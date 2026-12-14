"""S5E7 The Cow Prize Debate: quiz hall with the giant trophy, Janaka's thousand gold-horned cows, Gargi's woven-on-what
chain, Gargi's two arrows (sun and moon held by the Imperishable). Prop: s5e07_trophy."""
import random
from .. import backgrounds as B, characters as C
W, H, INK, F8 = B.W, B.H, B.INK, B.F8


def _trophy(x, y, s=1.0):
    """Giant gold trophy, base centre at (x, y)."""
    g = ('<path d="M-130 0 L130 0 L110 -60 L-110 -60 Z" fill="#5a3a2a" stroke="#2b1f24" stroke-width="6"/>'
         '<rect x="-80" y="-120" width="160" height="60" fill="#3a2a2a" stroke="#2b1f24" stroke-width="5"/>'
         '<rect x="-60" y="-104" width="120" height="28" rx="4" fill="#e8c860"/>'
         '<path d="M-26 -120 L-18 -200 L18 -200 L26 -120 Z" fill="#e0b030" stroke="#2b1f24" stroke-width="5"/>'
         '<path d="M-120 -380 C-120 -260 -60 -200 0 -200 C60 -200 120 -260 120 -380 Z" fill="#f2c14e" stroke="#2b1f24" stroke-width="6"/>'
         '<path d="M-120 -360 C-190 -360 -190 -260 -96 -250 M120 -360 C190 -360 190 -260 96 -250" stroke="#e0b030" stroke-width="16" fill="none" stroke-linecap="round"/>'
         '<path d="M-120 -360 C-190 -360 -190 -260 -96 -250 M120 -360 C190 -360 190 -260 96 -250" stroke="#2b1f24" stroke-width="3" fill="none" opacity=".5"/>'
         '<path d="M-80 -350 C-80 -290 -50 -250 -20 -240" stroke="#fff6c8" stroke-width="12" fill="none" stroke-linecap="round" opacity=".8"/>'
         '<ellipse cx="0" cy="-380" rx="120" ry="18" fill="#e0b030" stroke="#2b1f24" stroke-width="5"/>'
         # little golden person holding a golden book
         '<path d="M-26 -384 Q-24 -440 0 -446 Q24 -440 26 -384 Z" fill="#f2c14e" stroke="#2b1f24" stroke-width="4"/>'
         '<circle cx="0" cy="-468" r="22" fill="#f2c14e" stroke="#2b1f24" stroke-width="4"/>'
         '<rect x="-30" y="-434" width="60" height="34" rx="3" fill="#e0b030" stroke="#2b1f24" stroke-width="4"/><path d="M0 -434 L0 -400" stroke="#2b1f24" stroke-width="3"/>')
    for (dx, dy) in ((-160, -420), (150, -470), (-60, -520), (190, -300)):
        g += f'<path d="M{dx} {dy-14} L{dx+5} {dy-4} L{dx+15} {dy} L{dx+5} {dy+4} L{dx} {dy+14} L{dx-5} {dy+4} L{dx-15} {dy} L{dx-5} {dy-4} Z" fill="#fff6c8"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def quizhall(final=False):
    """School hall on quiz day: banner, scoreboard, two team tables with buzzers, the ridiculous trophy in the middle."""
    b = [f'<rect width="{W}" height="{H}" fill="#e8dcc0"/>', f'<rect y="0" width="{W}" height="120" fill="#c9b48a"/>']
    for x in (40, 770): b.append(f'<rect x="{x-14}" y="0" width="28" height="1000" fill="#d8c8a0" stroke="#a8946a" stroke-width="3"/>')
    b.append(f'<rect x="90" y="250" width="630" height="96" rx="10" fill="#2e5a8a" stroke="{INK}" stroke-width="5"/>'
             f'<text x="405" y="292" {F8} font-size="32" fill="#ffd34d">LAKE ROAD INTER-SCHOOL QUIZ</text>'
             f'<text x="405" y="330" {F8} font-size="22" fill="#fbf6e6">OPEN CATEGORY · CLASSES 5 TO 8</text>')
    # scoreboard (right wall)
    b.append(f'<rect x="560" y="390" width="200" height="150" rx="8" fill="#20302a" stroke="{INK}" stroke-width="5"/>'
             f'<text x="660" y="428" {F8} font-size="20" fill="#cfe8d0">TEAM MAITRA</text><text x="660" y="500" {F8} font-size="20" fill="#cfe8d0">TEAM BABY</text>')
    sa, sb = ("48", "46") if final else ("0", "0")
    b.append(f'<text x="660" y="470" {F8} font-size="34" fill="#ffd34d">{sa}</text><text x="660" y="532" {F8} font-size="30" fill="#ffd34d">{sb}</text>'.replace('y="532"', 'y="534"'))
    # question-mark bunting
    for i in range(9): b.append(f'<path d="M{60+i*86} 180 l40 0 l-20 44 Z" fill="{("#e8465a", "#ffd34d", "#2e7d6b")[i % 3]}" stroke="{INK}" stroke-width="3"/><text x="{80+i*86}" y="206" {F8} font-size="20" fill="#fff">?</text>')
    b.append('<path d="M40 180 Q405 196 770 180" stroke="#6a4a2a" stroke-width="4" fill="none"/>')
    # stage floor + centre table with the trophy
    b.append('<path d="M0 1000 L810 1000 L810 1440 L0 1440 Z" fill="#8a5a32"/>' + "".join(f'<path d="M0 {y} L810 {y}" stroke="#6a4224" stroke-width="3"/>' for y in range(1050, 1440, 60)))
    b.append(f'<rect x="250" y="900" width="310" height="110" fill="#a8223a" stroke="{INK}" stroke-width="5"/><rect x="240" y="886" width="330" height="22" rx="6" fill="#fbf6e6" stroke="{INK}" stroke-width="4"/>')
    b.append(_trophy(405, 886, 0.95))
    # team tables with buzzers
    for x in (20, 600):
        b.append(f'<rect x="{x}" y="880" width="190" height="130" fill="#2e5a8a" stroke="{INK}" stroke-width="5"/>')
        for k in range(3): b.append(f'<ellipse cx="{x+40+k*55}" cy="876" rx="20" ry="10" fill="#e8243a" stroke="{INK}" stroke-width="3"/><rect x="{x+22+k*55}" y="876" width="36" height="12" fill="#2b2b30"/>')
    return B._wrap("".join(b))


