"""S6E1 Mother Earth's Biggest Fan: Sundarbans boat, mudflat with pugmarks and trash, Bhumi (Earth) verse scene,
mangrove planting bank; boatman (no lines); props: sticker bottle, chips packet, sapling, sack, straw hat, group-chat phone."""
import random
from .. import backgrounds as B, characters as C
W, H, INK = B.W, B.H, B.INK
F = 'font-family="Baloo 2" font-weight="800"'

def _mangroves(r, y0, n=26, cols=("#2f5a2c", "#3d6e34", "#28502a"), hmin=150, hmax=280):
    o = []
    for k in range(n):
        x = k * (W / (n - 2)) - 20; h = r.randint(hmin, hmax)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y0-h/2:.0f}" rx="{r.randint(48, 78)}" ry="{h/2+26:.0f}" fill="{r.choice(cols)}" stroke="#1d3a1f" stroke-width="3"/>')
    o.append(f'<rect y="{y0-40}" width="{W}" height="60" fill="{cols[0]}"/>')
    # stilt roots
    for x in range(0, W, 38):
        o.append(f'<path d="M{x} {y0+30} Q{x+10} {y0} {x+18} {y0-30} M{x+36} {y0+30} Q{x+26} {y0} {x+18} {y0-30}" stroke="#5a4630" stroke-width="5" fill="none"/>')
    return "".join(o)

def _pneumato(r, y0, y1, n=70):
    return "".join(f'<path d="M{x} {y} l0 -{r.randint(14, 30)}" stroke="#6b5a44" stroke-width="5" stroke-linecap="round"/>'
                   for x, y in ((r.randint(0, W), r.randint(y0, y1)) for _ in range(n)))

def _sky(id_):
    return (f'<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fc3e4"/>'
            f'<stop offset=".7" stop-color="#d9ecef"/><stop offset="1" stop-color="#f3e7c6"/></linearGradient>')

def boat():
    """On a Sundarbans boat by day: mangrove walls across a wide brown creek, mudflat with breathing roots, wooden deck, blue rail, canopy."""
    r = random.Random(601)
    b = [f'<rect width="{W}" height="{H}" fill="url(#s6sky)"/>']
    b.append('<circle cx="640" cy="200" r="54" fill="#fff6d0"/><circle cx="640" cy="200" r="90" fill="#fff6d0" opacity=".3"/>')
    for x, y in ((140, 260), (420, 190)):
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="80" ry="24" fill="#fff" opacity=".8"/><ellipse cx="{x+40}" cy="{y-14}" rx="50" ry="22" fill="#fff" opacity=".8"/>')
    for x in (250, 300, 520):   # birds
        b.append(f'<path d="M{x} 330 q12 -12 24 0 q12 -12 24 0" stroke="#3a3a3a" stroke-width="3" fill="none"/>')
    b.append(_mangroves(r, 640))
    b.append(f'<path d="M0 660 Q200 640 420 668 T810 650 L810 720 L0 720 Z" fill="#8a7a66" stroke="#5a4a3a" stroke-width="3"/>')
    b.append(_pneumato(r, 670, 715, 60))
    b.append(f'<rect y="718" width="{W}" height="300" fill="#7f6a48"/>')
    for y in range(740, 1010, 30):
        b.append(f'<path d="M{(y*7)%240} {y} l120 0 M{(y*7)%240+380} {y+12} l100 0" stroke="#f1e2bd" stroke-opacity=".3" stroke-width="4"/>')
    # another boat far away
    b.append('<path d="M120 800 Q170 820 240 800 L226 818 L134 818 Z" fill="#3d6aa0" stroke="#2b1f24" stroke-width="3"/><path d="M160 800 L160 772 L210 772 L210 800" fill="#e8d9a8" stroke="#2b1f24" stroke-width="3"/>')
    # deck rail (blue) + deck
    b.append(f'<path d="M0 1000 L{W} 1000 M0 1046 L{W} 1046" stroke="#2f6fb0" stroke-width="12"/>')
    for x in range(20, W, 80): b.append(f'<path d="M{x} 1000 L{x} 1110" stroke="#2f6fb0" stroke-width="9"/>')
    b.append(f'<rect y="1110" width="{W}" height="330" fill="#b07a46" stroke="{INK}" stroke-width="5"/>')
    for y in range(1150, 1440, 44): b.append(f'<path d="M0 {y} L{W} {y}" stroke="#8e5f34" stroke-width="3"/>')
    # canopy posts + striped tarp
    b.append(f'<path d="M26 60 L26 1110 M784 60 L784 1110" stroke="#6a4a2a" stroke-width="16"/>')
    b.append(''.join(f'<path d="M{x} 0 L{x+60} 0 L{x+60} 84 Q{x+30} 100 {x} 84 Z" fill="{"#d8524b" if (x//60)%2 else "#f3e7c6"}" stroke="{INK}" stroke-width="3"/>' for x in range(-20, W, 60)))
    # life ring on the rail
    b.append('<circle cx="700" cy="1060" r="40" fill="none" stroke="#f06a2a" stroke-width="22"/><circle cx="700" cy="1060" r="40" fill="none" stroke="#fff" stroke-width="22" stroke-dasharray="16 47"/>')
    return B._wrap("".join(b), _sky("s6sky"))

