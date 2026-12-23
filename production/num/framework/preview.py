#!/usr/bin/env python3
"""Look at an episode before its voices are paid for: python3 preview.py num11 [num12 ...] -> out/<id>/preview.jpg
One frame per shot (two for a maths picture), timings guessed from the text as in tools/scene_check.py --estimate, plus
the scene check and the number of letters ElevenLabs will charge for. PREVIEW_COLS sets the columns."""
import glob, importlib.util, os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
sys.path[:0] = [ROOT, os.path.join(ROOT, '..', '..', 'tools')]
from PIL import Image
from num import engine as E, eleven
import scene_check
scene_check._fake_voices(E)


def main(sid):
    path = glob.glob(f'stories/{sid}_*.py')[0]
    spec = importlib.util.spec_from_file_location('s' + sid, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    ep = m.EP
    seen = {}
    for i in ep.order:
        f, say, _ = eleven.line_file(ep.L[i]['say'], E.CAST[ep.L[i]['spk']]['voice'])
        if not os.path.exists(f):
            seen[f] = len(say)
    ep = ep.build()
    only = os.environ.get('PREVIEW_ONLY', '')   # first letters of line ids, e.g. mnr: just the shots with those lines
    frames = []
    for s in ep.shots:
        for k in ((0.3, 0.6, 0.93) if s.set == 'maths' else (0.6,)):
            if s.name.endswith('_wait') or s.name == 'title' and not os.environ.get('PREVIEW_ALL'):
                continue
            if only and not any(i[0] in only for i in s.line_ids):
                continue
            frames.append(E.render_frame(ep, int((s.start + s.dur * k) * E.FPS)))
    cols = int(os.environ.get('PREVIEW_COLS', 9))
    rows = -(-len(frames) // cols)
    S = Image.new('RGB', (216 * cols, 384 * rows))
    for i, f in enumerate(frames):
        S.paste(Image.fromarray(f).resize((216, 384)), (i % cols * 216, i // cols * 384))
    os.makedirs(f'out/{sid}', exist_ok=True)
    S.save(f'out/{sid}/preview.jpg', quality=85)
    print(f'{sid}: about {ep.total:.0f}s, {len(seen)} new lines, {sum(seen.values())} letters to voice')
    if os.environ.get('PREVIEW_CHECK', '1') == '1':
        print('\n'.join(scene_check.summary(scene_check.check_episode(E, ep), 20)) or '  scene check ok')


for x in sys.argv[1:]:
    main(x)
