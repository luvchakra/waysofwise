"""S5E6 Lead Me From Fake to Real: the fake viral video, Baby's three clues, the Pavamana chant, Rule 6.
No new voices (Mr Dutta's voice note uses his existing voice)."""
from .. import backgrounds as B, characters as C

INK = B.INK
W, H = B.W, B.H
F8 = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
F6 = 'font-family="Baloo 2" font-weight="600"'
KAL = 'font-family="Kalam" font-weight="700" text-anchor="middle"'
KALL = 'font-family="Kalam" font-weight="700"'


def _dog(x, y, k=1.0, collar="#3a7bd5", ears_up=True, jump=False, fur="#b07a44"):
    """Side-view brown dog. ears_up=True: two pointy ears (the video dog). Bhulu: one up, one down."""
    dark = "#7a4f2a"
    rot = -18 if jump else 0
    ears = (f'<path d="M-30 -118 L-22 -170 L0 -124 Z" fill="{dark}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M6 -122 L22 -172 L36 -120 Z" fill="{dark}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>') if ears_up else \
           (f'<path d="M-30 -118 L-22 -170 L0 -124 Z" fill="{dark}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M14 -122 C44 -130 58 -100 50 -64 C40 -80 30 -96 18 -104 Z" fill="{dark}" stroke="{INK}" stroke-width="4"/>')
    return (f'<g transform="translate({x} {y}) scale({k}) rotate({rot})">'
            f'<path d="M-40 -20 C-60 -90 40 -100 120 -80 C170 -70 180 -20 160 0 L-30 0 Z" fill="{fur}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M150 -60 C190 -90 200 -120 190 -140" stroke="{fur}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<path d="M-20 0 L-24 50 M20 0 L22 50 M110 0 L104 50 M150 0 L156 50" stroke="{fur}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M-60 -60 C-70 -110 -30 -130 0 -126 C40 -122 50 -90 40 -60 C30 -40 -40 -36 -60 -60 Z" fill="{fur}" stroke="{INK}" stroke-width="5"/>'
            + ears +
            f'<ellipse cx="-62" cy="-66" rx="26" ry="18" fill="#e8c9a0" stroke="{INK}" stroke-width="4"/><ellipse cx="-80" cy="-72" rx="9" ry="7" fill="{INK}"/>'
            f'<circle cx="-16" cy="-92" r="7" fill="{INK}"/>'
            f'<path d="M-36 -44 Q4 -30 34 -50" stroke="{collar}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            '</g>')


def _man(x, y, k=1.0):
    """Man in a white shirt, side view, startled, with a tiny midday shadow under his feet."""
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<ellipse cx="0" cy="250" rx="46" ry="9" fill="#000" opacity=".35"/>'
            f'<path d="M-14 120 L-30 250 M14 120 L34 250" stroke="#3b4a6b" stroke-width="22" stroke-linecap="round"/>'
            f'<rect x="-36" y="0" width="72" height="130" rx="20" fill="#f7f7f2" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-30 20 L-70 -20 M30 20 L70 -24" stroke="#f7f7f2" stroke-width="18" stroke-linecap="round"/>'
            f'<circle cx="0" cy="-34" r="34" fill="#a8724c" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-30 -50 C-20 -80 20 -80 30 -50" fill="#1b1214"/>'
            f'<ellipse cx="-8" cy="-24" rx="8" ry="10" fill="{INK}"/></g>')


