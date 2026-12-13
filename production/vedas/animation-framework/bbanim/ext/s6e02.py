"""S6E2 Family Group Chat Peace Treaty: the exploding family group chat (big phone), Baby's detective wall of printed
messages, a cow licking her newborn calf (AV 3.30.1), the Jamai Shashthi floor lunch around Grandma's big chair
(spokes of a wheel, 3.30.6), the peace-treaty post with hearts. Prop: s6e02_phone (buzzing group chat)."""
from .. import backgrounds as B, characters as C
W, H, INK = B.W, B.H, B.INK
F = 'font-family="Baloo 2" font-weight="800"'
K = 'font-family="Kalam" font-weight="700"'

def _bubble(x, y, w, who, msg, mine=False, col="#2e7d6b"):
    fill = "#d9fdd3" if mine else "#ffffff"
    return (f'<rect x="{x}" y="{y}" width="{w}" height="74" rx="16" fill="{fill}" stroke="#b9b2a8" stroke-width="2"/>'
            f'<text x="{x+18}" y="{y+28}" {F} font-size="22" fill="{col}">{who}</text>'
            f'<text x="{x+18}" y="{y+58}" font-family="Baloo 2" font-weight="600" font-size="25" fill="#222">{msg}</text>')

def _phone_frame(title, sub, body, bg="#ece5dd"):
    """A huge phone filling the frame, WhatsApp-like group chat (no logos)."""
    b = [f'<rect width="{W}" height="{H}" fill="#f2c27a"/>']
    for k in range(9):
        b.append(f'<circle cx="{(k*137)%W}" cy="{140+(k*211)%1200}" r="{30+(k*13)%40}" fill="#f7d79c" opacity=".7"/>')
    b.append(f'<rect x="70" y="60" width="670" height="1320" rx="70" fill="#1b1b1b" stroke="{INK}" stroke-width="8"/>')
    b.append(f'<rect x="96" y="120" width="618" height="1200" rx="20" fill="{bg}"/>')
    b.append(f'<rect x="96" y="120" width="618" height="150" rx="20" fill="#2e7d6b"/><rect x="96" y="220" width="618" height="50" fill="#2e7d6b"/>')
    b.append(f'<circle cx="160" cy="200" r="38" fill="#f6d7a8" stroke="#fff" stroke-width="4"/><text x="160" y="214" {F} font-size="34" text-anchor="middle" fill="#2e7d6b">F</text>')
    b.append(f'<text x="216" y="196" {F} font-size="34" fill="#fff">{title}</text><text x="216" y="236" font-family="Baloo 2" font-weight="600" font-size="22" fill="#d6efe8">{sub}</text>')
    b.append(body)
    b.append(f'<rect x="96" y="1240" width="618" height="80" fill="#f4f1ec"/><rect x="120" y="1256" width="500" height="50" rx="25" fill="#fff" stroke="#ccc" stroke-width="2"/>'
             f'<circle cx="668" cy="1281" r="28" fill="#2e7d6b"/>')
    b.append(f'<rect x="330" y="80" width="150" height="20" rx="10" fill="#333"/>')
    return B._wrap("".join(b))