def mud():
    """Close-up: grey mudflat with a fresh line of tiger pugmarks; trash caught in mangrove roots (bottles, slipper, net, chips packet)."""
    r = random.Random(602)
    b = [f'<rect width="{W}" height="{H}" fill="url(#s6sky)"/>']
    b.append(_mangroves(r, 520, 24, hmin=200, hmax=360))
    b.append(f'<path d="M0 540 L{W} 540 L{W} 1160 L0 1160 Z" fill="#8d8478"/>')
    for _ in range(40):
        x, y = r.randint(0, W), r.randint(560, 1140)
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{r.randint(20, 60)}" ry="{r.randint(4, 9)}" fill="#a39a8c" opacity=".55"/>')
    b.append(_pneumato(r, 580, 760, 70))
    # pugmarks: a diagonal trail down to the water
    def pug(x, y, s=1.0):
        return (f'<ellipse cx="{x}" cy="{y}" rx="{30*s:.0f}" ry="{26*s:.0f}" fill="#5f574c" stroke="#4a4339" stroke-width="3"/>'
                + "".join(f'<ellipse cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" rx="{11*s:.0f}" ry="{14*s:.0f}" fill="#5f574c" stroke="#4a4339" stroke-width="3"/>'
                          for dx, dy in ((-34, -34), (-12, -46), (12, -46), (34, -34))))
    for i, (x, y) in enumerate(((140, 640), (250, 700), (200, 790), (320, 860), (270, 960), (400, 1040), (350, 1130))):
        b.append(pug(x, y, 0.8 + i * 0.07))
    # roots on the right with trash
    for k in range(9):
        x = 560 + k * 30
        b.append(f'<path d="M{x} 560 Q{x-30} 820 {x-10+k*6} 1160" stroke="#5a4630" stroke-width="12" fill="none"/>')
    b.append('<path d="M520 1000 Q640 960 790 1010" stroke="#4f7f7a" stroke-width="5" fill="none" stroke-dasharray="4 6"/>'
             '<path d="M540 1030 Q650 980 800 1040" stroke="#4f7f7a" stroke-width="5" fill="none" stroke-dasharray="4 6"/>')
    b.append('<g transform="rotate(-25 600 1000)"><rect x="560" y="980" width="90" height="34" rx="12" fill="#cfe6f2" stroke="#2b1f24" stroke-width="4" opacity=".9"/><rect x="646" y="988" width="16" height="18" fill="#2f6fb0" stroke="#2b1f24" stroke-width="3"/></g>')
    b.append('<g transform="rotate(15 700 1060)"><rect x="660" y="1040" width="86" height="32" rx="12" fill="#d8f0e0" stroke="#2b1f24" stroke-width="4" opacity=".9"/><rect x="742" y="1048" width="14" height="16" fill="#e8243a" stroke="#2b1f24" stroke-width="3"/></g>')
    b.append('<ellipse cx="560" cy="1100" rx="56" ry="20" fill="#3a7ab0" stroke="#2b1f24" stroke-width="4"/><path d="M540 1094 Q560 1070 584 1094" stroke="#f3e7c6" stroke-width="6" fill="none"/>')
    # chips packet
    b.append(f'<g transform="rotate(-10 690 940)"><path d="M640 890 L740 884 L746 990 L646 996 Z" fill="#e8243a" stroke="#2b1f24" stroke-width="4"/>'
             f'<path d="M640 890 l10 -10 l10 10 l10 -10 l10 10 l10 -10 l10 10 l10 -10 l10 10 l10 -10 l10 4" stroke="#2b1f24" stroke-width="3" fill="#e8243a"/>'
             f'<circle cx="694" cy="944" r="20" fill="#ffb020" stroke="#2b1f24" stroke-width="3"/>'
             f'<text x="694" y="912" {F} font-size="15" fill="#fff" text-anchor="middle">TANGY</text><text x="694" y="986" {F} font-size="14" fill="#fff" text-anchor="middle">TOMATO</text></g>')
    # water at the bottom
    b.append(f'<rect y="1160" width="{W}" height="280" fill="#7f6a48"/>')
    for y in range(1180, 1440, 34): b.append(f'<path d="M{(y*5)%220} {y} l120 0 M{(y*5)%220+400} {y+10} l90 0" stroke="#f1e2bd" stroke-opacity=".3" stroke-width="4"/>')
    return B._wrap("".join(b), _sky("s6sky"))

