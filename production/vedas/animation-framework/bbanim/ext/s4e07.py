"""S4E07 The Mystery Spirit (Kena Upanishad): Durga Puja pandal, power cut, the yaksha and the blade of grass, Uma Haimavati,
and the trophy credits table. All keys prefixed s4e07_."""
import math, random
from .. import backgrounds as B
from ..characters import INK, SW, _hand

W, H = B.W, B.H
F8 = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
FK = 'font-family="Kalam" font-weight="700" text-anchor="middle"'


def _lotus(x, y, s=1.0, c="#f29ac0"):
    p = []
    for a in (-50, -25, 0, 25, 50):
        p.append(f'<ellipse cx="{x}" cy="{y-18*s}" rx="{9*s}" ry="{22*s}" fill="{c}" stroke="{INK}" stroke-width="2.5" transform="rotate({a} {x} {y})"/>')
    p.append(f'<ellipse cx="{x}" cy="{y+2*s}" rx="{24*s}" ry="{6*s}" fill="#6f9a3c" stroke="{INK}" stroke-width="2.5"/>')
    return "".join(p)


def _lamp(x, y, lit=True):
    o = f'<path d="M{x-18} {y} Q{x} {y+18} {x+18} {y} Z" fill="#d9a441" stroke="{INK}" stroke-width="3"/>'
    if lit:
        o += f'<circle cx="{x}" cy="{y-10}" r="16" fill="#ffd34d" opacity=".35"/><path d="M{x} {y-24} Q{x+7} {y-10} {x} {y-2} Q{x-7} {y-10} {x} {y-24} Z" fill="#ff9f1c"/>'
    return o


