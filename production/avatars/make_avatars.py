#!/usr/bin/env python3
"""Profile pictures for the Account page ("Pick your picture!"), drawn from each series' cast.

Every picture is a 100x100 SVG in img/avatars/<id>.svg: a coloured round tile with a flat, friendly face,
the same style as the animal set. Two parts cover almost any cast:

  cat(...)     a cat head (ears, muzzle, coloured eyes, whiskers) with extras: stripes, ear notch, patch,
               collar, scar, fluffy cheeks, lab glasses
  person(...)  head and shoulders: skin, hair style, glasses, moustache, bindi, earrings and an outfit

ADDING A NEW SERIES (the site picks it up with no other code change):
  1. Look at the series' own art (posters img/<series>/epNN.jpg, the engine's palettes, e.g. whisker/art.py)
     and add 3-6 entries to CAST below, each with a short lowercase id (a-z only, 2-16 letters, unique
     across all series, because it is what the account stores) and a friendly label.
  2. Add the series to SECTIONS (title + ids, in the order they should show).
  3. Run  python3 production/avatars/make_avatars.py  from the repo root. It writes the SVGs, rewrites the
     AVATAR_SECTIONS block in config.js and saves a preview sheet to production/avatars/sheet.html.
  Keep the animals section last-but-one and the first-letter tile last (account.html adds that one).
Ids already in use must never be renamed or removed: viewers who picked them would lose their picture.
"""
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'img', 'avatars')
INK = '#2b1a1e'


def svg(bg, body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><clipPath id="c"><circle cx="50" cy="50" r="50"/>'
            '</clipPath></defs><circle cx="50" cy="50" r="50" fill="%s"/><g clip-path="url(#c)">%s</g></svg>' % (bg, body))