def chat():
    """The group chat at war: two aunts say the same thing, emojis, a fish-vs-goat vote, and 'Grandma left'."""
    o = []
    o.append(f'<rect x="300" y="290" width="210" height="36" rx="18" fill="#e1f2fb"/><text x="405" y="315" {F} font-size="20" fill="#556" text-anchor="middle">212 UNREAD</text>')
    o.append(_bubble(116, 345, 470, "Aunt Rina", "Ma, I'll do the lunch this year", col="#c0392b"))
    o.append(_bubble(116, 430, 470, "Aunt Mitu", "Ma, I'll do the lunch this year", col="#7b4bb7"))
    o.append(_bubble(116, 515, 480, "Aunt Rina", "Your flat is TOO FAR", col="#c0392b"))
    o.append(_bubble(116, 600, 540, "Aunt Mitu", "Your AC sounds like a helicopter", col="#7b4bb7"))
    o.append(f'<rect x="116" y="685" width="560" height="74" rx="16" fill="#fff" stroke="#b9b2a8" stroke-width="2"/>'
             f'<text x="134" y="713" {F} font-size="22" fill="#7b4bb7">Aunt Mitu</text>')
    for i in range(11):   # eleven angry faces
        x = 140 + i * 48
        o.append(f'<circle cx="{x}" cy="740" r="19" fill="#e8463a" stroke="#a42a20" stroke-width="2"/><path d="M{x-10} 733 l7 4 M{x+10} 733 l-7 4" stroke="#222" stroke-width="3"/>'
                 f'<path d="M{x-8} 749 q8 -7 16 0" stroke="#222" stroke-width="3" fill="none"/>')
    o.append(f'<rect x="116" y="770" width="380" height="130" rx="16" fill="#fff" stroke="#b9b2a8" stroke-width="2"/>'
             f'<text x="134" y="798" {F} font-size="22" fill="#1f7a3a">Uncle Bapi</text>'
             f'<text x="134" y="832" font-family="Baloo 2" font-weight="600" font-size="25" fill="#222">VOTE: fish or goat?</text>'
             f'<path d="M150 866 q30 -26 70 0 q-40 26 -70 0 Z M220 866 l20 -14 l0 28 Z" fill="#6aa8d8" stroke="{INK}" stroke-width="3"/>'
             f'<ellipse cx="360" cy="866" rx="34" ry="20" fill="#f1ece2" stroke="{INK}" stroke-width="3"/><circle cx="398" cy="852" r="14" fill="#f1ece2" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M392 840 l-6 -12 M404 840 l6 -12" stroke="{INK}" stroke-width="3"/>')
    o.append(_bubble(250, 915, 440, "Cousin Tito", "LOL family drama ep. 47", mine=True, col="#1f6fb0"))
    o.append(f'<rect x="250" y="1020" width="310" height="44" rx="22" fill="#e9e3d6"/><text x="405" y="1050" {F} font-size="25" fill="#7a7062" text-anchor="middle">Grandma left</text>')
    o.append(f'<path d="M150 1110 l0 0" />')
    return _phone_frame("Family (All) 47", "Rina, Mitu, Bapi, Tito, you +42", "".join(o))

def treaty():
    """Baby's peace-treaty post in the group chat, with hearts and Grandma back."""
    o = [f'<rect x="150" y="300" width="540" height="560" rx="18" fill="#fffdf4" stroke="#c9a24a" stroke-width="5"/>',
         f'<text x="420" y="350" {F} font-size="26" fill="#8a5a10" text-anchor="middle">FAMILY GROUP CHAT</text>',
         f'<text x="420" y="390" {F} font-size="38" fill="#8a2a10" text-anchor="middle">PEACE TREATY</text>',
         f'<path d="M190 410 L650 410" stroke="#c9a24a" stroke-width="3"/>']
    for i, t in enumerate(("1. One heart, one mind,", "    no hatred.", "2. No sister hates her sister.",
                           "3. Shared water, shared food:", "    lunch at GRANDMA'S!", "4. Grandma does NOT cook.")):
        o.append(f'<text x="180" y="{458 + i*52}" {K} font-size="29" fill="#2b1f24">{t}</text>')
    o.append(f'<text x="660" y="830" {K} font-size="27" fill="#1f6fb0" text-anchor="end">Signed, Baby (10)</text>')
    o.append(f'<circle cx="650" cy="785" r="10" fill="#e8463a"/>')
    # reactions
    o.append(f'<rect x="170" y="840" width="200" height="50" rx="25" fill="#fff" stroke="#ccc" stroke-width="2"/>')
    for i in range(3):
        x = 200 + i * 46
        o.append(f'<path d="M{x} 873 c-16 -12 -16 -28 0 -22 c16 -6 16 10 0 22 Z" fill="#e8243a"/>')
    o.append(f'<text x="335" y="876" {F} font-size="22" fill="#555">14</text>')
    o.append(f'<rect x="250" y="920" width="310" height="44" rx="22" fill="#e9e3d6"/><text x="405" y="950" {F} font-size="23" fill="#7a7062" text-anchor="middle">Baby added Grandma</text>')
    o.append(_bubble(116, 985, 520, "Grandma", "Good girl. I will frame it.", col="#a0522d"))
    o.append(_bubble(116, 1070, 560, "Aunt Mitu", "Didi, your fish and my mutton?", col="#7b4bb7"))
    o.append(_bubble(116, 1155, 520, "Aunt Rina", "Like old times. ❤", col="#c0392b"))
    return _phone_frame("Family (All) 47", "Grandma is typing...", "".join(o))

