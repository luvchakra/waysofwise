"""S5E4 Graduation Day: the school hall on Prize Day (stage with PRIZE DAY banner, marigold garlands, rows of audience
heads), the forest school farewell (teacher at the gate, students leaving with bundles at dawn), the teacher's list on
a palm leaf, and the four "devo bhava" circles (mother, father, teacher, guest). Props: Baby's blank speech sheet, her
finished two-page speech, Ma's plate of orange segments. No new voices."""
import math
from .. import backgrounds as B
from .. import characters as C

INK = B.INK
W, H = B.W, B.H
F8 = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
KAL = 'font-family="Kalam" font-weight="700" text-anchor="middle"'


def _marigolds(y, x0=0, x1=810, sag=40):
    o = []
    n = 22
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        yy = y + sag * math.sin(t * math.pi)
        col = "#ff9a1a" if i % 2 else "#ffc21a"
        o.append(f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="15" fill="{col}" stroke="#b8600a" stroke-width="2"/>')
    return "".join(o)


def hall():
    """Prize Day stage: the school stage with a PRIZE DAY banner, marigold garlands, a trophy table, and the backs of
    the audience's heads along the bottom."""
    s = B.SCENES["stage"]()
    s = s.replace("SCHOOL FEST", "PRIZE DAY")
    o = [_marigolds(110, 0, 810, 30), _marigolds(250, 160, 650, 24)]
    # trophy table, stage right
    o.append(f'<rect x="410" y="900" width="200" height="100" fill="#fbf6e6" stroke="{INK}" stroke-width="4"/>')
    for k, x in enumerate((445, 510, 575)):
        hgt = (70, 96, 64)[k]
        o.append(f'<path d="M{x-18} {900-hgt} L{x+18} {900-hgt} L{x+10} {900-hgt+40} L{x-10} {900-hgt+40} Z" fill="#ffd23a" stroke="{INK}" stroke-width="3"/>'
                 f'<rect x="{x-6}" y="{900-hgt+40}" width="12" height="{hgt-52}" fill="#e8b020" stroke="{INK}" stroke-width="2"/>'
                 f'<rect x="{x-16}" y="888" width="32" height="12" fill="#8a5a2a" stroke="{INK}" stroke-width="2"/>')
    # audience heads (backs), two rows
    for row, (y, r, col) in enumerate(((1250, 46, "#2a1a14"), (1360, 52, "#1a120e"))):
        for i in range(9):
            x = 30 + i * 95 + (47 if row else 0)
            o.append(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r+6}" fill="{col}" stroke="{INK}" stroke-width="3"/>'
                     f'<path d="M{x-r-10} {y+r+70} Q{x} {y+r-10} {x+r+10} {y+r+70} Z" fill="#4a5a8a" stroke="{INK}" stroke-width="3"/>')
    return s.replace("</svg>", "".join(o) + "</svg>")