def video(mark=None):
    """A CCTV frame: sunny street, a gate, the dog jumping at a man's ankle. Timestamp bottom-left.
    mark: None | 'date' | 'shadow' | 'collar' draws a yellow detective circle on that clue."""
    o = [f'<rect width="{W}" height="{H}" fill="#151320"/>',
         f'<text x="405" y="560" {F8} font-size="34" fill="#ff6b6b">● FORWARDED MANY TIMES</text>',
         # the video frame
         f'<rect x="60" y="600" width="690" height="560" rx="10" fill="#cfe7f5" stroke="#0d0b12" stroke-width="8"/>',
         f'<rect x="64" y="900" width="682" height="256" fill="#c8b89a"/>',
         f'<path d="M64 900 L746 900" stroke="#8a7a5a" stroke-width="4"/>',
         # sun high up
         f'<circle cx="640" cy="660" r="34" fill="#ffe46b" stroke="#f0b020" stroke-width="4"/>',
         # wall and gate
         f'<rect x="64" y="720" width="300" height="180" fill="#e8d6b0" stroke="{INK}" stroke-width="4"/>',
         f'<rect x="364" y="700" width="200" height="200" fill="none" stroke="#3a3a46" stroke-width="8"/>']
    for gx in range(384, 564, 30):
        o.append(f'<path d="M{gx} 704 L{gx} 896" stroke="#3a3a46" stroke-width="5"/>')
    o.append(_dog(290, 1040, 0.9, jump=True))
    o.append(_man(560, 880, 0.78))
    o.append(f'<ellipse cx="320" cy="1092" rx="70" ry="9" fill="#000" opacity=".3"/>')
    # CCTV overlay
    o.append(f'<circle cx="100" cy="640" r="10" fill="#ff3b3b"/><text x="120" y="650" {F6} font-size="28" fill="#fff">REC  CAM 2</text>'
             f'<rect x="76" y="1100" width="250" height="44" rx="6" fill="#000" opacity=".55"/>'
             f'<text x="90" y="1133" {F6} font-size="28" fill="#fff">14-07  12:41</text>')
    hi = {"date": (200, 1122, 150, 44), "shadow": (560, 1076, 100, 34), "collar": (280, 980, 90, 70)}
    if mark in hi:
        cx, cy, rx, ry = hi[mark]
        o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#ffd34d" stroke-width="10"/>')
        lab = {"date": "CLUE 1: DATE", "shadow": "CLUE 2: SHADOWS", "collar": "CLUE 3: COLLAR"}[mark]
        o.append(f'<rect x="185" y="1200" width="440" height="80" rx="16" fill="#ffd34d" stroke="{INK}" stroke-width="5"/>'
                 f'<text x="405" y="1256" {F8} font-size="44" fill="{INK}">{lab}</text>')
    return B._wrap("".join(o))


def compare():
    """Side by side: the video dog (blue collar, two ears up) vs Bhulu (red collar, one ear up, one down)."""
    o = [f'<rect width="{W}" height="{H}" fill="#2e3a5a"/>',
         f'<rect x="60" y="600" width="330" height="520" rx="20" fill="#f4ecd8" stroke="{INK}" stroke-width="6"/>',
         f'<rect x="420" y="600" width="330" height="520" rx="20" fill="#f4ecd8" stroke="{INK}" stroke-width="6"/>',
         f'<text x="225" y="660" {F8} font-size="38" fill="{INK}">VIDEO DOG</text>',
         f'<text x="585" y="660" {F8} font-size="38" fill="{INK}">BHULU</text>',
         _dog(210, 900, 1.0, collar="#3a7bd5", ears_up=True),
         _dog(570, 900, 1.0, collar="#e8465a", ears_up=False),
         f'<text x="225" y="1010" {KAL} font-size="30" fill="#2e5a8a">blue collar</text>',
         f'<text x="225" y="1052" {KAL} font-size="30" fill="#2e5a8a">two ears up</text>',
         f'<text x="585" y="1010" {KAL} font-size="30" fill="#a8322e">red collar</text>',
         f'<text x="585" y="1052" {KAL} font-size="30" fill="#a8322e">one up, one down</text>',
         f'<text x="405" y="1210" {F8} font-size="56" fill="#ffd34d">NOT THE SAME DOG</text>']
    return B._wrap("".join(o))


def _phone(lines, title="Shanti Apartments", note=None):
    o = [f'<rect x="130" y="560" width="550" height="720" rx="46" fill="#15131c" stroke="{INK}" stroke-width="8"/>',
         f'<rect x="156" y="610" width="498" height="620" rx="16" fill="#ece5dd"/>',
         f'<rect x="156" y="610" width="498" height="70" rx="16" fill="#1f6b5a"/>',
         f'<text x="405" y="657" {F8} font-size="30" fill="#fff">{title}</text>']
    y = 710
    for txt, col, mine in lines:
        rows = txt.split("|")
        h = 24 + 34 * len(rows)
        x = 250 if mine else 176
        o.append(f'<rect x="{x}" y="{y}" width="384" height="{h}" rx="14" fill="{col}" stroke="#b8b0a6" stroke-width="2"/>')
        for i, r in enumerate(rows):
            o.append(f'<text x="{x+16}" y="{y+42+i*34}" {F6} font-size="25" fill="{INK}">{r}</text>')
        y += h + 16
    if note:
        o.append(f'<rect x="200" y="1150" width="410" height="56" rx="28" fill="#e8465a"/>'
                 f'<text x="405" y="1188" {F8} font-size="30" fill="#fff">{note}</text>')
    return "".join(o)


