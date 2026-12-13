"""S6E5 What Is Time? New Market clock tower, Time's horse (AV 19.53.1), Baby's time budget; props: screen-time phone,
plum-cake bag, paper flag, lion coin."""
import random
from .. import backgrounds as B
W, H, INK = B.W, B.H, B.INK
F8 = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'


def _rain(seed, n=110, col="#cfe0f0", op=".45"):
    r = random.Random(seed)
    return "".join(f'<path d="M{x} {y} l-8 34" stroke="{col}" stroke-width="3" opacity="{op}" stroke-linecap="round"/>'
                   for x, y in ((r.randint(0, W), r.randint(0, H)) for _ in range(n)))


def market():
    """New Market (Hogg Market), Kolkata, on a drizzly July afternoon: red-brick front, arches, the clock tower at 4:00, pigeons."""
    defs = '<linearGradient id="mk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a9ab0"/><stop offset="1" stop-color="#d8d4cc"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#mk)"/>']
    # side wings
    b.append(f'<rect x="-10" y="700" width="830" height="420" fill="#b5523a" stroke="{INK}" stroke-width="6"/>')
    for x in range(-10, 820, 90):
        b.append(f'<path d="M{x} 700 L{x+45} 650 L{x+90} 700 Z" fill="#9a3f2c" stroke="{INK}" stroke-width="4"/>')
    for x in range(20, 800, 90):
        b.append(f'<path d="M{x} 1000 L{x} 820 Q{x+30} 770 {x+60} 820 L{x+60} 1000 Z" fill="#3a2a2a" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M{x-4} 760 L{x+64} 760" stroke="#f0e0c0" stroke-width="5"/>')
    # clock tower
    b.append(f'<rect x="320" y="420" width="170" height="320" fill="#c0603f" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M300 420 L405 300 L510 420 Z" fill="#7a3a2a" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M405 300 L405 262" stroke="{INK}" stroke-width="6"/><circle cx="405" cy="256" r="8" fill="#f2c14e" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="312" y="410" width="186" height="16" fill="#f0e0c0" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<circle cx="405" cy="530" r="66" fill="#fbf6e6" stroke="{INK}" stroke-width="7"/>'
             + "".join(f'<path d="M{405+54*__import__("math").sin(i*0.5236):.1f} {530-54*__import__("math").cos(i*0.5236):.1f} '
                       f'L{405+62*__import__("math").sin(i*0.5236):.1f} {530-62*__import__("math").cos(i*0.5236):.1f}" stroke="{INK}" stroke-width="4"/>' for i in range(12))
             + f'<path d="M405 530 L405 482" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
             f'<path d="M405 530 L436 548" stroke="{INK}" stroke-width="8" stroke-linecap="round"/><circle cx="405" cy="530" r="6" fill="{INK}"/>')
    b.append(f'<rect x="355" y="620" width="100" height="90" fill="#3a2a2a" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<rect x="240" y="720" width="330" height="56" rx="6" fill="#2e5a3a" stroke="{INK}" stroke-width="4"/>'
             f'<text x="405" y="760" {F8} font-size="34" fill="#fff6d8">NEW MARKET</text>')
    # pigeons
    for x, y, s in ((210, 640, 1), (600, 610, .9), (650, 660, .8), (150, 600, .8), (470, 380, .7)):
        b.append(f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="22" ry="12" fill="#8a8a9a" stroke="{INK}" stroke-width="3"/>'
                 f'<circle cx="18" cy="-8" r="8" fill="#8a8a9a" stroke="{INK}" stroke-width="3"/><path d="M-6 -4 L-30 -26 L-14 -4" fill="#6a6a7a" stroke="{INK}" stroke-width="3"/></g>')
    # wet street + umbrellas
    b.append(f'<rect y="1110" width="{W}" height="330" fill="#5a5a66"/>')
    for x, c in ((90, "#e8465a"), (300, "#2e5a8a"), (560, "#f2c14e"), (740, "#2e7d6b")):
        b.append(f'<path d="M{x-50} 1090 Q{x} 1030 {x+50} 1090 Z" fill="{c}" stroke="{INK}" stroke-width="4"/><path d="M{x} 1090 L{x} 1140" stroke="{INK}" stroke-width="4"/>')
    b.append(_rain(1874, 90))
    return B._wrap("".join(b), defs)