def ashram():
    """Long ago, at dawn: a forest school. A thatched hut and a fire, the old teacher at the gate with a raised hand,
    and three students with cloth bundles walking away down a path under big trees."""
    defs = ('<linearGradient id="asky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7c87a"/>'
            '<stop offset=".55" stop-color="#f4a46a"/><stop offset="1" stop-color="#c97a5a"/></linearGradient>')
    o = [f'<rect width="{W}" height="{H}" fill="url(#asky)"/>',
         '<circle cx="560" cy="420" r="90" fill="#fff0b8" opacity=".9"/>']
    # far hills
    o.append('<path d="M0 640 Q200 520 420 600 T810 560 L810 760 L0 760 Z" fill="#a8785a" opacity=".7"/>')
    # ground
    o.append(f'<path d="M0 700 L810 700 L810 1440 L0 1440 Z" fill="#7a8a4a"/>')
    # path winding away
    o.append(f'<path d="M260 1440 C300 1200 380 1000 430 860 C450 800 470 760 480 720 L520 720 C520 770 520 820 510 870 C480 1010 470 1200 560 1440 Z" fill="#d8b888" stroke="#8a6a4a" stroke-width="3"/>')
    # big trees
    for (x, y, k) in ((90, 560, 1.4), (720, 600, 1.2), (190, 650, 0.9)):
        o.append(f'<rect x="{x-14*k}" y="{y}" width="{28*k}" height="{260*k}" fill="#6a4a2a" stroke="{INK}" stroke-width="4"/>'
                 f'<circle cx="{x}" cy="{y-20*k}" r="{110*k}" fill="#4a7a3a" stroke="{INK}" stroke-width="4"/>'
                 f'<circle cx="{x-60*k}" cy="{y+30*k}" r="{70*k}" fill="#5a8a42" stroke="{INK}" stroke-width="4"/>'
                 f'<circle cx="{x+60*k}" cy="{y+20*k}" r="{76*k}" fill="#5a8a42" stroke="{INK}" stroke-width="4"/>')
    # thatched hut, left
    o.append(f'<rect x="60" y="900" width="240" height="180" fill="#c8a070" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M30 910 L180 780 L330 910 Z" fill="#b8903a" stroke="{INK}" stroke-width="5"/>'
             + "".join(f'<path d="M{60+k*30} {900-(k if k < 5 else 10-k)*22} L{50+k*30} 914" stroke="#8a6a2a" stroke-width="3"/>' for k in range(10))
             + f'<rect x="150" y="970" width="60" height="110" fill="#5a3a20" stroke="{INK}" stroke-width="4"/>')
    # little fire
    o.append(f'<ellipse cx="380" cy="1120" rx="50" ry="14" fill="#5a3a20"/><path d="M360 1120 Q370 1070 380 1050 Q392 1070 400 1120 Z" fill="#ff9f1c" stroke="#c8601a" stroke-width="2"/>')
    # gate posts
    o.append(f'<rect x="560" y="980" width="22" height="200" fill="#8a5a2a" stroke="{INK}" stroke-width="4"/><rect x="700" y="980" width="22" height="200" fill="#8a5a2a" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M548 986 L734 986" stroke="#8a5a2a" stroke-width="16"/><path d="M548 986 L734 986" stroke="{INK}" stroke-width="3" opacity=".4"/>')
    # the teacher at the gate: white robe, white beard, raised hand
    tx, ty = 640, 1120
    o.append(f'<path d="M{tx-60} {ty+170} Q{tx-52} {ty} {tx} {ty-8} Q{tx+52} {ty} {tx+60} {ty+170} Z" fill="#fbf6e6" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M{tx-50} {ty+20} L{tx+40} {ty+120}" stroke="#e8a03a" stroke-width="10"/>'
             f'<circle cx="{tx}" cy="{ty-46}" r="40" fill="#b8805a" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M{tx-30} {ty-40} Q{tx} {ty+20} {tx+30} {ty-40} Q{tx} {ty-20} {tx-30} {ty-40} Z" fill="#f4f1ea" stroke="{INK}" stroke-width="3"/>'
             f'<ellipse cx="{tx}" cy="{ty-84}" rx="22" ry="14" fill="#f4f1ea" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M{tx-50} {ty+40} L{tx-110} {ty-40}" stroke="#b8805a" stroke-width="16" stroke-linecap="round"/>'
             f'<circle cx="{tx-114}" cy="{ty-48}" r="14" fill="#b8805a" stroke="{INK}" stroke-width="3"/>')
    # three students walking away up the path (small, getting smaller), each with a bundle on a stick
    for (x, y, k) in ((470, 900, 0.7), (450, 800, 0.55), (488, 740, 0.42)):
        o.append(f'<path d="M{x-24*k} {y+90*k} L{x-20*k} {y} L{x+20*k} {y} L{x+24*k} {y+90*k} Z" fill="#fbf2dc" stroke="{INK}" stroke-width="3"/>'
                 f'<circle cx="{x}" cy="{y-20*k}" r="{20*k}" fill="#3a2420" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M{x+10*k} {y+10*k} L{x+50*k} {y-50*k}" stroke="#6a4a2a" stroke-width="{5*k+1}"/>'
                 f'<circle cx="{x+54*k}" cy="{y-58*k}" r="{16*k}" fill="#d84a3a" stroke="{INK}" stroke-width="2"/>')
    # birds
    for (x, y) in ((300, 300), (340, 280), (380, 320)):
        o.append(f'<path d="M{x-14} {y} q14 -12 14 0 q0 -12 14 0" stroke="{INK}" stroke-width="3" fill="none"/>')
    return B._wrap("".join(o), defs)