def _cow(x, y, s=1.0, flip=False, gold=True):
    f = -1 if flip else 1
    g = ['<ellipse cx="0" cy="0" rx="92" ry="52" fill="#f6f0e4" stroke="#2b1f24" stroke-width="5"/>',
         '<ellipse cx="-20" cy="-10" rx="26" ry="18" fill="#b07a44" opacity=".7"/>',
         '<path d="M-70 40 L-70 100 M-40 46 L-40 104 M40 46 L40 104 M70 40 L70 100" stroke="#2b1f24" stroke-width="10" stroke-linecap="round"/>',
         '<path d="M-92 -6 C-120 0 -124 40 -110 60" stroke="#2b1f24" stroke-width="5" fill="none"/>',
         '<path d="M70 -40 C90 -70 130 -76 150 -50 C164 -30 160 10 136 20 C116 28 90 10 80 -10 Z" fill="#f6f0e4" stroke="#2b1f24" stroke-width="5"/>',
         '<ellipse cx="150" cy="6" rx="18" ry="14" fill="#e8b0a0" stroke="#2b1f24" stroke-width="3"/><circle cx="126" cy="-36" r="5" fill="#2b1f24"/>',
         '<path d="M96 -54 C86 -90 96 -104 110 -110 M128 -64 C140 -96 160 -104 172 -100" stroke="#e8dcc0" stroke-width="10" fill="none" stroke-linecap="round"/>',
         '<path d="M96 -54 C86 -90 96 -104 110 -110 M128 -64 C140 -96 160 -104 172 -100" stroke="#2b1f24" stroke-width="3" fill="none"/>']
    if gold:
        g.append('<rect x="84" y="-92" width="26" height="20" rx="4" fill="#ffd34d" stroke="#8a6a1a" stroke-width="3" transform="rotate(-20 93 -86)"/>'
                 '<rect x="146" y="-104" width="26" height="20" rx="4" fill="#ffd34d" stroke="#8a6a1a" stroke-width="3" transform="rotate(20 155 -98)"/>'
                 '<path d="M110 -110 l4 -8 4 8 -4 8 Z M172 -100 l4 -8 4 8 -4 8 Z" fill="#fff6c8"/>')
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{"".join(g)}</g>'


