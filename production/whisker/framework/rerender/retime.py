"""Rebuild a published Whisker episode's timing from its burned captions, so the engine redraws it in sync with
the published soundtrack. Usage: retime.py <framework_dir> <story.py> <ocr.json> <published.mp4> -> prints report;
import and call load_timed() to get a timed Episode."""
import sys, os, json, re, difflib, importlib.util, tempfile, subprocess, hashlib
import numpy as np, soundfile as sf

def norm(s): return re.sub(r'[^a-z]', '', s.lower())

def segments(ocr):
    segs, cur = [], None
    for t, x in ocr:
        n = norm(x)
        if len(n) < 3:
            if cur: segs.append(cur); cur = None
            continue
        if cur and difflib.SequenceMatcher(None, cur['n'], n).ratio() > 0.55:
            cur['end'] = t
            if len(n) > len(cur['n']): cur['n'] = n
        else:
            if cur: segs.append(cur)
            cur = {'start': t, 'end': t, 'n': n}
    if cur: segs.append(cur)
    return segs

def load_timed(fw, story, ocr_path, pub, verbose=True):
    sys.path.insert(0, fw)
    from whisker import voices, engine
    tmp = tempfile.mkdtemp()
    def fake(text, vkey, out_path=None):            # timing comes from the published video, not from new voices
        # stand-in voice: one tone per phrase, 0.45 s pauses between, ~0.065 s per letter, so stories that
        # trim silence or look for sentence breaks in a line (ep34 _cuts, ep37 _synth_trim) still work
        parts = [x for x in re.split(r'(?<=[.!?,;:\u2014])\s+', text) if x.strip()] or [text]
        sr = 24000; a = [np.zeros(int(0.05 * sr))]
        for k, x in enumerate(parts):
            t = np.arange(int(max(0.25, len(x) * 0.065) * sr)) / sr
            a.append(0.3 * np.sin(2 * np.pi * 220 * t))
            if k < len(parts) - 1: a.append(np.zeros(int(0.45 * sr)))
        a.append(np.zeros(int(0.05 * sr))); a = np.concatenate(a)
        p = os.path.join(tmp, hashlib.md5((vkey + '|' + text).encode()).hexdigest() + '.wav')
        if not os.path.exists(p): sf.write(p, a, sr)
        return p, len(a) / sr
    voices.synth = fake
    spec = importlib.util.spec_from_file_location('story', story); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); ep = mod.EP.build()
    raw = json.load(open(ocr_path)); segs = segments(raw)
    order = [i for s in ep.shots for i in s.line_ids]
    nocap = {i for s in ep.shots if s.name in ('title', 'end', 'source', 'season') for i in s.line_ids}   # cards draw no captions
    # match each line (in order) to the OCR segment whose text matches best, scanning forward
    meas, k = {}, 0
    for i in order:
        n = norm(ep.L[i]['text']); best, bj = 0, None
        for j in range(k, min(k + 6, len(segs))):
            r = difflib.SequenceMatcher(None, n, segs[j]['n']).ratio()
            if r > best: best, bj = r, j
        if bj is not None and best > 0.45:
            st = segs[bj]['start']
            # a segment can start with the previous short line still showing (ep33 "Scooters honked." then
            # "Pressure cookers shrieked."): start at the first frame that shows this line's opening words
            pre = n[:10]
            st = next((t for t, x in raw if segs[bj]['start'] <= t <= segs[bj]['end'] and pre in norm(x)), st)
            meas[i] = (st, segs[bj]['end'], best); k = bj + 1
            continue
        # fallback: a short line that shares the caption band with sound words (ep33 "Bruno snored. PSSSSHHH!")
        # gets merged into its neighbour's segment; take the first frame after the last match that contains it
        t0 = max((m[0] for m in meas.values()), default=-1.0)
        hit = [t for t, x in raw if t0 < t < t0 + 30 and len(n) >= 6 and n in norm(x)]
        if hit:
            run = [hit[0]]
            for t in hit[1:]:
                if t - run[-1] > 0.3: break
                run.append(t)
            meas[i] = (run[0], run[-1], 0.5)
        elif verbose and i not in nocap and len(n) >= 6: print('  no caption found for line', i, ep.L[i]['text'][:50])
    # published audio for mouth envelopes
    wav = os.path.join(tmp, 'pub.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pub, '-ac', '1', '-ar', '44100', wav], check=True)
    A, sr = sf.read(wav)
    # caption visible ~ [at-0.1+fade, at+dur+0.25-fade]: first guess dur = visible length - 0.15
    for i in order:
        if i in meas: ep.L[i]['dur'] = max(0.5, meas[i][1] - meas[i][0] + 0.125 - 0.15)
    for it in range(6):
        ep.pad = None
        for ep.pad in (1.0, 0.85, 0.7, 0.55, 0.4, 0.3):
            ep._timing()
            if ep.total <= engine.MAX_TOTAL: break
        # predicted 'at' vs measured onset: fix each line's duration from the gap to the next measured line
        offs = [meas[i][0] - ep.L[i]['at'] for i in order if i in meas]
        c = float(np.median(offs))                    # constant OCR onset offset
        mo = [i for i in order if i in meas]
        for a, b in zip(mo, mo[1:]):
            # lines between two measured ones (caption not found): the gap error goes on the line just before b
            err = (meas[b][0] - meas[a][0]) - (ep.L[b]['at'] - ep.L[a]['at'])
            fix = order[order.index(b) - 1]
            ep.L[fix]['dur'] = max(0.3, ep.L[fix]['dur'] + err)
    ep._timing()
    # whole-episode shift: captions show ~0.06 s before their line starts (fade-in seen at 8 fps). A different
    # offset means the opening ran a little longer or shorter when it was published: move the title hold.
    offs = [meas[i][0] - ep.L[i]['at'] for i in order if i in meas]
    if offs:
        sh = float(np.median(offs)) + 0.06
        if abs(sh) > 0.03 and any(x.name == 'title' for x in ep.shots):
            ep.title_hold = max(0.5, ep.title_hold + sh)
            ep._timing()
    # closing cards (no voice lines): match their starts to the published video, and its total length
    dur_pub = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', pub],
                                   capture_output=True, text=True).stdout)
    ocr = json.load(open(ocr_path)); last = max(meas[i][1] for i in meas) if meas else 0
    def onset(word):
        return next((t for t, x in ocr if t > last and word in norm(x)), None)
    names = [s.name for s in ep.shots]
    for nm, word in (('source', 'fromthesource'), ('season', 'endofseason')):
        t = onset(word)
        if nm in names and t is not None:
            i = names.index(nm); prev = ep.shots[i - 1]
            prev.fixed_dur = max(1.0, (t - 0.8 - 0.05) - prev.start)
            ep._timing()
    ep.shots[-1].fixed_dur = max(1.0, dur_pub - ep.shots[-1].start)
    ep._timing()
    offs = np.array([meas[i][0] - ep.L[i]['at'] for i in order if i in meas]); c = float(np.median(offs))
    for i in order:
        l = ep.L[i]; s0 = int(l['at'] * sr); s1 = int((l['at'] + l['dur']) * sr)
        p = os.path.join(tmp, f'l{i}.wav'); sf.write(p, A[s0:s1] if s1 > s0 else np.zeros(100), sr)
        l['path'] = p; l['env'] = voices.envelope(p, engine.FPS)
    if verbose:
        print(f'{ep.id}: pad {ep.pad}, total {ep.total:.2f}s vs published {dur_pub:.2f}s; onset offset {c:.3f}s, '
              f'residual max {np.abs(offs - c).max():.3f}s, lines matched {len(meas)}/{len(order)}')
    return ep, dur_pub

if __name__ == '__main__':
    load_timed(*sys.argv[1:5])
