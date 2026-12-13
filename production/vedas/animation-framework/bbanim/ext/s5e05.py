"""S5E5 Five Layers of Baby: sick-day bedroom, Grandpa's five-tier tiffin carrier, Bhrigu and Varuna, the Action Manual rule."""
from .. import backgrounds as B

W, H, INK = B.W, B.H, B.INK
F8 = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
LAYERS = [("FOOD", "#f2a94e"), ("BREATH", "#7ccbe8"), ("MIND", "#b49be8"), ("KNOWING", "#7fd08a"), ("JOY", "#ffd34d")]


def sickroom(evening=False):
    """Baby's bedroom on a winter afternoon: daylight window with Bhulu's wall outside, blankets on the bed."""
    s = B.bedroom()
    sky = "#f3a560" if evening else "#bfe3f5"
    s = s.replace('fill="#1d1d46"', f'fill="{sky}"')
    for (x, y) in ((490, 380), (660, 420), (520, 560), (700, 600), (620, 370)):
        s = s.replace(f'<circle cx="{x}" cy="{y}" r="3" fill="#fff"/>', "")
    extra = (f'<rect x="458" y="590" width="264" height="74" fill="#c9b8a8" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M458 612 L722 612" stroke="#a8978a" stroke-width="3"/>'
             f'<path d="M640 470 Q700 420 722 440 L722 590 L600 590 Z" fill="#6f9a5a" opacity=".8"/>'
             # side table with thermometer, water glass and tissues
             f'<rect x="40" y="820" width="150" height="90" fill="#8a5a3a" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="60" y="770" width="40" height="52" rx="6" fill="#cfeaff" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="112" y="792" width="62" height="30" rx="6" fill="#f4f1e8" stroke="{INK}" stroke-width="4"/><path d="M130 792 q12 -26 24 0" fill="#fff" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M64 830 L170 812" stroke="#e8465a" stroke-width="6" stroke-linecap="round"/>')
    if evening:
        extra += '<rect width="810" height="1440" fill="#f39a4a" opacity=".12"/>'
    return s.replace("</svg>", extra + "</svg>")


def _carrier(cx, top, w, tier_h, open_n=0, labels=True, glow=None):
    """Five stacked steel boxes in a frame. open_n: tiers 1..open_n are shown lifted off (opened) and lit."""
    o = []
    x0 = cx - w / 2
    o.append(f'<path d="M{x0-18} {top+tier_h*5+30} L{x0-18} {top-40} Q{cx} {top-150} {x0+w+18} {top-40} L{x0+w+18} {top+tier_h*5+30}" '
             f'fill="none" stroke="#8d969e" stroke-width="14" stroke-linecap="round"/>')
    o.append(f'<path d="M{x0-18} {top+tier_h*5+30} L{x0-18} {top-40} Q{cx} {top-150} {x0+w+18} {top-40} L{x0+w+18} {top+tier_h*5+30}" '
             f'fill="none" stroke="{INK}" stroke-width="3" opacity=".5"/>')
    for i, (name, col) in enumerate(LAYERS):
        y = top + i * tier_h
        lit = glow == i + 1 or (open_n and i < open_n)
        o.append(f'<rect x="{x0}" y="{y}" width="{w}" height="{tier_h-8}" rx="18" fill="#d5dbe1" stroke="{INK}" stroke-width="6"/>'
                 f'<path d="M{x0+10} {y+14} L{x0+w-10} {y+14}" stroke="#f2f5f8" stroke-width="7" stroke-linecap="round"/>'
                 f'<rect x="{x0}" y="{y+tier_h-26}" width="{w}" height="18" rx="6" fill="#aeb7c0" stroke="{INK}" stroke-width="4"/>')
        if labels:
            o.append(f'<rect x="{cx-160}" y="{y+26}" width="320" height="{tier_h-62}" rx="14" fill="{col if lit else "#eef1f4"}" stroke="{INK}" stroke-width="4"/>'
                     f'<text x="{cx}" y="{y+tier_h/2+8}" {F8} font-size="{min(46, tier_h*0.32):.0f}" fill="{INK}">{i+1}. {name}</text>')
        if glow == i + 1:
            o.append(f'<rect x="{x0-14}" y="{y-10}" width="{w+28}" height="{tier_h+10}" rx="24" fill="none" stroke="#ffd34d" stroke-width="10" opacity=".9"/>')
    return "".join(o)


def tiffin(n=0):
    """Close-up of Grandpa's five-tier tiffin, layer n highlighted (0 = none)."""
    defs = ('<radialGradient id="tg" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#ffe6b8"/><stop offset="1" stop-color="#e59a5a"/></radialGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#tg)"/>',
         f'<path d="M0 1250 L810 1250 L810 1440 L0 1440 Z" fill="#4f6fbf" stroke="{INK}" stroke-width="6"/>']
    for x in range(40, 800, 90): b.append(f'<circle cx="{x}" cy="1340" r="16" fill="#ffd34d" opacity=".8"/>')
    b.append(_carrier(405, 700, 470, 108, glow=n or None))
    if n == 5:
        b.append('<circle cx="405" cy="1180" r="200" fill="#fff3b0" opacity=".35"/>')
    return B._wrap("".join(b), defs)