def cows():
    """Long ago, King Janaka's great sacrifice: a pillared hall, the king on his seat, rows of cows with gold on their horns."""
    defs = '<linearGradient id="jk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0b060"/><stop offset="1" stop-color="#f8e2b0"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#jk)"/>']
    b.append(f'<path d="M20 200 L405 90 L790 200 Z" fill="#a8522e" stroke="{INK}" stroke-width="6"/><rect x="20" y="200" width="770" height="30" fill="#7a3a1e" stroke="{INK}" stroke-width="4"/>')
    for x in (60, 230, 580, 750): b.append(f'<rect x="{x-20}" y="230" width="40" height="420" fill="#e8c890" stroke="{INK}" stroke-width="4"/>')
    for i in range(10): b.append(f'<path d="M{60+i*76} 232 q38 40 76 0" stroke="#e8465a" stroke-width="8" fill="none"/><circle cx="{98+i*76}" cy="258" r="8" fill="#ff9f1c"/>')
    # king Janaka on his seat
    b.append(f'<rect x="345" y="470" width="120" height="170" rx="10" fill="#a8223a" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M370 640 Q372 540 405 530 Q438 540 440 640 Z" fill="#ffd34d" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="405" cy="500" r="30" fill="#b07a54" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M378 478 L384 444 L396 466 L405 438 L414 466 L426 444 L432 478 Z" fill="#ffd34d" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M390 516 Q405 534 420 516" stroke="#2b1f24" stroke-width="4" fill="none"/>')
    b.append(f'<path d="M0 650 L810 650 L810 1440 L0 1440 Z" fill="#c9a46a"/>')
    rows = [(720, 0.62, (110, 300, 510, 700)), (860, 0.78, (90, 330, 570)), (1030, 0.95, (140, 470))]
    r = random.Random(7)
    for (y, s, xs) in rows:
        for x in xs: b.append(_cow(x + r.randint(-20, 20), y, s, flip=r.random() < .45))
    b.append(f'<rect x="250" y="1230" width="310" height="70" rx="10" fill="#fbf6e6" stroke="{INK}" stroke-width="4"/><text x="405" y="1278" {F8} font-size="36" fill="#a8322e">× 1,000</text>')
    return B._wrap("".join(b), defs)


