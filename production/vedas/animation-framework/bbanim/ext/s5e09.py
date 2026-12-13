"""S5E9 The Boy Who Argued With Death (Season 5 finale): the Shanti Apartments gate with Bhulu's full bowl, Vajashravasa's
old cows, Nachiketa waiting three nights at Yama's door, Yama's offers (elephants, horses, gold), the Katha chariot
(KU 1.3.3-4), the animal hospital garden. Character: s5e09_bhulu (bandaged paw; both ears up when happy)."""
import math, random
from .. import backgrounds as B, characters as C
W, H, INK, F8 = B.W, B.H, B.INK, B.F8


def _kid(x, y, s=1.0, sit=False, cloth="#f2c14e", q=False):
    """Little Nachiketa: dark hair tuft, yellow cloth, sitting or standing."""
    g = []
    if sit:
        g.append('<path d="M-56 120 Q-50 30 0 20 Q50 30 56 120 Z" fill="%s" stroke="#2b1f24" stroke-width="5"/>' % cloth)
        g.append('<ellipse cx="0" cy="124" rx="70" ry="18" fill="%s" stroke="#2b1f24" stroke-width="5"/>' % cloth)
    else:
        g.append('<path d="M-50 170 Q-46 30 0 20 Q46 30 50 170 Z" fill="%s" stroke="#2b1f24" stroke-width="5"/>' % cloth)
        g.append('<path d="M-22 170 L-22 220 M22 170 L22 220" stroke="#8d5a3b" stroke-width="14" stroke-linecap="round"/>')
    g.append('<path d="M-46 60 L46 130" stroke="#fff6d8" stroke-width="5"/>')
    g.append('<circle cx="0" cy="-14" r="32" fill="#8d5a3b" stroke="#2b1f24" stroke-width="5"/>')
    g.append('<path d="M-30 -24 Q-26 -50 0 -50 Q26 -50 30 -24 Q20 -38 0 -38 Q-20 -38 -30 -24 Z" fill="#1b1214"/><circle cx="0" cy="-54" r="9" fill="#1b1214"/>')
    g.append('<circle cx="-11" cy="-14" r="4" fill="#2b1f24"/><circle cx="11" cy="-14" r="4" fill="#2b1f24"/><path d="M-8 2 Q0 8 8 2" stroke="#2b1f24" stroke-width="3" fill="none"/>')
    if q: g.append(f'<text x="70" y="-60" {F8} font-size="90" fill="#ffd34d" stroke="#2b1f24" stroke-width="3">?</text>')
    return f'<g transform="translate({x} {y}) scale({s})">{"".join(g)}</g>'


def _cow(x, y, s=1.0, thin=True, flip=False):
    f = -1 if flip else 1
    g = ['<ellipse cx="0" cy="0" rx="86" ry="%d" fill="#e8e0d0" stroke="#2b1f24" stroke-width="5"/>' % (40 if thin else 52),
         '<path d="M-70 34 L-70 100 M-40 38 L-40 104 M40 38 L40 104 M70 34 L70 100" stroke="#2b1f24" stroke-width="8" stroke-linecap="round"/>',
         '<path d="M70 -36 C88 -64 126 -70 146 -46 C158 -28 154 8 132 16 C112 22 88 6 78 -12 Z" fill="#e8e0d0" stroke="#2b1f24" stroke-width="5"/>',
         '<circle cx="124" cy="-34" r="4" fill="#2b1f24"/><path d="M94 -52 C86 -82 96 -94 108 -98 M126 -58 C136 -86 154 -94 164 -90" stroke="#2b1f24" stroke-width="4" fill="none"/>',
         '<path d="M-86 -4 C-110 4 -112 36 -100 54" stroke="#2b1f24" stroke-width="4" fill="none"/>']
    if thin:
        g.append("".join(f'<path d="M{dx} -26 Q{dx+8} 0 {dx} 26" stroke="#9a8a7a" stroke-width="4" fill="none"/>' for dx in (-30, -10, 10, 30)))
        g.append('<path d="M112 -14 q8 6 16 0" stroke="#2b1f24" stroke-width="3" fill="none"/>')   # sleepy eye
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{"".join(g)}</g>'