def bhumi():
    """Illustration for the Bhumi Sukta: Mother Earth as a great green curve (hills, forests, rivers, fields, villages) under a rain cloud (Parjanya) and the sun."""
    r = random.Random(603)
    defs = ('<radialGradient id="s6glow" cx=".5" cy=".4" r=".7"><stop offset="0" stop-color="#ffe7a8"/><stop offset="1" stop-color="#e9a25a"/></radialGradient>'
            '<linearGradient id="s6earth" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6fae4a"/><stop offset="1" stop-color="#2f6a3a"/></linearGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#s6glow)"/>']
    b.append('<circle cx="620" cy="300" r="70" fill="#fff2b8" stroke="#e0a040" stroke-width="5"/>')
    b.append(''.join(f'<path d="M{620+100*__import__("math").cos(a/8*6.283):.0f} {300+100*__import__("math").sin(a/8*6.283):.0f} L{620+130*__import__("math").cos(a/8*6.283):.0f} {300+130*__import__("math").sin(a/8*6.283):.0f}" stroke="#f0b040" stroke-width="8" stroke-linecap="round"/>' for a in range(8)))
    # Parjanya: the rain cloud, with rain falling on the hills
    b.append('<g><ellipse cx="230" cy="330" rx="150" ry="70" fill="#7a8aa8" stroke="#2b1f24" stroke-width="5"/><ellipse cx="170" cy="290" rx="80" ry="60" fill="#8a9ab8" stroke="#2b1f24" stroke-width="5"/>'
             '<ellipse cx="290" cy="280" rx="90" ry="66" fill="#8a9ab8" stroke="#2b1f24" stroke-width="5"/><ellipse cx="230" cy="350" rx="140" ry="44" fill="#7a8aa8"/></g>')
    b.append(''.join(f'<path d="M{x} {420+(x*3)%40} l-14 60" stroke="#5a8ad0" stroke-width="5" stroke-linecap="round"/>' for x in range(110, 360, 26)))
    # the Earth: a huge curve
    b.append(f'<ellipse cx="405" cy="1650" rx="900" ry="1000" fill="url(#s6earth)" stroke="#2b1f24" stroke-width="6"/>')
    # hills + snowy peaks on the left
    b.append('<path d="M-20 760 L120 560 L200 660 L300 520 L420 720 Z" fill="#7a8a9a" stroke="#2b1f24" stroke-width="5"/><path d="M90 600 L120 560 L150 600 Z M270 560 L300 520 L330 560 Z" fill="#fff"/>')
    # forest on the right
    for k in range(12):
        x = 480 + k * 30 + r.randint(-6, 6); y = 700 + abs(k - 6) * 8
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="54" fill="{r.choice(("#2f6a3a", "#3f7f40", "#285a30"))}" stroke="#1d3a1f" stroke-width="3"/>')
    # a river winding down to the sea
    b.append('<path d="M300 720 Q360 820 300 900 Q240 1000 380 1080 Q520 1160 480 1440" stroke="#4aa0d8" stroke-width="34" fill="none"/>'
             '<path d="M300 720 Q360 820 300 900 Q240 1000 380 1080 Q520 1160 480 1440" stroke="#9ad0f0" stroke-width="8" fill="none"/>')
    # fields + village huts + a tiny family
    for y in range(860, 1000, 22): b.append(f'<path d="M540 {y} L760 {y+20}" stroke="#c8d86a" stroke-width="8"/>')
    for x, y in ((120, 900), (190, 940)):
        b.append(f'<rect x="{x}" y="{y}" width="60" height="44" fill="#d8a868" stroke="#2b1f24" stroke-width="4"/><path d="M{x-10} {y} L{x+30} {y-34} L{x+70} {y} Z" fill="#a8743a" stroke="#2b1f24" stroke-width="4"/>')
    for x, h in ((600, 60), (630, 44), (652, 36)):
        b.append(f'<circle cx="{x}" cy="{1080-h}" r="{h/5:.0f}" fill="#2b1f24"/><path d="M{x} {1080-h+h/5:.0f} L{x} 1080" stroke="#2b1f24" stroke-width="{max(4, h/8):.0f}"/>')
    # a tiger, tiny, in the forest edge (silhouette, far away)
    b.append('<path d="M700 770 q20 -16 50 -6 q14 -4 20 6 l-4 18 l-8 0 l0 -8 l-40 0 l0 8 l-8 0 Z" fill="#e08a2a" stroke="#2b1f24" stroke-width="3"/>')
    return B._wrap("".join(b), defs)

