"""S4E4 The Boy Who Told the Truth About His Dad (Chandogya Upanishad 4.4-4.9).
New: Aditya (Baby's classmate, speaking), the school form close-ups, Jabala's hut, Gautama's forest school,
Satyakama with the cows and his four teachers (bull, fire, swan, water bird), and Satyakama's return."""
import random
from .. import backgrounds as B, characters as C, voice as V

W, H, INK = B.W, B.H, B.INK

# ---------------- cast ----------------
# Aditya, Class 5: quiet boy, side-parted hair, pale blue school shirt with a navy tie.
_tie = ('<path d="M184 440 L220 474 L256 440" fill="none" stroke="#2b1f24" stroke-width="4"/>'
        '<path d="M212 472 L228 472 L238 590 L220 610 L202 590 Z" fill="#1f2f5a" stroke="#2b1f24" stroke-width="3"/>')
aditya = C.make_kid("#9a6644", "#161012", "#a9c9e8", "side", _tie)
CHARS = {"s4e04_aditya": aditya}
NAME = {"s4e04_aditya": "ADITYA"}
COL = {"s4e04_aditya": (140, 200, 250)}
# A distinct boy's voice: nobody else uses am_liam (Rohan am_echo 1.2, Arjun am_puck, Maitra am_michael).
VOICES = {"s4e04_aditya": dict(voice="am_liam", speed=0.96, pitch=1.24, eq=V._EQB, gain_db=0)}
V.ENGLISH_KOKORO.add("s4e04_aditya")   # this render only: plain v for Hindi ʋ, like the other English Kokoro boys
# Names keep their inner and final -a (Hindi G2P would say "Satyakaam", "Gautam").
# Whisper (en) grid 2026-12-12 on Baba, Baby, narrator, Aditya: Satyakama and Jabala are clearest with the plain
# English phonemiser (every /ipa/ variant was misheard on some voice), so only gotra gets an override.
INDIC = {"gotra": "/ɡˈoːtɾə/",
         "roti": "रोटी"}   # render 2026-12-14: English phonemiser said "row-dee"; Hindi G2P gives ro-tee (rotis -> ro-teez)


def props(P, skin):
    o = []
    if "s4e04_form" in P:     # the admission form, held in both hands
        o.append(f'<g transform="rotate(-4 220 520)"><rect x="120" y="430" width="200" height="180" rx="4" fill="#fffdf6" stroke="{INK}" stroke-width="5"/>'
                 + "".join(f'<path d="M138 {462+i*26} L{300 - (i % 2) * 40} {462+i*26}" stroke="#9aa4ae" stroke-width="4"/>' for i in range(6))
                 + f'<rect x="138" y="440" width="90" height="10" fill="#a8322e"/></g>' + C._hand(124, 580, skin) + C._hand(316, 572, skin))
    if "s4e04_roti" in P:     # rolling pin and a round roti
        o.append(f'<circle cx="220" cy="560" r="62" fill="#f3d39a" stroke="{INK}" stroke-width="4"/><circle cx="200" cy="545" r="6" fill="#d9a35a"/><circle cx="240" cy="575" r="5" fill="#d9a35a"/>'
                 f'<rect x="110" y="500" width="220" height="26" rx="13" fill="#c98a4a" stroke="{INK}" stroke-width="4"/>'
                 + C._hand(116, 514, skin) + C._hand(324, 514, skin))
    return "".join(o)


# ---------------- scenes ----------------
def _form(done):
    """Close-up of the school form on a desk. done=True: Aditya's honest answers, in pencil."""
    b = [f'<rect width="{W}" height="{H}" fill="#8a6244"/>']
    for y in range(0, H, 90): b.append(f'<path d="M0 {y} C200 {y+14} 600 {y-14} 810 {y+6}" stroke="#7a5539" stroke-width="4" fill="none"/>')
    b.append(f'<g transform="rotate(-2 405 840)"><rect x="70" y="470" width="670" height="720" rx="6" fill="#fffdf6" stroke="{INK}" stroke-width="6"/>')
    b.append('<rect x="70" y="470" width="670" height="70" fill="#a8322e"/><text x="405" y="518" font-family="Baloo 2" font-weight="800" font-size="34" fill="#fff6e6" text-anchor="middle">ANNUAL RECORD UPDATE</text>')
    rows = [("Student's Name", "Aditya" if done else ""), ("Father's Name", "Not applicable." if done else ""),
            ("", "I live with my mother." if done else ""), ("Mother's Occupation", "Nurse (night shift)." if done else ""),
            ("", "She is the best." if done else "")]
    y = 610
    for label, ans in rows:
        if label: b.append(f'<text x="100" y="{y}" font-family="Baloo 2" font-weight="600" font-size="30" fill="#4a4a55">{label}:</text>')
        b.append(f'<path d="M100 {y+70} L710 {y+70}" stroke="#9aa4ae" stroke-width="3"/>')
        if ans: b.append(f'<text x="120" y="{y+60}" font-family="Kalam" font-weight="700" font-size="40" fill="#1f2f8a">{ans}</text>')
        y += 118
    b.append('</g>')
    # pencil
    b.append(f'<g transform="rotate(32 640 1240)"><rect x="560" y="1225" width="190" height="30" fill="#f2c14e" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M560 1225 L520 1240 L560 1255 Z" fill="#f3d9a6" stroke="{INK}" stroke-width="4"/><path d="M520 1240 L532 1236 L532 1244 Z" fill="{INK}"/>'
             f'<rect x="750" y="1225" width="26" height="30" fill="#e8a0b0" stroke="{INK}" stroke-width="4"/></g>')
    return B._wrap("".join(b))


