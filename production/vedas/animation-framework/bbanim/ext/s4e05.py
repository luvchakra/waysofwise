"""S4E5 The Man Under the Cart (Chandogya Upanishad 4.1-3).
Scenes: the king's palace roof at night with two swans; Raikva under his cart (and the king's gifts); the Great Gatherer
(wind outside, breath inside); Bishu's garage with the white Ambassador. Cast: Mr Bose (retired maths teacher, ~75) and
Bishu-da (mechanic, ~50). Props: watering can, diya, spanner."""
from .. import backgrounds as B
from .. import characters as C
from .. import voice as V

INK = B.INK
W, H = B.W, B.H
F8 = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'


def _swan(x, y, k, flip=1):
    s = flip
    return (f'<g transform="translate({x} {y}) scale({s*k} {k})">'
            f'<path d="M-70 0 C-40 -30 40 -30 70 0 C40 20 -40 22 -70 0 Z" fill="#fbfbf6" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-20 -10 C-60 -80 -110 -70 -140 -40 C-100 -50 -70 -40 -40 -6 Z" fill="#fff" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M10 -12 C40 -90 100 -80 120 -50 C90 -56 60 -40 30 -8 Z" fill="#fff" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M64 -4 C90 -10 104 -30 118 -36" stroke="{INK}" stroke-width="12" stroke-linecap="round" fill="none"/>'
            f'<path d="M64 -4 C90 -10 104 -30 118 -36" stroke="#fbfbf6" stroke-width="6" stroke-linecap="round" fill="none"/>'
            f'<circle cx="122" cy="-38" r="12" fill="#fbfbf6" stroke="{INK}" stroke-width="4"/><path d="M132 -40 L156 -34 L132 -30 Z" fill="#f2a23a" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="124" cy="-42" r="2.5" fill="{INK}"/></g>')


def swans():
    """Long ago, night: King Janashruti asleep on his palace roof, a golden glow rising, two swans flying over."""
    defs = '<linearGradient id="sw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141a3a"/><stop offset="1" stop-color="#3a3a6a"/></linearGradient>'
    o = [f'<rect width="{W}" height="{H}" fill="url(#sw)"/>']
    for i in range(46):
        o.append(f'<circle cx="{(i*131)%W}" cy="{40+(i*71)%640}" r="{1.5+(i%3)}" fill="#fff" opacity=".75"/>')
    o.append(f'<circle cx="660" cy="170" r="46" fill="#f6efd0"/><circle cx="680" cy="158" r="44" fill="#1a2044"/>')
    o.append(f'<ellipse cx="405" cy="980" rx="420" ry="300" fill="#ffd27a" opacity=".18"/><ellipse cx="405" cy="1000" rx="300" ry="200" fill="#ffd27a" opacity=".2"/>')
    o.append(f'<path d="M405 960 L380 560 M405 960 L430 600 M405 960 L330 640 M405 960 L480 650" stroke="#ffe08a" stroke-width="6" opacity=".35"/>')
    o.append(_swan(260, 640, 0.95) + _swan(520, 560, 0.8))
    o.append(f'<path d="M60 1000 L750 1000 L750 1440 L60 1440 Z" fill="#c9a46a" stroke="{INK}" stroke-width="5"/>')
    for x in range(60, 760, 70):
        o.append(f'<rect x="{x}" y="960" width="44" height="44" fill="#d8b47a" stroke="{INK}" stroke-width="4"/>')
    for x in (130, 680):
        o.append(f'<rect x="{x-30}" y="1040" width="60" height="400" fill="#b88a50" stroke="{INK}" stroke-width="4"/>')
    o.append(f'<rect x="240" y="1100" width="330" height="40" rx="8" fill="#8a3a3a" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M260 1140 L260 1190 M550 1140 L550 1190" stroke="{INK}" stroke-width="8"/>'
             f'<path d="M250 1100 C300 1060 520 1060 560 1100 Z" fill="#e8c84a" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="275" cy="1080" r="26" fill="#a8724c" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M255 1060 L262 1036 L275 1052 L288 1036 L295 1060 Z" fill="#f2c14e" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M282 1080 q6 4 12 0" stroke="{INK}" stroke-width="3" fill="none"/>')
    o.append(f'<text x="560" y="1230" {F8} font-size="26" fill="#5a3a1a" opacity=".55">z z z</text>')
    return B._wrap("".join(o), defs)