def wall():
    """Baby's detective wall: printed chat messages taped up, red string linking two identical first messages."""
    b = [f'<rect width="{W}" height="{H}" fill="#f0b676"/>', f'<rect y="1080" width="{W}" height="360" fill="#a86a43"/>',
         f'<path d="M0 1080 L810 1080" stroke="{INK}" stroke-width="5"/>']
    b.append(f'<rect x="40" y="150" width="730" height="760" fill="#c8a272" stroke="{INK}" stroke-width="7"/>')
    import random
    r = random.Random(62)
    pins = []
    for row in range(5):
        for col in range(4):
            x = 70 + col * 175 + r.randint(-10, 10); y = 180 + row * 140 + r.randint(-8, 8)
            if (row, col) in ((0, 0), (0, 3)): continue
            b.append(f'<g transform="rotate({r.randint(-6, 6)} {x+70} {y+50})"><rect x="{x}" y="{y}" width="140" height="100" fill="#fff" stroke="#999" stroke-width="2"/>'
                     + "".join(f'<path d="M{x+14} {y+26+k*20} L{x+14+r.randint(60, 112)} {y+26+k*20}" stroke="#888" stroke-width="5"/>' for k in range(3))
                     + (f'<circle cx="{x+110}" cy="{y+70}" r="14" fill="#e8463a"/>' if r.random() < .35 else '') + '</g>')
            pins.append((x + 70, y + 8))
    # the two identical first messages, big, highlighted
    for x, who, colr in ((70, "RINA", "#c0392b"), (580, "MITU", "#7b4bb7")):
        b.append(f'<rect x="{x}" y="175" width="160" height="120" fill="#fff59a" stroke="{INK}" stroke-width="4"/>'
                 f'<text x="{x+80}" y="208" {F} font-size="24" fill="{colr}" text-anchor="middle">{who}</text>'
                 f'<text x="{x+80}" y="240" {K} font-size="19" fill="#2b1f24" text-anchor="middle">I\'ll do the</text>'
                 f'<text x="{x+80}" y="266" {K} font-size="19" fill="#2b1f24" text-anchor="middle">lunch :)</text>')
    b.append(f'<path d="M230 230 Q405 300 580 230" stroke="#d01818" stroke-width="5" fill="none"/>')
    b.append(f'<text x="405" y="330" {K} font-size="34" fill="#d01818" text-anchor="middle">SAME?!</text>')
    for (x, y) in pins[::3]:
        b.append(f'<path d="M{x} {y} L405 600" stroke="#d01818" stroke-width="3" opacity=".7"/>')
    b.append(f'<circle cx="405" cy="600" r="12" fill="#d01818" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<rect x="20" y="960" width="780" height="300" rx="24" fill="#4f6fbf" stroke="{INK}" stroke-width="6"/><rect x="20" y="900" width="780" height="90" rx="20" fill="#e9e1f2" stroke="{INK}" stroke-width="6"/>')
    return B._wrap("".join(b))