def gate(evening=True):
    """The Shanti Apartments gate after the storm: wet street, MISSING poster on the pillar, Bhulu's full steel bowl."""
    top, bot = ("#3a3a6a", "#e89a6a") if evening else ("#9cc8e8", "#e8eef0")
    defs = f'<linearGradient id="gt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#gt)"/>']
    # building behind
    b.append(f'<rect x="120" y="160" width="570" height="760" fill="#d8c8a8" stroke="{INK}" stroke-width="5"/>')
    for r in range(4):
        for k in range(4):
            lit = evening and (r + k) % 3 == 0
            b.append(f'<rect x="{160+k*134}" y="{200+r*160}" width="80" height="96" fill="{"#ffd98a" if lit else "#7a8aa0"}" stroke="{INK}" stroke-width="4"/>')
    # pillars + gate
    for x in (60, 680):
        b.append(f'<rect x="{x}" y="560" width="70" height="460" fill="#c9b48a" stroke="{INK}" stroke-width="5"/><rect x="{x-8}" y="546" width="86" height="24" fill="#a8946a" stroke="{INK}" stroke-width="4"/>')
    b.append("".join(f'<path d="M{x} 700 L{x} 1000" stroke="#3a3a40" stroke-width="7"/>' for x in range(150, 680, 36)))
    b.append(f'<path d="M130 700 L680 700 M130 850 L680 850" stroke="#3a3a40" stroke-width="8"/>')
    b.append(f'<rect x="250" y="640" width="310" height="44" rx="6" fill="#2e5a8a" stroke="{INK}" stroke-width="4"/><text x="405" y="672" {F8} font-size="26" fill="#fbf6e6">SHANTI APARTMENTS</text>')
    # MISSING poster on the left pillar
    b.append(f'<g transform="rotate(-4 95 640)"><rect x="40" y="590" width="112" height="140" fill="#fbf6e6" stroke="{INK}" stroke-width="3"/>'
             f'<text x="96" y="616" {F8} font-size="19" fill="#c0182c">MISSING</text>'
             f'<circle cx="96" cy="660" r="26" fill="#b07a44" stroke="{INK}" stroke-width="3"/><path d="M76 646 L78 616 L92 640 Z" fill="#7a4f2a"/><path d="M112 640 q14 6 10 26" stroke="#7a4f2a" stroke-width="8" fill="none"/>'
             f'<path d="M76 676 q20 10 40 0" stroke="#e8465a" stroke-width="5" fill="none"/><text x="96" y="716" {F8} font-size="16" fill="{INK}">BHULU</text></g>')
    # wet street + puddles
    b.append(f'<path d="M0 1000 L810 1000 L810 1440 L0 1440 Z" fill="#5a5a66"/>')
    b.append(f'<rect x="0" y="996" width="810" height="14" fill="#8a8a90"/>')
    for (x, y, w) in ((140, 1100, 120), (560, 1180, 160), (330, 1300, 200)):
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w//6}" fill="#8aa0c0" opacity=".55"/>')
    # gate step with the full bowl (centre, between the two characters)
    b.append(f'<rect x="300" y="960" width="210" height="40" fill="#b0a890" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<ellipse cx="405" cy="946" rx="54" ry="14" fill="#c8ccd4" stroke="{INK}" stroke-width="4"/><path d="M351 946 Q356 980 405 982 Q454 980 459 946" fill="#a8acb4" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M360 944 Q405 920 450 944 Z" fill="#e8d8b0" stroke="{INK}" stroke-width="3"/>')
    return B._wrap("".join(b), defs)