def _cow(x, y, k):
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<ellipse cx="0" cy="0" rx="60" ry="34" fill="#f4efe6" stroke="{INK}" stroke-width="4"/>'
            f'<ellipse cx="-20" cy="-6" rx="16" ry="10" fill="#b07a44"/>'
            f'<path d="M-40 26 L-40 66 M-20 30 L-20 66 M20 30 L20 66 M40 26 L40 66" stroke="{INK}" stroke-width="7"/>'
            f'<ellipse cx="70" cy="-20" rx="22" ry="18" fill="#f4efe6" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M58 -36 q-8 -18 4 -24 M82 -36 q8 -18 -4 -24" stroke="#c9a227" stroke-width="5" fill="none"/>'
            f'<circle cx="76" cy="-22" r="3" fill="{INK}"/></g>')


def cart(gifts=False):
    """Long ago, the edge of a dusty village: Raikva, scruffy, sitting under his bullock cart scratching his back.
    gifts=True: the king's six hundred cows (a few shown), a gold necklace and a chariot, and Raikva waving them away."""
    defs = '<linearGradient id="ct" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0b06a"/><stop offset="1" stop-color="#fae6b8"/></linearGradient>'
    o = [f'<rect width="{W}" height="{H}" fill="url(#ct)"/>', f'<circle cx="160" cy="520" r="60" fill="#fff2c0" opacity=".9"/>']
    o.append(f'<path d="M0 820 Q200 780 405 800 T810 790 L810 1440 L0 1440 Z" fill="#d8b47a" stroke="{INK}" stroke-width="4"/>')
    for x, y in ((80, 900), (700, 860), (300, 1300), (620, 1360)):
        o.append(f'<path d="M{x} {y} q10 -30 20 0 q10 -26 20 0" stroke="#8a7a3a" stroke-width="4" fill="none"/>')
    o.append(f'<path d="M700 820 L700 560" stroke="#6a4a2a" stroke-width="22"/><circle cx="700" cy="520" r="110" fill="#5a8a3a" stroke="{INK}" stroke-width="4"/><circle cx="640" cy="580" r="70" fill="#6a9a44" stroke="{INK}" stroke-width="4"/>')
    cx, cy = 300, 960 if not gifts else 1010
    o.append(f'<rect x="{cx-170}" y="{cy-60}" width="340" height="50" rx="6" fill="#a0703a" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M{cx-160} {cy-60} L{cx-160} {cy-110} M{cx+160} {cy-60} L{cx+160} {cy-110} M{cx-160} {cy-100} L{cx+160} {cy-100}" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M{cx+170} {cy-36} L{cx+300} {cy-20}" stroke="#7a5228" stroke-width="12" stroke-linecap="round"/>')
    for wx in (cx - 110, cx + 110):
        o.append(f'<circle cx="{wx}" cy="{cy+20}" r="70" fill="none" stroke="#6a4a2a" stroke-width="12"/><circle cx="{wx}" cy="{cy+20}" r="12" fill="#6a4a2a"/>'
                 + "".join(f'<path d="M{wx} {cy+20} l{int(66*c)} {int(66*s)}" stroke="#6a4a2a" stroke-width="6"/>' for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7))))
    # Raikva, sitting cross-legged under the cart, scratching his back
    rx, ry = cx, cy + 10
    o.append(f'<path d="M{rx-50} {ry+70} Q{rx} {ry+40} {rx+50} {ry+70} Z" fill="#e8d8b0" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M{rx-30} {ry+60} Q{rx-34} {ry} {rx} {ry-6} Q{rx+34} {ry} {rx+30} {ry+60} Z" fill="#a8724c" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="{rx}" cy="{ry-26}" r="22" fill="#a8724c" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M{rx-24} {ry-36} q-8 -20 8 -24 q6 -12 18 -4 q14 -10 20 6 q14 4 2 22" fill="#3a3030" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M{rx-14} {ry-12} q14 18 28 0 l-4 22 q-10 8 -20 0 Z" fill="#5a4a4a" stroke="{INK}" stroke-width="2"/>'
             f'<path d="M{rx+28} {ry+20} q30 -30 4 -56" stroke="#a8724c" stroke-width="10" stroke-linecap="round" fill="none"/>'
             f'<path d="M{rx+44} {ry-40} l12 -6 M{rx+48} {ry-28} l14 -2 M{rx+46} {ry-16} l12 4" stroke="{INK}" stroke-width="3"/>')
    if not gifts:
        # the king's servant peeking from behind the tree
        o.append(f'<circle cx="610" cy="720" r="22" fill="#b97c54" stroke="{INK}" stroke-width="4"/><path d="M590 706 Q610 680 632 706 Z" fill="#e8465a" stroke="{INK}" stroke-width="3"/>'
                 f'<circle cx="602" cy="722" r="3" fill="{INK}"/><path d="M630 742 L650 760 L640 820 L600 820 Z" fill="#e8465a" stroke="{INK}" stroke-width="4"/>')
    else:
        o.append(f'<path d="M{rx+30} {ry-20} l40 -50" stroke="#a8724c" stroke-width="10" stroke-linecap="round"/><ellipse cx="{rx+74}" cy="{ry-76}" rx="14" ry="16" fill="#a8724c" stroke="{INK}" stroke-width="3"/>')
        for x, y, k in ((560, 900, 0.8), (680, 960, 0.75), (520, 1010, 0.7), (640, 1060, 0.85)):
            o.append(_cow(x, y, k))
        o.append(f'<rect x="520" y="1180" width="220" height="90" rx="10" fill="#d8b04a" stroke="{INK}" stroke-width="5"/>'
                 f'<circle cx="560" cy="1290" r="40" fill="none" stroke="#6a4a2a" stroke-width="10"/><circle cx="700" cy="1290" r="40" fill="none" stroke="#6a4a2a" stroke-width="10"/>'
                 f'<path d="M540 1180 L560 1140 L700 1140 L720 1180" fill="#e8c84a" stroke="{INK}" stroke-width="4"/>')
        o.append(f'<ellipse cx="160" cy="1220" rx="90" ry="22" fill="#8a3a3a" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M110 1210 Q160 1260 210 1210" stroke="#f2c14e" stroke-width="8" fill="none"/>'
                 + "".join(f'<circle cx="{110+i*12.5}" cy="{1212+int(28*(1-((i-4)/4)**2))}" r="6" fill="#f2c14e" stroke="{INK}" stroke-width="2"/>' for i in range(9)))
    return B._wrap("".join(o), defs)


