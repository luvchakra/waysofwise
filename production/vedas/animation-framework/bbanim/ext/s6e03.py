"""S6E3 Varuna Is the Third Person in the Room: the third-floor landing with Ma's money-plant pot (broken, then glued with
gold lines and Baby's sign), the AV 4.16 Varuna picture (king of sky and waters, counting the blinks of the world's
eyes, two whisperers with a glowing third), and props (pot pieces, rosogolla box). No new voices."""
from .. import backgrounds as B
from .. import characters as C

INK = B.INK
F8 = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
KAL = 'font-family="Kalam" font-weight="700" text-anchor="middle"'


def _leaf(x, y, r, rot):
    return (f'<path d="M{x} {y} q{-r} {-r*0.9} 0 {-r*1.8} q{r} {r*0.9} 0 {r*1.8} Z" fill="#4fa04a" stroke="#24502a" stroke-width="3" '
            f'transform="rotate({rot} {x} {y})"/>')


def _vine(x, y, pts):
    """A money-plant vine from (x, y) through pts with heart leaves."""
    d = f"M{x} {y} " + " ".join(f"L{a} {b}" for a, b in pts)
    o = [f'<path d="{d}" stroke="#3f7a3c" stroke-width="5" fill="none" stroke-linejoin="round"/>']
    for i, (a, b) in enumerate(pts):
        o.append(_leaf(a, b, 22, (-50 if i % 2 else 50)))
    return "".join(o)


