"""S5E3 Don't Be Greedy, Bro: Diwali lobby with Mr Dutta's FREE SWEETS table (full / empty / with the TAKE ONE LEAVE ONE
shelf), the mall sale, the Diwali rooftop with diyas and fireworks, the Isha Upanishad verse picture, and Grandpa's
newspaper cutting. Props: laddoo pyramid plate, lit sparkler, sparkler boxes, shopping haul, corn cup, diya.
No new voices."""
import math
from .. import backgrounds as B
from .. import characters as C

INK = B.INK
F8 = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
KAL = 'font-family="Kalam" font-weight="700" text-anchor="middle"'


def _diya(x, y, k=1.0, flame=True):
    o = [f'<path d="M{x-30*k} {y} Q{x} {y+26*k} {x+30*k} {y} Q{x+14*k} {y-8*k} {x} {y-6*k} Q{x-14*k} {y-8*k} {x-30*k} {y} Z" fill="#c9643a" stroke="{INK}" stroke-width="3"/>']
    if flame:
        o.append(f'<circle cx="{x+16*k}" cy="{y-18*k}" r="{20*k}" fill="#ffd86a" opacity=".35"/>'
                 f'<path d="M{x+16*k} {y-6*k} q-9 -12 0 -30 q9 18 0 30 Z" fill="#ffb02a" stroke="#d8641a" stroke-width="2"/>')
    return "".join(o)


def _laddoo(x, y, r=16):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f29a2e" stroke="#a8561a" stroke-width="3"/>'
            f'<circle cx="{x-r*0.35}" cy="{y-r*0.35}" r="{r*0.3}" fill="#ffc46a"/>')


def _lights(y0=150):
    o = [f'<path d="M0 {y0} Q200 {y0+60} 405 {y0+10} T810 {y0+40}" stroke="#4a3a2a" stroke-width="3" fill="none"/>']
    cols = ("#ffd34a", "#ff6a5a", "#6ad0ff", "#9aff6a")
    for i in range(18):
        t = i / 17; x = t * 810
        y = y0 + 30 * math.sin(t * math.pi * 2) + 20
        o.append(f'<circle cx="{x}" cy="{y+8}" r="9" fill="{cols[i%4]}" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="{y+8}" r="20" fill="{cols[i%4]}" opacity=".25"/>')
    return "".join(o)


