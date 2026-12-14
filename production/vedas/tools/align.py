"""Work out each beat's timing in an already-published Vedas episode, so a re-render from the JSON lines up
frame-for-frame with the old video (and its audio). Kokoro lines are re-synthesised to get their exact length;
edge-tts lines (Ma, guest kids, clerk) can't be re-made offline, so their length is measured from the old video:
shot starts are the pure-black first frames, and each caption's on-screen span is found by matching the caption
the engine would draw against the old frame."""
import sys, os, json, subprocess, numpy as np
FW, FH, FPS = 720, 1280, 24
Y0, Y1 = 250, 1010

def frames(path):
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    n = FW * FH * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape(FH, FW, 3)

def scan(path):
    black, white, dark = [], [], []
    for f in frames(path):
        black.append(int(f.max()) < 40 and float(f.mean()) < 0.8)   # shot starts dip to black (allow codec noise)
        z = f[Y0:Y1]
        white.append(np.packbits(z.min(2) > 200)); dark.append(np.packbits(z.max(2) < 90))
    return np.array(black), np.array(white), np.array(dark)

def main(ep_path, old_mp4, out_json, root):
    sys.path.insert(0, root)
    from bbanim import voice as V, compose as Cm
    from PIL import Image
    ep = json.load(open(ep_path, encoding='utf-8'))
    edge = {k for k, v in V.VOICES.items() if v.get('engine') == 'edge'}
    cache = old_mp4 + '.scan.npz'
    if os.path.exists(cache):
        z = np.load(cache); black, white, dark = z['black'], z['white'], z['dark']
    else:
        black, white, dark = scan(old_mp4); np.savez(cache, black=black, white=white, dark=dark)
    N = len(black)
    starts = [i for i in range(N) if black[i] and (i == 0 or not black[i - 1])]
    nseg = len(ep['shots']) + len(ep.get('cards', []))
    print('old frames', N, 'black starts', len(starts), 'segments', nseg)
    def W(i): return np.unpackbits(white[i])[:(Y1 - Y0) * FW].reshape(Y1 - Y0, FW)
    def D(i): return np.unpackbits(dark[i])[:(Y1 - Y0) * FW].reshape(Y1 - Y0, FW)
    # placeholder lengths for edge beats so timeline() can run
    for sh in ep['shots']:
        for b in sh.get('beats', []):
            if b.get('say') and not b.get('silent') and b.get('who', 'narr') in edge: b['_vlen'] = 1.0
    segs, total = Cm.timeline(ep)
    shots_old = starts[:len(ep['shots'])]
    report = []
    for si, (kind, st, dur, pl) in enumerate(segs[:len(ep['shots'])]):
        sh = pl['shot']; f0 = shots_old[si]
        f1 = shots_old[si + 1] if si + 1 < len(shots_old) else (starts[len(ep['shots'])] if len(starts) > len(ep['shots']) else N)
        nframes = f1 - f0
        # measure each spoken beat's caption span in the old shot
        spans = []
        for (bt, d, b) in pl['beats']:
            if not b.get('say'): spans.append(None); continue
            cap = Cm.caption_img(b.get('who', 'narr'), b['say'], sh.get('cap_box', False))
            yy = max(Cm.CAP_T, min(Cm.SAFE_B - cap.height, int(sh.get('cap_y', Cm.CAP_DEFAULT))))
            a = np.array(cap)
            def pts(m):
                ys, xs = np.where(m); ys = ys + yy - Y0; xs = xs + Cm.SAFE_L
                ok = (ys >= 0) & (ys < Y1 - Y0); return ys[ok], xs[ok]
            wy, wx = pts((a[..., 3] > 250) & (a[..., :3].min(2) > 200))
            dy_, dx_ = pts((a[..., 3] > 250) & (a[..., :3].max(2) < 60))
            sc = np.array([W(i)[wy, wx].mean() * D(i)[dy_, dx_].mean() for i in range(f0, f1)])
            on = np.where(sc > 0.5 * sc.max())[0] if sc.max() > 0.3 else []
            spans.append((on[0], on[-1]) if len(on) else None)
        # offsets: in the engine, beat k starts at (bt - st) seconds into the shot
        rows = []
        for (bt, d, b), sp in zip(pl['beats'], spans):
            rows.append(dict(who=b.get('who'), edge=b.get('who', 'narr') in edge and bool(b.get('say')) and not b.get('silent'),
                             eng_start=round((bt - st) * FPS, 1), eng_len=round(d * FPS, 1), old=sp))
        # calibrate threshold delay on non-edge beats: old_on_start - eng_start
        ds = [r['old'][0] - r['eng_start'] for r in rows if r['old'] and not r['edge']]
        de = [r['old'][1] - (r['eng_start'] + r['eng_len']) for r in rows if r['old'] and not r['edge']]
        report.append(dict(shot=si, frames_old=nframes, frames_eng=int(round(dur * FPS)), d_start=ds, d_end=de, rows=rows))
    json.dump(report, open(out_json, 'w'), indent=1, default=int)