def cows():
    """Long ago: Vajashravasa's giving-away ceremony. The fire altar, the father handing over thin old cows, and his son
    Nachiketa watching with a question mark."""
    defs = '<linearGradient id="cw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0b060"/><stop offset="1" stop-color="#f8e2b0"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#cw)"/>']
    b.append(f'<path d="M0 640 L810 640 L810 1440 L0 1440 Z" fill="#c9a46a"/>')
    # thatched huts on the horizon
    for x in (120, 690):
        b.append(f'<rect x="{x-50}" y="540" width="100" height="100" fill="#b08a5a" stroke="{INK}" stroke-width="4"/><path d="M{x-70} 548 L{x} 470 L{x+70} 548 Z" fill="#8a6a3a" stroke="{INK}" stroke-width="4"/>')
    # fire altar centre
    b.append(f'<rect x="330" y="700" width="150" height="60" fill="#a8522e" stroke="{INK}" stroke-width="5"/>'
             '<path d="M405 590 C370 640 380 680 405 700 C430 680 440 640 405 590 Z" fill="#ff9f1c" stroke="#c84a10" stroke-width="4"/><path d="M405 640 C392 664 396 684 405 696 C414 684 418 664 405 640 Z" fill="#ffe08a"/>')
    # father (right), arm out, crowned like a rich man
    b.append(f'<g transform="translate(640 760)"><path d="M-70 200 Q-64 30 0 16 Q64 30 70 200 Z" fill="#a8223a" stroke="{INK}" stroke-width="5"/>'
             f'<circle cx="0" cy="-20" r="40" fill="#a8724c" stroke="{INK}" stroke-width="5"/><path d="M-30 -52 L-22 -84 L-8 -62 L0 -90 L8 -62 L22 -84 L30 -52 Z" fill="#ffd34d" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-30 -6 Q0 30 30 -6 Q20 40 0 44 Q-20 40 -30 -6 Z" fill="#e8e8e8" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M-50 70 L-170 40" stroke="#a8724c" stroke-width="18" stroke-linecap="round"/><path d="M-170 40 L-260 70" stroke="#7a4b2e" stroke-width="4"/></g>')
    # old thin cows (left), with a label
    b.append(_cow(200, 860, 0.85, thin=True)); b.append(_cow(150, 1060, 0.95, thin=True, flip=False))
    b.append(f'<rect x="40" y="1200" width="300" height="64" rx="10" fill="#fbf6e6" stroke="{INK}" stroke-width="4"/><text x="190" y="1243" {F8} font-size="28" fill="#a8322e">OLD COWS ONLY</text>')
    # Nachiketa watching, with a question mark
    b.append(_kid(470, 1020, 1.0, q=True))
    return B._wrap("".join(b), defs)