def plant():
    """Morning at the forest camp: fence, mud bank of the creek, a row of new mangrove saplings, sacks of collected trash, cardboard sign."""
    r = random.Random(604)
    b = [f'<rect width="{W}" height="{H}" fill="url(#s6sky)"/>']
    b.append(_mangroves(r, 560, 24))
    b.append(f'<rect y="580" width="{W}" height="200" fill="#7f6a48"/>')
    for y in range(600, 770, 30): b.append(f'<path d="M{(y*9)%260} {y} l120 0 M{(y*9)%260+400} {y+10} l90 0" stroke="#f1e2bd" stroke-opacity=".3" stroke-width="4"/>')
    b.append(f'<path d="M0 780 Q300 750 810 790 L810 1440 L0 1440 Z" fill="#8d8478" stroke="#5a4a3a" stroke-width="4"/>')
    for _ in range(30):
        x, y = r.randint(0, W), r.randint(800, 1420)
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{r.randint(20, 50)}" ry="{r.randint(4, 8)}" fill="#a39a8c" opacity=".5"/>')
    # row of saplings with stakes
    for i, x in enumerate(range(60, 780, 70)):
        y = 880 + (i % 2) * 18
        b.append(f'<path d="M{x} {y} L{x} {y-110}" stroke="#4f8a3a" stroke-width="7"/><path d="M{x} {y-100} q-30 -10 -34 -34 q26 4 34 30 M{x} {y-80} q30 -8 36 -32 q-28 6 -36 28" fill="#6fae4a" stroke="#2f6a3a" stroke-width="3"/>'
                 f'<path d="M{x+16} {y} L{x+16} {y-70}" stroke="#a8743a" stroke-width="5"/><ellipse cx="{x}" cy="{y+4}" rx="22" ry="7" fill="#5f574c"/>')
    # sacks of trash
    for x, y in ((90, 1000), (190, 1020)):
        b.append(f'<path d="M{x-46} {y+80} Q{x-56} {y} {x-20} {y-20} L{x+20} {y-20} Q{x+56} {y} {x+46} {y+80} Z" fill="#e0d8b8" stroke="#2b1f24" stroke-width="4"/><path d="M{x-24} {y-20} q24 -26 48 0" stroke="#2b1f24" stroke-width="4" fill="none"/>'
                 f'<rect x="{x-14}" y="{y-40}" width="20" height="40" rx="6" fill="#cfe6f2" stroke="#2b1f24" stroke-width="3" transform="rotate(20 {x} {y-20})"/>')
    # cardboard sign
    b.append(f'<path d="M640 1060 L640 960" stroke="#6a4a2a" stroke-width="10"/><rect x="530" y="900" width="230" height="90" rx="6" fill="#c9a86a" stroke="#2b1f24" stroke-width="5" transform="rotate(-4 645 945)"/>'
             f'<text x="645" y="938" {F} font-size="24" fill="#2b1f24" text-anchor="middle" transform="rotate(-4 645 945)">TIGER\'S NEW</text><text x="645" y="970" {F} font-size="24" fill="#2b1f24" text-anchor="middle" transform="rotate(-4 645 945)">NEIGHBOURS</text>')
    return B._wrap("".join(b), _sky("s6sky"))