# ------------------------------------------------------------------ cats
def cat(bg, fur, eye, ear='#f2b4b0', muzzle=None, stripes=None, notch=False, patch=None, collar=None,
        scar=False, fluffy=False, glasses=None, whisker='#5a4a4a', small=False):
    s = []
    k = 0.9 if small else 1.0           # kittens: a slightly smaller, rounder head with bigger eyes
    def X(x): return 50 + (x - 50) * k
    def Y(y): return 56 + (y - 56) * k
    if fluffy:
        s.append('<path d="M%.1f 58l-8-4 6-3-7-6 8 0-3-7 8 4M%.1f 58l8-4-6-3 7-6-8 0 3-7-8 4" fill="%s"/>' % (X(22), X(78), fur))
    s.append('<path d="M%.1f %.1fL%.1f %.1fl%.1f %.1fzM%.1f %.1fL%.1f %.1fl%.1f %.1fz" fill="%s"/>' % (
        X(22), Y(40), X(26), Y(14), 20 * k, 16 * k, X(78), Y(40), X(74), Y(14), -20 * k, 16 * k, fur))
    s.append('<path d="M%.1f %.1fl%.1f %.1f %.1f %.1fzM%.1f %.1fl%.1f %.1f %.1f %.1fz" fill="%s"/>' % (
        X(27), Y(34), 2 * k, -13 * k, 10 * k, 9 * k, X(73), Y(34), -2 * k, -13 * k, -10 * k, 9 * k, ear))
    if notch:   # Whisker's and Megh's nicked left ear
        s.append('<path d="M%.1f %.1fl5 2-4 4z" fill="%s"/>' % (X(23.5), Y(25), bg))
    s.append('<ellipse cx="50" cy="56" rx="%.1f" ry="%.1f" fill="%s"/>' % (31 * k, 27 * k, fur))
    if patch:
        s.append('<path d="M%.1f %.1fq%.1f %.1f %.1f 1q-1 9-7 13q-7-2-%.1f-14z" fill="%s"/>' % (
            X(29), Y(42), 9 * k, -12 * k, 22 * k, 15 * k, patch))
    if stripes:  # forehead and cheek stripes
        s.append('<path d="M50 %.1fv%.1fM%.1f %.1fl2 %.1fM%.1f %.1fl-2 %.1f" stroke="%s" stroke-width="3" stroke-linecap="round" fill="none"/>' % (
            Y(30), 9 * k, X(42), Y(32), 7 * k, X(58), Y(32), 7 * k, stripes))
        s.append('<path d="M%.1f %.1fh6M%.1f %.1fh5M%.1f %.1fh-6M%.1f %.1fh-5" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>' % (
            X(20), Y(52), X(21), Y(58), X(80), Y(52), X(79), Y(58), stripes))
    if muzzle:
        s.append('<ellipse cx="45" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/><ellipse cx="55" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (
            Y(65), 8 * k, 7 * k, muzzle, Y(65), 8 * k, 7 * k, muzzle))
    if scar:    # Bruno's old scar over the right eye
        s.append('<path d="M%.1f %.1fl5 13" stroke="#c9a68a" stroke-width="2" stroke-linecap="round"/>' % (X(64), Y(42)))
    er = 5.6 * (1.15 if small else 1)
    for ex in (X(38), X(62)):
        s.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (ex, Y(52), er, eye))
        s.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (ex, Y(52), er * 0.42, er * 0.86, INK))
        s.append('<circle cx="%.1f" cy="%.1f" r="1.7" fill="#fff"/>' % (ex + 1.6, Y(50)))
    s.append('<path d="M47 %.1fh6l-3 3.5z" fill="#ff8fa3"/>' % Y(60))
    s.append('<path d="M50 %.1fv2.5M50 %.1fq-4 3-7 0M50 %.1fq4 3 7 0" fill="none" stroke="%s" stroke-width="2" stroke-linecap="round"/>' % (
        Y(63.5), Y(66), Y(66), INK))
    s.append('<path d="M%.1f %.1fh-12M%.1f %.1fl-11 3M%.1f %.1fh12M%.1f %.1fl11 3" stroke="%s" stroke-width="1.6" stroke-linecap="round" opacity=".75"/>' % (
        X(30), Y(60), X(30), Y(64), X(70), Y(60), X(70), Y(64), whisker))
    if collar:  # Sultan's blue collar and bell
        s.append('<path d="M26 79q24 12 48 0l2 6q-26 13-52 0z" fill="%s"/><circle cx="50" cy="88" r="4.5" fill="#d8dde6"/><circle cx="50" cy="89" r="1.2" fill="#6b7280"/>' % collar)
    if glasses:  # Science's Kaalu: round lab glasses
        s.append('<g fill="none" stroke="%s" stroke-width="3"><circle cx="%.1f" cy="%.1f" r="9"/><circle cx="%.1f" cy="%.1f" r="9"/>'
                 '<path d="M%.1f %.1fh6"/></g>' % (glasses, X(38), Y(52), X(62), Y(52), 47, Y(52)))
    return svg(bg, ''.join(s))