def gather():
    """The Great Gatherer: above, the fire, sun, moon and water all drifting into the wind; below, a sleeping child whose
    speech, sight, hearing and mind drift into the breath."""
    defs = '<linearGradient id="gg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2a4a"/><stop offset=".5" stop-color="#3a5a8a"/><stop offset=".52" stop-color="#2a2040"/><stop offset="1" stop-color="#3a2a5a"/></linearGradient>'
    o = [f'<rect width="{W}" height="{H}" fill="url(#gg)"/>']
    for i in range(30):
        o.append(f'<circle cx="{(i*113)%W}" cy="{430+(i*37)%250}" r="{1.5+(i%2)}" fill="#fff" opacity=".6"/>')
    # wind swirl, centre (405, 560)
    for r, op in ((150, .25), (110, .35), (70, .5), (34, .7)):
        o.append(f'<path d="M{405-r} 560 A{r} {r*0.6} 0 1 1 {405+r} 560 A{r*0.8} {r*0.5} 0 1 1 {405-r*0.6} 556" stroke="#cfe6ff" stroke-width="6" fill="none" opacity="{op}"/>')
    o.append(f'<text x="405" y="760" {F8} font-size="34" fill="#e8f4ff">WIND</text>')
    icons = [(110, 470, f'<path d="M-24 30 Q-30 -10 0 -40 Q30 -10 24 30 Z" fill="#ff8a1f" stroke="{INK}" stroke-width="4"/><path d="M-10 26 Q-12 0 0 -16 Q12 0 10 26 Z" fill="#ffd27a"/>'),
             (700, 460, f'<circle r="36" fill="#ffe08a" stroke="{INK}" stroke-width="4"/>'),
             (130, 680, f'<circle r="30" fill="#f6efd0" stroke="{INK}" stroke-width="4"/><circle cx="12" cy="-6" r="28" fill="#2c3a5e"/>'),
             (690, 690, f'<path d="M0 -36 Q30 4 0 30 Q-30 4 0 -36 Z" fill="#6bc4ff" stroke="{INK}" stroke-width="4"/>')]
    for x, y, g in icons:
        o.append(f'<g transform="translate({x} {y})" opacity=".9">{g}</g>')
        o.append(f'<path d="M{x+(40 if x < 405 else -40)} {y} Q{(x+405)/2} {y-40} {405+(-60 if x < 405 else 60)} 560" stroke="#cfe6ff" stroke-width="4" stroke-dasharray="10 10" fill="none" opacity=".8"/>')
    o.append(f'<path d="M0 742 L810 742" stroke="#ffd27a" stroke-width="3" opacity=".5"/>')
    # sleeping child with breath
    o.append(f'<rect x="150" y="1060" width="510" height="70" rx="20" fill="#7a6aa8" stroke="{INK}" stroke-width="5"/>'
             f'<ellipse cx="230" cy="1048" rx="70" ry="26" fill="#f4efe6" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M290 1040 C380 1000 560 1010 640 1060 L300 1070 Z" fill="#c8b8ff" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="250" cy="1020" r="38" fill="#c08a62" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M214 1004 Q250 968 288 1004 Q260 990 230 1000 Z" fill="#2a1b1e"/>'
             f'<path d="M236 1018 q6 5 12 0 M258 1018 q6 5 12 0" stroke="{INK}" stroke-width="3" fill="none"/>')
    o.append(f'<path d="M290 1020 C340 990 360 950 405 930" stroke="#e8f4ff" stroke-width="6" fill="none" stroke-dasharray="4 12" stroke-linecap="round"/>'
             f'<circle cx="405" cy="900" r="40" fill="#e8f4ff" opacity=".25"/><circle cx="405" cy="900" r="22" fill="#e8f4ff" opacity=".45"/>')
    o.append(f'<text x="405" y="1210" {F8} font-size="34" fill="#e8f4ff">BREATH</text>')
    small = [(140, 860, "💬"), (670, 860, "👁"), (160, 960, "👂"), (660, 960, "💭")]
    for (x, y, _), shape in zip(small, (
            f'<rect x="-30" y="-20" width="60" height="38" rx="12" fill="#fbf6e6" stroke="{INK}" stroke-width="3"/><path d="M-10 18 l-8 14 l18 -14" fill="#fbf6e6" stroke="{INK}" stroke-width="3"/>',
            f'<ellipse rx="32" ry="18" fill="#fbf6e6" stroke="{INK}" stroke-width="3"/><circle r="10" fill="#4a3a6a"/>',
            f'<path d="M-6 -28 C24 -30 28 10 8 18 C0 22 4 32 -10 30" stroke="{INK}" stroke-width="5" fill="#e8b48a"/>',
            f'<circle r="24" fill="#fbf6e6" stroke="{INK}" stroke-width="3"/><circle cx="-24" cy="22" r="8" fill="#fbf6e6" stroke="{INK}" stroke-width="3"/>')):
        o.append(f'<g transform="translate({x} {y})" opacity=".85">{shape}</g>')
        o.append(f'<path d="M{x+(36 if x < 405 else -36)} {y} Q{(x+405)/2} {y+30} {405+(-30 if x < 405 else 30)} 900" stroke="#e8f4ff" stroke-width="3" stroke-dasharray="8 8" fill="none" opacity=".7"/>')
    return B._wrap("".join(o), defs)