def _person(x, y, s, skin, cloth, hair, kind="boy", flip=False, extra=""):
    """A small flat figure for the story scenes. kind: boy | mother | sage."""
    g = []
    if kind == "mother":
        g.append(f'<path d="M-70 260 C-70 120 -50 70 0 66 C50 70 70 120 70 260 Z" fill="{cloth}" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M-50 90 C-10 140 30 180 60 250" stroke="#f2c14e" stroke-width="10" fill="none"/>')
        g.append(f'<circle cx="0" cy="30" r="40" fill="{skin}" stroke="{INK}" stroke-width="5"/><path d="M-42 28 C-44 -20 44 -20 42 28 C30 6 -30 6 -42 28 Z" fill="{hair}"/><circle cx="34" cy="-4" r="18" fill="{hair}"/>')
    elif kind == "sage":
        g.append(f'<path d="M-95 250 C-95 150 -60 80 0 76 C60 80 95 150 95 250 Z" fill="{cloth}" stroke="{INK}" stroke-width="5"/>')
        g.append(f'<circle cx="0" cy="30" r="44" fill="{skin}" stroke="{INK}" stroke-width="5"/><path d="M-36 40 C-30 110 30 110 36 40 C20 60 -20 60 -36 40 Z" fill="#f4f1e8" stroke="{INK}" stroke-width="3"/>'
                 f'<circle cx="0" cy="-22" r="22" fill="#e8e4dc" stroke="{INK}" stroke-width="3"/><path d="M-10 10 L10 10" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M-22 24 q6 -6 12 0 M10 24 q6 -6 12 0" stroke="{INK}" stroke-width="3" fill="none"/>')
    else:
        g.append(f'<path d="M-46 210 C-46 120 -30 84 0 82 C30 84 46 120 46 210 Z" fill="{cloth}" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M-30 210 L-30 270 M30 210 L30 270" stroke="{skin}" stroke-width="18" stroke-linecap="round"/>')
        g.append(f'<circle cx="0" cy="44" r="36" fill="{skin}" stroke="{INK}" stroke-width="5"/><path d="M-38 40 C-40 0 40 0 38 40 C26 20 -26 20 -38 40 Z" fill="{hair}"/>'
                 f'<circle cx="-12" cy="48" r="4" fill="{INK}"/><circle cx="12" cy="48" r="4" fill="{INK}"/><path d="M-10 64 Q0 72 10 64" stroke="{INK}" stroke-width="3" fill="none"/>')
    g.append(extra)
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{"".join(g)}</g>'


_WOOD = ''.join(f'<rect x="{-58+i*4}" y="{120+i*14}" width="116" height="14" rx="7" fill="#8a5a2e" stroke="{INK}" stroke-width="3" transform="rotate(-12)"/>' for i in range(4))


def _cow(x, y, s=1.0, col="#e9e2d0", thin=False, flip=False):
    bw = 70 if thin else 90
    g = (f'<path d="M-50 40 L-50 100 M-20 44 L-20 104 M40 44 L40 104 M66 40 L66 100" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
         f'<ellipse cx="8" cy="20" rx="{bw}" ry="{38 if thin else 48}" fill="{col}" stroke="{INK}" stroke-width="5"/>'
         f'<circle cx="-10" cy="10" r="14" fill="#7a4a2a" opacity=".55"/>'
         f'<ellipse cx="-92" cy="-6" rx="30" ry="24" fill="{col}" stroke="{INK}" stroke-width="5"/>'
         f'<path d="M-108 -26 q-14 -18 -4 -30 M-78 -26 q10 -18 2 -30" stroke="#d9c79a" stroke-width="7" fill="none" stroke-linecap="round"/>'
         f'<circle cx="-100" cy="-8" r="3.5" fill="{INK}"/><path d="M96 10 q22 20 10 50" stroke="{INK}" stroke-width="5" fill="none"/>')
    if thin: g += f'<path d="M-30 6 L-30 34 M-10 4 L-10 36 M10 4 L10 36 M30 6 L30 34" stroke="#b9ae98" stroke-width="3"/>'
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{g}</g>'