def kala():
    """Atharva Veda 19.53.1: Time drives on like a horse with seven reins, thousand-eyed, never ageing; its wheels are all the worlds."""
    import math
    defs = ('<radialGradient id="kl" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="#3a2a7a"/><stop offset="1" stop-color="#0a0820"/></radialGradient>'
            '<radialGradient id="kg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe7a0" stop-opacity=".6"/><stop offset="1" stop-color="#ffe7a0" stop-opacity="0"/></radialGradient>')
    r = random.Random(1953)
    b = [f'<rect width="{W}" height="{H}" fill="url(#kl)"/>']
    for _ in range(120): b.append(f'<circle cx="{r.randint(0, W)}" cy="{r.randint(0, H)}" r="{r.choice((1.5, 2, 2.5))}" fill="#fff" opacity="{r.uniform(.3, .9):.2f}"/>')
    # thousand eyes in the sky
    for _ in range(46):
        x, y, s = r.randint(30, 780), r.randint(380, 1180), r.uniform(.6, 1.2)
        b.append(f'<g transform="translate({x},{y}) scale({s:.2f})" opacity=".55"><path d="M-14 0 Q0 -10 14 0 Q0 10 -14 0 Z" fill="#fff6d8"/><circle r="4" fill="#3a2a7a"/></g>')
    b.append('<ellipse cx="405" cy="760" rx="380" ry="260" fill="url(#kg)"/>')
    # chariot with world-wheels (left), horse (right)
    b.append(f'<path d="M110 700 L300 700 L320 790 L90 790 Z" fill="#c9965a" stroke="{INK}" stroke-width="5"/>')
    for cx, col, land in ((150, "#3a8fd0", "#6fae4a"), (270, "#e08a3a", "#a8322e")):
        b.append(f'<circle cx="{cx}" cy="820" r="62" fill="{col}" stroke="#ffe7a0" stroke-width="6"/>'
                 f'<path d="M{cx-40} 800 q20 -24 40 -6 q16 14 30 -2 l0 30 q-30 20 -70 0 Z" fill="{land}" opacity=".9"/>'
                 + "".join(f'<path d="M{cx} 820 L{cx+60*math.cos(a):.0f} {820+60*math.sin(a):.0f}" stroke="#ffe7a0" stroke-width="2" opacity=".5"/>' for a in [i*math.pi/4 for i in range(8)]))
    # horse
    hx, hy = 560, 720
    b.append(f'<g transform="translate({hx},{hy})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
             '<path d="M-70 60 L-90 170 M-40 70 L-30 175 M70 60 L95 165 M100 50 L130 150" stroke-width="16" stroke-linecap="round" stroke="#f2d27a"/>'
             '<ellipse cx="20" cy="30" rx="120" ry="62" fill="#f8e0a0"/>'
             '<path d="M100 0 L150 -110 L190 -100 L150 20 Z" fill="#f8e0a0"/>'
             '<path d="M150 -110 L230 -80 L222 -50 L170 -60 Z" fill="#f8e0a0"/>'
             '<path d="M150 -116 L140 -150 L166 -118" fill="#f8e0a0"/>'
             '<path d="M96 -10 Q120 -90 146 -120 Q126 -60 112 6 Z" fill="#ff8a3a"/>'
             '<path d="M-100 10 Q-170 0 -180 90 Q-140 40 -96 40 Z" fill="#ff8a3a"/>'
             '<circle cx="190" cy="-88" r="6" fill="#2b1f24" stroke="none"/></g>')
    # seven reins, rainbow
    for i, col in enumerate(["#e8465a", "#f29a4a", "#f2c14e", "#7ac47a", "#4aa3df", "#6a5ad8", "#b05ad8"]):
        b.append(f'<path d="M300 {705+i*6} Q520 {600+i*10} {hx+200} {hy-70+i*3}" stroke="{col}" stroke-width="4" fill="none"/>')
    b.append(f'<text x="405" y="1050" {F8} font-size="46" fill="#ffe7a0">KALA · TIME</text>'
             f'<text x="405" y="1096" {F8} font-size="24" fill="#fff6d8">seven reins · a thousand eyes · never old</text>')
    return B._wrap("".join(b), defs)


def budget():
    """Baby's TIME BUDGET poster on the fridge: 1,440 minutes as coloured bars."""
    b = [f'<rect width="{W}" height="{H}" fill="#f3e6c8"/>', f'<rect y="1080" width="{W}" height="360" fill="#c9a77a"/>']
    b.append(f'<rect x="90" y="300" width="630" height="900" rx="30" fill="#e8eef2" stroke="{INK}" stroke-width="6"/><path d="M90 640 L720 640" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<rect x="130" y="420" width="550" height="600" fill="#fffaf0" stroke="{INK}" stroke-width="5" transform="rotate(-2 405 720)"/>')
    g = [f'<text x="405" y="480" {F8} font-size="38" fill="#a8322e">BABY\'S TIME BUDGET</text>',
         f'<text x="405" y="516" {F8} font-size="24" fill="#555">1,440 minutes a day</text>']
    rows = [("Sleep", 600, "#6a5ad8"), ("School", 420, "#2e5a8a"), ("Family talk", 120, "#e8465a"), ("Eating", 90, "#f29a4a"),
            ("Homework", 60, "#7a4b2e"), ("Phone", 60, "#2b1f24"), ("Clouds", 60, "#4aa3df"), ("Plants", 30, "#4f8a3a")]
    for i, (n, m, c) in enumerate(rows):
        y = 556 + i * 54
        g.append(f'<text x="160" y="{y+28}" font-family="Kalam" font-weight="700" font-size="24" fill="#2b1f24">{n}</text>'
                 f'<rect x="320" y="{y+6}" width="{max(16, m*0.5):.0f}" height="28" rx="6" fill="{c}" stroke="{INK}" stroke-width="3"/>'
                 f'<text x="{330+max(16, m*0.5):.0f}" y="{y+29}" font-family="Baloo 2" font-weight="800" font-size="20" fill="#2b1f24">{m}</text>')
    g.append(f'<text x="560" y="{556+5*54+29}" font-family="Kalam" font-weight="700" font-size="20" fill="#a8322e">NOT 65!</text>')
    b.append(f'<g transform="rotate(-2 405 720)">{"".join(g)}</g>')
    b.append('<circle cx="405" cy="410" r="14" fill="#e8465a" stroke="#2b1f24" stroke-width="3"/>')
    return B._wrap("".join(b))