def fit(ep_path, old_mp4, out_json, root):
    """Write episodes/timing/<id>.json: lengths for the beats whose voice can't be re-made (edge-tts),
    chosen so every caption starts on the same frame as in the old video and every shot has the same frame count."""
    sys.path.insert(0, root)
    from bbanim import voice as V, compose as Cm
    ep = json.load(open(ep_path, encoding='utf-8'))
    edge = {k for k, v in V.VOICES.items() if v.get('engine') == 'edge'}
    z = np.load(old_mp4 + '.scan.npz') if os.path.exists(old_mp4 + '.scan.npz') else None
    if z is None:
        b_, w_, d_ = scan(old_mp4); np.savez(old_mp4 + '.scan.npz', black=b_, white=w_, dark=d_); z = np.load(old_mp4 + '.scan.npz')
    black, white, dark = z['black'], z['white'], z['dark']
    N = len(black)
    starts = [i for i in range(N) if black[i] and (i == 0 or not black[i - 1])]
    ns = len(ep['shots'])
    assert len(starts) >= ns, f'found {len(starts)} shot starts for {ns} shots'
    bounds = starts[:ns] + [starts[ns] if len(starts) > ns else N]
    W = lambda i: np.unpackbits(white[i])[:(Y1 - Y0) * FW].reshape(Y1 - Y0, FW)
    D = lambda i: np.unpackbits(dark[i])[:(Y1 - Y0) * FW].reshape(Y1 - Y0, FW)
    # measured caption spans (frames from the old shot start), independent of timing
    spans = {}
    for si, sh in enumerate(ep['shots']):
        f0, f1 = bounds[si], bounds[si + 1]
        for bi, b in enumerate(sh.get('beats', [])):
            if not b.get('say'): continue
            cap = Cm.caption_img(b.get('who', 'narr'), b['say'], sh.get('cap_box', False))
            yy = max(Cm.CAP_T, min(Cm.SAFE_B - cap.height, int(sh.get('cap_y', Cm.CAP_DEFAULT))))
            a = np.array(cap)
            def pts(m):
                ys, xs = np.where(m); ys = ys + yy - Y0; xs = xs + Cm.SAFE_L
                ok = (ys >= 0) & (ys < Y1 - Y0); return ys[ok], xs[ok]
            wy, wx = pts((a[..., 3] > 250) & (a[..., :3].min(2) > 200))
            dy_, dx_ = pts((a[..., 3] > 250) & (a[..., :3].max(2) < 60))
            sc = np.array([W(i)[wy, wx].mean() * D(i)[dy_, dx_].mean() for i in range(f0, f1)])
            if sc.max() > 0.3:
                on = np.where(sc > 0.5 * sc.max())[0]
                spans[(si, bi)] = (int(on[0]), int(on[-1]))
    isedge = lambda b: b.get('say') and not b.get('silent') and b.get('who', 'narr') in edge
    over = {}
    def layout():
        for si, sh in enumerate(ep['shots']):
            for bi, b in enumerate(sh.get('beats', [])):
                b.pop('_dur', None)
                if isedge(b): b['_vlen'] = 1.0
                if (si, bi) in over: b['_dur'] = over[(si, bi)]
        segs, _ = Cm.timeline(ep)
        info = {}
        for si, (kind, st, dur, pl) in enumerate(segs[:ns]):
            info[si] = dict(dur=dur, beats=[((bt - st) * FPS, d * FPS) for (bt, d, b) in pl['beats']])
        return info
    info = layout()
    ds = [spans[(si, bi)][0] - info[si]['beats'][bi][0] for si, sh in enumerate(ep['shots'])
          for bi, b in enumerate(sh.get('beats', [])) if (si, bi) in spans and not any(isedge(x) for x in sh['beats'][:bi + 1])]
    dS = float(np.median(ds)); print('caption threshold delay', round(dS, 2), 'frames from', len(ds), 'beats')
    for si, sh in enumerate(ep['shots']):
        bl = sh.get('beats', [])
        for bi, b in enumerate(bl):
            if not isedge(b): continue
            cur_s, cur_l = info[si]['beats'][bi]
            j = next((k for k in range(bi + 1, len(bl)) if (si, k) in spans), None)
            if j is not None:
                c = (spans[(si, j)][0] - dS) - info[si]['beats'][j][0]
            else:
                c = (bounds[si + 1] - bounds[si]) - info[si]['dur'] * FPS
            over[(si, bi)] = (cur_l + c) / FPS
            info = layout()
    # snap each shot to its exact frame count: via its last pinned beat, or else its tail
    tails = {}
    for si, sh in enumerate(ep['shots']):
        ks = [bi for bi in range(len(sh.get('beats', []))) if (si, bi) in over]
        c = (bounds[si + 1] - bounds[si]) - info[si]['dur'] * FPS
        if abs(c) <= 0.25: continue
        if ks: over[(si, ks[-1])] += c / FPS
        else:
            tails[si] = float(sh.get('tail', 0.4)) + c / FPS; sh['tail'] = tails[si]
        info = layout()
    # end cards: same frame count as the old video (their lengths were tweaked after some renders)
    cards = {}
    cst = starts[ns:]
    if len(cst) == len(ep.get('cards', [])):
        for ci, c in enumerate(ep.get('cards', [])):
            nf = (cst[ci + 1] if ci + 1 < len(cst) else N) - cst[ci]
            if nf != int(round(float(c.get('dur', 10)) * FPS)): cards[ci] = nf / FPS
    elif cst and ep.get('cards'):
        # a card edge wasn't seen (card art that never dips fully black): fix the total on the last card
        have = sum(int(round(float(c.get('dur', 10)) * FPS)) for c in ep['cards'])
        diff = (N - cst[0]) - have
        if diff: cards[len(ep['cards']) - 1] = float(ep['cards'][-1].get('dur', 10)) + diff / FPS
    # verify
    worst = 0; bad = []
    for si, sh in enumerate(ep['shots']):
        nf_old = bounds[si + 1] - bounds[si]; nf_new = int(round(info[si]['dur'] * FPS))
        if nf_old != nf_new: bad.append((si, nf_old, nf_new))
        for bi, b in enumerate(sh.get('beats', [])):
            if (si, bi) in spans:
                e = abs((spans[(si, bi)][0] - dS) - info[si]['beats'][bi][0]); worst = max(worst, e)
    print('cards re-timed:', cards, end=' | ')
    print('shots with different frame counts:', bad, '| worst caption start error', round(worst, 1), 'frames')
    os.makedirs(os.path.dirname(out_json), exist_ok=True)
    json.dump({'_doc': 'Beat lengths (s) pinned to the published render so its audio lines up; written by production/vedas/tools/align.py',
               'source_frames': N, 'beats': {f'{si}.{bi}': round(v, 4) for (si, bi), v in over.items()},
               'tails': {str(si): round(v, 4) for si, v in tails.items()},
               'cards': {str(ci): round(v, 4) for ci, v in cards.items()}}, open(out_json, 'w'), indent=1)
    return bad, worst

if __name__ == '__main__':
    # run inside production/vedas/animation-framework:  python3 ../tools/align.py episodes/s2e03.json old/s2e03.mp4
    ep, old = sys.argv[1], sys.argv[2]
    eid = os.path.splitext(os.path.basename(ep))[0]
    fit(ep, old, sys.argv[3] if len(sys.argv) > 3 else os.path.join('episodes', 'timing', eid + '.json'), '.')