def cowcalf():
    """Story scene for AV 3.30.1: a village at golden dusk, a cow licking her newborn calf, huts, a well and a wheel."""
    b = [f'<rect width="{W}" height="{H}" fill="url(#s6e02sky)"/>']
    b.append('<circle cx="600" cy="360" r="80" fill="#fff0b8"/><circle cx="600" cy="360" r="140" fill="#fff0b8" opacity=".25"/>')
    b.append(f'<path d="M0 640 Q200 560 420 620 T810 600 L810 760 L0 760 Z" fill="#a9b86a"/>')
    for x in (90, 250):   # huts
        b.append(f'<rect x="{x}" y="560" width="120" height="100" fill="#c98f5a" stroke="{INK}" stroke-width="4"/><path d="M{x-20} 566 L{x+60} 490 L{x+140} 566 Z" fill="#d9b25a" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="{x+44}" y="600" width="32" height="60" fill="#5a3a20"/>')
    b.append(f'<rect y="700" width="{W}" height="740" fill="#8fae55"/>')
    for k in range(40):
        x, y = (k * 97) % W, 720 + (k * 53) % 700
        b.append(f'<path d="M{x} {y} l6 -18 l6 18" stroke="#6f8f3a" stroke-width="3" fill="none"/>')
    # cow (lying, side view)
    b.append(f'<ellipse cx="420" cy="960" rx="210" ry="110" fill="#f4ecdc" stroke="{INK}" stroke-width="6"/>'
             f'<ellipse cx="360" cy="930" rx="60" ry="40" fill="#8a5a3a" opacity=".85"/><ellipse cx="500" cy="990" rx="50" ry="30" fill="#8a5a3a" opacity=".85"/>'
             f'<path d="M260 1040 l-10 40 l40 0 M560 1050 l10 34 l-40 0" stroke="{INK}" stroke-width="6" fill="#f4ecdc"/>'
             f'<path d="M620 960 q20 80 -30 120" stroke="{INK}" stroke-width="6" fill="none"/><circle cx="590" cy="1084" r="12" fill="#8a5a3a"/>')
    # cow head bending to calf
    b.append(f'<g transform="rotate(25 230 900)"><ellipse cx="200" cy="900" rx="70" ry="52" fill="#f4ecdc" stroke="{INK}" stroke-width="6"/>'
             f'<ellipse cx="150" cy="920" rx="34" ry="28" fill="#f2b5a8" stroke="{INK}" stroke-width="5"/><circle cx="215" cy="880" r="8" fill="{INK}"/>'
             f'<path d="M240 860 q20 -40 50 -40 M200 852 q-6 -40 -36 -48" stroke="#d9c79a" stroke-width="12" stroke-linecap="round" fill="none"/>'
             f'<path d="M250 880 l40 -10 l-20 30 Z" fill="#f4ecdc" stroke="{INK}" stroke-width="4"/></g>')
    # tongue licking
    b.append(f'<path d="M150 970 q-10 20 6 34" stroke="#e8607a" stroke-width="12" stroke-linecap="round" fill="none"/>')
    # calf
    b.append(f'<ellipse cx="160" cy="1110" rx="100" ry="60" fill="#c88a5a" stroke="{INK}" stroke-width="6"/>'
             f'<ellipse cx="150" cy="1030" rx="44" ry="36" fill="#c88a5a" stroke="{INK}" stroke-width="5"/><circle cx="136" cy="1024" r="6" fill="{INK}"/>'
             f'<path d="M180 1010 q20 -10 30 4" stroke="{INK}" stroke-width="5" fill="#c88a5a"/><path d="M110 1150 l-6 40 M200 1160 l6 36" stroke="{INK}" stroke-width="10"/>')
    # hearts
    for x, y, s in ((120, 800, 1.0), (280, 760, 0.7), (60, 900, 0.6)):
        b.append(f'<path d="M{x} {y} c-{30*s} -{24*s} -{30*s} -{56*s} 0 -{44*s} c{30*s} -{12*s} {30*s} {20*s} 0 {44*s} Z" fill="#e8463a" opacity=".85"/>')
    # cart wheel against a hut (spokes, verse 6)
    b.append(f'<circle cx="700" cy="760" r="70" fill="none" stroke="#6a4a2a" stroke-width="10"/><circle cx="700" cy="760" r="12" fill="#6a4a2a"/>'
             + "".join(f'<path d="M700 760 L{700+70*__import__("math").cos(a*0.5236):.0f} {760+70*__import__("math").sin(a*0.5236):.0f}" stroke="#6a4a2a" stroke-width="6"/>' for a in range(12)))
    sky = ('<linearGradient id="s6e02sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3a35a"/>'
           '<stop offset=".6" stop-color="#ffd59a"/><stop offset="1" stop-color="#ffe9c0"/></linearGradient>')
    return B._wrap("".join(b), sky)