def _leaf(o, y, h):
    o.append(f'<path d="M80 {y} Q405 {y-24} 730 {y} L730 {y+h} Q405 {y+h-24} 80 {y+h} Z" fill="#e8d29a" stroke="#8a6a3a" stroke-width="5"/>')
    for k in range(1, 4):
        o.append(f'<path d="M100 {y+k*h/4} Q405 {y+k*h/4-22} 710 {y+k*h/4}" stroke="#c8b07a" stroke-width="2" fill="none"/>')
    o.append(f'<circle cx="108" cy="{y+h/2-8}" r="9" fill="#5a3a1a"/><circle cx="702" cy="{y+h/2-8}" r="9" fill="#5a3a1a"/>')


def palmlist():
    """The oldest graduation speech, as a list on a palm-leaf bundle: SPEAK THE TRUTH / DO WHAT IS RIGHT /
    NEVER STOP LEARNING, with a lamp glowing beside it."""
    defs = ('<radialGradient id="pl" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#5a3a6a"/>'
            '<stop offset="1" stop-color="#1e1430"/></radialGradient>')
    o = [f'<rect width="{W}" height="{H}" fill="url(#pl)"/>']
    for i in range(30):
        o.append(f'<circle cx="{(i*137)%W}" cy="{(i*97)%600}" r="{1+(i%3)}" fill="#fff" opacity=".5"/>')
    o.append(f'<text x="405" y="600" {F8} font-size="34" fill="#ffd86a">THE TEACHER\'S FAREWELL</text>')
    lines = (("SPEAK THE TRUTH", "#8a2a1a"), ("DO WHAT IS RIGHT", "#2a5a2a"), ("NEVER STOP LEARNING", "#2a3a8a"))
    for i, (t, col) in enumerate(lines):
        y = 640 + i * 150
        _leaf(o, y, 120)
        o.append(f'<text x="405" y="{y+76}" {KAL} font-size="48" fill="{col}">{t}</text>')
    # lamp
    o.append('<circle cx="405" cy="1150" r="90" fill="#ffd86a" opacity=".22"/>'
             f'<path d="M345 1160 Q405 1200 465 1160 Q435 1146 405 1148 Q375 1146 345 1160 Z" fill="#c9643a" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M430 1150 q-12 -18 0 -44 q12 26 0 44 Z" fill="#ffb02a" stroke="#d8641a" stroke-width="2"/>')
    return B._wrap("".join(o), defs)


