#!/usr/bin/env python3
"""Episode covers (the site's posters): one frame of the story with no caption on it, cropped to the characters.

  python3 covers.py ep13 [ep14 ...]     # -> img/<id>-v2.webp and .jpg (540x960)

COVERS holds, for each episode: seconds into the website cut, then the crop's left, top and width in the 1080x1920
frame (its height is width * 16 / 9), then the gamma (below 1 brightens a night scene).
Pick a funny or mysterious moment that fits the title and doesn't give the ending away. Keep the characters in the lower
part (about 45-92% down): the audio-only screen shows a square and the "next" cards a 3:4 cut from there (season.html).
The app keeps every picture it has seen, so a changed cover needs a NEW file name: raise VERSION and update "poster" in
episodes.json.
"""
import glob, importlib.util, os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from PIL import Image
from whisker import engine

VERSION = 'v2'
COVERS = {
    'ep13': (214.5, 90, 40, 900, 0.88),    # Tiger guards the fish cart, Kaalu below
    'ep14': (199, 0, 0, 940, 1),           # Sheru growls, Tiger in front of Mithu
    'ep15': (115, 30, 0, 950, 1),          # the dustbin lid, about to roll the wrong way
    'ep16': (127, 75, 0, 920, 0.92),       # the grumpy cloud cat on Tiger's back
    'ep17': (156, 175, 150, 905, 1),       # a quiet morning by the closed tea stall
    'ep18': (17.5, 80, 130, 860, 0.84),    # the thief sniffs the fish while Whisker sleeps
    'ep19': (25, 25, 0, 1000, 0.94),       # two eyes and a wonky tail under the tub
    'ep20': (204, 90, 290, 800, 1),        # stuck under the door, tail up
    'ep21': (75, 50, 0, 980, 1),           # Tiger wishes to be everybody else
    'ep22': (58, 40, 0, 920, 1),           # two cats, one sunny spot
    'ep23': (17, 130, 390, 790, 1),        # Tiger and the bird in the bookshop cage
    'ep24': (87, 130, 200, 860, 1),        # under the autumn tree
}


def frame(eid, t):
    path = glob.glob(os.path.join(ROOT, 'stories', f'{eid}_*.py'))[0]
    spec = importlib.util.spec_from_file_location('story', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    engine.rules_captions = lambda *a, **k: None      # no story lines on a cover
    return Image.fromarray(engine.render_frame(mod.EP.build(), int(t * engine.FPS)))


def cover(eid):
    t, x, y, w, gamma = COVERS[eid]
    h = round(w * 16 / 9)
    assert x + w <= engine.W and y + h <= engine.H, f'{eid}: the crop leaves the frame'
    im = frame(eid, t).crop((x, y, x + w, y + h)).resize((540, 960), Image.LANCZOS)
    if gamma != 1:
        im = im.point([round(255 * (v / 255) ** gamma) for v in range(256)] * 3)
    out = os.path.join(ROOT, '..', '..', '..', 'img', f'{eid}-{VERSION}')
    im.save(out + '.webp', quality=78, method=6)
    im.save(out + '.jpg', quality=86, progressive=True)


if __name__ == '__main__':
    for eid in sys.argv[1:]:
        cover(eid)
