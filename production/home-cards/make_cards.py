#!/usr/bin/env python3
"""Home page series cards: one square picture per series with its main characters clearly in frame.

The round picture on each home page card (index.html, `.pal .face` and the "Meet the friends" rows) used to be a
zoomed crop of Episode 1's poster, which cut the leads off or showed only one of them (the founder, 2026-12-15:
"Ensure the main characters properly shown for that series"). These pictures are drawn with each series' own
render kit, so the characters look exactly as they do in the episodes: the leads standing together on their usual
set, cropped square around their faces.

    python3 production/home-cards/make_cards.py            # every series
    python3 production/home-cards/make_cards.py comp eng   # some of them

Writes img/home/<key>.webp (600x600). Needs the kits' own packages (pillow, numpy, pycairo).
Vedas and Money are square crops of their Episode 1 poster, which already shows both leads side by side.
The same file is the series' picture everywhere: home page card, "Meet the friends", the shelf heading (`face` in
browse.js, built from the series' page name) and the round avatar at the top of the series page (the founder, 2026-12-22).
ADDING A SERIES: write a function that returns a square RGBA/RGB image with the leads in the middle (faces in the
middle third, so the round crop keeps them), add it to CARDS, run the script and point the card's <img> at the file
with style="--x:50%;--y:50%;--z:1", and the series page's `.hero .av` <img> too. Name the file after the series' page (/money -> money.webp).
"""
import os
import sys
import importlib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'img', 'home')
SIZE = 600


def kit(path):
    """Put a render kit's framework folder first on the import path."""
    p = os.path.join(ROOT, 'production', path)
    if p not in sys.path:
        sys.path.insert(0, p)
    return p


def comp():
    """The Ways of Computers: Chutki and Kabir by the desk in their room (PIL kit)."""
    kit('comp/framework')
    art = importlib.import_module('comp.art')
    bg = art.get_set('room')['bg'].copy()
    for name, x, y in (('kabir', 420, 1560), ('chutki', 680, 1560)):
        im, (ax, ay) = art.draw_char(name, 'c', 0, 0, 1.0, False)
        bg.alpha_composite(im, (int(x - ax), int(y - ay)))
    return bg.crop((200, 760, 900, 1460))


def cairo_kit(path, pkg, setkw, actors, cam, box):
    """One still from a pycairo kit (Whisker, Superstitions, English, Science, Numbers): a single 10 s shot with
    no lines, drawn without any captions or titles, then cropped to box (x0, y0, x1, y1) in frame pixels.
    actors and cam are text, evaluated with the kit's engine names (Actor, fixed), so each kit uses its own."""
    import types
    from PIL import Image
    sys.modules.setdefault('soundfile', types.ModuleType('soundfile'))   # audio only; no voices are made here
    kit(path)
    E = importlib.import_module(pkg + '.engine')
    ns = dict(vars(E))
    ep = E.Episode(id='card', title='', subtitle='', quotes=[('', '')])
    ep.quotes, ep.rain = [], False
    ep.shot('card', dur=10.0, cam=eval(cam, ns), actors=eval(actors, ns), **setkw)
    ep.build()
    f = int(5 * E.FPS)   # mid-shot, away from the fade in and out
    arr = E.render_pair(ep, f)[1] if hasattr(E, 'render_pair') else E.render_frame(ep, f)
    return Image.fromarray(arr).crop(box)


def whisker():
    """The Ways of Whisker: Whisker and Tiger sitting together in their alley."""
    return cairo_kit('whisker/framework', 'whisker', dict(set='alley'),
                     "[Actor('whisker', 'sit', at=(450, 1800), smile=0.5, look=(0.3, 0)),"
                     " Actor('tiger', 'sit', at=(670, 1800), smile=0.6, look=(-0.5, 0))]",
                     'fixed(560, 1700, 1.9)', (160, 520, 920, 1280))


def superstitions():
    """The Ways of Superstitions: Kaalu in his lab glasses and Tara at the lab chalkboard."""
    return cairo_kit('science/framework', 'wos', dict(set='lab'),
                     "[Actor('kaalu', 'sit', at=(390, 1700), scale=1.5, glasses=1.0, smile=0.4, look=(0.4, 0)),"
                     " Actor('tara', 'stand', at=(690, 1880), scale=1.05, front=True, expr='happy', look=(-0.4, 0))]",
                     'fixed(540, 960, 1.0)', (150, 840, 910, 1600))


def english():
    """The Ways of English: Rumi and Bittu (in his station-master cap) on the Shabdpur Junction platform."""
    return cairo_kit('eng/framework', 'eng', dict(set='platform', tod='morning'),
                     "[Actor('rumi', 'stand', at=(370, 1872), scale=1.12, expr='happy', look=(0.3, 0)),"
                     " Actor('bittu', 'stand', at=(690, 1885), scale=1.15, expr='joy', look=(-0.3, 0))]",
                     'fixed(540, 1450, 1.0)', (150, 560, 910, 1320))


def science():
    """The Ways of Science: Mili and Gappu in their kitchen."""
    return cairo_kit('sci/framework', 'sci', dict(set='kitchen', bowl=False, rain=False),
                     "[Actor('mili', 'stand', at=(390, 1872), scale=1.15, expr='happy', look=(0.3, 0)),"
                     " Actor('gappu', 'stand', at=(660, 1885), scale=1.12, expr='joy', look=(-0.3, 0))]",
                     'fixed(540, 1450, 1.0)', (150, 440, 910, 1200))


def numbers():
    """The Ways of Numbers: Noor and Babloo at Dadi's Ek Number Kirana Store."""
    return cairo_kit('num/framework', 'num', dict(set='shop'),
                     "[Actor('noor', 'stand', at=(400, 1872), scale=1.15, expr='happy', look=(0.3, 0)),"
                     " Actor('babloo', 'stand', at=(670, 1880), scale=1.12, expr='joy', look=(-0.3, 0))]",
                     'fixed(540, 1450, 1.0)', (160, 460, 920, 1220))


def poster(path, box):
    """A square crop of a poster that already shows both leads."""
    from PIL import Image
    return Image.open(os.path.join(ROOT, 'img', path)).convert('RGB').crop(box)


def vedas():
    """The Way of Vedas: Baby and Baba on the terrace."""
    return poster('vedas/ep01.jpg', (0, 410, 540, 950))


def money():
    """The Ways of Money: Ira and Monty under Nani's gullak shelf."""
    return poster('mon/mon01.jpg', (0, 310, 460, 770))


CARDS = {'whisker': whisker, 'superstitions': superstitions, 'english': english, 'science': science,
         'computers': comp, 'numbers': numbers, 'vedas': vedas, 'money': money}


def main(keys):
    os.makedirs(OUT, exist_ok=True)
    for k in keys or CARDS:
        im = CARDS[k]().convert('RGB').resize((SIZE, SIZE), 1)   # 1 = LANCZOS
        path = os.path.join(OUT, f'{k}.webp')
        im.save(path, quality=86, method=6)
        print(k, path, os.path.getsize(path))


if __name__ == '__main__':
    main(sys.argv[1:])
