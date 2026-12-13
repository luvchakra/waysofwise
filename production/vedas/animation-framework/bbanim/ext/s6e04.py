"""S6E4 The Plant Doctors: rooftop herb garden in the monsoon, the AV 8.7 plant-family picture, Dr Roy's clinic,
and props (herb pot, thermometer, tea cup, garden sign). No new voices (Dr Roy has no lines)."""
from .. import backgrounds as B
from .. import characters as C

INK = B.INK
F8 = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
KAL = 'font-family="Kalam" font-weight="700" text-anchor="middle"'


def _pot(x, y, k, kind, label=None):
    """A clay pot at (x, y = rim) of size k with tulsi | mint | neem, and an ice-cream-stick label."""
    o = [f'<path d="M{x-48*k} {y} L{x+48*k} {y} L{x+38*k} {y+80*k} L{x-38*k} {y+80*k} Z" fill="#b9643a" stroke="{INK}" stroke-width="4"/>',
         f'<rect x="{x-54*k}" y="{y-12*k}" width="{108*k}" height="{18*k}" rx="4" fill="#c97448" stroke="{INK}" stroke-width="4"/>']
    if kind == "tulsi":
        for dx, h in ((-22, 120), (0, 150), (22, 110), (-10, 90), (14, 135)):
            o.append(f'<path d="M{x+dx*k} {y-8*k} L{x+dx*k*1.3} {y-h*k}" stroke="#7a5a3a" stroke-width="{5*k}"/>')
            for j in range(3):
                yy = y - (h - 20 - j * 32) * k
                o.append(f'<ellipse cx="{x+dx*k*1.3-12*k}" cy="{yy}" rx="{13*k}" ry="{7*k}" fill="#3f8a3c" stroke="#24502a" stroke-width="2"/>'
                         f'<ellipse cx="{x+dx*k*1.3+12*k}" cy="{yy+4*k}" rx="{13*k}" ry="{7*k}" fill="#4f9a44" stroke="#24502a" stroke-width="2"/>')
            o.append(f'<path d="M{x+dx*k*1.3} {y-h*k} l0 {-18*k}" stroke="#8a4a9a" stroke-width="{7*k}" stroke-linecap="round"/>')
    elif kind == "mint":
        for i in range(9):
            cx = x + (i - 4) * 11 * k; cy = y - (30 + (i * 37) % 60) * k
            o.append(f'<path d="M{cx} {y-6*k} L{cx} {cy}" stroke="#4f7a3a" stroke-width="{3*k}"/>'
                     f'<ellipse cx="{cx}" cy="{cy}" rx="{16*k}" ry="{11*k}" fill="#7cc46a" stroke="#2a5a2a" stroke-width="2"/>')
        o.append(f'<path d="M{x+44*k} {y-4*k} q30 10 40 40" stroke="#4f7a3a" stroke-width="{3*k}" fill="none"/><ellipse cx="{x+86*k}" cy="{y+38*k}" rx="{12*k}" ry="{8*k}" fill="#7cc46a" stroke="#2a5a2a" stroke-width="2"/>')
    elif kind == "neem":
        o.append(f'<path d="M{x} {y-6*k} L{x} {y-70*k}" stroke="#7a5a3a" stroke-width="{4*k}"/>')
        for i, s in enumerate((-1, 1, -1, 1, 0)):
            yy = y - (30 + i * 9) * k
            o.append(f'<path d="M{x} {yy} q{s*26*k if s else 0} {-10*k} {s*34*k if s else 0} {-20*k if s else -34*k}" stroke="#3f8a3c" stroke-width="{6*k}" stroke-linecap="round" fill="none"/>')
    if label:
        o.append(f'<path d="M{x+28*k} {y+30*k} L{x+28*k} {y-36*k}" stroke="#d8b07a" stroke-width="{8*k}"/><rect x="{x+28*k-34}" y="{y-58*k}" width="68" height="22" rx="4" fill="#fbf6e6" stroke="{INK}" stroke-width="2"/>'
                 f'<text x="{x+28*k}" y="{y-58*k+17}" {F8} font-size="14" fill="#2b5a2a">{label}</text>')
    return "".join(o)