def _forest_sky(top, bottom):
    return (f'<linearGradient id="fs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>')


def _trees(seed, base, col):
    r = random.Random(seed); o = []
    for x in range(-40, W + 60, 90):
        h = r.randint(160, 300)
        o.append(f'<path d="M{x} {base} L{x+50} {base-h} L{x+100} {base} Z" fill="{col}" stroke="{INK}" stroke-width="3"/>')
    return "".join(o)


def hut():
    """Long ago: Jabala and young Satyakama outside their small hut at dawn. She tells him the truth."""
    b = [f'<rect width="{W}" height="{H}" fill="url(#fs)"/>', '<circle cx="640" cy="560" r="80" fill="#ffe2a0" opacity=".9"/>']
    b.append(_trees(3, 860, "#5f7a4a"))
    b.append(f'<rect y="860" width="{W}" height="580" fill="#b88a5a"/>')
    # hut
    b.append(f'<path d="M60 900 L250 700 L440 900 Z" fill="#a8763e" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="100" y="900" width="300" height="230" fill="#d9b27a" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M200 1130 L200 990 Q250 950 300 990 L300 1130 Z" fill="#5a3520" stroke="{INK}" stroke-width="5"/>')
    for i in range(9): b.append(f'<path d="M{80+i*40} {880 - abs(4-i)*40} l14 26" stroke="#7a5228" stroke-width="4"/>')
    # a clay pot and a tulsi plant
    b.append(f'<ellipse cx="470" cy="1110" rx="40" ry="34" fill="#b5532e" stroke="{INK}" stroke-width="5"/><rect x="452" y="1066" width="36" height="16" fill="#b5532e" stroke="{INK}" stroke-width="4"/>')
    b.append(_person(560, 860, 1.25, "#b07a50", "#c0392b", "#1b1214", "mother"))
    b.append(_person(680, 930, 1.05, "#b07a50", "#f4ead2", "#1b1214", "boy", flip=True))
    return B._wrap("".join(b), _forest_sky("#f7b87a", "#fde3b0"))


def ashram(shine=False):
    """Gautama's forest school under a great banyan. shine=True: Satyakama returns, glowing, with his herd."""
    b = [f'<rect width="{W}" height="{H}" fill="url(#fs)"/>']
    # banyan
    b.append(f'<ellipse cx="300" cy="430" rx="360" ry="220" fill="#3f6b3a" stroke="{INK}" stroke-width="6"/><ellipse cx="160" cy="520" rx="170" ry="110" fill="#4f7d44" stroke="{INK}" stroke-width="5"/>'
             f'<ellipse cx="470" cy="540" rx="190" ry="110" fill="#4a7640" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M250 620 L230 900 L360 900 L330 620 Z" fill="#7a5530" stroke="{INK}" stroke-width="6"/>')
    for x in (120, 170, 450, 520, 570): b.append(f'<path d="M{x} 600 L{x+4} 900" stroke="#6a4a2a" stroke-width="5"/>')
    b.append(f'<rect y="880" width="{W}" height="560" fill="#9fb86a"/><path d="M0 880 L810 880" stroke="{INK}" stroke-width="4"/>')
    # sacred fire in a square altar
    b.append(f'<rect x="340" y="1130" width="130" height="50" fill="#c98a4a" stroke="{INK}" stroke-width="5"/>'
             '<g transform="translate(-130 130)"><path d="M535 1000 C500 970 510 930 532 896 C532 930 556 930 552 896 C580 930 576 976 535 1000 Z" fill="#ff9a2e"/>'
             '<path d="M535 998 C522 980 524 958 536 940 C540 962 552 968 535 998 Z" fill="#ffe27a"/></g>')
    b.append(_person(290, 850, 1.15, "#b9845a", "#f2d27a", "#d8d4d0", "sage"))
    if shine:
        b.append('<circle cx="690" cy="900" r="170" fill="#fff3b0" opacity=".45"/><circle cx="690" cy="900" r="110" fill="#fffbe0" opacity=".5"/>')
        b.append(_person(690, 860, 1.15, "#b07a50", "#f4ead2", "#1b1214", "boy", flip=True))
        for i, (x, y) in enumerate(((120, 1240), (330, 1290), (560, 1250), (760, 1300))): b.append(_cow(x, y, 0.85, "#f0e6d0", flip=i % 2 == 0))
    else:
        b.append(_person(680, 890, 1.05, "#b07a50", "#f4ead2", "#1b1214", "boy", flip=True, extra=_WOOD))
    return B._wrap("".join(b), _forest_sky("#bfe3e0", "#f2efc8"))