def _gargi(x, y, s=1.0, arms="up"):
    g = ['<path d="M-60 200 Q-56 40 0 24 Q56 40 60 200 Z" fill="#e8742a" stroke="#2b1f24" stroke-width="5"/>',
         '<path d="M-56 120 Q0 90 56 150" stroke="#ffd34d" stroke-width="10" fill="none"/>',
         '<circle cx="0" cy="-10" r="36" fill="#a8724c" stroke="#2b1f24" stroke-width="5"/>',
         '<path d="M-36 -14 Q-36 -52 0 -52 Q36 -52 36 -14 Q30 -36 0 -38 Q-30 -36 -36 -14 Z" fill="#1b1214"/><circle cx="24" cy="-50" r="16" fill="#1b1214"/>',
         '<circle cx="-12" cy="-10" r="4" fill="#2b1f24"/><circle cx="12" cy="-10" r="4" fill="#2b1f24"/><path d="M-10 8 Q0 16 10 8" stroke="#2b1f24" stroke-width="3" fill="none"/>',
         '<circle cx="0" cy="-26" r="4" fill="#c0182c"/>']
    if arms == "up": g.append('<path d="M40 60 L74 -40" stroke="#a8724c" stroke-width="16" stroke-linecap="round"/><circle cx="76" cy="-46" r="12" fill="#a8724c" stroke="#2b1f24" stroke-width="3"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{"".join(g)}</g>'


def woven():
    """Gargi stands up among the seated sages and asks: everything is woven on water; what is water woven on? A woven
    cloth climbs the sky: WATER, AIR, SKY... each with a question mark, fading into stars."""
    defs = '<linearGradient id="wv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140c2a"/><stop offset=".55" stop-color="#4a3a7a"/><stop offset="1" stop-color="#f0b060"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#wv)"/>']
    r = random.Random(3)
    for _ in range(70): b.append(f'<circle cx="{r.uniform(0, W):.0f}" cy="{r.uniform(0, 520):.0f}" r="{r.uniform(1, 2.6):.1f}" fill="#fff6d8" opacity="{r.uniform(.3, .9):.2f}"/>')
    # woven cloth (warp and weft) rising like a ladder
    steps = [("WATER", "#4a8ac0"), ("AIR", "#9fd0ff"), ("SKY", "#6a7ac8"), ("WORLDS", "#8a6ac8"), ("?", "#4a3a7a")]
    for i, (lab, col) in enumerate(steps):
        y = 720 - i * 120; w = 420 - i * 50; x = 405 - w / 2; op = 1 - i * 0.14
        b.append(f'<g opacity="{op:.2f}"><rect x="{x}" y="{y}" width="{w}" height="96" rx="6" fill="{col}" stroke="#fbf6e6" stroke-width="4"/>')
        b.append("".join(f'<path d="M{x+k} {y} L{x+k} {y+96}" stroke="#fbf6e6" stroke-width="2" opacity=".45"/>' for k in range(14, int(w), 18)))
        b.append("".join(f'<path d="M{x} {y+k} L{x+w} {y+k}" stroke="#2b1f24" stroke-width="2" opacity=".25"/>' for k in range(12, 96, 16)))
        b.append(f'<text x="405" y="{y+62}" {F8} font-size="{40 - i*3}" fill="#fff">{lab}{"" if lab == "?" else " ?"}</text></g>')
    # seated sages (white robes) along the ground
    b.append('<path d="M0 1000 L810 1000 L810 1440 L0 1440 Z" fill="#6a4a2a"/>')
    for i, x in enumerate((90, 190, 620, 720)):
        b.append(f'<path d="M{x-44} 1080 Q{x} 990 {x+44} 1080 Z" fill="#fbf6e6" stroke="{INK}" stroke-width="4"/><circle cx="{x}" cy="982" r="24" fill="#8d5a3b" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M{x-14} 996 Q{x} 1030 {x+14} 996 Z" fill="#e8e8e8"/><circle cx="{x}" cy="960" r="10" fill="#2b1f24"/>')
    b.append(_gargi(405, 900, 1.0))
    return B._wrap("".join(b), defs)