def _goddess(cx=405, top=250, glow=True):
    """A gentle, stylised Durga image as in a Kolkata pandal: halo (chalchitra), ten arms fanned, red sari, lion at her feet."""
    o = []
    if glow: o.append(f'<circle cx="{cx}" cy="{top+170}" r="250" fill="#fff3b0" opacity=".25"/>')
    o.append(f'<path d="M{cx-230} {top+420} A230 250 0 0 1 {cx+230} {top+420} Z" fill="#f2c14e" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<path d="M{cx-200} {top+420} A200 220 0 0 1 {cx+200} {top+420} Z" fill="#fbe7a0" stroke="#c99a2e" stroke-width="4"/>')
    for k in range(9):
        a = math.radians(200 + k * 17.5); r1, r2 = 205, 226
        o.append(f'<circle cx="{cx + r2*math.cos(a):.0f}" cy="{top+420 + r2*math.sin(a):.0f}" r="9" fill="#e8465a" stroke="{INK}" stroke-width="2"/>')
    # ten arms (5 each side), fanned behind the shoulders
    sh_y = top + 250
    for side in (-1, 1):
        for i in range(5):
            ang = math.radians(-60 + i * 30)
            ex, ey = cx + side * (70 + 120 * math.cos(ang)), sh_y + 110 * math.sin(ang)
            o.append(f'<path d="M{cx+side*40} {sh_y+20} Q{cx+side*80} {sh_y} {ex:.0f} {ey:.0f}" stroke="{INK}" stroke-width="20" fill="none" stroke-linecap="round"/>'
                     f'<path d="M{cx+side*40} {sh_y+20} Q{cx+side*80} {sh_y} {ex:.0f} {ey:.0f}" stroke="#f0b860" stroke-width="13" fill="none" stroke-linecap="round"/>'
                     f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="11" fill="#f0b860" stroke="{INK}" stroke-width="3"/>')
    # body in red sari with gold border
    o.append(f'<path d="M{cx-70} {sh_y+10} Q{cx} {sh_y-20} {cx+70} {sh_y+10} L{cx+110} {top+520} L{cx-110} {top+520} Z" fill="#c8102e" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M{cx-60} {sh_y+16} L{cx+90} {top+500}" stroke="#f2c14e" stroke-width="12"/>'
             f'<path d="M{cx-110} {top+512} L{cx+110} {top+512}" stroke="#f2c14e" stroke-width="10"/>')
    # neck, face, hair, crown, three eyes
    o.append(f'<rect x="{cx-16}" y="{top+190}" width="32" height="50" fill="#f0b860" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M{cx-82} {top+150} C{cx-90} {top+260} {cx+90} {top+260} {cx+82} {top+150} Z" fill="#1c1418"/>'
             f'<ellipse cx="{cx}" cy="{top+150}" rx="58" ry="70" fill="#f3c46e" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M{cx-66} {top+96} L{cx-50} {top+20} L{cx-24} {top+70} L{cx} {top+4} L{cx+24} {top+70} L{cx+50} {top+20} L{cx+66} {top+96} Z" fill="#f2c14e" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="{cx}" cy="{top+52}" r="8" fill="#e8465a"/>'
             f'<path d="M{cx-36} {top+140} q14 -12 28 0 M{cx+8} {top+140} q14 -12 28 0" stroke="{INK}" stroke-width="4" fill="none"/>'
             f'<path d="M{cx-34} {top+148} q12 8 24 0 M{cx+10} {top+148} q12 8 24 0" stroke="{INK}" stroke-width="3" fill="#fff"/>'
             f'<ellipse cx="{cx}" cy="{top+116}" rx="5" ry="9" fill="#c8102e" stroke="{INK}" stroke-width="2"/>'
             f'<circle cx="{cx}" cy="{top+170}" r="4" fill="#c8102e"/>'
             f'<path d="M{cx-14} {top+190} Q{cx} {top+200} {cx+14} {top+190}" stroke="#a8223a" stroke-width="5" fill="none"/>')
    # lion at her feet (left)
    lx, ly = cx - 170, top + 500
    o.append(f'<circle cx="{lx}" cy="{ly}" r="62" fill="#c97a2a" stroke="{INK}" stroke-width="5"/>'
             f'<circle cx="{lx}" cy="{ly+6}" r="40" fill="#f2c14e" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="{lx-14}" cy="{ly-2}" r="5" fill="{INK}"/><circle cx="{lx+14}" cy="{ly-2}" r="5" fill="{INK}"/>'
             f'<path d="M{lx-8} {ly+16} L{lx+8} {ly+16} L{lx} {ly+24} Z" fill="{INK}"/><path d="M{lx-12} {ly+30} q12 8 24 0" stroke="{INK}" stroke-width="3" fill="none"/>')
    return "".join(o)


def _pandal(state="night"):
    lit = state != "dark"
    day = state == "day"
    defs = '<linearGradient id="pd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a0f22"/><stop offset="1" stop-color="#2a0812"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#pd)"/>']
    for x in range(0, W, 90):   # cloth folds
        b.append(f'<path d="M{x} 0 Q{x+45} 520 {x} 1040" stroke="#7a1a32" stroke-width="22" fill="none" opacity=".6"/>')
    # painted Himalaya backdrop (the kids' board)
    b.append(f'<rect x="110" y="180" width="590" height="640" rx="20" fill="{"#9fd0ff" if day else "#6a8ac8"}" stroke="{INK}" stroke-width="6"/>')
    b.append('<path d="M110 620 L220 380 L300 520 L405 300 L520 500 L600 400 L700 620 L700 820 L110 820 Z" fill="#e8f0ff" stroke="#2b3f6a" stroke-width="4"/>'
             '<path d="M220 380 L250 440 L200 450 Z M405 300 L440 370 L370 372 Z M600 400 L625 450 L580 452 Z" fill="#ffffff"/>')
    b.append(_goddess(405, 260))
    # stage with paper lotuses and clay lamps
    b.append(f'<rect x="60" y="820" width="690" height="70" fill="#a8223a" stroke="{INK}" stroke-width="5"/><path d="M60 832 L750 832" stroke="#f2c14e" stroke-width="6"/>')
    for i, x in enumerate(range(90, 740, 58)): b.append(_lotus(x, 870, 0.85, ("#f29ac0", "#ffd0e0", "#e8709a")[i % 3]))
    for x in range(120, 720, 75): b.append(_lamp(x, 912, lit))
    # valance + fairy lights
    b.append(f'<path d="M0 0 L{W} 0 L{W} 120 ' + " ".join(f"Q{x-45} 170 {x-90} 120" for x in range(W, 0, -90)) + ' Z" fill="#f2c14e" stroke="#2b1f24" stroke-width="5"/>')
    for k in range(3):
        y0 = 150 + k * 12
        for i, x in enumerate(range(14, W, 34)):
            y = y0 + 26 * math.sin(x / 70 + k)
            c = ("#fff17a", "#ff9fd0", "#9fe8ff")[(i + k) % 3] if lit else "#555"
            if lit: b.append(f'<circle cx="{x}" cy="{y:.0f}" r="10" fill="{c}" opacity=".35"/>')
            b.append(f'<circle cx="{x}" cy="{y:.0f}" r="5" fill="{c}"/>')
    # dhak drum at the right and floor
    b.append(f'<rect y="1000" width="{W}" height="440" fill="#6a1a1a"/>' + "".join(f'<path d="M0 {y} L{W} {y}" stroke="#7a2a22" stroke-width="3"/>' for y in range(1040, 1440, 60)))
    b.append(f'<g transform="rotate(-12 720 960)"><ellipse cx="720" cy="960" rx="70" ry="50" fill="#c9965a" stroke="{INK}" stroke-width="5"/><ellipse cx="660" cy="960" rx="16" ry="48" fill="#fbf6e6" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M760 920 q30 -60 10 -100" stroke="#fbf6e6" stroke-width="10" fill="none"/><path d="M770 820 q-20 -10 -30 -40" stroke="#fbf6e6" stroke-width="6" fill="none"/></g>')
    return B._wrap("".join(b), defs)


