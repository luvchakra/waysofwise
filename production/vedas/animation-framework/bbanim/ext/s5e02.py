"""S5E2 The Fish That Grew: Kali Puja fair ring-toss stall, the bathroom (fish in Ma's bathtub), Mr Dutta's old cement tank,
the park pond, and the Shatapatha Brahmana story (Manu washing, the fish in his hands; jar -> pit -> sea; the horned fish
towing the ship to the northern mountain). Props: fish in a fair bag, in a glass, in a red bucket, THE ACTION MANUAL.
No new voices."""
from .. import backgrounds as B
from .. import characters as C

INK = B.INK
W, H = B.W, B.H
F8 = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'


def _fish(x, y, k=1.0, body="#9aa4ae", stripe="#f28c28", flip=False, horn=False, glow=False):
    """A small cartoon fish centred at (x, y), facing right (or left when flip)."""
    s = -k if flip else k
    o = [f'<g transform="translate({x} {y}) scale({s} {k})">']
    if glow: o.append('<circle cx="0" cy="0" r="70" fill="#fff6c8" opacity=".35"/>')
    o.append(f'<path d="M-46 0 L-74 -24 L-70 0 L-74 24 Z" fill="{body}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
             f'<ellipse cx="0" cy="0" rx="50" ry="28" fill="{body}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-6 -27 Q2 0 -6 27" stroke="{stripe}" stroke-width="9" fill="none"/>'
             f'<path d="M-10 -26 Q6 -46 22 -26" fill="{body}" stroke="{INK}" stroke-width="3"/>'
             f'<circle cx="28" cy="-6" r="8" fill="#fff" stroke="{INK}" stroke-width="3"/><circle cx="30" cy="-6" r="4" fill="{INK}"/>'
             f'<path d="M40 10 Q46 12 50 8" stroke="{INK}" stroke-width="3" fill="none"/>')
    if horn: o.append(f'<path d="M36 -20 L70 -78 L50 -16 Z" fill="#f2d27a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def _sage(x, y, k=1.0, robe="#f0e8d0", skin="#8d5a3b", hands_cupped=False):
    """Manu: a standing sage with a white beard, anchored at (x, y = feet)."""
    o = [f'<g transform="translate({x} {y}) scale({k})">',
         f'<path d="M-60 0 L-50 -240 Q0 -270 50 -240 L60 0 Z" fill="{robe}" stroke="{INK}" stroke-width="4"/>',
         f'<path d="M-50 -230 L40 -110" stroke="#d8b060" stroke-width="10"/>',
         f'<circle cx="0" cy="-296" r="46" fill="{skin}" stroke="{INK}" stroke-width="4"/>',
         f'<path d="M-34 -282 Q0 -186 34 -282 Z" fill="#f4f4f4" stroke="{INK}" stroke-width="3"/>',
         f'<circle cx="0" cy="-346" r="20" fill="{INK}"/>',
         f'<path d="M-24 -300 l12 0 M12 -300 l12 0" stroke="{INK}" stroke-width="4"/>']
    if hands_cupped:
        o.append(f'<path d="M-44 -150 Q0 -110 44 -150 Q30 -120 0 -116 Q-30 -120 -44 -150 Z" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def _lights(y0, n=14, seed=0):
    cols = ("#ffd34d", "#ff6a6a", "#7ad0ff", "#a0f08a", "#ff9ad8")
    o = [f'<path d="M-10 {y0} Q{W/2} {y0+70} {W+10} {y0}" stroke="#3a3040" stroke-width="3" fill="none"/>']
    for i in range(n):
        t = (i + 0.5) / n; x = -10 + t * (W + 20); y = y0 + 4 * 70 * t * (1 - t) * 0.5 * 2
        o.append(f'<circle cx="{x:.0f}" cy="{y + 10:.0f}" r="9" fill="{cols[(i + seed) % 5]}"/>')
    return "".join(o)


def fair():
    """Kali Puja fair in the park at night: fairy lights, a ring-toss stall with rows of bottles and prize bags of fish."""
    defs = '<linearGradient id="s5f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d0b26"/><stop offset="1" stop-color="#3a2457"/></linearGradient>'
    o = [f'<rect width="{W}" height="{H}" fill="url(#s5f)"/>', B._skyline(True, 41, 760, "#1a1530")]
    o.append(_lights(250, 16)); o.append(_lights(420, 14, 2))
    # ferris wheel far back
    o.append('<circle cx="660" cy="560" r="150" fill="none" stroke="#6a5a8a" stroke-width="6"/>'
             + "".join(f'<path d="M660 560 L{660+150*__import__("math").cos(a*0.5236):.0f} {560+150*__import__("math").sin(a*0.5236):.0f}" stroke="#6a5a8a" stroke-width="3"/>' for a in range(12)))
    # stall
    o.append(f'<rect x="60" y="560" width="690" height="70" fill="#c0182c" stroke="{INK}" stroke-width="5"/>'
             + "".join(f'<path d="M{60+i*69} 630 q34 40 69 0" fill="{"#fff6d8" if i % 2 else "#c0182c"}" stroke="{INK}" stroke-width="4"/>' for i in range(10))
             + f'<text x="405" y="610" {F8} font-size="40" fill="#fff6d8">RING TOSS · 3 RINGS ₹10</text>')
    o.append(f'<rect x="80" y="670" width="650" height="330" fill="#5a3a22" stroke="{INK}" stroke-width="5"/>')
    for r, y in enumerate((760, 860, 960)):
        o.append(f'<rect x="90" y="{y}" width="630" height="14" fill="#8a5a32" stroke="{INK}" stroke-width="3"/>')
        for i in range(9):
            x = 130 + i * 68 + (r % 2) * 20
            o.append(f'<path d="M{x-12} {y} L{x-12} {y-46} Q{x-12} {y-58} {x-4} {y-62} L{x-4} {y-80} L{x+4} {y-80} L{x+4} {y-62} Q{x+12} {y-58} {x+12} {y-46} L{x+12} {y} Z" fill="{("#4a9a6a", "#6ab0d0", "#c9a46a")[(i + r) % 3]}" stroke="{INK}" stroke-width="3" opacity=".9"/>')
    # prize bags hanging
    for i, x in enumerate((150, 300, 510, 660)):
        o.append(f'<path d="M{x} 700 L{x} 720" stroke="#ddd" stroke-width="3"/><path d="M{x-26} 724 Q{x} 716 {x+26} 724 L{x+30} 780 Q{x} 800 {x-30} 780 Z" fill="#cfe8ff" opacity=".75" stroke="#fff" stroke-width="3"/>'
                 + _fish(x, 760, 0.22, "#ffb347" if i % 2 else "#9aa4ae"))
    o.append(f'<rect y="1000" width="{W}" height="440" fill="#3a5a3a"/><path d="M0 1000 L{W} 1000" stroke="{INK}" stroke-width="5"/>')
    return B._wrap("".join(o), defs)


def bath():
    """Ma's bathroom: blue tiles, a white bathtub, and a fish looking up out of the water."""
    o = [f'<rect width="{W}" height="{H}" fill="#cfe6ee"/>']
    for y in range(0, 1000, 70):
        for x in range(0, W, 70):
            o.append(f'<rect x="{x}" y="{y}" width="70" height="70" fill="none" stroke="#a8ccd8" stroke-width="3"/>')
    o.append('<rect x="560" y="200" width="160" height="200" rx="14" fill="#e8f4f8" stroke="#2b1f24" stroke-width="5"/><rect x="574" y="214" width="132" height="172" rx="8" fill="#b8d8e8"/>')
    o.append('<path d="M120 300 L120 420 M100 300 L140 300" stroke="#9aa4ae" stroke-width="10" stroke-linecap="round"/><circle cx="120" cy="440" r="28" fill="#c9d0d8" stroke="#2b1f24" stroke-width="4"/>')
    o.append(f'<rect y="1000" width="{W}" height="440" fill="#e8e0d0"/>')
    o.append(f'<path d="M60 760 L750 760 L720 1000 Q405 1060 90 1000 Z" fill="#ffffff" stroke="{INK}" stroke-width="6"/>')
    o.append('<ellipse cx="405" cy="772" rx="330" ry="34" fill="#9ad0e8" stroke="#2b1f24" stroke-width="4"/>')
    o.append(_fish(420, 760, 0.9, "#9aa4ae", glow=False))
    o.append('<ellipse cx="420" cy="796" rx="80" ry="10" fill="#9ad0e8" opacity=".9"/>')
    o.append('<path d="M640 740 q20 -40 50 -30" stroke="#9aa4ae" stroke-width="12" fill="none" stroke-linecap="round"/>')
    o.append('<circle cx="300" cy="720" r="10" fill="none" stroke="#fff" stroke-width="3"/><circle cx="330" cy="690" r="7" fill="none" stroke="#fff" stroke-width="3"/>')
    return B._wrap("".join(o))


def tank(clean=False):
    """Behind the building: Mr Dutta's old square cement tank with water lilies, his marigolds and chillies."""
    o = [f'<rect width="{W}" height="{H}" fill="#cfe6f4"/>',
         '<rect x="0" y="120" width="810" height="700" fill="#d8c8a8" stroke="#2b1f24" stroke-width="5"/>']
    for y in range(200, 800, 160):
        for x in (60, 260, 460, 660):
            o.append(f'<rect x="{x}" y="{y}" width="90" height="110" fill="#8ab0c8" stroke="#2b1f24" stroke-width="4"/><path d="M{x+45} {y} L{x+45} {y+110}" stroke="#2b1f24" stroke-width="3"/>')
    o.append('<path d="M700 120 L700 820" stroke="#7a7a80" stroke-width="12"/>')
    o.append(f'<rect y="820" width="{W}" height="620" fill="#8aa86a"/>')
    # the tank
    o.append(f'<rect x="170" y="860" width="470" height="200" fill="#a8a8a0" stroke="{INK}" stroke-width="6"/><rect x="190" y="860" width="430" height="40" fill="#4a7a6a" stroke="{INK}" stroke-width="4"/>')
    o.append('<path d="M180 940 l30 -10 M420 1000 l40 6 M560 920 l20 20" stroke="#7a7a72" stroke-width="3"/>')
    for x, c in ((250, "#f0a0c0"), (380, "#ffffff"), (540, "#f0a0c0")):
        o.append(f'<ellipse cx="{x}" cy="876" rx="40" ry="12" fill="#3a8a4a" stroke="{INK}" stroke-width="3"/><path d="M{x-12} 870 l12 -26 l12 26 Z M{x-22} 872 l6 -20 l14 18 Z M{x+22} 872 l-6 -20 l-14 18 Z" fill="{c}" stroke="{INK}" stroke-width="2"/>')
    if not clean:
        for i in range(10): o.append(f'<path d="M{220+i*42} {820-(i*29)%80} l6 -6 l6 6" stroke="#2b2b30" stroke-width="2" fill="none"/>')
    # marigolds + chillies in pots
    for x in (60, 740):
        o.append(f'<path d="M{x-40} 1000 L{x+40} 1000 L{x+30} 1090 L{x-30} 1090 Z" fill="#c0603a" stroke="{INK}" stroke-width="4"/>'
                 + "".join(f'<circle cx="{x-24+j*24}" cy="{970-(j%2)*20}" r="16" fill="#f2a01a" stroke="{INK}" stroke-width="3"/>' for j in range(3)))
    return B._wrap("".join(o))


def pond():
    """The big pond in the park on a winter morning: green water, a ghat step, trees."""
    o = [f'<rect width="{W}" height="{H}" fill="#e6f0f4"/>',
         '<ellipse cx="140" cy="520" rx="200" ry="140" fill="#4f8a44"/><ellipse cx="650" cy="500" rx="220" ry="150" fill="#3f7a3a"/>',
         '<path d="M130 560 L120 860 L160 860 L150 560 Z M650 560 L640 860 L680 860 L670 560 Z" fill="#6a4a2a"/>',
         B._skyline(True, 51, 700, "#c9b8a8").replace("#ffd77a", "#fff0c8").replace("#2a2540", "#a8988a")]
    o.append(f'<rect y="840" width="{W}" height="600" fill="#9ac06a"/>')
    o.append(f'<ellipse cx="405" cy="960" rx="420" ry="110" fill="#3a8a6a" stroke="{INK}" stroke-width="5"/>')
    for i in range(6): o.append(f'<path d="M{120+i*100} {930+(i%3)*24} q20 -8 40 0" stroke="#8ad0b0" stroke-width="4" fill="none"/>')
    o.append(_fish(560, 950, 0.5, "#e8902a", flip=True))
    o.append('<path d="M500 952 q-20 -14 -40 -6" stroke="#bfe8d8" stroke-width="4" fill="none"/>')
    o.append(f'<rect x="0" y="1060" width="{W}" height="40" fill="#c9b8a0" stroke="{INK}" stroke-width="4"/>')
    return B._wrap("".join(o))


def manu():
    """Long ago, at dawn by a river: Manu washing his hands; a tiny glowing fish has come into his cupped hands."""
    defs = '<linearGradient id="s5m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6b46a"/><stop offset="1" stop-color="#f6e2b8"/></linearGradient>'
    o = [f'<rect width="{W}" height="{H}" fill="url(#s5m)"/>', '<circle cx="620" cy="560" r="80" fill="#fff0b0"/>',
         '<path d="M0 700 L180 560 L320 680 L470 540 L640 690 L810 600 L810 760 L0 760 Z" fill="#a87a6a" opacity=".6"/>',
         f'<rect y="740" width="{W}" height="300" fill="#6aa0c8"/>']
    for y in range(770, 1040, 40): o.append(f'<path d="M0 {y} Q200 {y-12} 405 {y} T810 {y}" stroke="#a8d0e8" stroke-width="4" fill="none"/>')
    o.append(f'<rect y="1040" width="{W}" height="400" fill="#c9a86a"/>')
    o.append(f'<path d="M560 1180 Q600 1100 640 1180 Z" fill="#b8642a" stroke="{INK}" stroke-width="4"/><ellipse cx="600" cy="1110" rx="22" ry="8" fill="#8a4a1a"/>')
    o.append(_sage(330, 1260, 1.05, hands_cupped=True))
    o.append(_fish(330, 1100, 0.28, "#b8c4ce", glow=True))
    return B._wrap("".join(o), defs)


def jars():
    """Jar, then pit, then sea: three panels with the same fish, growing."""
    o = [f'<rect width="{W}" height="{H}" fill="#f4ecd8"/>']
    # jar
    o.append(f'<path d="M120 640 Q100 560 150 540 L250 540 Q300 560 280 640 L280 840 Q200 870 120 840 Z" fill="#cfe8f4" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M130 620 L270 620" stroke="#7ab8d8" stroke-width="4"/>' + _fish(200, 730, 0.4, "#b8c4ce")
             + f'<text x="200" y="920" {F8} font-size="40" fill="#6a3a10">JAR</text>')
    o.append(f'<path d="M330 720 l60 0 m-18 -14 l18 14 l-18 14" stroke="{INK}" stroke-width="6" fill="none"/>')
    # pit
    o.append(f'<path d="M440 700 L760 700 L740 860 L460 860 Z" fill="#7aa0b8" stroke="{INK}" stroke-width="5"/><path d="M420 700 L780 700" stroke="#8a6a3a" stroke-width="14"/>'
             + _fish(600, 780, 0.9, "#b8c4ce") + f'<text x="600" y="920" {F8} font-size="40" fill="#6a3a10">PIT</text>')
    o.append(f'<path d="M600 960 l0 60 m-14 -18 l14 18 l14 -18" stroke="{INK}" stroke-width="6" fill="none"/>')
    # sea
    o.append(f'<rect x="60" y="1060" width="690" height="250" rx="16" fill="#3a7ab0" stroke="{INK}" stroke-width="5"/>')
    for y in range(1090, 1300, 40): o.append(f'<path d="M70 {y} Q240 {y-12} 405 {y} T740 {y}" stroke="#8ac0e8" stroke-width="4" fill="none"/>')
    o.append(_fish(405, 1190, 2.1, "#b8c4ce", horn=True) + f'<text x="405" y="1370" {F8} font-size="40" fill="#6a3a10">SEA</text>')
    return B._wrap("".join(o))


def ship(land=False):
    """The flood: a huge horned fish tows Manu's ship by a rope to the northern mountain. land=True: the ship tied to a tree
    on the mountain, the water going down."""
    defs = '<linearGradient id="s5s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4a6a"/><stop offset="1" stop-color="#8aa0b8"/></linearGradient>'
    o = [f'<rect width="{W}" height="{H}" fill="url(#s5s)"/>']
    if not land:
        for i in range(30): o.append(f'<path d="M{(i*53)%W} {(i*97)%700} l-14 40" stroke="#c8d8e8" stroke-width="3" opacity=".6"/>')
    o.append('<path d="M420 800 L600 380 L700 520 L810 470 L810 800 Z" fill="#5a6a7a" stroke="#2b2b3a" stroke-width="5"/><path d="M570 450 L600 380 L630 444 Z" fill="#fff"/>')
    o.append(f'<text x="470" y="330" {F8} font-size="24" fill="#f4ecd8">THE NORTHERN MOUNTAIN</text>')
    wl = 1000 if land else 800
    if land:
        o.append('<path d="M620 560 L640 470 M640 500 L670 470 M640 520 L610 490" stroke="#4a3a2a" stroke-width="10" stroke-linecap="round"/><ellipse cx="640" cy="460" rx="50" ry="34" fill="#4f8a44"/>')
        o.append(f'<path d="M560 620 L640 520" stroke="#c9a46a" stroke-width="6"/>')
        o.append(f'<path d="M420 640 L620 640 L590 700 L450 700 Z" fill="#8a5a2a" stroke="{INK}" stroke-width="5" transform="rotate(-12 520 670)"/>')
        o.append(f'<path d="M420 800 L810 800 L810 {wl} L300 {wl} Z" fill="#6a7a5a"/>')
        for y in (820, 860, 900, 940): o.append(f'<path d="M300 {y} L810 {y}" stroke="#8a9a7a" stroke-width="3" stroke-dasharray="20 14"/>')
    o.append(f'<rect y="{wl}" width="{W}" height="{H-wl}" fill="#2e5a8a"/>')
    for y in range(wl + 30, H, 50): o.append(f'<path d="M0 {y} Q200 {y-18} 405 {y} T810 {y}" stroke="#7aa8d8" stroke-width="5" fill="none"/>')
    if not land:
        o.append(_fish(260, 1000, 3.0, "#b8c4ce", horn=True))
        o.append(f'<path d="M478 838 Q520 880 560 930" stroke="#c9a46a" stroke-width="7" fill="none"/>')
        o.append(f'<path d="M500 930 L740 930 L700 1010 L540 1010 Z" fill="#8a5a2a" stroke="{INK}" stroke-width="5"/><path d="M620 930 L620 800" stroke="{INK}" stroke-width="6"/><path d="M624 806 L700 880 L624 900 Z" fill="#f4ecd8" stroke="{INK}" stroke-width="4"/>')
        o.append(_sage(600, 940, 0.32))
    return B._wrap("".join(o), defs)


SCENES = {"s5e02_fair": fair, "s5e02_bath": bath, "s5e02_tank": tank, "s5e02_tank_clean": lambda: tank(True),
          "s5e02_pond": pond, "s5e02_manu": manu, "s5e02_jars": jars, "s5e02_ship": ship,
          "s5e02_mountain": lambda: ship(True)}


def props(P, skin):
    o = []
    h = lambda x, y: C._hand(x, y, skin)
    if "s5e02_bag" in P:      # clear fair bag of water, tied with a rubber band, one tiny fish
        o.append(f'<path d="M282 390 L318 390 L314 410 L286 410 Z" fill="#e8465a" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M286 410 Q230 440 236 510 Q250 560 300 560 Q350 560 364 510 Q370 440 314 410 Z" fill="#d8eeff" opacity=".95" stroke="{INK}" stroke-width="4"/>'
                 + _fish(300, 500, 0.3, "#9aa4ae") + h(300, 400))
    if "s5e02_glass" in P:    # drinking glass with the fish
        o.append(f'<path d="M250 440 L350 440 L340 580 L260 580 Z" fill="#dff0fa" opacity=".97" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M254 470 L346 470" stroke="#8ac0e0" stroke-width="3"/>' + _fish(300, 525, 0.42, "#9aa4ae") + h(250, 560) + h(350, 560))
    if "s5e02_bucket" in P:   # red plastic bucket, fish peeking up
        o.append(f'<path d="M150 470 L330 470 L310 610 L170 610 Z" fill="#d8323a" stroke="{INK}" stroke-width="{C.SW}"/>'
                 f'<ellipse cx="240" cy="470" rx="90" ry="18" fill="#9ad0e8" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M150 470 Q240 380 330 470" stroke="{INK}" stroke-width="5" fill="none"/>'
                 + _fish(240, 468, 0.55, "#9aa4ae") + f'<ellipse cx="240" cy="482" rx="60" ry="9" fill="#9ad0e8"/>' + h(150, 540) + h(330, 540))
    if "s5e02_manual" in P:   # THE ACTION MANUAL, open to Rule 2
        o.append(f'<g transform="rotate(-6 220 530)"><rect x="118" y="460" width="204" height="150" rx="8" fill="#8a5a32" stroke="{INK}" stroke-width="6"/>'
                 f'<rect x="130" y="468" width="180" height="134" rx="4" fill="#f4ecd8" stroke="{INK}" stroke-width="3"/><path d="M220 468 L220 602" stroke="{INK}" stroke-width="3"/>'
                 f'<text x="175" y="500" {F8} font-size="16" fill="#2e5a8a">RULE 1</text><text x="265" y="500" {F8} font-size="16" fill="#2e5a8a">RULE 2</text>'
                 + "".join(f'<path d="M140 {520+i*18} L210 {520+i*18} M230 {520+i*18} L300 {520+i*18}" stroke="#a8c8e8" stroke-width="3"/>' for i in range(4))
                 + _fish(265, 586, 0.14, "#9aa4ae") + '</g>' + h(118, 566) + h(326, 556))
    return "".join(o)


INDIC = {"Manu": "/mˈʌnuː/", "Matsya": "/mˈəʦjə/", "Kali": "काली", "Manava": "/mˈaːnəvə/", "Manushya": "/mənˈʊʃjə/"}
