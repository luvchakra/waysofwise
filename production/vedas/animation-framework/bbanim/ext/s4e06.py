"""S4E6 The Salt in the Water: banyan roof scene, Uddalaka's forest, the salt-glass experiment; banyan fruit, seed,
clear salt-water glass and certificate props; Uddalaka and Shvetaketu (no lines; Baba and Ma tell their words)."""
import random
from .. import backgrounds as B, characters as C

W, H, INK = B.W, B.H, B.INK


def _banyan(cx, ground, scale=1.0, leaf="#3f7a3c", leaf2="#5a9a48", trunk="#7a5a3a"):
    """A big banyan: thick trunk, wide crown, hanging aerial roots."""
    s = scale
    r = random.Random(61)
    o = [f'<path d="M{cx-70*s} {ground} C{cx-60*s} {ground-200*s} {cx-40*s} {ground-330*s} {cx-20*s} {ground-420*s} L{cx+30*s} {ground-420*s} '
         f'C{cx+50*s} {ground-330*s} {cx+70*s} {ground-200*s} {cx+90*s} {ground} Z" fill="{trunk}" stroke="{INK}" stroke-width="5"/>']
    for bx in (-260, -170, -90, 120, 200, 290):
        o.append(f'<path d="M{cx+bx*0.3*s} {ground-380*s} Q{cx+bx*0.7*s} {ground-460*s} {cx+bx*s} {ground-470*s}" stroke="{trunk}" stroke-width="{22*s:.0f}" fill="none" stroke-linecap="round"/>')
    for _ in range(22):
        x = cx + r.uniform(-360, 360) * s; y = ground - r.uniform(400, 640) * s; rr = r.uniform(70, 120) * s
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.0f}" fill="{r.choice((leaf, leaf2))}" stroke="#2a5a2a" stroke-width="4"/>')
    for _ in range(26):
        x = cx + r.uniform(-330, 330) * s; y0 = ground - r.uniform(390, 450) * s; ln = r.uniform(160, 380) * s
        o.append(f'<path d="M{x:.0f} {y0:.0f} q{r.uniform(-12,12):.0f} {ln/2:.0f} {r.uniform(-6,6):.0f} {ln:.0f}" stroke="#8a6a4a" stroke-width="{r.uniform(4,7):.1f}" fill="none" stroke-linecap="round"/>')
    for _ in range(14):  # little red figs
        x = cx + r.uniform(-320, 320) * s; y = ground - r.uniform(420, 640) * s
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{9*s:.0f}" fill="#d8402e" stroke="{INK}" stroke-width="3"/>')
    return "".join(o)


def banyan_roof():
    """Shanti Apartments roof at sunset with the huge banyan growing out of the old house next door."""
    top, mid, low = "#f6a04a", "#f6c27a", "#ffe0a8"
    defs = f'<linearGradient id="bsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset=".6" stop-color="{mid}"/><stop offset="1" stop-color="{low}"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#bsky)"/>', '<circle cx="150" cy="640" r="66" fill="#ffdf8a"/>']
    b.append(B._skyline(False, 7, 930, "#8a6a7a").replace("#2a2540", "#a88a98"))
    # old house wall next door, with the banyan growing out of it
    b.append(f'<path d="M470 1010 L470 760 L810 760 L810 1010 Z" fill="#c98a62" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M500 800 L560 800 L560 880 L500 880 Z M620 800 L680 800 L680 880 L620 880 Z" fill="#5a3a2a" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M480 900 q30 -10 60 4 M700 930 q30 -14 70 0" stroke="#9a6a4a" stroke-width="4" fill="none"/>')
    b.append(_banyan(600, 790, 1.0))
    b.append(f'<path d="M0 1010 L810 1010 L810 1440 L0 1440 Z" fill="#b8aab0" stroke="{INK}" stroke-width="4"/>')
    for y in range(1060, 1440, 70): b.append(f'<path d="M0 {y} L810 {y}" stroke="#a6979e" stroke-width="3"/>')
    b.append(f'<rect x="-10" y="930" width="830" height="90" fill="#d8ccc8" stroke="{INK}" stroke-width="5"/><rect x="-10" y="918" width="830" height="20" fill="#e8dcd8" stroke="{INK}" stroke-width="4"/>')
    # a few roots hanging over our parapet
    for x, ln in ((520, 120), (560, 170), (610, 90), (700, 150), (760, 110)):
        b.append(f'<path d="M{x} 900 q6 {ln/2} 0 {ln}" stroke="#8a6a4a" stroke-width="6" fill="none" stroke-linecap="round"/>')
    return B._wrap("".join(b), defs)