def _entrance():
    """Morning: the pandal entrance, a small table with the silver trophy and Baby's credits card on an easel."""
    b = [f'<rect width="{W}" height="{H}" fill="#fbe7c8"/>']
    b.append('<path d="M60 1000 L60 180 Q405 60 750 180 L750 1000" stroke="#c97a2a" stroke-width="26" fill="none"/>'
             '<path d="M60 180 Q405 60 750 180 L750 250 Q405 130 60 250 Z" fill="#a8223a" stroke="#2b1f24" stroke-width="5"/>')
    b.append(f'<text x="405" y="200" {F8} font-size="22" fill="#ffe7a0">SHANTI APARTMENTS DURGA PUJA</text>')
    for i, x in enumerate(range(80, 740, 44)):
        b.append(f'<path d="M{x} 250 l22 30 l22 -30" fill="{("#f2c14e", "#e8465a", "#7ac47a")[i % 3]}" stroke="#2b1f24" stroke-width="2"/>')
    # easel card
    b.append('<path d="M300 900 L340 340 M510 900 L470 340" stroke="#7a4b2e" stroke-width="12"/>')
    b.append(f'<rect x="230" y="320" width="350" height="420" rx="10" fill="#fffdf4" stroke="{INK}" stroke-width="6"/>')
    lines = [("BEST SMALL PANDAL", 24, "#a8223a", F8), ("Made by:", 22, INK, FK), ("the Kumartuli artists", 19, INK, FK), ("the drummers", 19, INK, FK),
             ("Mishti's dad (lights)", 19, INK, FK), ("Haru-da (generator)", 19, INK, FK), ("Mr Dutta (cables)", 19, INK, FK),
             ("every family (money, food, time)", 18, INK, FK), ("our parents (patience)", 19, INK, FK), ("five kids (lotuses, lamps)", 19, INK, FK),
             ("And Uma, who reminded us.", 21, "#2e5a8a", FK)]
    y = 364
    for t, fs, c, f in lines:
        b.append(f'<text x="405" y="{y}" {f} font-size="{fs}" fill="{c}">{t}</text>'); y += 34 if fs > 20 else 32
    # table with the trophy
    b.append(f'<rect x="180" y="880" width="450" height="30" rx="6" fill="#a8322e" stroke="{INK}" stroke-width="5"/><path d="M210 910 L210 1040 M600 910 L600 1040" stroke="#7a4b2e" stroke-width="12"/>')
    b.append(_trophy(405, 764))
    b.append(f'<rect y="1000" width="{W}" height="440" fill="#d9b48a"/>')
    for x in (120, 690): b.append(_lotus(x, 980, 1.2))
    return B._wrap("".join(b))