def cows():
    """Years in the forest: the herd grows, and a bull, a fire, a swan and a water bird teach Satyakama."""
    b = [f'<rect width="{W}" height="{H}" fill="url(#fs)"/>', _trees(9, 820, "#3f6b3a"), f'<rect y="820" width="{W}" height="620" fill="#8fb35a"/>']
    b.append(f'<path d="M0 1010 C200 980 520 1040 810 1000 L810 1080 C520 1110 200 1060 0 1090 Z" fill="#6aa8d8" stroke="{INK}" stroke-width="4"/>')
    r = random.Random(5)
    for i in range(7):
        x, y = 90 + i * 110 + r.randint(-20, 20), 1200 + (i % 2) * 90
        b.append(_cow(x, y, 0.62, r.choice(("#e9e2d0", "#f4f1e8", "#d9c4a0")), flip=i % 2 == 1))
    # the four teachers, in round frames above the meadow
    circ = lambda cx, cy, inner: (f'<circle cx="{cx}" cy="{cy}" r="88" fill="#fff6dd" stroke="{INK}" stroke-width="6"/>'
                                  f'<g transform="translate({cx} {cy})">{inner}</g>')
    bull = (f'<ellipse cx="6" cy="16" rx="52" ry="30" fill="#8a5a3a" stroke="{INK}" stroke-width="4"/><ellipse cx="-46" cy="-6" rx="22" ry="18" fill="#8a5a3a" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-60 -18 q-16 -14 -10 -30 M-34 -18 q12 -16 6 -30" stroke="#f4ead2" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M-10 -12 q16 -22 30 -4" fill="#a86a42" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M-24 44 L-24 62 M30 44 L30 62" stroke="{INK}" stroke-width="7"/>')
    fire = ('<path d="M0 50 C-44 20 -36 -30 -6 -62 C-8 -24 22 -22 18 -60 C52 -20 48 26 0 50 Z" fill="#ff9a2e" stroke="#a1441f" stroke-width="3"/>'
            '<path d="M0 46 C-16 26 -14 0 2 -22 C6 4 22 14 0 46 Z" fill="#ffe27a"/>'
            f'<rect x="-40" y="46" width="80" height="14" rx="6" fill="#7a4a2a" stroke="{INK}" stroke-width="3"/>')
    swan = (f'<path d="M-50 30 C-40 -6 30 -6 46 20 C30 44 -30 50 -50 30 Z" fill="#ffffff" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M30 14 C40 -20 30 -50 10 -54 C-4 -56 -8 -40 4 -36" stroke="{INK}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            '<path d="M30 14 C40 -20 30 -50 10 -54 C-4 -56 -8 -40 4 -36" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round"/>'
            '<path d="M-2 -38 l-16 4 14 6 Z" fill="#f08a3c"/><path d="M-60 50 Q0 62 60 50" stroke="#6aa8d8" stroke-width="6" fill="none"/>')
    diver = (f'<path d="M-46 20 C-30 -10 30 -14 44 10 C30 34 -28 38 -46 20 Z" fill="#3a4a5a" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="38" cy="-6" r="18" fill="#3a4a5a" stroke="{INK}" stroke-width="4"/><path d="M54 -6 L78 0 L54 4 Z" fill="#f2c14e" stroke="{INK}" stroke-width="2"/><circle cx="42" cy="-10" r="4" fill="#ff5a4a"/>'
             '<path d="M-60 44 Q0 58 60 44" stroke="#6aa8d8" stroke-width="6" fill="none"/>')
    for (cx, cy, inner) in ((200, 560, bull), (610, 560, fire), (200, 790, swan), (610, 790, diver)): b.append(circ(cx, cy, inner))
    b.append(_person(405, 720, 1.0, "#b07a50", "#f4ead2", "#1b1214", "boy"))
    return B._wrap("".join(b), _forest_sky("#cfe8f0", "#eef6d8"))


SCENES = {"s4e04_form": lambda: _form(False), "s4e04_form_done": lambda: _form(True), "s4e04_hut": hut,
          "s4e04_ashram": ashram, "s4e04_return": lambda: ashram(True), "s4e04_cows": cows}
