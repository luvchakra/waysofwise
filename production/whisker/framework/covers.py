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
import glob, importlib.util, os, subprocess, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from PIL import Image
from whisker import engine

VERSION = 'v2'
COVERS = {
    'ep01': (71.8, 110, 0, 800, 1),        # Tiger is cross, Whisker sits down beside him
    'ep02': (75.9, 180, 0, 900, 1),        # somebody grey behind the cooler
    'ep03': (157.8, 130, 0, 900, 0.88),    # a big moon over the roofs
    'ep04': (98.1, 40, 0, 920, 1),         # Whisker's paw goes up
    'ep05': (80.3, 100, 100, 760, 1),      # a paw stuck in the jar
    'ep06': (213, 270, 100, 790, 1),        # climbing up to the tank
    'ep07': (83.3, 230, 0, 800, 0.85),     # the smell comes over the locked gate
    'ep08': (69.1, 15, 0, 920, 1),         # Tiger and the nest
    'ep09': (74.2, 220, 240, 760, 0.82),   # Bruno on a wobbling paint tin
    'ep10': (94.9, 40, 0, 1000, 1),        # peeping at what grows under the mud
    'ep11': (27.2, 90, 40, 720, 1),        # Whisker asleep on his secret
    'ep12': (168.9, 170, 0, 900, 0.72),    # six cats in one drum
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
    'ep25': (8, 104, 120, 800, 1),         # King Tiger on the drum
    'ep26': (160, 60, 60, 980, 1),         # Tiger sits down in Sheru's street
    'ep27': (7, 194, 100, 800, 1),         # alone on a ledge in the fog
    'ep28': (71, 60, 20, 1000, 1),         # the rat in the story is growing
    'ep29': (13, 180, 0, 900, 1),          # Tiger guards a drum full of treasure
    'ep30': (106, 100, 280, 800, 0.72),    # a paw on something very big
    'ep31': (62, 50, 30, 1000, 0.82),      # the monster on the wall
    'ep32': (144, 40, 20, 1000, 1),        # one big dog, three cats on the wall
    'ep33': (22, 80, 0, 1000, 1),          # asleep beside the tuba
    'ep34': (22, 60, 60, 900, 1),          # what is that stripe?
    'ep35': (111, 130, 231, 950, 1),       # Tiger finds the ants
    'ep36': (19, 60, 60, 900, 1),          # just one more
    'ep37': (12, 0, 60, 900, 1),           # Tiger runs at sunrise
    'ep38': (24, 80, 100, 1000, 0.95),     # a very funny smell
    'ep39': (23, 100, 0, 900, 1),          # nose to nose
    'ep40': (21, 90, 60, 950, 0.88),       # somebody under the step
    'ep41': (27, 0, 0, 1000, 0.95),        # two eyes in the crate
    'ep42': (21, 0, 0, 1080, 0.68),        # the torch finds a tail
    'ep43': (4, 0, 20, 900, 1),            # flat ears on the drum
    'ep44': (177, 40, 60, 1000, 1),        # thinking about the wheel
    'ep45': (15, 180, 130, 900, 0.95),     # it wasn't me, it was my paws
    'ep46': (24, 40, 60, 1000, 1),         # Sultan dangles the bag
    'ep47': (8, 0, 60, 1000, 1),           # a rat as big as a goat
    'ep48': (138, 260, 380, 800, 1),       # the cushion bursts on the roof
    'ep49': (11, 170, 330, 720, 0.8),       # a tiny light under the glass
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
    if len(sys.argv) == 2:
        cover(sys.argv[1])
    else:       # one process each: a story file changes the drawing code (Tiger's tail), which must not reach the next one
        for eid in sys.argv[1:]:
            subprocess.run([sys.executable, __file__, eid], check=True)