def yama():
    """Night at the house of Yama: a huge dark door with buffalo horns, three moons (three nights), little Nachiketa
    sitting on the step, waiting, an untouched leaf of food beside him."""
    defs = '<linearGradient id="ym" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c0a20"/><stop offset=".7" stop-color="#2a2050"/><stop offset="1" stop-color="#3a2a40"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#ym)"/>']
    r = random.Random(9)
    for _ in range(80): b.append(f'<circle cx="{r.uniform(0, W):.0f}" cy="{r.uniform(0, 600):.0f}" r="{r.uniform(1, 2.6):.1f}" fill="#fff6d8" opacity="{r.uniform(.3, .9):.2f}"/>')
    # three moons = three nights
    for i, x in enumerate((200, 405, 610)):
        b.append(f'<circle cx="{x}" cy="230" r="44" fill="#f4f0d0"/><circle cx="{x+22}" cy="218" r="40" fill="#0c0a20"/>'
                 f'<text x="{x}" y="320" {F8} font-size="24" fill="#cfc8f0">NIGHT {i+1}</text>')
    # palace wall + door
    b.append(f'<rect x="60" y="420" width="690" height="620" fill="#2a2438" stroke="#120e1c" stroke-width="6"/>')
    b.append("".join(f'<path d="M60 {y} L750 {y}" stroke="#1c1828" stroke-width="3"/>' for y in range(480, 1040, 60)))
    b.append('<path d="M250 1040 L250 640 Q405 520 560 640 L560 1040 Z" fill="#14101e" stroke="#6a5a8a" stroke-width="6"/>')
    b.append('<path d="M405 600 L405 1040" stroke="#3a3050" stroke-width="5"/><circle cx="380" cy="840" r="10" fill="#8a7aa8"/><circle cx="430" cy="840" r="10" fill="#8a7aa8"/>')
    # buffalo horns over the door
    b.append('<path d="M405 520 C340 520 300 480 290 430 C330 470 370 480 405 480 C440 480 480 470 520 430 C510 480 470 520 405 520 Z" fill="#8a7aa8" stroke="#2b1f24" stroke-width="5"/>'
             '<circle cx="405" cy="500" r="16" fill="#ffd34d" stroke="#2b1f24" stroke-width="4"/>')
    # step + Nachiketa + untouched food
    b.append('<rect x="180" y="1040" width="450" height="50" fill="#3a3448" stroke="#120e1c" stroke-width="5"/>')
    b.append('<path d="M0 1090 L810 1090 L810 1440 L0 1440 Z" fill="#241e30"/>')
    b.append(_kid(330, 930, 0.95, sit=True, cloth="#e8b84a"))
    b.append('<ellipse cx="470" cy="1032" rx="50" ry="12" fill="#3a8a3a" stroke="#2b1f24" stroke-width="3"/><circle cx="458" cy="1024" r="12" fill="#fbf6e6"/><circle cx="482" cy="1026" r="10" fill="#f2c14e"/>')
    return B._wrap("".join(b), defs)