# ------------------------------------------------------------------ people
def person(bg, skin, hair, outfit, hair_style='short', eyes='open', glasses=None, mustache=False, bindi=False,
           earrings=None, temples=None, blush=True, mouth='smile'):
    s = []
    hx, hy, rx, ry = 50, 47, 20, 22
    # back hair (behind the head)
    if hair_style == 'buns':        # Baby: two round side buns
        s.append('<circle cx="27" cy="42" r="10" fill="%s"/><circle cx="73" cy="42" r="10" fill="%s"/>' % (hair, hair))
    if hair_style == 'topbun':      # Ma / Dadi: bun on top
        s.append('<circle cx="50" cy="21" r="8" fill="%s"/>' % hair)
    # body / outfit
    s.append(outfit)
    if hair_style == 'braid':       # Tara: long side braid with a red bow
        s.append('<path d="M31 44q-6 18 -1 38" stroke="%s" stroke-width="8" stroke-linecap="round" fill="none"/>' % hair)
        s.append('<path d="M27 52h8M27 60h8M27 68h8M28 76h7" stroke="#00000033" stroke-width="1.5"/>')
        s.append('<path d="M30 83l-7-4v8zM30 83l7-4v8z" fill="#e23b3b"/><circle cx="30" cy="83" r="2" fill="#b82525"/>')
    # neck, ears, head
    s.append('<rect x="44" y="62" width="12" height="14" rx="3" fill="%s"/>' % skin)
    s.append('<ellipse cx="30.5" cy="50" rx="3.6" ry="5" fill="%s"/><ellipse cx="69.5" cy="50" rx="3.6" ry="5" fill="%s"/>' % (skin, skin))
    s.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s"/>' % (hx, hy, rx, ry, skin))
    if earrings:
        s.append('<circle cx="30" cy="56.5" r="2.2" fill="%s"/><circle cx="70" cy="56.5" r="2.2" fill="%s"/>' % (earrings, earrings))
    # front hair
    if hair_style in ('buns', 'topbun'):
        s.append('<path d="M30 47q-1-22 20-23q21 1 20 23q-4-12-20-13q-16 1-20 13z" fill="%s"/>' % hair)
    elif hair_style == 'braid':
        s.append('<path d="M29.5 50q-2-27 20.5-27q23 0 20.5 27l-2-9q-1-4-4-4h-29q-3 0-4 4z" fill="%s"/>' % hair)
    elif hair_style == 'short':     # Baba: short side-parted hair
        s.append('<path d="M30 46q-2-23 21-23q19 0 19 21q-3-9-10-11q-12 4-26 2q-3 4-4 11z" fill="%s"/>' % hair)
    elif hair_style == 'bald':      # Pappu chacha: bald top, hair at the sides, three curls on top
        s.append('<path d="M30.5 52q-1-10 3-14l3 1q-2 6-1.5 14zM69.5 52q1-10-3-14l-3 1q2 6 1.5 14z" fill="%s"/>' % hair)
        s.append('<path d="M46 26q-1-5 2-5q2 1 0 4M50 25q0-5 3-5q2 1 0 4M54 26q1-4 4-4q2 2-1 4" fill="none" stroke="%s" stroke-width="1.4" stroke-linecap="round"/>' % hair)
        s.append('<ellipse cx="44" cy="31" rx="5" ry="2.5" fill="#fff" opacity=".28"/>')
    if temples:  # greying temples
        s.append('<path d="M30 46q0-5 2-8l2 1q-1 4-1 8zM70 46q0-5-2-8l-2 1q1 4 1 8z" fill="%s"/>' % temples)
    if bindi:
        s.append('<circle cx="50" cy="37" r="1.8" fill="#d6202f"/>')
    # eyes
    if eyes == 'closed':
        s.append('<path d="M38 49q4 3 7 0M55 49q4 3 7 0" fill="none" stroke="%s" stroke-width="2" stroke-linecap="round"/>' % INK)
    elif eyes == 'big':   # Science style: big white eyes with dark pupils
        for ex in (42, 58):
            s.append('<ellipse cx="%d" cy="49" rx="5" ry="5.6" fill="#fff"/><circle cx="%d" cy="49.5" r="3.1" fill="%s"/><circle cx="%.1f" cy="48" r="1.1" fill="#fff"/>' % (ex, ex, INK, ex + 1.1))
    else:
        for ex in (42, 58):
            s.append('<circle cx="%d" cy="49" r="3.2" fill="%s"/><circle cx="%.1f" cy="47.8" r="1.1" fill="#fff"/>' % (ex, INK, ex + 1.1))
    s.append('<path d="M38 43q4-2 7 0M55 43q4-2 7 0" fill="none" stroke="%s" stroke-width="1.6" stroke-linecap="round" opacity=".8"/>' % INK)
    if glasses:
        s.append('<g fill="none" stroke="%s" stroke-width="1.8"><circle cx="42" cy="49" r="6.4"/><circle cx="58" cy="49" r="6.4"/><path d="M48.4 48.5q1.6-1.3 3.2 0M35.6 48l-5-1.5M64.4 48l5-1.5"/></g>' % glasses)
    if blush:
        s.append('<ellipse cx="36" cy="57" rx="3.6" ry="2.4" fill="#ff8fa3" opacity=".45"/><ellipse cx="64" cy="57" rx="3.6" ry="2.4" fill="#ff8fa3" opacity=".45"/>')
    s.append('<path d="M48.5 52.5q1.5 2 3 0" fill="none" stroke="#00000040" stroke-width="1.3" stroke-linecap="round"/>')
    if mustache:
        s.append('<path d="M50 57.5q-4-3-8.5-.5q-2.5 2.5 1 3q4-1 7.5-1.5q3.5.5 7.5 1.5q3.5-.5 1-3q-4.5-2.5-8.5.5z" fill="%s"/>' % INK)
        if mouth == 'grin':
            s.append('<path d="M45 61.5q5 5 10 0z" fill="#fff" stroke="%s" stroke-width="1.4" stroke-linejoin="round"/>' % INK)
        else:
            s.append('<path d="M46 62.5q4 2.5 8 0" fill="none" stroke="%s" stroke-width="1.6" stroke-linecap="round"/>' % INK)
    elif mouth == 'open':
        s.append('<path d="M44.5 58.5q5.5 7.5 11 0z" fill="#8f2236"/><path d="M47 62.6q3-2 6 0q-3 1.6-6 0z" fill="#ff8fa3"/>')
    else:
        s.append('<path d="M45 59.5q5 4.5 10 0" fill="none" stroke="%s" stroke-width="1.8" stroke-linecap="round"/>' % INK)
    # people are drawn a little larger so their faces fill the tile like the animals do
    return svg(bg, '<g transform="translate(50 60) scale(1.12) translate(-50 -60)">' + ''.join(s) + '</g>')