SCENES = {"s6e01_boat": boat, "s6e01_mud": mud, "s6e01_bhumi": bhumi, "s6e01_plant": plant}

# Boatman: quiet old man with a towel on his shoulder (no lines).
_bm = C.make_adult2("#8a5a3a", "#d0d0d0", "#ece4cc", hairstyle="grey", moustache=True)
def boatman(expr="neutral", talk=False, blink=False, prop=None):
    s = _bm(expr, talk, blink, prop)
    towel = f'<path d="M300 440 C330 470 350 540 356 620 L316 620 C312 548 296 486 270 452 Z" fill="#d8524b" stroke="{INK}" stroke-width="4"/><path d="M290 470 L336 470 M300 500 L344 500" stroke="#f3e7c6" stroke-width="5"/>'
    i = s.rfind("</svg>")
    return s[:i] + towel + s[i:] if i > 0 else s
CHARS = {"s6e01_boatman": boatman}

def props(P, skin):
    o = []
    hand = C._hand
    if "s6e01_bottle" in P or "s6e01_bottle2" in P:
        kid = "s6e01_bottle2" in P
        o.append(f'<rect x="270" y="430" width="70" height="150" rx="16" fill="#3aa0a8" stroke="{INK}" stroke-width="4"/><rect x="284" y="410" width="42" height="26" rx="6" fill="#2a6a70" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="262" y="470" width="86" height="{70 if kid else 54}" rx="8" fill="#5ad06a" stroke="{INK}" stroke-width="3"/>'
                 f'<text x="305" y="492" {F} font-size="13" fill="#fff" text-anchor="middle">EARTH\'S</text><text x="305" y="508" {F} font-size="13" fill="#fff" text-anchor="middle">BIGGEST</text>'
                 f'<text x="305" y="522" {F} font-size="13" fill="#fff" text-anchor="middle">FAN</text>'
                 + (f'<text x="305" y="536" font-family="Kalam" font-weight="700" font-size="14" fill="#2b1f24" text-anchor="middle">+ KID</text>' if kid else '')
                 + '<circle cx="276" cy="478" r="3" fill="#fff"/><circle cx="336" cy="526" r="3" fill="#fff"/>' + hand(280, 560, skin))
    if "s6e01_packet" in P:
        o.append(f'<path d="M250 450 L340 444 L346 540 L256 546 Z" fill="#e8243a" stroke="{INK}" stroke-width="4"/><circle cx="298" cy="496" r="18" fill="#ffb020" stroke="{INK}" stroke-width="3"/>'
                 f'<text x="298" y="470" {F} font-size="13" fill="#fff" text-anchor="middle">TANGY</text><text x="298" y="534" {F} font-size="12" fill="#fff" text-anchor="middle">TOMATO</text>' + hand(262, 548, skin) + hand(340, 546, skin))
    if "s6e01_sapling" in P:
        o.append(f'<path d="M300 600 L300 380" stroke="#4f8a3a" stroke-width="9"/><path d="M300 400 q-40 -14 -46 -46 q36 6 46 40 M300 430 q40 -10 48 -44 q-36 8 -48 40" fill="#6fae4a" stroke="#2f6a3a" stroke-width="3"/>'
                 f'<ellipse cx="300" cy="560" rx="30" ry="14" fill="#5f574c" stroke="{INK}" stroke-width="3"/>' + hand(300, 540, skin))
    if "s6e01_sack" in P:
        o.append(f'<path d="M80 620 Q60 500 110 470 L190 470 Q230 500 210 620 Z" fill="#e0d8b8" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="120" y="430" width="24" height="50" rx="8" fill="#cfe6f2" stroke="{INK}" stroke-width="3" transform="rotate(-15 132 455)"/>'
                 f'<path d="M156 446 L196 440 L200 480 L160 486 Z" fill="#e8243a" stroke="{INK}" stroke-width="3"/>' + hand(150, 480, skin))
    if "s6e01_hat" in P:
        o.append(f'<ellipse cx="220" cy="150" rx="190" ry="40" fill="#e8c878" stroke="{INK}" stroke-width="5"/><path d="M120 150 C120 60 320 60 320 150 Z" fill="#e8c878" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M124 132 C180 118 260 118 316 132" stroke="#d8524b" stroke-width="12" fill="none"/>')
    if "s6e01_chat" in P:
        o.append(f'<rect x="140" y="440" width="160" height="150" rx="16" fill="#1a1a1a" stroke="{INK}" stroke-width="4"/><rect x="148" y="452" width="144" height="122" rx="6" fill="#ece5dd"/>'
                 f'<rect x="148" y="452" width="144" height="20" fill="#2e7d6b"/><text x="220" y="467" {F} font-size="12" fill="#fff" text-anchor="middle">Family (All)</text>'
                 f'<circle cx="272" cy="500" r="18" fill="#25d366"/><text x="272" y="506" {F} font-size="15" fill="#fff" text-anchor="middle">147</text>'
                 f'<rect x="156" y="484" width="96" height="18" rx="6" fill="#fff"/><text x="162" y="497" font-size="10" fill="#333">Lunch at OURS!!</text>'
                 f'<rect x="170" y="510" width="96" height="18" rx="6" fill="#d9fdd3"/><text x="176" y="523" font-size="10" fill="#333">No, OURS!!</text>'
                 f'<rect x="156" y="536" width="110" height="18" rx="6" fill="#fff"/><text x="162" y="549" font-size="10" fill="#333">Jamai Shashthi!!!</text>'
                 + hand(144, 580, skin) + hand(296, 580, skin))
    return "".join(o)

INDIC = {"Sundarbans": "/sˈʊndəɹbˌɑːnz/", "Jamai Shashthi": "/ʤˈɑːmaɪ ʃˈɔʃtiː/", "Bhumi": "भूमि", "Odisha": "ओडिशा", "tulsi": "तुलसी", "Jamai": "जामाई", "Shashthi": "षष्ठी"}
NAME = {"s6e01_boatman": "BOATMAN"}
COL = {"s6e01_boatman": (200, 120, 80)}