def _icon(kind, cx, cy):
    o = []
    if kind == "mother":
        o.append(f'<circle cx="{cx}" cy="{cy-18}" r="30" fill="#c98d60" stroke="{INK}" stroke-width="3"/><path d="M{cx-34} {cy-26} Q{cx} {cy-70} {cx+34} {cy-26} L{cx+40} {cy+30} L{cx+20} {cy-6} Q{cx} {cy-50} {cx-20} {cy-6} L{cx-40} {cy+30} Z" fill="#2a1a14"/>'
                 f'<circle cx="{cx}" cy="{cy-30}" r="5" fill="#d8282a"/><path d="M{cx-44} {cy+60} Q{cx} {cy+6} {cx+44} {cy+60} Z" fill="#d84a7a" stroke="{INK}" stroke-width="3"/>')
    elif kind == "father":
        o.append(f'<circle cx="{cx}" cy="{cy-18}" r="30" fill="#b8805a" stroke="{INK}" stroke-width="3"/><path d="M{cx-30} {cy-28} Q{cx} {cy-64} {cx+30} {cy-28} Z" fill="#2a1a14"/>'
                 f'<rect x="{cx-18}" y="{cy-24}" width="14" height="10" rx="3" fill="none" stroke="{INK}" stroke-width="3"/><rect x="{cx+4}" y="{cy-24}" width="14" height="10" rx="3" fill="none" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M{cx-44} {cy+60} Q{cx} {cy+6} {cx+44} {cy+60} Z" fill="#3a6a9a" stroke="{INK}" stroke-width="3"/>')
    elif kind == "teacher":
        o.append(f'<rect x="{cx-50}" y="{cy-50}" width="100" height="64" fill="#2a5a3a" stroke="#6a4a2a" stroke-width="6"/>'
                 f'<text x="{cx}" y="{cy-10}" {KAL} font-size="22" fill="#fff">A B C</text><path d="M{cx-30} {cy+30} L{cx+30} {cy+30} L{cx+40} {cy+60} L{cx-40} {cy+60} Z" fill="#fbf6e6" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M{cx-40} {cy+60} L{cx} {cy+44} L{cx+40} {cy+60}" stroke="{INK}" stroke-width="3" fill="none"/>')
    else:  # guest: open door + tiffin box
        o.append(f'<rect x="{cx-40}" y="{cy-56}" width="80" height="112" fill="#8a5a3a" stroke="{INK}" stroke-width="4"/><path d="M{cx-40} {cy-56} L{cx-6} {cy-44} L{cx-6} {cy+68} L{cx-40} {cy+56} Z" fill="#a8744a" stroke="{INK}" stroke-width="3"/>'
                 f'<rect x="{cx+2}" y="{cy}" width="44" height="36" rx="6" fill="#c8ccd4" stroke="{INK}" stroke-width="3"/><path d="M{cx+2} {cy+14} L{cx+46} {cy+14}" stroke="{INK}" stroke-width="2"/>')
    return "".join(o)


def devo():
    """The four 'devo bhava' circles in a glowing ring: MOTHER, FATHER, TEACHER, GUEST, each with a little picture,
    and a lamp in the middle."""
    defs = ('<radialGradient id="dg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff2b0" stop-opacity=".9"/>'
            '<stop offset="1" stop-color="#ff9a2a" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="dsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1a4a"/><stop offset="1" stop-color="#6a3a5a"/></linearGradient>')
    o = [f'<rect width="{W}" height="{H}" fill="url(#dsky)"/>']
    for i in range(36):
        o.append(f'<circle cx="{(i*151)%W}" cy="{(i*83)%H}" r="{1+(i%3)}" fill="#fff" opacity=".5"/>')
    cx, cy = 405, 830
    o.append(f'<circle cx="{cx}" cy="{cy}" r="340" fill="url(#dg)"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="196" fill="none" stroke="#ffd86a" stroke-width="4" stroke-dasharray="10 12"/>')
    spots = (("mother", "MOTHER", cx, cy - 196), ("father", "FATHER", cx + 220, cy), ("teacher", "TEACHER", cx, cy + 196), ("guest", "GUEST", cx - 220, cy))
    for kind, label, x, y in spots:
        o.append(f'<circle cx="{x}" cy="{y}" r="104" fill="#fbf2dc" stroke="#e8a03a" stroke-width="8"/>')
        o.append(_icon(kind, x, y - 10))
        o.append(f'<rect x="{x-84}" y="{y+62}" width="168" height="40" rx="10" fill="#c8402a" stroke="{INK}" stroke-width="3"/>'
                 f'<text x="{x}" y="{y+92}" {F8} font-size="26" fill="#fff6c8">{label}</text>')
    o.append(f'<path d="M{cx-50} {cy+20} Q{cx} {cy+60} {cx+50} {cy+20} Q{cx+24} {cy+6} {cx} {cy+8} Q{cx-24} {cy+6} {cx-50} {cy+20} Z" fill="#c9643a" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M{cx+20} {cy+10} q-14 -22 0 -56 q14 34 0 56 Z" fill="#ffb02a" stroke="#d8641a" stroke-width="2"/>')
    
    return B._wrap("".join(o), defs)