SHOULDERS = 'M14 106q0-28 22-32q7-1 14 4q7-5 14-4q22 4 22 32z'


def hoodie(c, star='#ffd23f'):   # Baby's purple hoodie with drawstrings and a star
    return ('<path d="%s" fill="%s"/><path d="M38 74q12 9 24 0" fill="none" stroke="#00000022" stroke-width="3"/>'
            '<path d="M45 79v11M55 79v11" stroke="#fff" stroke-width="1.5"/><circle cx="45" cy="91" r="1.6" fill="#fff"/><circle cx="55" cy="91" r="1.6" fill="#fff"/>'
            '<path d="M70 86l1.6 3.4 3.7.4-2.8 2.5.8 3.7-3.3-1.9-3.3 1.9.8-3.7-2.8-2.5 3.7-.4z" fill="%s"/>' % (SHOULDERS, c, star))


def kurta_shawl(kurta, shawl):  # Baba: mustard kurta, maroon shawl on his right shoulder
    return ('<path d="%s" fill="%s"/><path d="M50 76v24" stroke="#00000030" stroke-width="1.4"/>'
            '<circle cx="50" cy="82" r="1.3" fill="#fff"/><circle cx="50" cy="88" r="1.3" fill="#fff"/><circle cx="50" cy="94" r="1.3" fill="#fff"/>'
            '<path d="M14 106q0-28 22-32q4 0 6 2q-12 10-14 30z" fill="%s"/><path d="M38 77q-9 10-10 28" fill="none" stroke="#f2c14e" stroke-width="1.2" stroke-dasharray="2.5 2"/>'
            % (SHOULDERS, kurta, shawl))


def saree(cloth, border, blouse=None):  # white saree with a red border over the left shoulder
    s = '<path d="%s" fill="%s"/>' % (SHOULDERS, blouse or cloth)
    if blouse:
        s += '<path d="M44 76q6 6 12 0l4 30h-20z" fill="%s"/>' % cloth
    s += '<path d="M38 75l34 30h-10l-28-26z" fill="%s"/><path d="M36 75l36 31" stroke="%s" stroke-width="5"/>' % (cloth, border)
    return s