def _trophy(x, y, s=1.0):
    return (f'<path d="M{x-50*s} {y} L{x+50*s} {y} Q{x+46*s} {y+70*s} {x} {y+80*s} Q{x-46*s} {y+70*s} {x-50*s} {y} Z" fill="#d9dee4" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{x-50*s} {y+12*s} q-34 6 -24 36 q8 18 32 14 M{x+50*s} {y+12*s} q34 6 24 36 q-8 18 -32 14" stroke="{INK}" stroke-width="5" fill="none"/>'
            f'<rect x="{x-10*s}" y="{y+78*s}" width="{20*s}" height="{20*s}" fill="#c0c6cc" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="{x-36*s}" y="{y+96*s}" width="{72*s}" height="{20*s}" rx="4" fill="#6a3a1a" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x-30*s} {y+14*s} L{x-22*s} {y+50*s}" stroke="#fff" stroke-width="5" opacity=".7"/>')


def _myth(state):
    """The Kena story. state: spirit (the gods meet the yaksha), agni, vayu, uma."""
    defs = ('<linearGradient id="km" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140f38"/><stop offset="1" stop-color="#4a2f6a"/></linearGradient>'
            '<radialGradient id="ky" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#fff3b0" stop-opacity=".8"/><stop offset="1" stop-color="#fff3b0" stop-opacity="0"/></radialGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#km)"/>']
    rnd = random.Random(7)
    for _ in range(70):
        b.append(f'<circle cx="{rnd.randint(0, W)}" cy="{rnd.randint(0, 900)}" r="{rnd.choice((1.5, 2, 2.5))}" fill="#fff8e0" opacity="{rnd.choice((.5, .8, 1))}"/>')
    # Himalaya on the horizon
    b.append('<path d="M0 980 L120 760 L210 880 L330 640 L450 860 L560 700 L680 860 L810 740 L810 1000 L0 1000 Z" fill="#3a3a7a" stroke="#1a1840" stroke-width="4"/>'
             '<path d="M330 640 L370 712 L292 712 Z M560 700 L590 752 L532 752 Z M120 760 L150 814 L92 814 Z" fill="#e8f0ff"/>')
    b.append(f'<rect y="1000" width="{W}" height="440" fill="#2a3a2a"/><path d="M0 1000 Q405 960 810 1000" fill="#3a5a3a"/>')
    fg = len(b)   # foreground below sits 170 px lower so captions (top) never cover faces
    if state != "uma":
        # the mysterious spirit: a column of soft light with no face
        b.append('<ellipse cx="600" cy="760" rx="170" ry="330" fill="url(#ky)"/>'
                 '<ellipse cx="600" cy="760" rx="70" ry="220" fill="#fffdf0" opacity=".85"/>'
                 '<ellipse cx="600" cy="560" rx="46" ry="54" fill="#ffffff" opacity=".9"/>')
        for k in range(12):
            a = k * math.pi / 6
            b.append(f'<path d="M{600+90*math.cos(a):.0f} {760+150*math.sin(a):.0f} L{600+150*math.cos(a):.0f} {760+240*math.sin(a):.0f}" stroke="#fff3b0" stroke-width="3" opacity=".6"/>')
        # the single blade of grass, upright and untouched
        b.append('<ellipse cx="420" cy="1010" rx="60" ry="14" fill="#4a3a2a"/>'
                 '<path d="M420 1010 C414 960 424 910 444 860 C430 912 428 960 428 1010 Z" fill="#7ac47a" stroke="#2b5a2a" stroke-width="3"/>')
    if state == "spirit":
        for i, (x, c) in enumerate(((120, "#ff7a3a"), (200, "#9fd0ff"), (280, "#f2c14e"))):
            b.append(f'<path d="M{x-40} 1000 Q{x-40} 860 {x} 850 Q{x+40} 860 {x+40} 1000 Z" fill="{c}" stroke="{INK}" stroke-width="4"/><circle cx="{x}" cy="820" r="30" fill="{c}" stroke="{INK}" stroke-width="4"/>'
                     f'<text x="{x+10}" y="790" {F8} font-size="34" fill="#fff8e0">?</text>')
    if state == "agni":
        # Agni: a figure of flame rushing at the grass; the fire stops short of it
        b.append(f'<path d="M150 1000 Q140 840 210 800 Q280 840 270 1000 Z" fill="#e8461a" stroke="{INK}" stroke-width="5"/>'
                 f'<circle cx="210" cy="760" r="44" fill="#f28a3a" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M170 740 Q160 670 200 640 Q196 690 214 700 Q220 650 250 620 Q250 690 252 740 Z" fill="#ffd34d" stroke="{INK}" stroke-width="3"/>'
                 f'<circle cx="196" cy="756" r="5" fill="{INK}"/><circle cx="226" cy="756" r="5" fill="{INK}"/><path d="M196 780 q14 8 28 0" stroke="{INK}" stroke-width="4" fill="none"/>')
        for i in range(5):
            x = 290 + i * 22
            b.append(f'<path d="M{x} {990-i*6} Q{x+18} {930-i*10} {x+6} {880-i*8} Q{x+30} {930} {x+20} {990}" fill="#ff9f1c" stroke="#e8461a" stroke-width="3" opacity="{0.9-i*0.12:.2f}"/>')
        b.append(f'<text x="210" y="600" {F8} font-size="40" fill="#ffd34d">AGNI</text>')
    if state == "vayu":
        b.append(f'<path d="M150 1000 Q140 840 210 800 Q280 840 270 1000 Z" fill="#9fd0ff" stroke="{INK}" stroke-width="5"/>'
                 f'<circle cx="210" cy="760" r="44" fill="#d8efff" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M180 730 q30 -60 70 -20" stroke="#ffffff" stroke-width="8" fill="none"/>'
                 f'<circle cx="196" cy="756" r="5" fill="{INK}"/><circle cx="226" cy="756" r="5" fill="{INK}"/><ellipse cx="236" cy="784" rx="12" ry="9" fill="{INK}"/>')
        for i in range(5):
            y = 800 + i * 40
            b.append(f'<path d="M270 {y} C320 {y-30} 360 {y+20} 400 {y-10} c20 -16 0 -40 -16 -26" stroke="#e8f6ff" stroke-width="6" fill="none" opacity=".8"/>')
        b.append(f'<text x="210" y="600" {F8} font-size="40" fill="#d8efff">VAYU</text>')
    if state == "uma":
        # Uma Haimavati, shining, where the spirit stood; Indra (crowned) before her, hands joined
        b.append('<circle cx="560" cy="640" r="230" fill="url(#ky)"/>')
        b.append(f'<path d="M470 1000 Q470 780 560 740 Q650 780 650 1000 Z" fill="#fbf6e6" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M500 790 L640 1000" stroke="#c8102e" stroke-width="16"/>'
                 f'<path d="M500 620 C490 740 630 740 620 620 Z" fill="#1c1418"/>'
                 f'<ellipse cx="560" cy="640" rx="50" ry="60" fill="#f3c46e" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M520 586 L530 540 L548 572 L560 530 L572 572 L590 540 L600 586 Z" fill="#f2c14e" stroke="{INK}" stroke-width="3"/>'
                 f'<circle cx="560" cy="606" r="6" fill="#c8102e"/>'
                 f'<path d="M532 640 q10 8 20 0 M568 640 q10 8 20 0" stroke="{INK}" stroke-width="4" fill="none"/><path d="M548 672 q12 8 24 0" stroke="#a8223a" stroke-width="4" fill="none"/>')
        b.append(f'<text x="560" y="420" {F8} font-size="34" fill="#fff3b0">UMA HAIMAVATI</text>')
        b.append(f'<path d="M180 1000 Q170 860 240 830 Q310 860 300 1000 Z" fill="#2e5a8a" stroke="{INK}" stroke-width="5"/>'
                 f'<circle cx="240" cy="790" r="42" fill="#e0a070" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M206 762 L214 716 L230 748 L240 706 L250 748 L266 716 L274 762 Z" fill="#f2c14e" stroke="{INK}" stroke-width="3"/>'
                 f'<circle cx="228" cy="790" r="5" fill="{INK}"/><circle cx="254" cy="790" r="5" fill="{INK}"/><path d="M230 812 q10 6 20 0" stroke="{INK}" stroke-width="4" fill="none"/>'
                 f'<path d="M270 900 L300 860 L284 904 Z" fill="#e0a070" stroke="{INK}" stroke-width="3"/>')
        b.append(f'<text x="240" y="660" {F8} font-size="34" fill="#9fd0ff">INDRA</text>')
    b[fg:] = ['<g transform="translate(0,170)">' + "".join(b[fg:]) + '</g>']
    return B._wrap("".join(b), defs)