def forest():
    """Long ago: Uddalaka's forest home at dawn, a great banyan, a hut, a clay pot of water."""
    defs = ('<linearGradient id="fsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4b77a"/><stop offset=".55" stop-color="#f7d9a2"/><stop offset="1" stop-color="#e9e2b8"/></linearGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#fsky)"/>']
    b.append('<path d="M0 860 C140 780 300 820 430 770 C560 720 690 790 810 750 L810 1000 L0 1000 Z" fill="#a8b27a"/>')
    b.append(_banyan(470, 1000, 1.05, "#4a7a3a", "#6a9a4a", "#6a4a2e"))
    # hut on the left
    b.append(f'<path d="M20 1000 L20 880 L190 880 L190 1000 Z" fill="#c9965a" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M0 890 L105 790 L210 890 Z" fill="#d8b46a" stroke="{INK}" stroke-width="5"/><path d="M80 1000 L80 920 L130 920 L130 1000 Z" fill="#5a3a20" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<rect y="990" width="{W}" height="450" fill="#9a8a5a"/><path d="M0 990 L810 990" stroke="{INK}" stroke-width="4"/>')
    for x in range(30, 810, 90): b.append(f'<path d="M{x} 1030 q8 -20 16 0 M{x+40} 1090 q8 -20 16 0" stroke="#6a7a3a" stroke-width="4" fill="none"/>')
    # clay pot of water by the roots
    b.append(f'<ellipse cx="690" cy="1010" rx="56" ry="46" fill="#b0603a" stroke="{INK}" stroke-width="5"/><ellipse cx="690" cy="972" rx="30" ry="9" fill="#8ac4e8" stroke="{INK}" stroke-width="4"/>')
    return B._wrap("".join(b), defs)


def saltglass():
    """The experiment: a big clear glass of salt water on the dining table, TOP / MIDDLE / BOTTOM all SALTY."""
    b = [f'<rect width="{W}" height="{H}" fill="#f4ead6"/>']
    for x in range(0, W, 90): b.append(f'<rect x="{x}" y="0" width="45" height="1000" fill="#efe2c8"/>')
    b.append(f'<rect y="985" width="{W}" height="480" fill="#b07a4a" stroke="{INK}" stroke-width="5"/><path d="M0 1025 L810 1025" stroke="#8a5a30" stroke-width="4"/>')
    # glass (kept left of centre and below the caption band so labels stay inside the frame)
    b.append(f'<path d="M180 560 L440 560 L414 990 L206 990 Z" fill="#dff1fb" stroke="{INK}" stroke-width="7"/>'
             f'<path d="M186 600 L434 600" stroke="#9ccbe6" stroke-width="5"/>'
             f'<path d="M218 630 L232 950" stroke="#fff" stroke-width="10" opacity=".8" stroke-linecap="round"/>')
    r = random.Random(9)
    for _ in range(30):  # faint sparkle: the salt you can't see
        b.append(f'<circle cx="{r.uniform(220,400):.0f}" cy="{r.uniform(620,960):.0f}" r="{r.uniform(2,4):.1f}" fill="#ffffff" opacity="{r.uniform(.5,.9):.2f}"/>')
    for y, lab in ((640, "TOP"), (780, "MIDDLE"), (920, "BOTTOM")):
        b.append(f'<path d="M446 {y} L490 {y}" stroke="{INK}" stroke-width="4" stroke-dasharray="8 6"/>'
                 f'<text x="500" y="{y-4}" font-family="Baloo 2" font-weight="800" font-size="30" fill="#2e5a8a">{lab}</text>'
                 f'<text x="500" y="{y+28}" font-family="Kalam" font-weight="700" font-size="28" fill="#c0392b">salty!</text>')
    # salt bowl and spoon
    b.append(f'<path d="M80 1000 C90 1050 190 1050 200 1000 Z" fill="#c9d0d8" stroke="{INK}" stroke-width="5"/><ellipse cx="140" cy="1000" rx="60" ry="14" fill="#ffffff" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M170 990 L120 900" stroke="#9aa4ae" stroke-width="8" stroke-linecap="round"/>')
    return B._wrap("".join(b), defs="")