def garage(legs=True):
    """Bishu's garage at the end of the lane: tyres, tools on a pegboard, an old radio, and a white Ambassador car.
    legs=True: two legs in greasy trousers stick out from under the car."""
    o = [f'<rect width="{W}" height="{H}" fill="#6a6a72"/>', f'<rect x="0" y="0" width="{W}" height="200" fill="#4a4a52"/>']
    for x in range(0, W, 90):
        o.append(f'<path d="M{x} 0 L{x+40} 200" stroke="#3a3a42" stroke-width="5"/>')
    o.append(f'<rect x="40" y="430" width="330" height="240" fill="#a0805a" stroke="{INK}" stroke-width="5"/>')
    for i, (x, y) in enumerate(((80, 470), (140, 470), (200, 470), (260, 470), (320, 470), (100, 560), (180, 560), (260, 560))):
        o.append(f'<path d="M{x} {y} l0 70" stroke="#c8c8d0" stroke-width="{8 if i % 2 else 6}" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="{10 if i % 2 else 7}" fill="none" stroke="#c8c8d0" stroke-width="5"/>')
    o.append(f'<rect x="480" y="470" width="130" height="80" rx="10" fill="#8a3a2a" stroke="{INK}" stroke-width="4"/><circle cx="520" cy="510" r="24" fill="#d8c8a0" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="556" y="490" width="40" height="10" fill="#f2c14e"/><path d="M590 470 L630 410" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M640 460 q14 -10 20 4 M660 440 q16 -12 24 6" stroke="#f2c14e" stroke-width="4" fill="none"/>')
    for x, y in ((700, 760), (720, 840), (690, 920)):
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="80" ry="38" fill="#1f1f24" stroke="{INK}" stroke-width="4"/><ellipse cx="{x}" cy="{y}" rx="36" ry="16" fill="#4a4a52"/>')
    o.append(f'<path d="M0 960 L810 960 L810 1440 L0 1440 Z" fill="#8a8478" stroke="{INK}" stroke-width="4"/>')
    for x, y, r in ((160, 1300, 80), (560, 1360, 110), (420, 1240, 50)):
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*0.25}" fill="#3a3630" opacity=".5"/>')
    # the white Ambassador, side view, nose to the left
    o.append(f'<path d="M60 1010 C60 960 90 930 150 925 L250 920 C280 860 330 830 400 828 L560 828 C620 830 660 870 690 920 L760 930 C790 940 800 970 800 1010 L800 1050 L60 1050 Z" fill="#f4f1e8" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M280 920 C300 870 340 850 400 848 L470 848 L470 920 Z" fill="#a8d0e8" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M490 848 L560 848 C610 850 640 880 660 920 L490 920 Z" fill="#a8d0e8" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="60" y="990" width="40" height="18" fill="#d8d0b0" stroke="{INK}" stroke-width="3"/><circle cx="90" cy="960" r="18" fill="#fff6c8" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M60 1030 L800 1030" stroke="#c8c0b0" stroke-width="6"/>')
    for wx in (210, 650):
        o.append(f'<circle cx="{wx}" cy="1050" r="60" fill="#1f1f24" stroke="{INK}" stroke-width="5"/><circle cx="{wx}" cy="1050" r="26" fill="#c8c8d0" stroke="{INK}" stroke-width="4"/>')
    if legs:
        o.append(f'<path d="M330 1080 L330 1150 L470 1150 L470 1080 Z" fill="#1f1f24" opacity=".6"/>'
                 f'<path d="M360 1090 L340 1240 M440 1090 L470 1240" stroke="#4a4a5a" stroke-width="40" stroke-linecap="round"/>'
                 f'<circle cx="350" cy="1190" r="10" fill="#2a2a2a" opacity=".6"/><circle cx="456" cy="1150" r="12" fill="#2a2a2a" opacity=".6"/>'
                 f'<path d="M314 1240 L364 1240 L368 1270 L310 1270 Z M450 1240 L500 1240 L504 1270 L446 1270 Z" fill="#3a2a1a" stroke="{INK}" stroke-width="4"/>')
    return B._wrap("".join(o))