def chat():
    """The building group exploding: the forwarded video post and angry replies."""
    o = [f'<rect width="{W}" height="{H}" fill="#2a2540"/>',
         _phone([("Forwarded many times|STRAY DOG BITES MAN.|IS THIS OUR BHULU???", "#fff", False),
                 ("Call the corporation!!", "#fff", False),
                 ("My children play there!", "#fff", False),
                 ("It looks like him...", "#fff", False)], note="43 new messages")]
    return B._wrap("".join(o))


def proof():
    """Baby's post in the group: the three clues."""
    o = [f'<rect width="{W}" height="{H}" fill="#2a2540"/>',
         _phone([("This is NOT Bhulu.|1. DATE: July, 2 years ago|2. SHADOWS: midday sun|3. COLLAR: blue, 2 ears up|Check before you share!|- Baby, 4B", "#dcf8c6", True),
                 ("Sorry everyone. I just|forwarded it.", "#fff", False)])]
    return B._wrap("".join(o))


def soma():
    """The Pavamana chant: dawn, a square fire altar, three singers, the patron whispering beside them."""
    o = [f'<defs><linearGradient id="dw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2a5a"/><stop offset=".6" stop-color="#e88a5a"/><stop offset="1" stop-color="#f6c77a"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#dw)"/>',
         f'<rect y="1040" width="{W}" height="400" fill="#6a4a2a"/>',
         f'<rect x="300" y="960" width="210" height="110" fill="#b5653a" stroke="{INK}" stroke-width="6"/>',
         f'<path d="M340 960 C330 880 390 860 380 800 C430 850 470 880 460 960 Z" fill="#ff9a2a" stroke="#c0501a" stroke-width="4"/>',
         f'<path d="M370 960 C370 910 405 900 400 860 C430 900 440 920 430 960 Z" fill="#ffe46b"/>']
    for sx in (120, 210, 620):
        o.append(f'<g transform="translate({sx} 1040)"><path d="M-46 0 C-46 -90 46 -90 46 0 Z" fill="#f0e8d0" stroke="{INK}" stroke-width="5"/>'
                 f'<circle cx="0" cy="-112" r="30" fill="#8d5a3b" stroke="{INK}" stroke-width="5"/>'
                 f'<ellipse cx="0" cy="-96" rx="12" ry="8" fill="{INK}"/>'
                 f'<path d="M14 -128 q30 -20 50 -10 M18 -116 q34 -8 56 6" stroke="#fff" stroke-width="4" fill="none" opacity=".8"/></g>')
    # the patron, whispering, hands folded
    o.append(f'<g transform="translate(700 1040)"><path d="M-40 0 C-40 -80 40 -80 40 0 Z" fill="#e8c06a" stroke="{INK}" stroke-width="5"/>'
             f'<circle cx="0" cy="-104" r="28" fill="#8d5a3b" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M-8 -40 L0 -70 L8 -40 Z" fill="#8d5a3b" stroke="{INK}" stroke-width="3"/></g>')
    o.append(f'<text x="405" y="1200" {KAL} font-size="40" fill="#ffe7b0">pavamana: the one that purifies</text>')
    return B._wrap("".join(o))