def check_shirt(base, line):   # Pappu chacha: blue checked shirt, collar, pocket with a pen
    s = '<path d="%s" fill="%s"/>' % (SHOULDERS, base)
    s += '<g stroke="%s" stroke-width="1.6" opacity=".55">' % line
    s += ''.join('<path d="M%d 76v30"/>' % x for x in range(20, 84, 6))
    s += ''.join('<path d="M12 %dh76"/>' % y for y in range(80, 106, 6)) + '</g>'
    s += '<path d="M42 74l8 8 8-8-3-2-5 5-5-5z" fill="#cfe2fb"/><path d="M50 82v24" stroke="#2f4f80" stroke-width="1.2"/>'
    s += '<rect x="58" y="86" width="9" height="9" rx="1" fill="none" stroke="#2f4f80" stroke-width="1.3"/><path d="M61 83v8" stroke="#2f4f80" stroke-width="2" stroke-linecap="round"/>'
    return s


def kurta_dots(c, dot):  # Tara: pink kurta with yellow dots
    s = '<path d="%s" fill="%s"/><path d="M50 76v12" stroke="#00000030" stroke-width="1.4"/>' % (SHOULDERS, c)
    s += ''.join('<circle cx="%d" cy="%d" r="1.1" fill="%s"/>' % (x, y, dot) for x in range(22, 82, 7) for y in range(84, 104, 7) if abs(x - 50) > 3)
    return s


SKIN_V = '#c68a5c'    # Vedas family
SKIN_S = '#d99a6c'    # Science characters

CAST = {
    # Whisker & Tiger (palettes from production/whisker/framework/whisker/art.py)
    'whisker': ('Whisker, the wise grey cat', cat('#ffd166', '#8d929c', '#e3a536', ear='#e8b4a8', muzzle='#f3efe6', notch=True)),
    'tiger': ('Tiger, the orange kitten', cat('#8ee3d6', '#ee9440', '#9fcf5a', ear='#f2b0a0', muzzle='#fbe8c4', stripes='#9c4a18', small=True)),
    'megh': ('Megh, the thin grey cat', cat('#cdeec0', '#a9adb3', '#9fcf5a', ear='#d9a8a0', muzzle='#e6e6e2', stripes='#868b93', notch=True)),
    'mithu': ('Mithu, the white kitten', cat('#ffd6e4', '#f4ede2', '#6cc0d8', muzzle='#ffffff', patch='#e39a4a', small=True)),
    'sultan': ('Sultan, the fluffy house cat', cat('#bfe0ff', '#fbf8f3', '#5aa8e8', ear='#f4c0c0', fluffy=True, collar='#2f6fd0', whisker='#9aa0aa')),
    'bruno': ('Bruno, the big brown cat', cat('#f6c7a0', '#3f3530', '#b9d24a', ear='#7a5550', muzzle='#b99a7a', scar=True, whisker='#2b2320')),
    # Vedas: Baba & Baby (from the episode posters img/vedas/)
    'baby': ('Baby', person('#ffe08a', SKIN_V, '#24160f', hoodie('#9d8cf2'), hair_style='buns', mouth='open')),
    'baba': ('Baba', person('#b8e3c9', '#bd8052', '#24160f', kurta_shawl('#e2a634', '#8a2b2b'), hair_style='short',
                            glasses='#5a4038', mustache=True, temples='#cfcfcf', blush=False)),
    'ma': ('Ma', person('#ffc9b9', SKIN_V, '#24160f', saree('#fbf5e8', '#d63a3a'), hair_style='topbun', bindi=True,
                        earrings='#f2b705', eyes='closed')),
    # Science: Kaalu's Lab (from production/science/framework and img/science/)
    'tara': ('Tara, with the Lab Book', person('#c7f0e4', '#e2a47c', '#3a2218', kurta_dots('#e8508a', '#ffd23f'), hair_style='braid', eyes='big')),
    'pappu': ('Pappu chacha', person('#ffd9a0', SKIN_S, '#2a1a12', check_shirt('#8fb8e8', '#5f86c0'), hair_style='bald', eyes='big',
                                     mustache=True, mouth='grin')),
    'dadi': ('Dadi', person('#e3d4ff', '#d9a07a', '#ebe6dc', saree('#fbf5e8', '#c8283a', blouse='#9c2335'), hair_style='topbun',
                            glasses='#6b4a3e', blush=True)),
    'kaalu': ('Kaalu, the lab cat', cat('#c9b6ff', '#2b2b33', '#ffd166', ear='#6b5b6b', glasses='#7fd6ff', whisker='#ffd166')),
}