def _elephant(x, y, s=1.0):
    g = ('<ellipse cx="0" cy="0" rx="90" ry="62" fill="#9aa0aa" stroke="#2b1f24" stroke-width="5"/>'
         '<path d="M-60 40 L-60 100 M-24 50 L-24 104 M24 50 L24 104 M60 40 L60 100" stroke="#2b1f24" stroke-width="14" stroke-linecap="round"/>'
         '<circle cx="90" cy="-30" r="50" fill="#9aa0aa" stroke="#2b1f24" stroke-width="5"/><path d="M120 -10 C150 30 140 80 120 96" stroke="#9aa0aa" stroke-width="22" fill="none" stroke-linecap="round"/>'
         '<path d="M120 -10 C150 30 140 80 120 96" stroke="#2b1f24" stroke-width="3" fill="none" opacity=".4"/>'
         '<ellipse cx="60" cy="-30" rx="30" ry="40" fill="#8a909a" stroke="#2b1f24" stroke-width="4"/><circle cx="104" cy="-40" r="5" fill="#2b1f24"/>'
         '<path d="M40 -86 L140 -86 L130 -60 L50 -60 Z" fill="#a8223a" stroke="#2b1f24" stroke-width="4"/><path d="M50 -60 L60 -40 L70 -60 L80 -40 L90 -60 L100 -40 L110 -60 L120 -40 L130 -60" stroke="#ffd34d" stroke-width="4" fill="none"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def _horse(x, y, s=1.0, col="#c88a4a", flip=False):
    f = -1 if flip else 1
    g = (f'<ellipse cx="0" cy="0" rx="80" ry="38" fill="{col}" stroke="#2b1f24" stroke-width="5"/>'
         '<path d="M-56 26 L-62 96 M-26 32 L-26 100 M30 32 L34 100 M60 26 L66 96" stroke="#2b1f24" stroke-width="9" stroke-linecap="round"/>'
         f'<path d="M56 -20 L96 -90 L130 -80 L140 -56 L104 -50 L80 0 Z" fill="{col}" stroke="#2b1f24" stroke-width="5" stroke-linejoin="round"/>'
         '<path d="M96 -90 L90 -110 L106 -94" fill="#2b1f24" stroke="#2b1f24" stroke-width="3"/><circle cx="116" cy="-74" r="4" fill="#2b1f24"/>'
         '<path d="M60 -30 C70 -60 84 -80 96 -90" stroke="#3a2418" stroke-width="10" fill="none"/>'
         '<path d="M-80 -4 C-110 0 -116 40 -104 64" stroke="#3a2418" stroke-width="10" fill="none" stroke-linecap="round"/>')
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'


def boons():
    """Yama on his throne (dark blue, crown, staff) offering the third-boon bribes: an elephant, a horse, a heap of
    gold, a palace; little Nachiketa stands firm with his question."""
    defs = ('<linearGradient id="bn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1440"/><stop offset=".6" stop-color="#4a3070"/><stop offset="1" stop-color="#6a4a5a"/></linearGradient>'
            '<radialGradient id="gl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe08a" stop-opacity=".8"/><stop offset="1" stop-color="#ffe08a" stop-opacity="0"/></radialGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#bn)"/>']
    # Yama on a throne, top centre
    b.append(f'<rect x="300" y="380" width="210" height="260" rx="16" fill="#5a2a3a" stroke="{INK}" stroke-width="5"/>')
    b.append(f'<g transform="translate(405 470)"><path d="M-80 180 Q-74 20 0 4 Q74 20 80 180 Z" fill="#2a3a6a" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M-60 70 Q0 40 60 90" stroke="#ffd34d" stroke-width="8" fill="none"/>'
             f'<circle cx="0" cy="-40" r="46" fill="#3a5a8a" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M-40 -76 L-30 -122 L-12 -92 L0 -132 L12 -92 L30 -122 L40 -76 Z" fill="#ffd34d" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="-15" cy="-44" r="5" fill="#fbf6e6"/><circle cx="15" cy="-44" r="5" fill="#fbf6e6"/><path d="M-14 -16 Q0 -8 14 -16" stroke="#fbf6e6" stroke-width="3" fill="none"/>'
             f'<path d="M-20 -6 Q0 30 20 -6 Q12 26 0 28 Q-12 26 -20 -6 Z" fill="#1b1214"/>'
             f'<path d="M90 -120 L90 180" stroke="#8a6a3a" stroke-width="10"/><circle cx="90" cy="-130" r="16" fill="#ffd34d" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M60 60 L90 40" stroke="#3a5a8a" stroke-width="16" stroke-linecap="round"/></g>')
    b.append(f'<text x="405" y="340" {F8} font-size="34" fill="#ffd34d">YAMA</text>')
    # the offers
    b.append(_elephant(150, 820, 0.8))
    b.append(_horse(640, 820, 0.85, flip=True))
    b.append('<ellipse cx="190" cy="1060" rx="150" ry="70" fill="url(#gl)"/>' + "".join(
        f'<ellipse cx="{150+dx}" cy="{1060+dy}" rx="26" ry="10" fill="#ffd34d" stroke="#8a6a1a" stroke-width="3"/>' for dx, dy in
        ((0, 0), (50, 0), (25, -14), (-25, -14), (75, -14), (0, -28), (50, -28), (25, -42), (-50, 0), (100, 0))))
    b.append(f'<g transform="translate(640 1010)"><rect x="-90" y="-60" width="180" height="110" fill="#e8d8b0" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M-110 -60 L0 -130 L110 -60 Z" fill="#a8522e" stroke="{INK}" stroke-width="5"/><rect x="-20" y="-10" width="40" height="60" fill="#7a4b2e"/>'
             f'<circle cx="0" cy="-150" r="10" fill="#ffd34d"/></g>')
    for (x, y, t) in ((150, 950, "ELEPHANTS"), (640, 930, "HORSES"), (190, 1150, "GOLD"), (640, 1110, "A KINGDOM")):
        b.append(f'<text x="{x}" y="{y}" {F8} font-size="26" fill="#fbf6e6">{t}</text>')
    b.append('<path d="M0 1200 L810 1200 L810 1440 L0 1440 Z" fill="#2a1e30"/>')
    # Nachiketa, standing firm, centre
    b.append(_kid(405, 960, 1.0, q=True))
    return B._wrap("".join(b), defs)


def ratha():
    """The Katha Upanishad chariot (KU 1.3.3-4): rider = SELF, chariot = BODY, driver = INTELLECT, reins = MIND,
    five horses = SENSES. Labels in the middle band, picture below them."""
    defs = '<linearGradient id="rt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6d08a"/><stop offset="1" stop-color="#e8a060"/></linearGradient>'
    b = []
    b.append('<path d="M0 1080 L810 1080 L810 1440 L0 1440 Z" fill="#c08a50"/><path d="M0 1080 L810 1080" stroke="#8a5a30" stroke-width="6"/>')
    # horses (left), five, overlapping
    for i, (x, y) in enumerate(((170, 820), (230, 860), (150, 900), (250, 940), (180, 975))):
        b.append(_horse(x, y, 0.62, col=("#c88a4a", "#fbf6e6", "#8a5a3a", "#e8c070", "#5a3a2a")[i], flip=True))
    # reins from horses to driver
    b.append('<path d="M150 790 C300 720 400 720 470 760 M170 830 C300 760 400 750 470 772" stroke="#a8223a" stroke-width="5" fill="none"/>')
    # chariot body (right)
    b.append(f'<path d="M430 760 L690 760 L670 940 L450 940 Z" fill="#a8522e" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M450 800 L670 800" stroke="#ffd34d" stroke-width="6"/>')
    b.append(f'<circle cx="560" cy="960" r="90" fill="none" stroke="{INK}" stroke-width="12"/><circle cx="560" cy="960" r="90" fill="none" stroke="#ffd34d" stroke-width="6"/>'
             + "".join(f'<path d="M560 960 L{560+86*math.cos(a*math.pi/4):.0f} {960+86*math.sin(a*math.pi/4):.0f}" stroke="{INK}" stroke-width="5"/>' for a in range(8))
             + '<circle cx="560" cy="960" r="14" fill="#ffd34d" stroke="#2b1f24" stroke-width="4"/>')
    # driver (front) and rider (back, taller, glowing)
    b.append('<circle cx="640" cy="640" r="70" fill="#ffe08a" opacity=".55"/>')
    b.append(_kid(480, 700, 0.62, cloth="#2e7d6b"))
    b.append(_kid(640, 640, 0.78, cloth="#f2c14e"))
    # labels with pointers
    labels = [(640, 500, "RIDER = SELF", (640, 560)), (430, 560, "DRIVER = INTELLECT", (480, 650)),
              (230, 640, "REINS = MIND", (300, 735)), (190, 1120, "HORSES = SENSES", (190, 1000)), (580, 1120, "CHARIOT = BODY", (560, 1050))]
    for (x, y, t, (px, py)) in labels:
        w = 16 * len(t) + 30
        b.append(f'<path d="M{x} {y + (14 if py > y else -30)} L{px} {py}" stroke="#2b1f24" stroke-width="3" stroke-dasharray="6 5"/>')
        b.append(f'<rect x="{x - w/2:.0f}" y="{y-30}" width="{w}" height="46" rx="10" fill="#fbf6e6" stroke="{INK}" stroke-width="4"/>'
                 f'<text x="{x}" y="{y+2}" {F8} font-size="26" fill="#2b1f24">{t}</text>')
    bg = f'<rect width="{W}" height="{H}" fill="url(#rt)"/><path d="M0 1190 L810 1190 L810 1440 L0 1440 Z" fill="#c08a50"/>'
    return B._wrap(bg + f'<g transform="translate(0 110)">{"".join(b)}</g>' + f'<text x="405" y="1360" {F8} font-size="38" fill="#5a2a1a">THE CHARIOT · KATHA 1.3</text>', defs)


def vet():
    """The animal hospital's back garden in Belgachia: hospital wall with a sign, trees, a bench in the sun."""
    defs = '<linearGradient id="vt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8ec8ea"/><stop offset="1" stop-color="#e8f4f0"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#vt)"/>']
    b.append(f'<rect x="60" y="300" width="690" height="640" fill="#f4efe4" stroke="{INK}" stroke-width="5"/>')
    b.append(f'<rect x="150" y="340" width="510" height="90" rx="10" fill="#2e7d6b" stroke="{INK}" stroke-width="5"/>'
             f'<text x="405" y="384" {F8} font-size="34" fill="#fbf6e6">ANIMAL HOSPITAL</text><text x="405" y="418" {F8} font-size="22" fill="#cfe8d0">BELGACHIA · KOLKATA</text>')
    b.append(f'<g transform="translate(405 520)"><rect x="-40" y="-14" width="80" height="28" fill="#e8465a"/><rect x="-14" y="-40" width="28" height="80" fill="#e8465a"/></g>')
    for k in range(4): b.append(f'<rect x="{110+k*160}" y="600" width="110" height="130" fill="#a8c8d8" stroke="{INK}" stroke-width="4"/><path d="M{165+k*160} 600 L{165+k*160} 730" stroke="{INK}" stroke-width="3"/>')
    # paw-print path
    b.append("".join(f'<g transform="translate({x} {y})" fill="#b0a080"><ellipse cx="0" cy="0" rx="10" ry="8"/><circle cx="-9" cy="-11" r="4"/><circle cx="0" cy="-14" r="4"/><circle cx="9" cy="-11" r="4"/></g>' for x, y in ((140, 1300), (200, 1240), (250, 1180), (320, 1130))))
    # trees
    for x in (40, 770):
        b.append(f'<rect x="{x-16}" y="700" width="32" height="300" fill="#7a4b2e"/><circle cx="{x}" cy="660" r="110" fill="#4a9a4a" stroke="{INK}" stroke-width="5"/>')
    b.append(f'<path d="M0 960 L810 960 L810 1440 L0 1440 Z" fill="#8cc06a"/>')
    # bench
    b.append(f'<rect x="230" y="900" width="350" height="26" fill="#a8723a" stroke="{INK}" stroke-width="4"/><rect x="230" y="850" width="350" height="22" fill="#a8723a" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M260 926 L260 990 M550 926 L550 990" stroke="{INK}" stroke-width="8"/>')
    return B._wrap("".join(b), defs)