SCENES = {"s4e06_banyan": banyan_roof, "s4e06_forest": forest, "s4e06_salt": saltglass}

uddalaka = C.make_adult2("#b5794e", "#e8e4e0", "#f4ead2", "grey", tilak=True)   # the father, an old teacher
shvetaketu = C.make_adult2("#c08a5e", "#1f1719", "#e8b04a", "short")            # the proud son, 24
CHARS = {"s4e06_uddalaka": uddalaka, "s4e06_shveta": shvetaketu}


def props(P, skin):
    o = []
    if "s4e06_fig" in P:  # a little red banyan fruit held up between finger and thumb
        o.append(f'<circle cx="300" cy="492" r="20" fill="#d8402e" stroke="{INK}" stroke-width="4"/><path d="M296 474 q2 -8 8 -10" stroke="#5a3a20" stroke-width="3" fill="none"/>'
                 f'<circle cx="292" cy="486" r="5" fill="#f08a6a"/>' + C._hand(300, 528, skin))
    if "s4e06_split" in P:  # the fruit broken open: tiny seeds inside
        o.append(f'<path d="M262 500 a26 26 0 0 1 52 0 Z" fill="#f2c9a0" stroke="{INK}" stroke-width="4"/><path d="M262 500 a26 26 0 0 0 52 0" fill="none" stroke="#d8402e" stroke-width="8"/>'
                 + "".join(f'<circle cx="{272+i*6}" cy="{492-(i%3)*4}" r="2.2" fill="#7a3a1a"/>' for i in range(7)) + C._hand(288, 532, skin))
    if "s4e06_salt" in P:  # clear glass of salt water, no steam
        x, y = 290, 470
        o.append(f'<path d="M{x} {y} L{x+60} {y} L{x+52} {y+96} L{x+8} {y+96} Z" fill="#dff1fb" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M{x+4} {y+12} L{x+56} {y+12}" stroke="#9ccbe6" stroke-width="4"/><path d="M{x+14} {y+22} L{x+18} {y+84}" stroke="#fff" stroke-width="5" opacity=".9" stroke-linecap="round"/>'
                 + C._hand(x - 4, y + 56, skin))
    if "s4e06_cert" in P:  # Junior Science Camp certificate
        o.append(f'<rect x="200" y="420" width="170" height="120" rx="6" fill="#fffbe8" stroke="{INK}" stroke-width="4"/><rect x="210" y="430" width="150" height="100" fill="none" stroke="#d9a441" stroke-width="4"/>'
                 f'<text x="285" y="465" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="16" fill="#2e5a8a">SCIENCE CAMP</text>'
                 f'<path d="M230 485 L340 485 M240 500 L330 500" stroke="#9aa0ad" stroke-width="3"/><circle cx="335" cy="518" r="12" fill="#e8465a" stroke="{INK}" stroke-width="3"/>'
                 + C._hand(206, 540, skin) + C._hand(366, 540, skin))
    return "".join(o)


INDIC = {
    "Uddalaka": "/ʊddˈaːləkə/",
    "Shvetaketu": "/ʃʋˈeːtəkˌeːtʊ/",
    "Tat tvam asi": "/tˈʌt tvˈʌm ˈʌsi/",
    "tat tvam asi": "/tˈʌt tvˈʌm ˈʌsi/",
}