def _pot_whole(x, y, gold=True):
    """Big clay pot standing on the landing floor; y = base. Gold repair lines if gold."""
    o = [f'<path d="M{x-80} {y-150} L{x+80} {y-150} L{x+60} {y} L{x-60} {y} Z" fill="#b9643a" stroke="{INK}" stroke-width="5"/>',
         f'<rect x="{x-90}" y="{y-172}" width="180" height="26" rx="6" fill="#c97448" stroke="{INK}" stroke-width="5"/>',
         f'<ellipse cx="{x}" cy="{y-170}" rx="80" ry="10" fill="#5a3a24"/>']
    if gold:
        for d in (f"M{x-70} {y-120} L{x-30} {y-90} L{x-40} {y-50} L{x-10} {y-10}",
                  f"M{x+74} {y-110} L{x+30} {y-80} L{x+44} {y-40}", f"M{x-30} {y-90} L{x+30} {y-80}"):
            o.append(f'<path d="{d}" stroke="#f2c33a" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append(_vine(x - 20, y - 172, [(x - 60, y - 260), (x - 30, y - 340), (x - 90, y - 420), (x - 60, y - 500), (x - 120, y - 570)]))
    o.append(_vine(x + 20, y - 172, [(x + 70, y - 240), (x + 40, y - 320), (x + 100, y - 380)]))
    return "".join(o)


def _pot_broken(x, y):
    """Four clay pieces, spilled soil and the money plant lying on its side."""
    o = [f'<ellipse cx="{x}" cy="{y}" rx="190" ry="34" fill="#6a4a30" opacity=".9"/>']
    for (dx, dy, rot) in ((-120, -10, -20), (-40, 6, 15), (60, -14, -8), (140, 2, 30)):
        o.append(f'<path d="M{x+dx-40} {y+dy} L{x+dx+40} {y+dy} L{x+dx+28} {y+dy-50} L{x+dx-30} {y+dy-44} Z" fill="#b9643a" stroke="{INK}" stroke-width="5" '
                 f'transform="rotate({rot} {x+dx} {y+dy})"/>')
    o.append(f'<ellipse cx="{x+10}" cy="{y-20}" rx="46" ry="26" fill="#5a3a24" stroke="{INK}" stroke-width="3"/>')
    o.append(_vine(x + 10, y - 22, [(x + 90, y - 40), (x + 170, y - 30), (x + 240, y - 50), (x + 300, y - 34)]))
    o.append(_vine(x, y - 22, [(x - 80, y - 46), (x - 160, y - 30)]))
    return "".join(o)


def landing(state="broken"):
    """Shanti Apartments stairs, third-floor landing: Ma's money-plant pot broken | glued (gold lines) | glued + sign."""
    s = B.SCENES["stairs"]()
    o = []
    if state == "broken":
        o.append(_pot_broken(560, 1215))
        o.append(f'<circle cx="250" cy="1340" r="20" fill="#d8323a" stroke="{INK}" stroke-width="4"/><path d="M234 1334 q16 8 32 0" stroke="#fff" stroke-width="3" fill="none"/>')
    else:
        o.append(_pot_whole(600, 1330))
        if state == "sign":
            o.append(f'<rect x="440" y="1185" width="320" height="96" rx="8" fill="#fbf6e6" stroke="{INK}" stroke-width="4" transform="rotate(-4 600 1233)"/>'
                     f'<text x="600" y="1222" {KAL} font-size="21" fill="#2b1f24" transform="rotate(-4 600 1233)">THE THIRD PERSON IN</text>'
                     f'<text x="600" y="1250" {KAL} font-size="21" fill="#2b1f24" transform="rotate(-4 600 1233)">THE ROOM IS THE TRUTH</text>'
                     f'<text x="600" y="1274" {KAL} font-size="17" fill="#8a3a2a" transform="rotate(-4 600 1233)">(not Bhulu)</text>')
    return s.replace("</svg>", "".join(o) + "</svg>")


def varuna():
    """AV 4.16: Varuna, king of the sky and the waters, over the night ocean; the sky full of watching stars-as-eyes;
    below, two little whisperers on a step, with a glowing dotted third figure beside them."""
    W, H = B.W, B.H
    defs = ('<linearGradient id="vsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1440"/><stop offset="1" stop-color="#1f3f7a"/></linearGradient>'
            '<linearGradient id="vsea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c5a8a"/><stop offset="1" stop-color="#0a2a4a"/></linearGradient>'
            '<radialGradient id="vglow"><stop offset="0" stop-color="#fff3b0" stop-opacity=".9"/><stop offset="1" stop-color="#fff3b0" stop-opacity="0"/></radialGradient>')
    o = [f'<rect width="{W}" height="{H}" fill="url(#vsky)"/>']
    # sky of eyes (little almond eyes among stars)
    for i in range(46):
        x = (i * 151) % W; y = 60 + (i * 89) % 560
        if i % 3 == 0:
            o.append(f'<path d="M{x-14} {y} q14 -12 28 0 q-14 12 -28 0 Z" fill="#fdf6d8" opacity=".75"/><circle cx="{x}" cy="{y}" r="4" fill="#1a2a5a"/>')
        else:
            o.append(f'<circle cx="{x}" cy="{y}" r="{2 + i % 3}" fill="#fff8e1" opacity=".8"/>')
    # Varuna: big calm figure, blue skin, crown, rope noose, seated over the waters
    sk = "#4a7ac8"
    o.append(f'<circle cx="405" cy="560" r="230" fill="url(#vglow)"/>')
    o.append(f'<path d="M250 900 C250 720 320 650 405 650 C490 650 560 720 560 900 Z" fill="#f2f2f8" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<path d="M290 760 C330 800 480 800 520 760" stroke="#e2b23a" stroke-width="10" fill="none"/>')
    o.append(f'<rect x="385" y="610" width="40" height="50" fill="{sk}" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<ellipse cx="405" cy="545" rx="72" ry="86" fill="{sk}" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<path d="M340 470 L350 400 L378 440 L405 380 L432 440 L460 400 L470 470 Z" fill="#f2c33a" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<circle cx="405" cy="420" r="10" fill="#d8323a" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<path d="M370 548 q10 8 20 0 M420 548 q10 8 20 0" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M385 596 Q405 610 425 596" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M335 500 C320 560 330 640 360 680 M475 500 C490 560 480 640 450 680" stroke="#101028" stroke-width="16" fill="none" stroke-linecap="round"/>')
    # right arm with a rope noose; left arm open
    o.append(f'<path d="M545 760 C600 780 630 740 640 700" stroke="{sk}" stroke-width="30" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M640 700 C700 640 720 760 650 760 C600 760 610 700 640 700 M650 760 C660 820 640 880 670 940" stroke="#d8b07a" stroke-width="8" fill="none"/>')
    o.append(f'<path d="M265 760 C210 780 180 740 170 700" stroke="{sk}" stroke-width="30" fill="none" stroke-linecap="round"/>')
    # ocean
    o.append(f'<path d="M0 900 Q200 870 405 890 T810 880 L810 1440 L0 1440 Z" fill="url(#vsea)" stroke="{INK}" stroke-width="5"/>')
    for y in range(940, 1440, 56):
        o.append(f'<path d="M0 {y} q50 -14 100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0" stroke="#5ab0e0" stroke-width="3" fill="none" opacity=".5"/>')
    # two whisperers on a little rock island, plus a glowing dotted third
    o.append(f'<ellipse cx="405" cy="1270" rx="250" ry="46" fill="#5a4a3a" stroke="{INK}" stroke-width="5"/>')
    for (x, col) in ((300, "#e8465a"), (400, "#2a9a8a")):
        o.append(f'<path d="M{x-40} 1262 C{x-40} 1180 {x+40} 1180 {x+40} 1262 Z" fill="{col}" stroke="{INK}" stroke-width="4"/>'
                 f'<circle cx="{x}" cy="1150" r="36" fill="#c08a64" stroke="{INK}" stroke-width="4"/><path d="M{x-36} 1140 C{x-30} 1104 {x+30} 1104 {x+36} 1140 Z" fill="#1f1719"/>')
    o.append(f'<path d="M330 1150 q20 -16 40 0" stroke="#fff6c8" stroke-width="3" fill="none" opacity=".9"/><text x="350" y="1112" {KAL} font-size="26" fill="#fff6c8">psst...</text>')
    o.append(f'<circle cx="520" cy="1190" r="90" fill="url(#vglow)"/>'
             f'<path d="M480 1262 C480 1180 560 1180 560 1262 Z" fill="none" stroke="#fff3b0" stroke-width="4" stroke-dasharray="10 8"/>'
             f'<circle cx="520" cy="1150" r="36" fill="none" stroke="#fff3b0" stroke-width="4" stroke-dasharray="10 8"/>'
             f'<text x="520" y="1340" {F8} font-size="30" fill="#fff3b0">THE THIRD</text>')
    return B._wrap("".join(o), defs)


SCENES = {"s6e03_landing": landing, "s6e03_glued": lambda: landing("glued"), "s6e03_sign": lambda: landing("sign"),
          "s6e03_varuna": varuna}


def props(P, skin):
    o = []
    if "s6e03_shards" in P:   # two clay pieces held up
        o.append(f'<path d="M250 470 L320 470 L310 420 L262 426 Z" fill="#b9643a" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M290 520 L350 510 L346 470 L300 478 Z" fill="#c97448" stroke="{INK}" stroke-width="4"/>' + C._hand(300, 520, skin))
    if "s6e03_sweets" in P:   # open rosogolla box with two gaps
        o.append(f'<rect x="220" y="470" width="170" height="80" rx="6" fill="#fbf6e6" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="226" y="476" width="158" height="68" rx="4" fill="#f3e2a0"/>')
        for i in range(8):
            if i in (6, 7): continue
            x = 250 + (i % 4) * 38; y = 494 + (i // 4) * 32
            o.append(f'<circle cx="{x}" cy="{y}" r="15" fill="#fffdf2" stroke="#c9b27a" stroke-width="3"/>')
        o.append(C._hand(300, 556, skin))
    return "".join(o)


# Bengali sweet name on Kokoro/edge speakers (narrator, Baby): "ro-sho-GOL-la".
INDIC = {"rosogolla": "/ɾˌɔʃoɡˈɔlːa/"}