SCENES = {
    "s4e07_pandal": lambda: _pandal("night"),
    "s4e07_pandal_day": lambda: _pandal("day"),
    "s4e07_pandal_dark": lambda: _pandal("dark"),
    "s4e07_entrance": _entrance,
    "s4e07_spirit": lambda: _myth("spirit"),
    "s4e07_agni": lambda: _myth("agni"),
    "s4e07_vayu": lambda: _myth("vayu"),
    "s4e07_uma": lambda: _myth("uma"),
}


def props(P, skin):
    o = []
    if "s4e07_trophy" in P:
        o.append(_trophy(220, 400, 1.25) + _hand(150, 470, skin) + _hand(290, 470, skin))
    if "s4e07_lotus" in P:
        o.append(f'<path d="M110 500 L330 500 L310 600 L130 600 Z" fill="#c9965a" stroke="{INK}" stroke-width="{SW}"/>'
                 + "".join(_lotus(x, 498, 0.9, c) for x, c in ((150, "#f29ac0"), (200, "#ffd0e0"), (250, "#e8709a"), (300, "#f29ac0")))
                 + _hand(116, 560, skin) + _hand(324, 560, skin))
    return "".join(o)


INDIC = {
    "pandal": "/pˈʌndɑːl/",
    "pandals": "/pˈʌndɑːlz/",
    "Kumartuli": "/kʊmˈɑːɹ tˈʊliː/",
    "Brahman": "/bɹˈʌmən/",
    "Brahman's": "/bɹˈʌmənz/",
    "yaksha": "/jˈʌkʃɑː/",
    "Vayu": "/vˈɑːjuː/",
    "Raikva": "/ɹˈaɪkvɑː/",
    "Tat tvam asi": "/tˈɑːt tvˈɑːm ˈɑːsiː/",
    "Haimavati": "/hˈɛːmʌvʌtiː/",
    "Uma": "/ˈʊmɑː/",
}

# Mishti's dad mumbling round the torch: spelled "mm-hmm-mm" it came out as letters ("em em hem em em"). Hum it instead.
WORD_PH = {"mm-hmm-mm": "mˈm hˈəm mˈm"}