SCENES = {"s4e05_swans": swans, "s4e05_cart": cart, "s4e05_gifts": lambda: cart(gifts=True),
          "s4e05_gather": gather, "s4e05_garage": garage, "s4e05_garage_out": lambda: garage(legs=False)}

# Mr Bose: retired maths teacher (~75), white hair, spectacles, cream kurta. Bishu-da: mechanic (~50), grey stubble, overalls.
_bose = C.make_adult2("#c08a62", "#f0ece6", "#e8dcc0", "grey", glasses=True)
_bishu0 = C.make_adult2("#8a5634", "#4a4448", "#4a5a6a", "short", moustache=True)


def _bishu(expr="neutral", talk=False, blink=False, prop=None):
    s = _bishu0(expr, talk, blink, prop)
    grease = (f'<ellipse cx="160" cy="300" rx="16" ry="8" fill="#2a2a2a" opacity=".45"/>'
              f'<path d="M150 520 q20 30 60 10 M260 560 l30 20" stroke="#2a2a2a" stroke-width="10" opacity=".4" stroke-linecap="round"/>')
    i = s.rfind("</svg>")
    return s[:i] + grease + s[i:] if i > 0 else s


CHARS = {"s4e05_bose": _bose, "s4e05_bishu": _bishu}


def props(P, skin):
    o = []
    if "s4e05_can" in P:
        o.append(f'<path d="M250 480 L340 480 L334 570 L256 570 Z" fill="#3f8a6a" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M340 500 L400 450" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M340 500 L400 450" stroke="#3f8a6a" stroke-width="5" stroke-linecap="round"/>'
                 f'<ellipse cx="404" cy="446" rx="10" ry="6" fill="#3f8a6a" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M262 480 Q295 430 328 480" stroke="{INK}" stroke-width="5" fill="none"/>' + C._hand(295, 470, skin))
    if "s4e05_diya" in P:
        o.append(f'<circle cx="300" cy="470" r="70" fill="#ffd27a" opacity=".22"/>'
                 f'<path d="M250 500 Q300 550 350 500 Q340 520 300 524 Q260 520 250 500 Z" fill="#c9643a" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M290 498 Q286 470 300 452 Q314 470 310 498 Z" fill="#ff8a1f" stroke="{INK}" stroke-width="2"/><path d="M296 496 Q296 478 300 470 Q304 478 304 496 Z" fill="#ffe08a"/>'
                 + C._hand(300, 540, skin))
    if "s4e05_smoke" in P:
        o.append(f'<path d="M250 500 Q300 550 350 500 Q340 520 300 524 Q260 520 250 500 Z" fill="#c9643a" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M300 496 C280 460 320 430 300 400 C280 370 320 340 300 300 C290 280 300 260 310 240" stroke="#e8e8f0" stroke-width="5" fill="none" opacity=".7" stroke-linecap="round"/>'
                 + C._hand(300, 540, skin))
    if "s4e05_spanner" in P:
        o.append(f'<g transform="rotate(-35 320 500)"><rect x="312" y="420" width="16" height="130" rx="6" fill="#c8c8d0" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M300 420 C300 390 340 390 340 420 L330 420 L330 404 L310 404 L310 420 Z" fill="#c8c8d0" stroke="{INK}" stroke-width="4"/></g>' + C._hand(330, 520, skin))
    return "".join(o)