def herbs(sign=False):
    """Shanti Apartments roof on a grey monsoon day: puddles, heavy clouds from the south, and the herb pots by the water tank."""
    s = B.rooftop_day()
    s = s.replace("#8cc8ec", "#7d8a9a").replace("#b6dcf2", "#a6b0bc").replace("#e8f4fa", "#d6dce2").replace('fill="#fff6c8"', 'fill="#d6dce2" opacity="0"')
    o = []
    for cx, cy, r in ((120, 240, 110), (290, 200, 130), (470, 250, 120), (660, 210, 140), (780, 300, 90), (380, 330, 90)):
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#5d6675" opacity=".85"/>')
    for (x, y, w) in ((160, 1180, 150), (560, 1300, 190), (330, 1390, 120)):
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*0.16}" fill="#9fb0c4" stroke="#7d8a9a" stroke-width="3" opacity=".8"/>')
    o.append(_pot(470, 975, 0.9, "tulsi", "TULSI") + _pot(560, 990, 0.8, "tulsi") + _pot(380, 990, 0.85, "mint", "MINT") + _pot(660, 1000, 0.7, "neem", "NEEM"))
    if sign:
        o.append(f'<path d="M300 1010 L300 880" stroke="#8a6a3a" stroke-width="10"/><rect x="170" y="790" width="260" height="110" rx="8" fill="#fbf6e6" stroke="{INK}" stroke-width="5"/>'
                 f'<text x="300" y="836" {F8} font-size="26" fill="#2b5a2a">THE PLANT</text><text x="300" y="874" {F8} font-size="26" fill="#2b5a2a">DOCTORS</text>')
    return s.replace("</svg>", "".join(o) + "</svg>")


def plants():
    """AV 8.7, the plants' family: Heaven (sky) above as father, Earth as mother, roots reaching down to the ocean,
    and plants of every colour (brown, bright, red, spotted, dark, black) on the ground."""
    W, H = B.W, B.H
    defs = ('<linearGradient id="pk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3a7a"/><stop offset="1" stop-color="#8ab8e8"/></linearGradient>'
            '<linearGradient id="po" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a7ab0"/><stop offset="1" stop-color="#123a6a"/></linearGradient>')
    o = [f'<rect width="{W}" height="760" fill="url(#pk)"/>']
    for i in range(30):
        o.append(f'<circle cx="{(i*97)%W}" cy="{40+(i*53)%260}" r="{2+(i%3)}" fill="#fff" opacity=".7"/>')
    o.append(f'<circle cx="405" cy="200" r="70" fill="#ffe08a" stroke="{INK}" stroke-width="4"/>')
    o.append(f'<text x="405" y="330" {F8} font-size="38" fill="#fff6c8">HEAVEN · FATHER</text>')
    for x in range(60, 800, 46):
        o.append(f'<path d="M{x} 400 l-10 60" stroke="#cfe6ff" stroke-width="4" stroke-linecap="round" opacity=".8"/>')
    o.append(f'<path d="M0 760 Q200 720 405 740 T810 750 L810 1040 L0 1040 Z" fill="#8a5a3a" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<text x="405" y="990" {F8} font-size="36" fill="#ffe0b8">EARTH · MOTHER</text>')
    o.append(f'<rect x="0" y="1040" width="{W}" height="{H-1040}" fill="url(#po)"/>')
    for y in range(1090, 1440, 60):
        o.append(f'<path d="M0 {y} q50 -14 100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0" stroke="#5ab0e0" stroke-width="3" fill="none" opacity=".6"/>')
    o.append(f'<text x="405" y="1380" {F8} font-size="36" fill="#cfeaff">OCEAN · ROOT</text>')
    cols = (("#8a5a2a", None), ("#f4f4e8", None), ("#d8323a", None), ("#e8c84a", "#6a3a1a"), ("#3a4a5a", None), ("#1a1a1a", None))
    for i, (col, spot) in enumerate(cols):
        x = 90 + i * 126; base = 760 if i in (0, 5) else 745
        o.append(f'<path d="M{x} {base} C{x-10} {base+120} {x+30} {base+190} {x+10} 1200" stroke="#c9a46a" stroke-width="4" fill="none"/>'
                 f'<path d="M{x} {base} C{x+30} {base+100} {x-20} {base+170} {x-14} 1160" stroke="#c9a46a" stroke-width="3" fill="none"/>')
        o.append(f'<path d="M{x} {base} L{x} {base-150}" stroke="#3f7a3c" stroke-width="7"/>')
        for j, (dx, dy) in enumerate(((-30, -60), (30, -90), (-26, -120), (26, -40), (0, -160))):
            o.append(f'<ellipse cx="{x+dx}" cy="{base+dy}" rx="26" ry="14" fill="{col}" stroke="{INK}" stroke-width="3" transform="rotate({-30 if dx<0 else 30} {x+dx} {base+dy})"/>')
            if spot: o.append(f'<circle cx="{x+dx-6}" cy="{base+dy}" r="4" fill="{spot}"/><circle cx="{x+dx+8}" cy="{base+dy+3}" r="3" fill="{spot}"/>')
    return B._wrap("".join(o), defs)