def bhulu_bandaged(expr="neutral", talk=False, blink=False, prop=None):
    """Bhulu after the storm: a white bandage on his front paw. When happy, BOTH ears go up (first time in history)."""
    s = C.bhulu(expr, talk, blink, prop)
    add = ('<rect x="128" y="560" width="46" height="62" rx="12" fill="#fbf6e6" stroke="#2b1f24" stroke-width="4"/>'
           '<path d="M132 578 L170 578 M132 596 L170 596" stroke="#c8c0b0" stroke-width="3"/>')
    if expr in ("happy", "laugh", "grin", "smile"):
        add += '<path d="M280 190 C320 170 360 210 350 290 C330 270 310 240 290 230 Z" fill="#b07a44" stroke="none"/>'   # hide the floppy ear
        add += '<path d="M300 210 L290 110 L240 180 Z" fill="#7a4f2a" stroke="#2b1f24" stroke-width="4" stroke-linejoin="round"/>'
    return s.replace("</svg>", add + "</svg>")


SCENES = {"s5e09_gate": lambda: gate(True), "s5e09_gate_day": lambda: gate(False), "s5e09_cows": cows,
          "s5e09_yama": yama, "s5e09_boons": boons, "s5e09_ratha": ratha, "s5e09_vet": vet}
CHARS = {"s5e09_bhulu": bhulu_bandaged}

# Pronunciations, tested with Whisper small (en + hi) on baba/narr/baby, 2026-12-12 (Kokoro speakers only)
INDIC = {"Nachiketa": "/nˈɑːʧɪkeːtɑː/", "Katha Upanishad": "/kˈʌʈʰə ʊpˈʌnɪʂəd/", "Uttishthata": "/ʊtˈɪʂʈʰʌtʌ/",
         "Jagrata": "/ʤˈaːɡɾətaː/", "Belgachia": "/bˈelɡɑːʧiːə/"}
