#!/usr/bin/env python3
"""Look at a story before its voices exist: a contact sheet with guessed line lengths (no credits, no voice files).
Usage: python3 tools/preview.py stories/sci11_haldi.py [out.jpg] [moments per shot, default 1] [only,these,shots]
Needs: pip install pycairo numpy scipy pillow soundfile, and the fonts from ci_setup.sh."""
import importlib.util, multiprocessing, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, '..', '..', 'tools')]
import scene_check
from sci import engine as E
from PIL import Image, ImageDraw
scene_check._fake_voices(E)
story = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else '/tmp/preview.jpg'
n = int(sys.argv[3]) if len(sys.argv) > 3 else 1
only = sys.argv[4].split(',') if len(sys.argv) > 4 else None
spec = importlib.util.spec_from_file_location('story', story)
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
ep = mod.EP.build()
print(ep.id, f'{ep.total:.0f}s', len(ep.shots), 'shots')


def one(s):
    """The frames of one shot (each shot is drawn in its own process, so its caption place is worked out once)."""
    r = []
    for i in range(n):
        im = Image.fromarray(E.render_frame(ep, int((s.start + s.dur * ((i + 0.62) / n if n == 1 else (i + 0.5) / n)) * E.FPS))).resize((324, 576))
        ImageDraw.Draw(im).text((8, 8), s.name, fill=(255, 0, 0))
        r.append(im)
    return r


def shot_k(k):
    return one(todo[k])


todo = [s for s in ep.shots if s.name not in ('intro_slot', 'source') and not (only and s.name not in only)]
with multiprocessing.get_context('fork').Pool(os.cpu_count()) as pool:
    ims = [im for r in pool.imap(shot_k, range(len(todo)), chunksize=1) for im in r]
cols = 8
S = Image.new('RGB', (324 * cols, 576 * -(-len(ims) // cols)))
for i, im in enumerate(ims):
    S.paste(im, (i % cols * 324, i // cols * 576))
S.save(out, quality=85)
