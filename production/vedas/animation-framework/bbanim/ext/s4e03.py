"""S4E3 The Dogs Who Sang for Food (Chandogya Upanishad 1.12): Bijoya door-to-door visits in Shanti Apartments.
Scenes: s4e03_door (a flat's front door on the landing, Bijoya marigolds; top=True for the top floor at dusk),
s4e03_village (long ago: edge of a village at dawn, the student Baka Dalbhya under a tree, the white dog and the pack),
s4e03_parade (the dogs marching in a circle, each holding the tail of the one in front, chanting).
Cast: s4e03_dida = Mrs Chakraborty (85, top floor). Props: s4e03_tiffin (steel tiffin box), s4e03_naru (plate of
coconut sweets), s4e03_sweets (small sweet box)."""
import math
from .. import backgrounds as B
from .. import characters as C
from .. import voice as V

INK = B.INK
W, H = B.W, B.H
F8 = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'


def _marigold(x0, x1, y, sag=40):
    o = [f'<path d="M{x0} {y} Q{(x0+x1)/2} {y+sag*2} {x1} {y}" stroke="#4f7a3a" stroke-width="3" fill="none"/>']
    n = int((x1 - x0) / 26)
    for i in range(n + 1):
        t = i / n; x = x0 + (x1 - x0) * t; yy = (1 - t) ** 2 * y + 2 * (1 - t) * t * (y + sag * 2) + t ** 2 * y
        col = "#f2a23a" if i % 2 else "#f7c948"
        o.append(f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="14" fill="{col}" stroke="#b06a1a" stroke-width="2"/>')
    for x in (x0, x1):
        for j in range(6):
            o.append(f'<circle cx="{x}" cy="{y+14+j*24}" r="12" fill="{"#f2a23a" if j % 2 else "#f7c948"}" stroke="#b06a1a" stroke-width="2"/>')
    return "".join(o)


def door(top=False):
    """A Shanti Apartments landing: wall, a wooden front door with a brass nameplate, a marigold garland for Bijoya,
    an alpana design on the floor. top=True: the top floor at dusk, with a window of orange sky and a lit lamp."""
    wall, lower = ("#e9d9b8", "#d8c49c") if not top else ("#e4caa8", "#cfae86")
    o = [f'<rect width="{W}" height="{H}" fill="{wall}"/>', f'<rect y="0" width="{W}" height="110" fill="{lower}"/>',
         f'<rect y="1030" width="{W}" height="{H-1030}" fill="#b9a48a"/>', f'<rect y="1018" width="{W}" height="16" fill="#9a8468" stroke="{INK}" stroke-width="3"/>']
    # the door
    o.append(f'<rect x="250" y="330" width="320" height="700" rx="6" fill="#6a3d22" stroke="{INK}" stroke-width="8"/>')
    for (x, y, w, h) in ((282, 370, 120, 270), (418, 370, 120, 270), (282, 670, 120, 320), (418, 670, 120, 320)):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#7d4a2a" stroke="#4a2814" stroke-width="5"/>')
    o.append(f'<circle cx="530" cy="660" r="12" fill="#e0b84a" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<rect x="340" y="300" width="140" height="0" />')
    # nameplate + bell
    o.append(f'<rect x="620" y="560" width="130" height="56" rx="6" fill="#e0b84a" stroke="{INK}" stroke-width="4"/>'
             f'<text x="685" y="597" {F8} font-size="26" fill="#5a3a12">{"7A" if top else "3B"}</text>'
             f'<rect x="660" y="650" width="50" height="70" rx="8" fill="#f4f1e8" stroke="{INK}" stroke-width="4"/><circle cx="685" cy="685" r="12" fill="#d8323a" stroke="{INK}" stroke-width="3"/>')
    o.append(_marigold(250, 570, 330, 28))
    # alpana on the floor
    o.append(f'<ellipse cx="410" cy="1150" rx="230" ry="60" fill="none" stroke="#fbf6e6" stroke-width="8"/>'
             f'<ellipse cx="410" cy="1150" rx="140" ry="34" fill="none" stroke="#fbf6e6" stroke-width="6"/>')
    for i in range(12):
        a = i / 12 * 2 * math.pi
        o.append(f'<circle cx="{410+190*math.cos(a):.0f}" cy="{1150+48*math.sin(a):.0f}" r="9" fill="#fbf6e6"/>')
    o.append(f'<path d="M380 1150 q30 -30 60 0 q-30 30 -60 0 Z" fill="#d8323a" opacity=".8"/>')
    if top:
        o.append(f'<rect x="50" y="300" width="150" height="240" fill="#ff9a4a" stroke="{INK}" stroke-width="7"/>'
                 f'<circle cx="125" cy="470" r="40" fill="#ffd27a"/><path d="M50 420 L200 420 M125 300 L125 540" stroke="#4a4a52" stroke-width="5"/>')
        o.append(f'<path d="M110 760 q15 -30 30 0 Z" fill="#ffb347"/><ellipse cx="125" cy="770" rx="34" ry="12" fill="#b9643a" stroke="{INK}" stroke-width="3"/>'
                 f'<circle cx="125" cy="740" r="40" fill="#ffd27a" opacity=".3"/>')
    else:
        o.append(f'<rect x="50" y="300" width="150" height="240" fill="#bfe3f2" stroke="{INK}" stroke-width="7"/><path d="M50 420 L200 420 M125 300 L125 540" stroke="#4a4a52" stroke-width="5"/>')
        o.append(f'<text x="125" y="660" {F8} font-size="44" fill="#9a8468">{"3rd"}</text>')
    return B._wrap("".join(o))


def _dog(x, y, k=1.0, fur="#c9a06a", dark="#8a6a3a", face=1, sit=False, tail_to=None):
    """A side-view cartoon dog, facing right (face=1) or left (-1). (x, y) = feet line centre. Returns SVG."""
    f = face
    o = []
    if sit:
        o.append(f'<path d="M{x-40*k*f} {y} C{x-50*k*f} {y-70*k} {x-10*k*f} {y-110*k} {x+20*k*f} {y-100*k} C{x+40*k*f} {y-80*k} {x+30*k*f} {y-20*k} {x+20*k*f} {y} Z" fill="{fur}" stroke="{INK}" stroke-width="4"/>')
        hx, hy = x + 30 * k * f, y - 120 * k
    else:
        o.append(f'<ellipse cx="{x}" cy="{y-50*k}" rx="{60*k}" ry="{28*k}" fill="{fur}" stroke="{INK}" stroke-width="4"/>')
        for dx in (-40, -22, 26, 44):
            o.append(f'<path d="M{x+dx*k} {y-34*k} L{x+dx*k} {y}" stroke="{INK}" stroke-width="{11*k+4}" stroke-linecap="round"/>'
                     f'<path d="M{x+dx*k} {y-34*k} L{x+dx*k} {y}" stroke="{fur}" stroke-width="{11*k}" stroke-linecap="round"/>')
        hx, hy = x + 62 * k * f, y - 82 * k
    # tail
    tx, ty = x - 58 * k * f, y - 60 * k
    end = tail_to or (tx - 34 * k * f, ty - 40 * k)
    o.append(f'<path d="M{tx} {ty} Q{(tx+end[0])/2-10*k*f} {ty-10*k} {end[0]} {end[1]}" stroke="{INK}" stroke-width="{12*k+4}" fill="none" stroke-linecap="round"/>'
             f'<path d="M{tx} {ty} Q{(tx+end[0])/2-10*k*f} {ty-10*k} {end[0]} {end[1]}" stroke="{fur}" stroke-width="{12*k}" fill="none" stroke-linecap="round"/>')
    # head
    o.append(f'<ellipse cx="{hx}" cy="{hy}" rx="{30*k}" ry="{26*k}" fill="{fur}" stroke="{INK}" stroke-width="4"/>'
             f'<ellipse cx="{hx+26*k*f}" cy="{hy+8*k}" rx="{18*k}" ry="{12*k}" fill="{fur}" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="{hx+42*k*f}" cy="{hy+4*k}" r="{6*k}" fill="{INK}"/>'
             f'<circle cx="{hx+8*k*f}" cy="{hy-6*k}" r="{5*k}" fill="{INK}"/>'
             f'<path d="M{hx-14*k*f} {hy-18*k} q{-6*k*f} {26*k} {6*k*f} {34*k}" fill="{dark}" stroke="{INK}" stroke-width="3"/>')
    return "".join(o), (hx + 44 * k * f, hy + 14 * k), (tx, ty)


def _sky_village(dawn=True):
    o = [f'<defs><linearGradient id="vs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6c48a"/><stop offset="1" stop-color="#fbe8c4"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#vs)"/>', '<circle cx="640" cy="560" r="70" fill="#ffdf8a" opacity=".9"/>']
    o.append('<path d="M0 820 C160 760 320 790 470 750 C600 720 700 770 810 740 L810 1440 L0 1440 Z" fill="#c9a46a"/>')
    o.append('<path d="M0 880 C200 850 420 870 810 840 L810 1440 L0 1440 Z" fill="#b8925a"/>')
    for x in (90, 250):
        o.append(f'<path d="M{x-60} 820 L{x} 760 L{x+60} 820 Z" fill="#8a5a2a" stroke="{INK}" stroke-width="4"/><rect x="{x-46}" y="820" width="92" height="64" fill="#c98a52" stroke="{INK}" stroke-width="4"/><rect x="{x-12}" y="846" width="24" height="38" fill="#5a3a1a"/>')
    return o


def village():
    """Long ago, dawn at the edge of a village: Baka Dalbhya (a student in white with a palm-leaf book) under a tree,
    the white dog sitting, and a few thin, hungry dogs coming up to it."""
    o = _sky_village()
    # tree
    o.append(f'<path d="M160 1180 C150 1040 170 960 150 880" stroke="#6a4a2a" stroke-width="34" fill="none"/>'
             f'<circle cx="150" cy="820" r="120" fill="#4f8a3a" stroke="{INK}" stroke-width="5"/><circle cx="70" cy="880" r="80" fill="#5a9a44" stroke="{INK}" stroke-width="5"/><circle cx="240" cy="880" r="80" fill="#5a9a44" stroke="{INK}" stroke-width="5"/>')
    # the student, seated, small
    o.append(f'<ellipse cx="230" cy="1150" rx="60" ry="26" fill="#f4f1e8" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M190 1150 C190 1080 210 1050 230 1050 C250 1050 270 1080 270 1150 Z" fill="#f4f1e8" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="230" cy="1022" r="30" fill="#b5794e" stroke="{INK}" stroke-width="4"/><path d="M210 1000 q20 -26 40 0" fill="#1f1719"/>'
             f'<rect x="236" y="1090" width="56" height="16" fill="#d8b07a" stroke="{INK}" stroke-width="3" transform="rotate(-12 264 1098)"/>')
    s, _, _ = _dog(470, 1150, 1.25, fur="#fbfbf6", dark="#d8d4cc", face=-1, sit=True)
    o.append(s)
    for i, (x, fur) in enumerate(((620, "#b07a44"), (720, "#6a5a4a"), (560, "#c9a06a"))):
        s, _, _ = _dog(x, 1230 + i * 40, 0.9, fur=fur, face=-1)
        o.append(s)
    return B._wrap("".join(o))


def parade():
    """The dogs' 'priest parade': five dogs walking in a circle around a small fire altar, each holding the tail of the
    dog in front in its mouth; musical notes and OM rising."""
    o = _sky_village()
    cx, cy = 600, 1010
    o.append(f'<ellipse cx="420" cy="1200" rx="400" ry="150" fill="#a98450" opacity=".55"/>')
    o.append(f'<ellipse cx="420" cy="1200" rx="370" ry="130" fill="none" stroke="#7a5a2a" stroke-width="4" stroke-dasharray="6 16" opacity=".6"/>')
    o.append(f'<rect x="{cx-50}" y="{cy-30}" width="100" height="50" fill="#b9643a" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M{cx-30} {cy-30} Q{cx-10} {cy-110} {cx} {cy-140} Q{cx+16} {cy-100} {cx+30} {cy-30} Z" fill="#ff9a2e" stroke="#c0501a" stroke-width="3"/>'
             f'<path d="M{cx-14} {cy-30} Q{cx} {cy-80} {cx+4} {cy-96} Q{cx+12} {cy-70} {cx+16} {cy-30} Z" fill="#ffe08a"/>')
    # a conga line along the front of the circle, walking right: each dog's mouth holds the tail of the dog ahead
    furs = ["#fbfbf6", "#b07a44", "#6a5a4a", "#c9a06a"]
    k = 1.0; x, y = 690, 1300
    for i, fur in enumerate(furs):
        tail_to = (x - 58 * k - 40 * k, y - 66 * k)
        sv, mouth, _ = _dog(x, y, k, fur=fur, face=1, tail_to=tail_to)
        o.append(sv)
        x, y = tail_to[0] - 106 * k + 4, tail_to[1] + 68 * k + 4
    for i, (nx, ny) in enumerate(((140, 860), (300, 800), (430, 880), (740, 840))):
        if i % 2:
            o.append(f'<ellipse cx="{nx}" cy="{ny}" rx="16" ry="12" fill="#8a4a1a" opacity=".75"/><path d="M{nx+14} {ny} L{nx+14} {ny-60} q20 10 26 30" stroke="#8a4a1a" stroke-width="6" fill="none" opacity=".75"/>')
        else:
            o.append(f'<text x="{nx}" y="{ny}" {F8} font-size="50" fill="#8a4a1a" opacity=".75">OM</text>')
    return B._wrap("".join(o))


SCENES = {"s4e03_door": door, "s4e03_door_top": lambda: door(True), "s4e03_village": village, "s4e03_parade": parade}

dida = C.make_adult2("#d4a07a", "#e4e2de", "#f8f6f0", "bun", glasses=True, sari="#c0392b")   # Mrs Chakraborty, 85, white sari, red border
CHARS = {"s4e03_dida": dida}

VOICES = {"s4e03_dida": dict(engine="edge", voice="hi-IN-SwaraNeural", hz=-30, rate=-14, eq=V._EQF, gain_db=0)}
COL = {"s4e03_dida": (255, 214, 200), "dutta": (200, 210, 230)}
NAME = {"s4e03_dida": "MRS CHAKRABORTY"}

INDIC = {
    "Baka": "/bˈʌkaː/", "Dalbhya": "/dˈaːlbjə/", "Glava": "/ɡlˈaːvə/", "Maitreya": "/maɪtɹˈeɪjə/",
    "Prajapati": "/pɾəʤˈaːpəti/", "Bijoya": "/bˈɪʤɔjaː/", "sandesh": "/sˈʌndeːʃ/", "rosogolla": "/ɹˌɒsəɡˈɒlə/",
    "naru": "/nˈaːɾu/", "Sengupta": "/sˈɛnɡʊptə/", "Chakraborty": "/ʧˈʌkɹəbɔːɹti/", "Upanishads": "/ʊpˈʌnɪʂədz/",
}


def props(P, skin):
    o = []
    hand = C._hand
    if "s4e03_tiffin" in P:   # a three-tier steel tiffin carrier held in front
        for i in range(3):
            y = 470 + i * 44
            o.append(f'<rect x="170" y="{y}" width="100" height="44" rx="10" fill="#c9d0d8" stroke="{INK}" stroke-width="4"/><path d="M174 {y+10} L266 {y+10}" stroke="#eef2f5" stroke-width="4"/>')
        o.append(f'<path d="M178 470 L178 430 Q220 400 262 430 L262 470" stroke="#9aa4ae" stroke-width="8" fill="none"/>' + hand(160, 560, skin) + hand(280, 560, skin))
    if "s4e03_naru" in P:     # a steel plate heaped with coconut sweets
        o.append(f'<ellipse cx="220" cy="520" rx="120" ry="28" fill="#c9d0d8" stroke="{INK}" stroke-width="4"/>')
        for i, (dx, dy) in enumerate(((-60, -6), (-20, -10), (20, -8), (60, -4), (-40, -32), (0, -36), (40, -30), (-20, -58), (20, -56))):
            o.append(f'<circle cx="{220+dx}" cy="{514+dy}" r="20" fill="#f4e8c8" stroke="#a88a5a" stroke-width="3"/><circle cx="{216+dx}" cy="{508+dy}" r="4" fill="#fff"/>')
        o.append(hand(104, 540, skin) + hand(336, 540, skin))
    return "".join(o)