VOICES = {
    # Mr Bose: slow, warm, old. Kokoro hm_omega (no other character uses it).
    "s4e05_bose": dict(voice="hm_omega", speed=0.86, pitch=0.93, eq="highpass=f=70,equalizer=f=160:t=q:w=1:g=2,equalizer=f=3000:t=q:w=1.2:g=2", gain_db=0),
    # Bishu-da: low, gruff, unhurried. Kokoro am_onyx with Indian phonemes.
    "s4e05_bishu": dict(voice="am_onyx", speed=0.94, pitch=0.9, eq="highpass=f=60,equalizer=f=150:t=q:w=1:g=3,equalizer=f=3200:t=q:w=1.2:g=2", gain_db=1.0),
}
INDIAN = {"s4e05_bose", "s4e05_bishu"}
V.ENGLISH_KOKORO.add("s4e05_bishu")
INDIC = {"Raikva": "/ɹˈaɪkwə/", "Janashruti": "/ʤˌɑːnəʃɹˈʊti/", "Satyakama": "/sˌʌtjəkˈɑːmə/",
         "jhalmuri": "/ʤˈɑːlmʊɹi/", "diya": "/dˈiːjɑː/", "Bishu": "/bˈɪʃu/", "Upanishads": "/ʊpˈʌnɪʂədz/"}
COL = {"s4e05_bose": (230, 220, 200), "s4e05_bishu": (170, 190, 210)}
NAME = {"s4e05_bose": "MR BOSE", "s4e05_bishu": "BISHU-DA"}

# compose runs as __main__ (python -m bbanim.compose), so ext.load()'s COL/NAME update lands on a second copy of the
# module and the name tags never show. Patch the running __main__ too when it is compose.
import sys as _sys
_m = _sys.modules.get("__main__")
if _m is not None and hasattr(_m, "NAME") and hasattr(_m, "COL"):
    _m.COL.update(COL); _m.NAME.update(NAME)