def clinic():
    """Dr Roy's clinic above the sweet shop: desk, money plant, eye chart, a window with rain, and Dr Roy (white coat,
    stethoscope) sitting behind the desk. She has no lines."""
    W, H = B.W, B.H
    o = [f'<rect width="{W}" height="{H}" fill="#dfe9e6"/>', f'<rect x="0" y="1040" width="{W}" height="400" fill="#c9b79a" stroke="{INK}" stroke-width="4"/>']
    o.append(f'<rect x="470" y="200" width="270" height="330" rx="8" fill="#8a9aaa" stroke="{INK}" stroke-width="6"/><path d="M605 200 L605 530 M470 365 L740 365" stroke="{INK}" stroke-width="5"/>')
    for i in range(14):
        o.append(f'<path d="M{490+(i*37)%240} {220+(i*61)%290} l-6 26" stroke="#dfeaf2" stroke-width="3"/>')
    o.append(f'<rect x="80" y="230" width="190" height="270" rx="6" fill="#fbfbf6" stroke="{INK}" stroke-width="5"/>')
    for i, (t, sz) in enumerate((("E", 60), ("F P", 40), ("T O Z", 30), ("L P E D", 22))):
        o.append(f'<text x="175" y="{310+i*52}" {F8} font-size="{sz}" fill="#2b1f24">{t}</text>')
    o.append(f'<rect x="300" y="160" width="150" height="40" rx="6" fill="#fff" stroke="{INK}" stroke-width="4"/><text x="375" y="188" {F8} font-size="22" fill="#2a6a8a">DR. ROY</text>')
    # Dr Roy behind the desk
    skin = "#c08a64"
    o.append(f'<path d="M250 900 C250 760 320 700 405 700 C490 700 560 760 560 900 Z" fill="#fbfbfb" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<path d="M405 712 L380 900 M405 712 L430 900" stroke="#d8d8d8" stroke-width="4"/>')
    o.append(f'<path d="M345 730 C330 800 360 850 405 850 C450 850 480 800 465 730" stroke="#3a3a46" stroke-width="7" fill="none"/><circle cx="405" cy="856" r="14" fill="#9aa4ae" stroke="{INK}" stroke-width="4"/>')
    o.append(f'<rect x="385" y="660" width="40" height="50" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    o.append(f'<path d="M325 560 C325 480 360 450 405 450 C455 450 488 485 488 560 L488 640 L325 640 Z" fill="#1f1719"/>')
    o.append(f'<ellipse cx="405" cy="585" rx="70" ry="85" fill="{skin}" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<path d="M335 540 C350 480 460 480 475 540 C440 510 370 510 335 540 Z" fill="#1f1719"/>')
    o.append(f'<circle cx="380" cy="580" r="18" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="430" cy="580" r="18" fill="none" stroke="{INK}" stroke-width="4"/><path d="M398 580 L412 580" stroke="{INK}" stroke-width="4"/>')
    o.append(f'<circle cx="380" cy="582" r="5" fill="{INK}"/><circle cx="430" cy="582" r="5" fill="{INK}"/><path d="M385 625 Q405 640 425 625" stroke="{INK}" stroke-width="4" fill="none"/>')
    o.append(f'<circle cx="405" cy="546" r="5" fill="#c0182c"/>')
    # desk + money plant
    o.append(f'<rect x="60" y="880" width="690" height="70" rx="6" fill="#8a5a3a" stroke="{INK}" stroke-width="6"/><rect x="90" y="950" width="630" height="120" fill="#7a4a2a" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<path d="M620 880 L630 820 L700 820 L710 880 Z" fill="#e8f0f0" stroke="{INK}" stroke-width="4"/>')
    for i in range(8):
        x = 640 + (i * 23) % 70; y = 800 - (i * 29) % 90
        o.append(f'<path d="M665 822 Q{x} {y+40} {x} {y}" stroke="#3f7a3c" stroke-width="3" fill="none"/><path d="M{x} {y} q-16 -6 -20 -22 q16 -2 20 22 Z" fill="#6ab45a" stroke="#2a5a2a" stroke-width="2"/>')
    o.append(f'<rect x="130" y="852" width="120" height="30" rx="4" fill="#fbf6e6" stroke="{INK}" stroke-width="3"/><path d="M140 864 L240 864 M140 872 L210 872" stroke="#8a8a8a" stroke-width="2"/>')
    return B._wrap("".join(o))


SCENES = {"s6e04_herbs": herbs, "s6e04_sign": lambda: herbs(True), "s6e04_plants": plants, "s6e04_clinic": clinic}


def props(P, skin):
    o = []
    if "s6e04_pot" in P:
        o.append('<g transform="translate(0 -40)">' + _pot(300, 500, 0.9, "tulsi") + "</g>" + C._hand(250, 540, skin) + C._hand(350, 540, skin))
    if "s6e04_thermo" in P:
        o.append(f'<g transform="rotate(-30 300 500)"><rect x="292" y="430" width="16" height="110" rx="8" fill="#f4f4f4" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="297" y="470" width="6" height="64" fill="#e8465a"/><circle cx="300" cy="540" r="11" fill="#e8465a" stroke="{INK}" stroke-width="4"/></g>' + C._hand(330, 520, skin))
    if "s6e04_tea" in P:
        o.append(f'<path d="M262 480 L338 480 L330 560 L270 560 Z" fill="#f4efe6" stroke="{INK}" stroke-width="4"/><ellipse cx="300" cy="482" rx="38" ry="9" fill="#c9965a" stroke="{INK}" stroke-width="3"/>'
                 f'<ellipse cx="292" cy="480" rx="9" ry="5" fill="#3f8a3c"/><path d="M338 500 q22 4 18 26 q-4 14 -22 12" stroke="{INK}" stroke-width="4" fill="none"/>'
                 f'<path d="M285 460 q-10 -20 0 -36 M310 460 q10 -20 0 -40" stroke="#ffffff" stroke-width="4" fill="none" opacity=".8"/>' + C._hand(300, 566, skin))
    return "".join(o)


# Plant names on Kokoro speakers (Baba, Baby, narrator). Note: ext.load() merges INDIC into voice.INDIC but the
# voice regexes (_IRE/_MRE/_ILOW) were compiled at import, so ext words would be ignored. Merge and rebuild here.
INDIC = {"tulsi": "तुलसी", "neem": "नीम", "Arundhati": "/əɾˈʊndʰətiː/"}
def _rebuild():
    import re
    from .. import voice as V
    V.INDIC.update(INDIC)
    V._IKEYS = sorted(V.INDIC, key=len, reverse=True)
    V._IRE = re.compile(r"(?<![\w-])(" + "|".join(re.escape(k) for k in V._IKEYS) + r")('s|s|es)?(?![\w-])", re.I)
    V._ILOW = {k.lower(): k for k in V.INDIC}
    V._MRE = re.compile("|".join([r"\b(?P<w>" + "|".join(sorted(V.WORD_PH, key=len, reverse=True)) + r")\b", V._IRE.pattern]), re.I)
_rebuild()