def bhrigu(step=0):
    """Bhrigu and his father Varuna by the night sea; five stepping stones (food, breath, mind, knowing, joy) lead to a light.
    step = how many stones are lit."""
    defs = ('<linearGradient id="bsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1236"/><stop offset=".6" stop-color="#1f3a7a"/><stop offset="1" stop-color="#2f6aa0"/></linearGradient>'
            '<radialGradient id="bj" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6c8"/><stop offset=".5" stop-color="#ffd34d" stop-opacity=".7"/><stop offset="1" stop-color="#ffd34d" stop-opacity="0"/></radialGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#bsky)"/>']
    import random
    r = random.Random(5)
    for _ in range(60): b.append(f'<circle cx="{r.randint(0, W)}" cy="{r.randint(0, 700)}" r="{r.choice((2, 2, 3))}" fill="#fff" opacity=".8"/>')
    # the sea
    b.append(f'<path d="M0 760 L810 760 L810 1440 L0 1440 Z" fill="#1b4f86"/>')
    for y in range(790, 1440, 60):
        b.append(f'<path d="M0 {y} Q100 {y-14} 200 {y} T400 {y} T600 {y} T810 {y}" stroke="#4f8ac0" stroke-width="5" fill="none" opacity=".7"/>')
    # Varuna, seated on the waves at left: blue, crowned, holding a noose
    b.append(f'<g transform="translate(70 520)">'
             f'<path d="M20 420 C10 300 60 230 130 226 C200 230 250 300 240 420 Z" fill="#2c7fb8" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M80 236 C100 270 160 270 180 236" fill="none" stroke="#ffd34d" stroke-width="8"/>'
             f'<circle cx="130" cy="160" r="70" fill="#5aa9e0" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M70 110 L84 50 L106 92 L130 40 L154 92 L176 50 L190 110 Z" fill="#ffd34d" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
             f'<circle cx="108" cy="160" r="7" fill="{INK}"/><circle cx="152" cy="160" r="7" fill="{INK}"/><path d="M112 192 Q130 204 148 192" stroke="{INK}" stroke-width="5" fill="none"/>'
             f'<path d="M80 200 C70 240 70 270 100 280 C120 260 140 260 160 280 C190 270 190 240 180 200" fill="#e9eef5" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="250" cy="300" r="34" fill="none" stroke="#e8c26a" stroke-width="8"/><path d="M226 330 L210 360" stroke="#e8c26a" stroke-width="8"/>'
             f'</g>')
    b.append(f'<text x="200" y="1000" {F8} font-size="34" fill="#e9eef5">VARUNA</text>')
    # five stepping stones rising to the right, toward a light
    pts = [(330, 1180), (430, 1080), (520, 960), (600, 830), (680, 690)]
    for i, ((x, y), (name, col)) in enumerate(zip(pts, LAYERS)):
        lit = i < step
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="74" ry="30" fill="{col if lit else "#5d6a80"}" stroke="{INK}" stroke-width="5"/>'
                 f'<text x="{x}" y="{y+56}" {F8} font-size="24" fill="{"#fff6c8" if lit else "#9fb0c8"}">{name}</text>')
    if step >= 5:
        b.append('<circle cx="680" cy="560" r="170" fill="url(#bj)"/>')
    # Bhrigu, a boy with a top-knot, standing on the latest stone
    x, y = pts[max(0, min(step, 5) - 1)] if step else (250, 1260)
    b.append(f'<g transform="translate({x-40} {y-150})">'
             f'<path d="M10 150 C6 100 20 74 40 72 C60 74 74 100 70 150 Z" fill="#f2c14e" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="40" cy="48" r="28" fill="#c98d60" stroke="{INK}" stroke-width="4"/><circle cx="40" cy="16" r="11" fill="#2a1b1e"/>'
             f'<path d="M14 40 Q40 14 66 40" fill="#2a1b1e"/><circle cx="31" cy="50" r="3.5" fill="{INK}"/><circle cx="49" cy="50" r="3.5" fill="{INK}"/></g>')
    b.append(f'<text x="{x}" y="{y-162 if step else 1080}" {F8} font-size="26" fill="#fff6c8">BHRIGU</text>' if step < 5 else "")
    return B._wrap("".join(b), defs)