def lunch():
    """Jamai Shashthi lunch at Grandma's: Grandma in a big chair at the back, banana leaves in a ring on the floor like spokes."""
    import math
    b = [f'<rect width="{W}" height="{H}" fill="#f3d9a8"/>', f'<rect y="760" width="{W}" height="680" fill="#c9824e"/>',
         f'<path d="M0 760 L810 760" stroke="{INK}" stroke-width="5"/>']
    # window, photo, garland
    b.append(f'<rect x="80" y="240" width="200" height="260" fill="#bfe3f2" stroke="{INK}" stroke-width="7"/><path d="M180 240 L180 500 M80 370 L280 370" stroke="#e7d2a8" stroke-width="8"/>')
    b.append(''.join(f'<circle cx="{60+k*36}" cy="{170+12*math.sin(k*0.8):.0f}" r="12" fill="{"#f39c12" if k%2 else "#f1c40f"}"/>' for k in range(21)))
    # Grandma's big chair with Grandma
    b.append(f'<path d="M300 330 Q405 240 510 330 L520 720 L290 720 Z" fill="#8e3b2e" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="270" y="600" width="270" height="60" rx="16" fill="#a8483a" stroke="{INK}" stroke-width="5"/>')
    b.append(f'<path d="M330 720 Q330 520 405 500 Q480 520 480 720 Z" fill="#f7f3ea" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M336 690 L474 690" stroke="#c0392b" stroke-width="8"/>'
             f'<circle cx="405" cy="450" r="56" fill="#c98f63" stroke="{INK}" stroke-width="5"/><path d="M350 440 Q405 370 460 440 Q460 400 405 392 Q350 400 350 440 Z" fill="#e6e2da" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="385" cy="450" r="16" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="425" cy="450" r="16" fill="none" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M385 480 Q405 494 425 480" stroke="{INK}" stroke-width="4" fill="none"/>'
             f'<path d="M370 560 l-20 60 M440 560 l20 60" stroke="#c98f63" stroke-width="22" stroke-linecap="round"/>')
    # ring of banana leaves (spokes) around a central brass pot
    cx, cy = 405, 960
    for k in range(10):
        a = k * math.pi / 5
        x, y = cx + 270 * math.cos(a), cy + 120 * math.sin(a)
        deg = math.degrees(a)
        b.append(f'<g transform="rotate({deg:.0f} {x:.0f} {y:.0f})"><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="70" ry="26" fill="#3f9a3a" stroke="#1f5a1f" stroke-width="3"/>'
                 f'<path d="M{x-66:.0f} {y:.0f} L{x+66:.0f} {y:.0f}" stroke="#a6d96a" stroke-width="3"/></g>'
                 f'<circle cx="{x-10:.0f}" cy="{y-4:.0f}" r="12" fill="#fff8e8"/><ellipse cx="{x+18:.0f}" cy="{y:.0f}" rx="14" ry="8" fill="#e0a030"/>')
        b.append(f'<path d="M{cx} {cy} L{x:.0f} {y:.0f}" stroke="#b07040" stroke-width="3" opacity=".5"/>')
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="70" ry="34" fill="#d9a63a" stroke="{INK}" stroke-width="5"/><ellipse cx="{cx}" cy="{cy-10}" rx="52" ry="18" fill="#f4e3c0"/>')
    b.append(f'<rect x="300" y="770" width="210" height="44" rx="10" fill="#fffdf4" stroke="#c9a24a" stroke-width="4"/>'
             f'<text x="405" y="800" {F} font-size="22" fill="#8a2a10" text-anchor="middle">PEACE TREATY (framed)</text>')
    return B._wrap("".join(b))

SCENES = {"s6e02_chat": chat, "s6e02_treaty": treaty, "s6e02_wall": wall, "s6e02_cowcalf": cowcalf, "s6e02_lunch": lunch}

def props(P, skin):
    o = []
    if "s6e02_phone" in P:   # Baby's phone showing the buzzing chat
        o.append(f'<rect x="140" y="430" width="160" height="170" rx="16" fill="#1a1a1a" stroke="{INK}" stroke-width="4"/><rect x="148" y="442" width="144" height="146" rx="6" fill="#ece5dd"/>'
                 f'<rect x="148" y="442" width="144" height="22" fill="#2e7d6b"/><text x="220" y="458" {F} font-size="12" fill="#fff" text-anchor="middle">Family (All)</text>'
                 f'<circle cx="270" cy="490" r="18" fill="#25d366"/><text x="270" y="496" {F} font-size="14" fill="#fff" text-anchor="middle">212</text>'
                 f'<rect x="156" y="476" width="92" height="18" rx="6" fill="#fff"/><rect x="170" y="502" width="96" height="18" rx="6" fill="#d9fdd3"/>'
                 f'<rect x="156" y="528" width="110" height="18" rx="6" fill="#fff"/><rect x="176" y="554" width="90" height="18" rx="6" fill="#d9fdd3"/>'
                 f'<path d="M128 470 l-14 -6 M128 500 l-16 0 M312 470 l14 -6 M312 500 l16 0" stroke="#e8463a" stroke-width="4" stroke-linecap="round"/>'
                 + C._hand(144, 590, skin) + C._hand(296, 590, skin))
    return "".join(o)

INDIC = {"Jamai Shashthi": "/ʤˈɑːmaɪ ʃˈɔʃtiː/", "Sundarbans": "/sˈʊndəɹbˌɑːnz/"}