def lobby(state="full"):
    """Ground-floor lobby of Shanti Apartments at Diwali: letterboxes, the lift with Haru-da's stool, fairy lights, diyas
    on the floor, and Mr Dutta's table. state: full | empty | shelf (adds the TAKE ONE. LEAVE ONE. shelf)."""
    W, H = B.W, B.H
    o = [f'<rect width="{W}" height="{H}" fill="#e9dcc0"/>',
         f'<rect x="0" y="0" width="{W}" height="120" fill="#d8c8a6"/>',
         f'<rect x="0" y="1060" width="{W}" height="{H-1060}" fill="#b9a27e" stroke="{INK}" stroke-width="4"/>']
    for x in range(0, W, 90):
        o.append(f'<path d="M{x} 1060 L{x-60} {H}" stroke="#a48c68" stroke-width="3"/>')
    # lift door with Haru-da's stool
    o.append(f'<rect x="560" y="380" width="200" height="680" fill="#9aa4ae" stroke="{INK}" stroke-width="6"/><path d="M660 380 L660 1060" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="600" y="330" width="120" height="36" rx="6" fill="#2b2b33" stroke="{INK}" stroke-width="3"/><text x="660" y="356" {F8} font-size="22" fill="#ff7a4a">G</text>'
             f'<rect x="770" y="980" width="34" height="80" fill="#8a5a3a" stroke="{INK}" stroke-width="3"/>')
    # letterboxes
    for i in range(3):
        for j in range(2):
            o.append(f'<rect x="{50+i*72}" y="{300+j*62}" width="62" height="52" rx="4" fill="#6a7a5a" stroke="{INK}" stroke-width="3"/><path d="M{62+i*72} {316+j*62} l38 0" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<text x="155" y="280" {F8} font-size="22" fill="#5a4a3a">SHANTI APARTMENTS</text>')
    o.append(_lights(140))
    # sign on the wall
    o.append(f'<rect x="120" y="500" width="380" height="150" rx="6" fill="#fffbea" stroke="{INK}" stroke-width="5" transform="rotate(-2 310 575)"/>'
             f'<text x="310" y="558" {KAL} font-size="40" fill="#b8282a" transform="rotate(-2 310 575)">FREE SWEETS</text>'
             f'<text x="310" y="600" {KAL} font-size="28" fill="#2b1f24" transform="rotate(-2 310 575)">Happy Diwali.</text>'
             f'<text x="310" y="636" {KAL} font-size="28" fill="#2b1f24" transform="rotate(-2 310 575)">Take some.</text>')
    if state == "shelf":
        # the swap shelf under the sign, left of the table
        o.append(f'<rect x="20" y="700" width="150" height="360" fill="#a8743e" stroke="{INK}" stroke-width="5"/>')
        for k, yy in enumerate((800, 900, 1000)):
            o.append(f'<rect x="20" y="{yy}" width="150" height="12" fill="#7a4f2a" stroke="{INK}" stroke-width="3"/>')
        o.append(f'<rect x="34" y="740" width="22" height="60" fill="#d84a4a" stroke="{INK}" stroke-width="2"/><rect x="58" y="748" width="20" height="52" fill="#4a8ad8" stroke="{INK}" stroke-width="2"/>'
                 f'<rect x="80" y="744" width="22" height="56" fill="#e8c84a" stroke="{INK}" stroke-width="2"/><rect x="112" y="766" width="46" height="34" fill="#fbf6e6" stroke="{INK}" stroke-width="2"/>'
                 f'<rect x="34" y="854" width="70" height="46" rx="4" fill="#3a8a5a" stroke="{INK}" stroke-width="2"/><circle cx="130" cy="880" r="20" fill="#f4efe6" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M34 960 q40 -40 80 0 l0 40 l-80 0 Z" fill="#7a6ad0" stroke="{INK}" stroke-width="2"/><rect x="124" y="952" width="34" height="48" rx="4" fill="#ffe8b0" stroke="{INK}" stroke-width="2"/>')
        o.append(f'<rect x="10" y="660" width="170" height="44" rx="6" fill="#fffbea" stroke="{INK}" stroke-width="4"/>'
                 f'<text x="95" y="680" {F8} font-size="17" fill="#2b5a2a">TAKE ONE.</text><text x="95" y="698" {F8} font-size="17" fill="#b8282a">LEAVE ONE.</text>')
    # the table
    tx = 200 if state == "shelf" else 120
    o.append(f'<rect x="{tx}" y="760" width="420" height="40" rx="4" fill="#c8282a" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M{tx} 800 L{tx+20} 900 L{tx+400} 900 L{tx+420} 800 Z" fill="#b8202a" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M{tx+30} 900 L{tx+30} 1060 M{tx+390} 900 L{tx+390} 1060" stroke="{INK}" stroke-width="10"/>')
    for i in range(3):
        cx = tx + 75 + i * 135
        o.append(f'<ellipse cx="{cx}" cy="760" rx="62" ry="16" fill="#d8d8e0" stroke="{INK}" stroke-width="4"/>')
        if state == "full":
            if i == 0:
                for (dx, dy) in ((-30, -8), (0, -8), (30, -8), (-15, -32), (15, -32), (0, -56)):
                    o.append(_laddoo(cx + dx, 760 + dy, 15))
            elif i == 1:
                for (dx, dy) in ((-34, -10), (-8, -10), (18, -10), (40, -10), (-20, -28), (6, -28), (30, -28)):
                    o.append(f'<path d="M{cx+dx-12} {760+dy} l12 -12 l12 12 l-12 12 Z" fill="#e8e0c8" stroke="#a8a090" stroke-width="2"/>')
            else:
                for (dx, dy) in ((-30, -10), (0, -12), (30, -10), (-15, -30), (15, -30)):
                    o.append(f'<ellipse cx="{cx+dx}" cy="{760+dy}" rx="15" ry="10" fill="#fbf2dc" stroke="#c8b08a" stroke-width="2"/>')
        else:
            for k in range(5):
                o.append(f'<circle cx="{cx-30+k*14}" cy="{758+(k%2)*4}" r="2.5" fill="#d8a050"/>')
    for x in (60, 250, 470, 700):
        o.append(_diya(x, 1100, 1.0))
    return B._wrap("".join(o))