SCENES = {"s6e05_market": market, "s6e05_kala": kala, "s6e05_budget": budget}


def props(P, skin):
    o = []
    hand = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="26" ry="22" fill="{skin}" stroke="{INK}" stroke-width="4"/>'
    if "s6e05_timer" in P:   # phone showing the screen-time warning
        o.append(f'<g transform="rotate(-6 220 525)"><rect x="136" y="456" width="168" height="136" rx="18" fill="#1f2229" stroke="{INK}" stroke-width="5"/>'
                 '<rect x="148" y="470" width="144" height="108" rx="6" fill="#fff4e0"/><circle cx="174" cy="500" r="16" fill="none" stroke="#e8465a" stroke-width="5"/>'
                 '<path d="M174 500 L174 490 M174 500 L182 504" stroke="#e8465a" stroke-width="4"/>'
                 '<text x="240" y="496" font-family="Baloo 2" font-weight="800" font-size="13" fill="#333" text-anchor="middle">SCREEN TIME</text>'
                 '<text x="240" y="512" font-family="Baloo 2" font-weight="800" font-size="12" fill="#e8465a" text-anchor="middle">almost up</text>'
                 '<text x="220" y="566" font-family="Baloo 2" font-weight="800" font-size="34" fill="#e8465a" text-anchor="middle">5:00</text></g>'
                 + hand(134, 560) + hand(306, 548))
    if "s6e05_cake" in P:   # brown paper bag with a horse doodle
        o.append(f'<path d="M150 470 L290 470 L300 590 L140 590 Z" fill="#c9965a" stroke="{INK}" stroke-width="4"/><path d="M150 470 L160 450 L280 450 L290 470" fill="#b07a4a" stroke="{INK}" stroke-width="4"/>'
                 f'<ellipse cx="230" cy="530" rx="34" ry="16" fill="none" stroke="{INK}" stroke-width="3"/><path d="M256 524 L272 500 L282 506 M206 540 L200 560 M250 540 L256 560" stroke="{INK}" stroke-width="3" fill="none"/>'
                 f'<circle cx="182" cy="568" r="12" fill="none" stroke="#2e5a8a" stroke-width="3"/><circle cx="214" cy="568" r="12" fill="none" stroke="#2e5a8a" stroke-width="3"/>'
                 + hand(140, 560) + hand(300, 556))
    if "s6e05_flag" in P:   # small paper tricolour on a stick
        o.append(f'<path d="M320 600 L320 420" stroke="#7a4b2e" stroke-width="6"/><rect x="322" y="424" width="90" height="20" fill="#ff9933" stroke="{INK}" stroke-width="2"/>'
                 f'<rect x="322" y="444" width="90" height="20" fill="#fff" stroke="{INK}" stroke-width="2"/><rect x="322" y="464" width="90" height="20" fill="#138808" stroke="{INK}" stroke-width="2"/>'
                 f'<circle cx="367" cy="454" r="7" fill="none" stroke="#000080" stroke-width="2"/>' + hand(320, 580))
    if "s6e05_coin" in P:   # coin with the lion capital and सत्यमेव जयते
        o.append(f'<circle cx="300" cy="500" r="62" fill="#d8c27a" stroke="{INK}" stroke-width="5"/><circle cx="300" cy="500" r="52" fill="none" stroke="#a8903a" stroke-width="3"/>'
                 + "".join(f'<circle cx="{300+dx}" cy="482" r="13" fill="#c0a85a" stroke="{INK}" stroke-width="3"/><path d="M{300+dx-8} 470 q8 -10 16 0" stroke="{INK}" stroke-width="2" fill="none"/>' for dx in (-26, 0, 26))
                 + f'<rect x="268" y="498" width="64" height="10" fill="#c0a85a" stroke="{INK}" stroke-width="2"/>'
                 '<text x="300" y="534" font-family="Tiro Devanagari Sanskrit" font-size="15" fill="#2b1f24" text-anchor="middle">सत्यमेव जयते</text>'
                 + hand(300, 572))
    return "".join(o)


INDIC = {"Kala": "/kˈaːlaː/", "Nahoum's": "/nəhˈuːmz/"}