SCENES = {"s5e04_hall": hall, "s5e04_ashram": ashram, "s5e04_list": palmlist, "s5e04_devo": devo}


def props(P, skin):
    o = []
    if "s5e04_page" in P:   # the blank speech sheet, one crossed-out line, a chewed pen
        o.append(f'<g transform="rotate(-6 300 500)"><rect x="210" y="400" width="180" height="200" fill="#fdfdf8" stroke="{INK}" stroke-width="4"/>'
                 f'<text x="300" y="434" {KAL} font-size="16" fill="#2a3a8a">CLASS 5 FAREWELL</text><text x="300" y="454" {KAL} font-size="16" fill="#2a3a8a">SPEECH</text>'
                 f'<path d="M226 486 L374 486" stroke="#8a8aa0" stroke-width="3"/><path d="M222 490 L378 480" stroke="#d8282a" stroke-width="4"/></g>'
                 f'<path d="M380 470 L420 400" stroke="#2a6ad8" stroke-width="8" stroke-linecap="round"/>'
                 + C._hand(380, 476, skin))
    if "s5e04_speech" in P:   # two finished pages, full of short lines
        for k, (dx, r) in enumerate(((-14, -8), (14, 4))):
            o.append(f'<g transform="rotate({r} {300+dx} 500)"><rect x="{214+dx}" y="400" width="172" height="200" fill="#fdfdf8" stroke="{INK}" stroke-width="4"/>'
                     + "".join(f'<path d="M{230+dx} {426+j*22} L{(360 if j % 3 else 330)+dx} {426+j*22}" stroke="#2a3a8a" stroke-width="3"/>' for j in range(8))
                     + '</g>')
        o.append(C._hand(220, 560, skin) + C._hand(380, 560, skin))
    if "s5e04_orange" in P:   # a steel plate of peeled orange segments
        o.append(f'<ellipse cx="300" cy="540" rx="90" ry="22" fill="#d8dce4" stroke="{INK}" stroke-width="4"/>')
        for k in range(7):
            a = k * math.pi * 2 / 7
            x, y = 300 + 42 * math.cos(a), 532 + 10 * math.sin(a)
            o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="16" ry="10" fill="#ff9a2a" stroke="#c8601a" stroke-width="2" transform="rotate({k*51} {x:.0f} {y:.0f})"/>')
        o.append(f'<path d="M370 520 q30 -20 50 -6 q-20 4 -30 20" fill="#ff8a1a" stroke="#c8601a" stroke-width="2"/>')
        o.append(C._hand(220, 560, skin) + C._hand(380, 560, skin))
    return "".join(o)


# Sanskrit on Kokoro speakers (Baba, Baby, narrator). Ma (edge en-IN) says the devo bhava lines natively.
INDIC = {
    "Taittiriya": "/tˈaɪtɪɾˈiːjə/",
    "Satyam vada": "/sˈʌtjəm vˈʌdɑː/",
    "Dharmam chara": "/dˈʌɾməm ʧˈʌɾə/",
    "Svadhyayan ma pramadah": "/svɑːdjˈɑːjɑːn mˈɑː pɾˈʌmədəh/",
    "Atithi devo bhava": "/ˈʌtɪti dˈeːvoː bˈʌvɑː/",
}
