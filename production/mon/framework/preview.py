#!/usr/bin/env python3
"""Look at an episode before its voices are paid for: python3 preview.py mon11 [mon12 ...] -> out/<id>/preview.jpg
One frame per shot (three for a money picture), timings guessed from the text as in tools/scene_check.py --estimate, plus
the scene check, the length (website and Reel copy) and the number of letters ElevenLabs will charge for.
PREVIEW_COLS sets the columns, PREVIEW_CHECK=0 skips the scene check, PREVIEW_VOICES=1 uses the recorded voices.
Shots are shared out over the processor cores."""
import glob, importlib.util, os, sys
from multiprocessing import Pool
ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
sys.path[:0] = [ROOT, os.path.join(ROOT, '..', '..', 'tools')]
from PIL import Image
from mon import engine as E, eleven, autoframe
import scene_check
if os.environ.get('PREVIEW_VOICES') != '1':
    scene_check._fake_voices(E)
EPS = {}


def load(sid):
    path = glob.glob(f'stories/{sid}_*.py')[0]
    spec = importlib.util.spec_from_file_location('s' + sid, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.EP


def job(a):
    sid, i, check = a
    ep = EPS[sid]
    s = ep.shots[i]
    ims = [Image.fromarray(E.render_frame(ep, int((s.start + s.dur * k) * E.FPS))).resize((270, 480))
           for k in ((0.3, 0.6, 0.93) if s.set in ('cards', 'board') else (0.6,))]
    probs = []
    if check:
        keep, ep.shots = ep.shots, [s]
        probs = scene_check.check_episode(E, ep)
        ep.shots = keep
    return sid, i, ims, probs


def main(ids):
    check = os.environ.get('PREVIEW_CHECK', '1') == '1'
    letters, jobs = {}, []
    for sid in ids:
        E.REEL, E.MAX_TOTAL = True, 1e9
        reel = load(sid)
        keep, autoframe.autoframe = autoframe.autoframe, lambda ep: ep   # only the length is needed
        reel = reel.build().total
        autoframe.autoframe = keep
        E.REEL, E.MAX_TOTAL = False, 330.0
        ep = load(sid)
        unused = [i for i in ep.order if not any(i in s.line_ids for s in ep.shots)]
        assert not unused, (sid, 'in no shot', unused)
        new = {}
        for i in ep.order:
            f, say, _ = eleven.line_file(ep.L[i]['say'], E.CAST[ep.L[i]['spk']]['voice'])
            if not os.path.exists(f):
                new[f] = len(say)
        EPS[sid] = ep.build()
        print(f'{sid}: about {ep.total:.0f}s, Reel {reel:.0f}s before tightening, {len(new)} new lines, {sum(new.values())} letters to voice', flush=True)
        jobs += [(sid, i, check) for i, s in enumerate(ep.shots) if s.name not in ('title', 'source')]
    got = {}
    with Pool() as p:
        for sid, i, ims, probs in p.imap(job, jobs):
            g = got.setdefault(sid, ([], []))
            g[0].extend(ims)
            g[1].extend(probs)
    cols = int(os.environ.get('PREVIEW_COLS', 9))
    for sid, (frames, probs) in got.items():
        rows = -(-len(frames) // cols)
        S = Image.new('RGB', (270 * cols, 480 * rows))
        for i, f in enumerate(frames):
            S.paste(f, (i % cols * 270, i // cols * 480))
        os.makedirs(f'out/{sid}', exist_ok=True)
        S.save(f'out/{sid}/preview.jpg', quality=85)
        if check:
            print(sid, '\n'.join(scene_check.summary(probs, 20)) or 'scene check ok')


main(sys.argv[1:])