def rule():
    """Baby's Action Manual, open at Rule 5."""
    b = [f'<rect width="{W}" height="{H}" fill="#3f5a8a"/>',
         f'<rect x="70" y="250" width="670" height="820" rx="20" fill="#f6efdc" stroke="{INK}" stroke-width="7"/>',
         f'<path d="M405 250 L405 1070" stroke="#c9b99a" stroke-width="5"/>']
    for y in range(340, 1060, 52): b.append(f'<path d="M100 {y} L380 {y} M430 {y} L710 {y}" stroke="#bcd3e8" stroke-width="2"/>')
    b.append(f'<text x="240" y="330" {F8} font-size="34" fill="#9a3a2a">THE ACTION</text><text x="240" y="372" {F8} font-size="34" fill="#9a3a2a">MANUAL</text>')
    lines = ["RULE 5", "When you feel", "like nothing,", "check all", "five layers."]
    for i, t in enumerate(lines):
        b.append(f'<text x="240" y="{470+i*62}" font-family="Kalam" font-weight="700" font-size="{44 if i == 0 else 38}" text-anchor="middle" fill="{INK}">{t}</text>')
    for i, (name, col) in enumerate(LAYERS):
        y = 400 + i * 118
        b.append(f'<rect x="470" y="{y}" width="200" height="86" rx="14" fill="{col}" stroke="{INK}" stroke-width="4"/>'
                 f'<text x="570" y="{y+56}" font-family="Kalam" font-weight="700" font-size="34" text-anchor="middle" fill="{INK}">{name}</text>')
    b.append(f'<text x="570" y="1010" font-family="Kalam" font-size="26" text-anchor="middle" fill="{INK}">(joy doesn\'t fit</text><text x="570" y="1040" font-family="Kalam" font-size="26" text-anchor="middle" fill="{INK}">in a box)</text>')
    b.append(f'<path d="M640 1120 L720 1040 L740 1060 L660 1140 Z" fill="#f2c14e" stroke="{INK}" stroke-width="4"/>')
    return B._wrap(b[0] + '<g transform="translate(0 190)">' + "".join(b[1:]) + "</g>")


SCENES = {"s5e05_sickroom": sickroom, "s5e05_sickroom_eve": lambda: sickroom(True), "s5e05_rule": rule}
for _n in range(6):
    SCENES[f"s5e05_tiffin{_n}"] = (lambda n: (lambda: tiffin(n)))(_n)
    SCENES[f"s5e05_bhrigu{_n}"] = (lambda n: (lambda: bhrigu(n)))(_n)


def props(P, skin):
    o = []
    if "s5e05_blanket" in P:   # quilt pulled up to the chest: the character is in bed
        o.append(f'<path d="M-20 470 C80 440 360 440 460 470 L460 640 L-20 640 Z" fill="#e85a7a" stroke="{INK}" stroke-width="6"/>'
                 f'<path d="M-20 500 C80 474 360 474 460 500" stroke="#fff" stroke-width="10" fill="none" opacity=".7"/>'
                 + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#ffd34d"/>' for (x, y) in ((60, 560), (150, 590), (250, 560), (350, 590), (410, 540))))
    if "s5e05_carrier" in P:   # held in front with both hands
        o.append(f'<g transform="translate(80 360) scale(.34)">{_carrier(400, 140, 360, 110, labels=False)}</g>'
                 f'<ellipse cx="150" cy="520" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="290" cy="520" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    if "s5e05_soup" in P:   # steel bowl of clear soup with steam
        o.append(f'<path d="M140 500 C150 580 290 580 300 500 Z" fill="#c9d0d8" stroke="{INK}" stroke-width="6"/><ellipse cx="220" cy="500" rx="80" ry="14" fill="#e8b45a" stroke="{INK}" stroke-width="4"/>'
                 f'<circle cx="200" cy="498" r="6" fill="#f07a3c"/><circle cx="236" cy="502" r="6" fill="#f07a3c"/>'
                 f'<path d="M190 470 q-12 -24 0 -48 M220 466 q-12 -24 0 -48 M250 470 q-12 -24 0 -48" stroke="#fff" stroke-width="5" fill="none" opacity=".8"/>')
    if "s5e05_scroll" in P:
        o.append(f'<rect x="130" y="470" width="180" height="90" rx="10" fill="#f6efdc" stroke="{INK}" stroke-width="5"/><text x="220" y="528" {F8} font-size="34" fill="#9a3a2a">BHRIGU</text>'
                 f'<path d="M128 470 L128 560 M312 470 L312 560" stroke="#c9a46a" stroke-width="12" stroke-linecap="round"/>')
    if "s5e05_puzzle" in P:
        o.append(f'<rect x="140" y="460" width="160" height="120" fill="#f4f1e8" stroke="{INK}" stroke-width="5"/>'
                 + "".join(f'<path d="M{140+i*40} 460 L{140+i*40} 580 M140 {460+i*30} L300 {460+i*30}" stroke="#888" stroke-width="2"/>' for i in range(1, 4))
                 + f'<text x="160" y="485" font-family="Kalam" font-size="20" fill="{INK}">7</text><text x="240" y="545" font-family="Kalam" font-size="20" fill="{INK}">3</text>')
    return "".join(o)


INDIC = {"Taittiriya": "/tˈɛɪttɪɾiːjə/"}