def manual():
    """THE ACTION MANUAL open at Rule 6."""
    o = [f'<rect width="{W}" height="{H}" fill="#4f6fbf"/>',
         f'<rect x="70" y="560" width="670" height="660" rx="16" fill="#8a5a32" stroke="{INK}" stroke-width="6"/>',
         f'<rect x="96" y="584" width="618" height="612" rx="8" fill="#f4ecd8" stroke="{INK}" stroke-width="4"/>',
         f'<path d="M405 584 L405 1196" stroke="#c9b48a" stroke-width="4"/>']
    for y in range(660, 1180, 46):
        o.append(f'<path d="M116 {y} L694 {y}" stroke="#bcd0e8" stroke-width="2"/>')
    o.append(f'<text x="250" y="640" {F8} font-size="26" fill="#8a5a32">THE ACTION MANUAL</text>')
    blue = "#2e5a8a"
    rows = [("Rule 6:", 44), ("Before you", 40), ("share it,", 40), ("check it.", 40)]
    y = 720
    for t, s in rows:
        o.append(f'<text x="128" y="{y}" {KALL} font-size="{s}" fill="{blue}">{t}</text>'); y += 92
    rows2 = ["Date.", "Shadows.", "Collar.", "Lead it from", "fake to real.", "(Bhulu is", "innocent.)"]
    y = 708
    for t in rows2:
        o.append(f'<text x="428" y="{y}" {KALL} font-size="36" fill="{blue}">{t}</text>'); y += 66
    return B._wrap("".join(o))


def _fit(fn, bg, k=0.78, top=560, to=330):
    """Shrink a panel scene and lift it into the upper frame, so captions can sit below it (cap_y ~830)."""
    def f():
        svg = fn()
        body = svg[svg.index("</defs>") + 7: svg.rindex("</svg>")]
        tx, ty = 405 * (1 - k), to - top * k
        return B._wrap(f'<rect width="{W}" height="{H}" fill="{bg}"/><g transform="translate({tx} {ty}) scale({k})">{body}</g>')
    return f


SCENES = {"s5e06_chat": _fit(chat, "#2a2540"), "s5e06_video": _fit(video, "#151320", top=530),
          "s5e06_date": _fit(lambda: video("date"), "#151320", top=530),
          "s5e06_shadow": _fit(lambda: video("shadow"), "#151320", top=530),
          "s5e06_collar": _fit(lambda: video("collar"), "#151320", top=530),
          "s5e06_compare": _fit(compare, "#2e3a5a", top=590), "s5e06_proof": _fit(proof, "#2a2540"),
          "s5e06_soma": soma, "s5e06_manual": _fit(manual, "#4f6fbf", k=0.85, top=550)}



def props(P, skin):
    o = []
    h = lambda x, y: C._hand(x, y, skin)
    if "s5e06_phone" in P:     # a phone held up, glowing, showing the video
        o.append(f'<g transform="rotate(-8 220 520)"><rect x="166" y="420" width="110" height="200" rx="16" fill="#15131c" stroke="{INK}" stroke-width="5"/>'
                 f'<rect x="176" y="436" width="90" height="160" rx="6" fill="#cfe7f5"/>'
                 f'<rect x="176" y="530" width="90" height="66" fill="#c8b89a"/>'
                 f'<path d="M196 530 C190 512 214 506 232 512 L240 530 Z" fill="#b07a44" stroke="{INK}" stroke-width="2"/>'
                 f'<circle cx="186" cy="446" r="5" fill="#ff3b3b"/></g>' + h(190, 600) + h(268, 590))
    if "s5e06_thermo" in P:    # thermometer in the mouth, sick-day look
        o.append(f'<path d="M232 382 L300 400" stroke="#ffffff" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M232 382 L300 400" stroke="{INK}" stroke-width="2" fill="none"/><circle cx="300" cy="400" r="6" fill="#e8465a" stroke="{INK}" stroke-width="2"/>')
    if "s5e06_manual" in P:    # fat brown notebook THE ACTION MANUAL (same look as S5E1)
        o.append(f'<g transform="rotate(-6 220 530)"><rect x="118" y="460" width="204" height="150" rx="8" fill="#8a5a32" stroke="{INK}" stroke-width="6"/>'
                 f'<rect x="118" y="460" width="22" height="150" fill="#6a4426" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="150" y="498" width="160" height="70" rx="4" fill="#f4ecd8" stroke="{INK}" stroke-width="3"/>'
                 f'<text x="230" y="526" {F8} font-size="20" fill="#2b1f24">THE ACTION</text><text x="230" y="552" {F8} font-size="20" fill="#2b1f24">MANUAL</text></g>'
                 + h(118, 566) + h(326, 556))
    return "".join(o)


INDIC = {
    "Pavamana": "/pəvəmˈaːnə/",
}