def mall():
    """City Centre mall at the Diwali sale: red SALE banners, a rack of hoodies, a counter, and a stack of black
    MYSTERY BOX boxes with question marks, under a giant cardboard diya."""
    W, H = B.W, B.H
    o = [f'<rect width="{W}" height="{H}" fill="#f2ece6"/>', f'<rect x="0" y="1060" width="{W}" height="{H-1060}" fill="#d8d0c8" stroke="{INK}" stroke-width="4"/>']
    for x in range(0, W, 120):
        o.append(f'<path d="M{x} 1060 L{x-90} {H}" stroke="#c8beb4" stroke-width="3"/>')
    o.append(f'<rect x="0" y="0" width="{W}" height="130" fill="#c8202a"/><text x="405" y="92" {F8} font-size="60" fill="#fff6c8">DIWALI MEGA SALE</text>')
    for i, (x, y, r, t1, t2) in enumerate(((140, 330, -8, "UP TO", "70% OFF"), (420, 300, 4, "BUY 2", "GET 1"), (680, 350, -4, "LAST", "DAY!"))):
        o.append(f'<g transform="rotate({r} {x} {y})"><path d="M{x-100} {y-70} L{x+100} {y-70} L{x+100} {y+70} L{x-100} {y+70} Z" fill="#ffd23a" stroke="{INK}" stroke-width="5"/>'
                 f'<text x="{x}" y="{y-10}" {F8} font-size="34" fill="#c8202a">{t1}</text><text x="{x}" y="{y+42}" {F8} font-size="44" fill="#c8202a">{t2}</text></g>')
    # hoodie rack
    o.append(f'<path d="M40 540 L360 540" stroke="#6a6a72" stroke-width="10"/><path d="M60 540 L60 1060 M340 540 L340 1060" stroke="#6a6a72" stroke-width="8"/>')
    for i, col in enumerate(("#3a6ad8", "#d84a8a", "#2a9a6a", "#e8a02a", "#6a4ad8")):
        x = 90 + i * 56
        o.append(f'<path d="M{x} 548 L{x-26} 580 L{x-30} 760 L{x+30} 760 L{x+26} 580 Z" fill="{col}" stroke="{INK}" stroke-width="3"/><path d="M{x-10} 560 q10 16 20 0" stroke="{INK}" stroke-width="2" fill="none"/>')
    # counter and mystery boxes
    o.append(f'<rect x="430" y="820" width="360" height="240" fill="#8a6a5a" stroke="{INK}" stroke-width="5"/><rect x="420" y="800" width="380" height="30" fill="#6a4a3a" stroke="{INK}" stroke-width="4"/>')
    o.append(f'<rect x="680" y="720" width="90" height="80" rx="6" fill="#2b2b33" stroke="{INK}" stroke-width="4"/><text x="725" y="768" {F8} font-size="22" fill="#6aff8a">₹ ????</text>')
    for (x, y) in ((470, 730), (540, 730), (505, 660)):
        o.append(f'<rect x="{x}" y="{y}" width="64" height="68" rx="4" fill="#1a1a22" stroke="#ffd23a" stroke-width="3"/><text x="{x+32}" y="{y+50}" {F8} font-size="44" fill="#ffd23a">?</text>')
    o.append(f'<text x="540" y="640" {F8} font-size="22" fill="#2b1f24">MYSTERY BOX</text>')
    # giant cardboard diya
    o.append(_diya(640, 560, 2.2))
    return B._wrap("".join(o))