# The animal set drawn by hand earlier (kept as they are; their SVGs are not generated here)
ANIMALS = [('owl', 'Owl'), ('elephant', 'Elephant'), ('monkey', 'Monkey'), ('panda', 'Panda'), ('bunny', 'Bunny'),
           ('fox', 'Fox'), ('frog', 'Frog'), ('lion', 'Lion'), ('puppy', 'Puppy')]

SECTIONS = [
    ('The Ways of Whisker', ['whisker', 'tiger', 'megh', 'mithu', 'sultan', 'bruno']),
    ('The Way of Vedas', ['baby', 'baba', 'ma']),
    ('The Ways of Superstitions', ['tara', 'pappu', 'dadi', 'kaalu']),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    for cid, (label, data) in CAST.items():
        assert re.fullmatch(r'[a-z]{2,16}', cid), cid
        with open(os.path.join(OUT, cid + '.svg'), 'w') as f:
            f.write(data + '\n')
    sections = [{'title': t, 'items': [[i, CAST[i][0]] for i in ids]} for t, ids in SECTIONS]
    sections.append({'title': 'Animals', 'items': [[i, l] for i, l in ANIMALS]})
    ids = [i for s in sections for i, _ in s['items']]
    assert len(ids) == len(set(ids)), 'duplicate avatar id'
    for i in ids:
        assert os.path.exists(os.path.join(OUT, i + '.svg')), i
    # config.js: the one list the site reads (account picker + top-bar icon)
    cfg_path = os.path.join(ROOT, 'config.js')
    cfg = open(cfg_path).read()
    block = ('  /* AVATAR_SECTIONS: written by production/avatars/make_avatars.py (edit CAST/SECTIONS there, then re-run) */\n'
             '  C.AVATAR_SECTIONS = ' + json.dumps(sections, ensure_ascii=False) + ';\n')
    cfg, n = re.subn(r'  /\* AVATAR_SECTIONS:.*?\n  C\.AVATAR_SECTIONS = .*?;\n', lambda m: block, cfg, flags=re.S)
    assert n == 1, 'AVATAR_SECTIONS block not found in config.js'
    open(cfg_path, 'w').write(cfg)
    # preview sheet
    rows = ''.join('<h3>%s</h3><div>%s</div>' % (s['title'], ''.join(
        '<figure><img src="../../img/avatars/%s.svg" width="96"><figcaption>%s</figcaption></figure>' % (i, l) for i, l in s['items']))
        for s in sections)
    open(os.path.join(os.path.dirname(__file__), 'sheet.html'), 'w').write(
        '<!doctype html><meta charset="utf-8"><style>body{font:14px sans-serif;background:#fff8f0;margin:20px}div{display:flex;flex-wrap:wrap;gap:14px}'
        'figure{margin:0;width:110px;text-align:center}figcaption{font-size:12px}</style>' + rows)
    print('wrote', len(CAST), 'avatars;', len(ids), 'in', len(sections), 'sections')


if __name__ == '__main__':
    main()