def arrows():
    """Gargi's two arrows: she aims two question-mark arrows; above, the sun and the moon stand in their places, held by
    golden threads from a light at the top: the Imperishable."""
    defs = ('<linearGradient id="ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1440"/><stop offset=".6" stop-color="#7a4a8a"/><stop offset="1" stop-color="#f6c66a"/></linearGradient>'
            '<radialGradient id="imp" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fffbe0"/><stop offset=".4" stop-color="#ffe08a" stop-opacity=".7"/><stop offset="1" stop-color="#ffe08a" stop-opacity="0"/></radialGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#ar)"/>']
    b.append('<circle cx="405" cy="300" r="150" fill="url(#imp)"/><circle cx="405" cy="300" r="34" fill="#fffbe0"/>')
    b.append('<path d="M405 300 L190 560 M405 300 L620 560" stroke="#ffe08a" stroke-width="4" stroke-dasharray="10 8"/>')
    b.append('<circle cx="190" cy="600" r="64" fill="#ffb02e" stroke="#c86a10" stroke-width="5"/>' + "".join(f'<path d="M{190+84*__import__("math").cos(a*0.785):.0f} {600+84*__import__("math").sin(a*0.785):.0f} l{14*__import__("math").cos(a*0.785):.0f} {14*__import__("math").sin(a*0.785):.0f}" stroke="#ffb02e" stroke-width="8" stroke-linecap="round"/>' for a in range(8)))
    b.append('<circle cx="620" cy="600" r="58" fill="#f4f0e0" stroke="#a8a090" stroke-width="5"/><circle cx="648" cy="586" r="54" fill="#5a3a7a"/>')
    b.append('<path d="M0 1000 L810 1000 L810 1440 L0 1440 Z" fill="#5a3a2a"/>')
    # Gargi with a bow and two question-mark arrows
    b.append(_gargi(250, 900, 1.0, arms="none"))
    b.append('<path d="M330 760 Q420 880 330 1000" stroke="#7a4b2e" stroke-width="10" fill="none"/><path d="M330 760 L330 1000" stroke="#fbf6e6" stroke-width="2"/>')
    for k, dy in enumerate((-26, 26)):
        y = 880 + dy
        b.append(f'<path d="M300 {y} L600 {y-60}" stroke="#e8dcc0" stroke-width="6"/>'
                 f'<text x="626" y="{y-48}" {F8} font-size="96" fill="#ffd34d" stroke="#2b1f24" stroke-width="2">?</text>'
                 f'<path d="M300 {y} l-22 -12 M300 {y} l-22 10" stroke="#e8465a" stroke-width="6"/>')
    b.append('<path d="M290 900 L330 880" stroke="#a8724c" stroke-width="16" stroke-linecap="round"/>')
    return B._wrap("".join(b), defs)


SCENES = {"s5e07_quizhall": quizhall, "s5e07_quizfinal": lambda: quizhall(True), "s5e07_cows": cows,
          "s5e07_woven": woven, "s5e07_arrows": arrows}


def props(P, skin):
    o = []
    if "s5e07_trophy" in P:   # the ridiculous trophy, held up in both hands
        o.append(_trophy(220, 600, 0.55) + C._hand(140, 520, skin) + C._hand(300, 520, skin))
    if "s5e07_cards" in P:    # flash cards
        o.append('<g transform="rotate(-8 300 500)"><rect x="250" y="450" width="120" height="80" rx="6" fill="#fbf6e6" stroke="#2b1f24" stroke-width="4"/>'
                 '<path d="M266 476 L350 476 M266 496 L336 496" stroke="#2e5a8a" stroke-width="5"/></g>'
                 '<rect x="240" y="470" width="120" height="80" rx="6" fill="#fff2b0" stroke="#2b1f24" stroke-width="4"/>'
                 '<path d="M256 496 L340 496 M256 516 L320 516" stroke="#a8322e" stroke-width="5"/>' + C._hand(300, 560, skin))
    return "".join(o)


INDIC = {"Yajnavalkya": "/jˌɑːɡjəvˈʌlkjə/", "Janaka": "/ʤˈʌnəkə/", "Gargi": "/ɡˈɑːɾɡiː/", "Vachaknavi": "/vˈɑːʧəknəviː/",
         "Samashravas": "/sˈɑːməʃɾəvəs/", "Videha": "/vɪdˈeːhə/"}