def roof():
    """Diwali night on the roof: the lit rooftop with diyas along the parapet and fireworks over the city."""
    s = B.SCENES["rooftop_lit"]()
    o = []
    for (cx, cy, col) in ((160, 260, "#ff6a8a"), (600, 200, "#ffd34a"), (420, 380, "#6ad0ff")):
        for k in range(14):
            a = k * math.pi * 2 / 14
            o.append(f'<path d="M{cx+20*math.cos(a):.0f} {cy+20*math.sin(a):.0f} L{cx+80*math.cos(a):.0f} {cy+80*math.sin(a):.0f}" stroke="{col}" stroke-width="4" stroke-linecap="round" opacity=".85"/>')
        o.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="#fff6c8"/>')
    for x in range(50, 800, 95):
        o.append(_diya(x, 1012, 0.8))
    return s.replace("</svg>", "".join(o) + "</svg>")


def isha():
    """Isha Upanishad 1, the picture: a round world with a city, river, trees, a cow, birds and people, all wrapped in
    one golden glow; below it, an open hand letting a light float up. Words: ALL THIS ... FILLED WITH THE LORD."""
    W, H = B.W, B.H
    defs = ('<radialGradient id="ig" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff2b0" stop-opacity=".95"/>'
            '<stop offset=".6" stop-color="#ffc24a" stop-opacity=".45"/><stop offset="1" stop-color="#ff9a2a" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="isky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1440"/><stop offset="1" stop-color="#4a2a6a"/></linearGradient>')
    o = [f'<rect width="{W}" height="{H}" fill="url(#isky)"/>']
    for i in range(40):
        o.append(f'<circle cx="{(i*131)%W}" cy="{(i*89)%H}" r="{1+(i%3)}" fill="#fff" opacity=".6"/>')
    cx, cy, R = 405, 640, 230
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R+170}" fill="url(#ig)"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#4a9a5a" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<path d="M{cx-R+10} {cy+40} C{cx-100} {cy-20} {cx+40} {cy+120} {cx+R-10} {cy+40}" stroke="#3a8ad8" stroke-width="30" fill="none"/>')
    for k in range(6):
        x = cx - 150 + k * 50; h = 60 + (k * 37) % 70
        o.append(f'<rect x="{x}" y="{cy-40-h}" width="40" height="{h}" fill="#d8c8a8" stroke="{INK}" stroke-width="3"/>'
                 f'<rect x="{x+10}" y="{cy-30-h}" width="10" height="12" fill="#ffd34a"/>')
    for (x, y) in ((cx-170, cy+120), (cx+150, cy+110), (cx+60, cy+170), (cx-80, cy+180)):
        o.append(f'<path d="M{x} {y+20} L{x} {y-10}" stroke="#6a4a2a" stroke-width="6"/><circle cx="{x}" cy="{y-24}" r="22" fill="#2a7a3a" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<ellipse cx="{cx+130}" cy="{cy-30}" rx="28" ry="16" fill="#f4f0e8" stroke="{INK}" stroke-width="3"/><circle cx="{cx+160}" cy="{cy-40}" r="10" fill="#f4f0e8" stroke="{INK}" stroke-width="3"/>')
    for (x, y) in ((cx-40, cy-210), (cx+20, cy-240), (cx+90, cy-200)):
        o.append(f'<path d="M{x-14} {y} q7 -10 14 0 q7 -10 14 0" stroke="#fff" stroke-width="3" fill="none"/>')
    for (x, col) in ((cx-30, "#d84a4a"), (cx+10, "#3a6ad8"), (cx+50, "#e8a02a")):
        o.append(f'<circle cx="{x}" cy="{cy+60}" r="9" fill="#c08a64" stroke="{INK}" stroke-width="2"/><path d="M{x-10} {cy+92} L{x} {cy+70} L{x+10} {cy+92} Z" fill="{col}" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<text x="405" y="260" {F8} font-size="44" fill="#fff2b0">ALL THIS...</text>')
    o.append(f'<text x="405" y="1000" {F8} font-size="40" fill="#fff2b0">FILLED WITH THE LORD</text>')
    # open hand letting a light go
    o.append(f'<path d="M300 1260 C300 1180 340 1150 405 1150 C470 1150 510 1180 510 1260 L510 1330 L300 1330 Z" fill="#c08a64" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M330 1180 L320 1130 M370 1160 L366 1110 M440 1160 L444 1110 M480 1180 L490 1130" stroke="{INK}" stroke-width="4"/>')
    o.append(f'<circle cx="405" cy="1080" r="34" fill="#ffd86a" opacity=".5"/><circle cx="405" cy="1080" r="16" fill="#fff6c8"/>')
    return B._wrap("".join(o), defs)


def cutting():
    """Grandpa's trunk, open, with a yellowed newspaper cutting: HARIJAN, 30 January 1937, and the opening words of the
    Isha Upanishad underlined (no portrait)."""
    W, H = B.W, B.H
    o = [f'<rect width="{W}" height="{H}" fill="#3a2a22"/>',
         f'<rect x="60" y="760" width="690" height="420" rx="10" fill="#7a4a2a" stroke="{INK}" stroke-width="6"/>',
         f'<path d="M60 760 L110 520 L700 520 L750 760 Z" fill="#8a5a3a" stroke="{INK}" stroke-width="6"/>',
         f'<rect x="380" y="740" width="50" height="40" rx="4" fill="#d8b04a" stroke="{INK}" stroke-width="4"/>']
    o.append(f'<g transform="rotate(-4 405 760)"><rect x="170" y="440" width="470" height="520" fill="#efe0b0" stroke="#8a7a50" stroke-width="4"/>'
             f'<text x="405" y="500" font-family="Tiro Devanagari Sanskrit" font-weight="700" text-anchor="middle" font-size="44" fill="#2b1f24">HARIJAN</text>'
             f'<text x="405" y="536" {F8} font-size="20" fill="#5a4a3a">30 January 1937</text>'
             f'<path d="M200 552 L610 552" stroke="#5a4a3a" stroke-width="3"/>')
    for i in range(9):
        o.append(f'<path d="M200 {590+i*36} L{600-(i%3)*40} {590+i*36}" stroke="#8a7a60" stroke-width="5" opacity=".7"/>')
    o.append(f'<text x="405" y="930" {KAL} font-size="30" fill="#b8282a">"Ishavasyam idam sarvam..."</text><path d="M200 942 L610 942" stroke="#b8282a" stroke-width="4"/></g>')
    return B._wrap("".join(o))


SCENES = {"s5e03_lobby": lambda: lobby("full"), "s5e03_lobby_empty": lambda: lobby("empty"),
          "s5e03_lobby_shelf": lambda: lobby("shelf"), "s5e03_mall": mall, "s5e03_roof": roof,
          "s5e03_isha": isha, "s5e03_cutting": cutting}


def props(P, skin):
    o = []
    if "s5e03_plate" in P:   # paper plate, laddoo pyramid, one kaju katli on top as a flag
        o.append(f'<ellipse cx="300" cy="540" rx="80" ry="18" fill="#fbfbf6" stroke="{INK}" stroke-width="4"/>')
        for (dx, dy) in ((-48, -14), (-16, -14), (16, -14), (48, -14), (-32, -42), (0, -42), (32, -42), (-16, -70), (16, -70), (0, -98)):
            o.append(_laddoo(300 + dx, 540 + dy, 16))
        o.append(f'<path d="M288 432 l12 -14 l12 14 l-12 14 Z" fill="#e8e0c8" stroke="#a8a090" stroke-width="2"/>')
        o.append(C._hand(230, 556, skin) + C._hand(370, 556, skin))
    if "s5e03_sparkler" in P:   # a lit sparkler, fizzing gold
        o.append(f'<path d="M330 560 L380 380" stroke="#6a6a72" stroke-width="5"/>')
        for k in range(16):
            a = k * math.pi * 2 / 16; r = 30 + (k % 3) * 14
            o.append(f'<path d="M{380+8*math.cos(a):.0f} {380+8*math.sin(a):.0f} L{380+r*math.cos(a):.0f} {380+r*math.sin(a):.0f}" stroke="#ffd34a" stroke-width="3" stroke-linecap="round"/>')
        o.append(f'<circle cx="380" cy="380" r="12" fill="#fff6c8"/>' + C._hand(330, 560, skin))
    if "s5e03_boxes" in P:   # sparkler boxes in her arms
        for i, col in enumerate(("#d8282a", "#2a6ad8")):
            y = 470 + i * 44
            o.append(f'<rect x="210" y="{y}" width="180" height="40" rx="4" fill="{col}" stroke="{INK}" stroke-width="4"/>'
                     f'<text x="300" y="{y+28}" {F8} font-size="20" fill="#ffd34a">SPARKLERS</text>')
        o.append(C._hand(206, 530, skin) + C._hand(394, 530, skin))
    if "s5e03_bags" in P:   # shopping haul + mystery box
        o.append(f'<rect x="200" y="440" width="90" height="110" rx="4" fill="#c8202a" stroke="{INK}" stroke-width="4"/><path d="M220 440 q25 -40 50 0" stroke="{INK}" stroke-width="4" fill="none"/>'
                 f'<text x="245" y="505" {F8} font-size="18" fill="#fff6c8">SALE</text>'
                 f'<rect x="300" y="460" width="90" height="90" rx="4" fill="#1a1a22" stroke="#ffd23a" stroke-width="3"/><text x="345" y="525" {F8} font-size="56" fill="#ffd23a">?</text>')
        o.append(C._hand(246, 556, skin) + C._hand(345, 556, skin))
    if "s5e03_hoodie" in P:   # one hoodie, hugged
        o.append(f'<path d="M230 460 L370 460 L390 560 L210 560 Z" fill="#3a6ad8" stroke="{INK}" stroke-width="4"/><path d="M280 470 q20 24 40 0" stroke="{INK}" stroke-width="3" fill="none"/>'
                 + C._hand(220, 520, skin) + C._hand(380, 520, skin))
    if "s5e03_corn" in P:   # paper cup of roasted corn
        o.append(f'<path d="M270 470 L330 470 L322 556 L278 556 Z" fill="#fbfbf6" stroke="{INK}" stroke-width="4"/>')
        for k in range(7):
            o.append(f'<circle cx="{278+k*7}" cy="{466-(k%2)*5}" r="6" fill="#f2c84a" stroke="#a88020" stroke-width="2"/>')
        o.append(C._hand(300, 560, skin))
    if "s5e03_diya" in P:   # a lit diya in her hands
        o.append(_diya(300, 530, 1.6) + C._hand(250, 556, skin) + C._hand(350, 556, skin))
    if "s5e03_ladbox" in P:   # small sweet box of laddoos
        o.append(f'<rect x="230" y="480" width="140" height="70" rx="4" fill="#fbe8c8" stroke="{INK}" stroke-width="4"/>')
        for k in range(3):
            o.append(_laddoo(262 + k * 38, 500, 13))
        o.append(C._hand(226, 540, skin) + C._hand(374, 540, skin))
    return "".join(o)


INDIC = {"Isha": "/ˈiːʃaː/", "Quilon": "/kwˈiːlɒn/", "Kasya svid dhanam": "/kˈəsjə svˈɪd dˈənəm/",
         "Upanishads": "/ʊpˈʌnɪʂədz/", "Lakshmi": "लक्ष्मी", "Gandhi": "/ɡˈɑːndiː/", "diya": "/dˈiːjɑː/", "diyas": "/dˈiːjɑːz/"}
