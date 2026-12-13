"""S6E6 Truth Alone Wins: 15 August at Shanti Apartments, the lions on the coin, Mr Dutta's window."""
import math
from .. import backgrounds as B
W, H, INK = B.W, B.H, B.INK
F8 = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
DV = 'font-family="Tiro Devanagari Sanskrit" text-anchor="middle"'
SAFF, GREEN, NAVY = "#ff9933", "#138808", "#0b2a7a"

import base64, io, os
_FD = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "fonts", "TiroDevaSanskrit.ttf")
def _deva(text, cx, cy, size, col=(58, 46, 16)):
    """Devanagari shaped by PIL/raqm (cairosvg can't shape conjuncts), embedded as a PNG image centred at cx, cy."""
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype(_FD, int(size * 2), layout_engine=ImageFont.Layout.RAQM)
    l, t, r, b = f.getbbox(text)
    im = Image.new("RGBA", (r - l + 8, b - t + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 - l, 4 - t), text, font=f, fill=col + (255,))
    buf = io.BytesIO(); im.save(buf, "PNG"); w, h = im.size[0] / 2, im.size[1] / 2
    return f'<image x="{cx - w/2:.1f}" y="{cy - h/2:.1f}" width="{w:.1f}" height="{h:.1f}" href="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}"/>'

def _chakra(cx, cy, r, col=NAVY, sw=3):
    s = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{sw}"/>']
    for i in range(24):
        a = i * math.pi / 12
        s.append(f'<path d="M{cx} {cy} L{cx + r*math.cos(a):.1f} {cy + r*math.sin(a):.1f}" stroke="{col}" stroke-width="{max(1, sw-1)}"/>')
    return "".join(s)

def _tricolour(x, y, w, h, wave=True):
    """Flag with its top-left corner at x,y."""
    t = h / 3
    def band(i, c):
        y0 = y + i * t
        if wave:
            return f'<path d="M{x} {y0} q{w/4} -10 {w/2} 0 t{w/2} 0 l0 {t} q-{w/4} 10 -{w/2} 0 t-{w/2} 0 Z" fill="{c}" stroke="{INK}" stroke-width="2"/>'
        return f'<rect x="{x}" y="{y0}" width="{w}" height="{t}" fill="{c}" stroke="{INK}" stroke-width="2"/>'
    return band(0, SAFF) + band(1, "#ffffff") + band(2, GREEN) + _chakra(x + w/2, y + h/2, t*0.42, sw=2)

def _lion_head(cx, cy, s=1.0, col="#e6d9b0", dark="#8a7a50"):
    pts = []
    for i in range(20):
        a = i * math.pi / 10; r = (60 if i % 2 == 0 else 46) * s
        pts.append(f"{cx + r*math.cos(a):.1f},{cy + r*math.sin(a):.1f}")
    return (f'<polygon points="{" ".join(pts)}" fill="{dark}" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{36*s}" fill="{col}" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="{cx-12*s}" cy="{cy-8*s}" r="{4*s}" fill="{INK}"/><circle cx="{cx+12*s}" cy="{cy-8*s}" r="{4*s}" fill="{INK}"/>'
            f'<path d="M{cx-9*s} {cy+8*s} L{cx+9*s} {cy+8*s} L{cx} {cy+18*s} Z" fill="{INK}"/>'
            f'<path d="M{cx} {cy+18*s} q-10 10 -18 4 M{cx} {cy+18*s} q10 10 18 4" stroke="{INK}" stroke-width="3" fill="none"/>')

def _capital(cx, top, s=1.0, col="#e6d9b0", dark="#8a7a50", motto=True, mcol=INK):
    """The Lion Capital as on the emblem: three lions seen, abacus with wheel, bull (left) and horse (right), motto below."""
    o = []
    # bodies
    o.append(f'<path d="M{cx-150*s} {top+230*s} L{cx-120*s} {top+90*s} L{cx+120*s} {top+90*s} L{cx+150*s} {top+230*s} Z" fill="{col}" stroke="{INK}" stroke-width="4"/>')
    for dx in (-90, 90):
        o.append(f'<path d="M{cx+dx*s-20*s} {top+230*s} L{cx+dx*s-14*s} {top+170*s} M{cx+dx*s+20*s} {top+230*s} L{cx+dx*s+14*s} {top+170*s}" stroke="{INK}" stroke-width="4"/>')
    o.append(_lion_head(cx - 100*s, top + 80*s, 0.95*s, col, dark) + _lion_head(cx + 100*s, top + 80*s, 0.95*s, col, dark) + _lion_head(cx, top + 60*s, 1.15*s, col, dark))
    # abacus
    ay = top + 230*s
    o.append(f'<rect x="{cx-190*s}" y="{ay}" width="{380*s}" height="{80*s}" rx="{6*s}" fill="{col}" stroke="{INK}" stroke-width="4"/>')
    o.append(_chakra(cx, ay + 40*s, 30*s, INK, 3))
    # bull (left) and horse (right), simple silhouettes
    o.append(f'<path d="M{cx-170*s} {ay+60*s} l10 -26 l60 0 l14 -14 l10 6 l-4 20 l-6 14 M{cx-160*s} {ay+60*s} l0 12 M{cx-110*s} {ay+60*s} l0 12" stroke="{INK}" stroke-width="4" fill="none"/>')
    o.append(f'<path d="M{cx+170*s} {ay+60*s} l-10 -26 l-60 0 l-10 -20 l-14 -4 l6 14 l4 10 M{cx+160*s} {ay+60*s} l0 12 M{cx+110*s} {ay+60*s} l0 12" stroke="{INK}" stroke-width="4" fill="none"/>')
    o.append(f'<path d="M{cx-150*s} {ay+80*s} Q{cx} {ay+170*s} {cx+150*s} {ay+80*s} Z" fill="{col}" stroke="{INK}" stroke-width="4"/>')
    if motto:
        o.append(_deva("सत्यमेव जयते", cx, ay + 195*s, 46*s))
    return "".join(o)

def court(broken=False, crowd=True):
    """Shanti Apartments courtyard on 15 August: building front, flagpole with the tricolour, marigold strings, paper bunting.
    broken=True: Mr Dutta's ground-floor window (right) has a ball-sized hole with cracks."""
    defs = '<linearGradient id="s6sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8cc8ec"/><stop offset="1" stop-color="#e8f4fa"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#s6sky)"/>', '<circle cx="680" cy="150" r="46" fill="#fff6c8"/>']
    # building facade
    b.append(f'<rect x="-10" y="520" width="{W+20}" height="560" fill="#f1e4c8" stroke="{INK}" stroke-width="5"/>')
    for fy in (560, 720):
        for fx in (60, 300, 560):
            b.append(f'<rect x="{fx}" y="{fy}" width="170" height="110" fill="#a8d0e0" stroke="{INK}" stroke-width="4"/><path d="M{fx+85} {fy} L{fx+85} {fy+110}" stroke="{INK}" stroke-width="3"/>'
                     f'<rect x="{fx-12}" y="{fy+110}" width="194" height="14" fill="#c9b090" stroke="{INK}" stroke-width="3"/>')
            b.append("".join(f'<path d="M{fx+10+k*20} {fy+124} L{fx+10+k*20} {fy+150}" stroke="#5a6a6a" stroke-width="3"/>' for k in range(8)))
    b.append(f'<text x="405" y="548" {F8} font-size="26" fill="#7a4b2e">SHANTI APARTMENTS</text>')
    # ground floor: door + Mr Dutta's window (right)
    b.append(f'<rect x="80" y="880" width="130" height="200" fill="#7a4b2e" stroke="{INK}" stroke-width="5"/>')
    wx, wy = 540, 880
    b.append(f'<rect x="{wx}" y="{wy}" width="210" height="150" fill="#a8d0e0" stroke="{INK}" stroke-width="5"/><path d="M{wx+105} {wy} L{wx+105} {wy+150} M{wx} {wy+75} L{wx+210} {wy+75}" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="{wx-14}" y="{wy+150}" width="238" height="14" fill="#c9b090" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<path d="M{wx+120} {wy+20} l60 0" stroke="#fff" stroke-width="5" opacity=".7"/>')
    if broken:
        hx, hy = wx + 155, wy + 110
        b.append(f'<circle cx="{hx}" cy="{hy}" r="22" fill="#2b2b30" stroke="{INK}" stroke-width="3"/>')
        for k in range(9):
            a = k * 0.7 + 0.3; r = 45 + (k % 3) * 14
            b.append(f'<path d="M{hx} {hy} L{hx + r*math.cos(a):.0f} {hy + r*math.sin(a)*0.8:.0f}" stroke="#fff" stroke-width="3"/>')
    # flagpole + flag
    b.append(f'<rect x="392" y="200" width="12" height="900" fill="#e8e8ee" stroke="{INK}" stroke-width="3"/><circle cx="398" cy="196" r="12" fill="#f2c14e" stroke="{INK}" stroke-width="3"/>')
    b.append(_tricolour(404, 214, 220, 144))
    # marigold strings and paper bunting
    for (x0, x1, y0, sag) in ((0, 392, 470, 60), (404, 810, 470, 60)):
        n = 14
        for k in range(n + 1):
            t = k / n; x = x0 + (x1 - x0) * t; y = y0 + sag * 4 * t * (1 - t)
            b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{"#ff9f1c" if k % 2 else "#ffd23f"}" stroke="#b5651d" stroke-width="2"/>')
    for (x0, x1, y0, sag) in ((0, 392, 380, 40), (404, 810, 400, 40)):
        n = 9
        for k in range(n):
            t = (k + .5) / n; x = x0 + (x1 - x0) * t; y = y0 + sag * 4 * t * (1 - t)
            c = (SAFF, "#ffffff", GREEN)[k % 3]
            b.append(f'<path d="M{x-14:.0f} {y:.0f} L{x+14:.0f} {y:.0f} L{x:.0f} {y+28:.0f} Z" fill="{c}" stroke="{INK}" stroke-width="2"/>')
    # courtyard floor
    b.append(f'<rect y="1080" width="{W}" height="360" fill="#b9b0a8" stroke="{INK}" stroke-width="4"/>')
    for y in range(1120, 1440, 60): b.append(f'<path d="M0 {y} L810 {y}" stroke="#a69c94" stroke-width="3"/>')
    b.append(f'<path d="M360 1090 L440 1090 L430 1110 L370 1110 Z" fill="#9a8e84" stroke="{INK}" stroke-width="3"/>')
    if not crowd:  # cricket: chalk stumps on the wall by the door
        b.append('<path d="M250 940 L250 1070 M275 940 L275 1070 M300 940 L300 1070 M245 940 L305 940" stroke="#fff" stroke-width="6"/>')
    return B._wrap("".join(b), defs)

def coin():
    """Close-up of a coin on a wooden table: the Lion Capital, the motto, भारत / INDIA."""
    defs = ('<radialGradient id="s6coin" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#f4e8c0"/><stop offset=".7" stop-color="#cfc29a"/><stop offset="1" stop-color="#a89a70"/></radialGradient>'
            '<radialGradient id="s6vig" cx=".5" cy=".55" r=".7"><stop offset="0" stop-color="#7a4b2e"/><stop offset="1" stop-color="#3a2216"/></radialGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#s6vig)"/>']
    for y in range(0, H, 90): b.append(f'<path d="M0 {y} Q400 {y+20} 810 {y}" stroke="#5a3420" stroke-width="3" fill="none" opacity=".6"/>')
    cx, cy, r = 405, 960, 310
    b.append(f'<circle cx="{cx+10}" cy="{cy+16}" r="{r}" fill="#00000055"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#s6coin)" stroke="#6a5a30" stroke-width="10"/>'
             f'<circle cx="{cx}" cy="{cy}" r="{r-26}" fill="none" stroke="#8a7a50" stroke-width="4" stroke-dasharray="4 8"/>')
    b.append(_capital(cx, cy - 250, 0.82, "#efe3bd", "#a89668", True, "#3a2e10"))
    b.append(_deva("भारत", cx - 200, cy + 18, 40) + f'<text x="{cx+200}" y="{cy+30}" {F8} font-size="34" fill="#3a2e10">INDIA</text>')
    return B._wrap("".join(b), defs)

def sarnath():
    """Long ago at Sarnath: Ashoka's polished pillar with the lions on top, a stupa behind, deer on the grass."""
    defs = '<linearGradient id="s6sar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6c27a"/><stop offset="1" stop-color="#ffe9c4"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#s6sar)"/>', '<circle cx="640" cy="260" r="60" fill="#fff2c0"/>']
    b.append(f'<path d="M520 1000 C520 820 760 820 760 1000 Z" fill="#c98a5a" stroke="{INK}" stroke-width="5"/><rect x="510" y="990" width="260" height="40" fill="#b07a4a" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<rect y="1010" width="{W}" height="430" fill="#8fbf6a" stroke="{INK}" stroke-width="4"/>')
    for x in (90, 640, 720):
        b.append(f'<path d="M{x} 1150 l30 -10 l40 0 l10 -24 l8 -14 l4 14 l-4 20 M{x+8} 1146 l-4 36 M{x+64} 1146 l4 36" stroke="#7a4b2e" stroke-width="6" fill="none" stroke-linecap="round"/>')
    # pillar: shaft + bell + lions
    b.append(f'<rect x="370" y="560" width="70" height="470" fill="#efe3c8" stroke="{INK}" stroke-width="5"/><path d="M392 580 L392 1010" stroke="#fff" stroke-width="8" opacity=".8"/>')
    b.append(f'<path d="M330 560 Q405 470 480 560 Z" fill="#e6d9b0" stroke="{INK}" stroke-width="5"/>')
    b.append(_capital(405, 302, 0.6, motto=False))
    b.append('<g opacity=".8">' + "".join(f'<path d="M{x} {y} l12 -8 l12 8" stroke="#fff" stroke-width="5" fill="none"/>' for x, y in ((150, 380), (190, 360), (640, 420))) + '</g>')
    return B._wrap("".join(b), defs)

def ashram():
    """Long ago in a forest: the teacher Angiras under a tree, the householder Shaunaka before him with firewood. Silhouettes."""
    defs = '<linearGradient id="s6as" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2a5c"/><stop offset=".6" stop-color="#e07a4a"/><stop offset="1" stop-color="#ffcf8a"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#s6as)"/>']
    for x, h in ((40, 520), (160, 600), (690, 560), (780, 480)):
        b.append(f'<path d="M{x} 1040 L{x} {1040-h}" stroke="#2a1a2a" stroke-width="18"/><circle cx="{x}" cy="{1040-h}" r="{h*0.22:.0f}" fill="#2a1a2a"/>')
    b.append('<path d="M560 1040 L560 560" stroke="#1e121e" stroke-width="34"/><ellipse cx="560" cy="520" rx="220" ry="150" fill="#1e121e"/>')
    b.append(f'<rect y="1040" width="{W}" height="400" fill="#2a1a2a"/>')
    # Angiras seated (right) and Shaunaka standing (left) holding firewood
    b.append('<circle cx="560" cy="890" r="36" fill="#1a0e1a"/><path d="M500 1040 Q500 930 560 930 Q620 930 620 1040 Z" fill="#1a0e1a"/><path d="M548 856 q12 -30 24 0" stroke="#1a0e1a" stroke-width="12"/>')
    b.append('<circle cx="270" cy="800" r="34" fill="#1a0e1a"/><path d="M230 1040 L240 840 L300 840 L310 1040 Z" fill="#1a0e1a"/><path d="M300 880 L350 900 M330 885 L380 875 M330 895 L384 900" stroke="#1a0e1a" stroke-width="9" stroke-linecap="round"/>')
    b.append('<circle cx="430" cy="1010" r="26" fill="#ffb35c" opacity=".9"/><path d="M420 1010 q10 -40 20 0" fill="#ffe08a"/>')
    return B._wrap("".join(b), defs)

def room():
    """Mr Dutta's ground-floor living room: the window with a cricket-ball hole, glass on the floor, tulsi pot, clock, sofa."""
    b = [f'<rect width="{W}" height="{H}" fill="#e8dcc4"/>', f'<rect y="1060" width="{W}" height="380" fill="#b88a5a"/>']
    for x in range(0, W, 120): b.append(f'<path d="M{x} 1060 L{x-60} 1440" stroke="#a07448" stroke-width="3"/>')
    wx, wy = 420, 420
    b.append(f'<rect x="{wx}" y="{wy}" width="330" height="380" fill="#a8d0e0" stroke="{INK}" stroke-width="7"/><path d="M{wx+165} {wy} L{wx+165} {wy+380} M{wx} {wy+190} L{wx+330} {wy+190}" stroke="{INK}" stroke-width="6"/>')
    b.append(f'<path d="M{wx+20} {wy+330} q60 -40 120 -10 l0 40 l-120 0 Z" fill="#8fbf6a" opacity=".7"/>')
    hx, hy = wx + 250, wy + 290
    b.append(f'<circle cx="{hx}" cy="{hy}" r="26" fill="#3a4a50" stroke="{INK}" stroke-width="3"/>')
    for k in range(10):
        a = k * 0.63; r = 50 + (k % 3) * 18
        b.append(f'<path d="M{hx} {hy} L{hx + r*math.cos(a):.0f} {hy + r*math.sin(a):.0f}" stroke="#fff" stroke-width="3"/>')
    for x, y in ((560, 1090), (600, 1110), (650, 1095), (700, 1120), (520, 1130)):
        b.append(f'<path d="M{x} {y} l14 -10 l8 16 Z" fill="#dff1ff" stroke="#6a8a9a" stroke-width="2"/>')
    b.append(f'<circle cx="190" cy="300" r="60" fill="#fbf6e6" stroke="{INK}" stroke-width="6"/><path d="M190 300 L190 260 M190 300 L220 312" stroke="{INK}" stroke-width="5"/>')
    b.append(f'<rect x="90" y="430" width="200" height="150" fill="#c9965a" stroke="{INK}" stroke-width="5"/><rect x="108" y="448" width="164" height="114" fill="#d8c8a8"/><circle cx="190" cy="490" r="26" fill="#8a7a6a"/><path d="M150 562 Q190 510 230 562" fill="#8a7a6a"/>')
    b.append(f'<path d="M60 880 L360 880 L360 1060 L60 1060 Z" fill="#6a8a5a" stroke="{INK}" stroke-width="5"/><rect x="40" y="820" width="340" height="80" rx="20" fill="#7a9a6a" stroke="{INK}" stroke-width="5"/>')
    b.append(f'<path d="M430 980 L510 980 L500 1060 L440 1060 Z" fill="#b9643a" stroke="{INK}" stroke-width="4"/><path d="M470 980 Q450 920 460 880 M470 980 Q490 910 486 870 M470 980 Q470 900 470 860" stroke="#3f7a3c" stroke-width="8" fill="none" stroke-linecap="round"/>')
    return B._wrap("".join(b))

def roof():
    """Rooftop at sunset on 15 August: a paper tricolour on the parapet, two little birds side by side on the water tank."""
    svg = B.rooftop_day(evening=True)
    extra = (f'<path d="M300 918 L300 840" stroke="{INK}" stroke-width="4"/>' + _tricolour(300, 840, 70, 46, wave=False)
             + "".join(f'<g transform="translate({x} 672) scale(1.5)"><ellipse cx="0" cy="0" rx="18" ry="13" fill="{c}" stroke="{INK}" stroke-width="3"/>'
                       f'<circle cx="{12*d}" cy="-12" r="9" fill="{c}" stroke="{INK}" stroke-width="3"/><path d="M{20*d} -12 l{8*d} 3 l{-8*d} 3" fill="#f2a03a"/>'
                       f'<circle cx="{14*d}" cy="-14" r="2" fill="{INK}"/><path d="M-4 12 l0 8 M4 12 l0 8" stroke="{INK}" stroke-width="2"/></g>'
                       for x, c, d in ((500, "#8a6a4a", 1), (548, "#a88a6a", -1))))
    return svg.replace("</svg>", extra + "</svg>")

SCENES = {"s6e06_court": court, "s6e06_court_cricket": lambda: court(False, False), "s6e06_court_broken": lambda: court(True, False),
          "s6e06_coin": coin, "s6e06_sarnath": sarnath, "s6e06_ashram": ashram, "s6e06_room": room, "s6e06_roof": roof}

def _hand(x, y, skin): return f'<ellipse cx="{x}" cy="{y}" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/>'
def props(P, skin):
    o = []
    if "s6e06_coin" in P:
        o.append(f'<circle cx="300" cy="468" r="30" fill="#d8cca0" stroke="{INK}" stroke-width="4"/><circle cx="300" cy="468" r="22" fill="none" stroke="#8a7a50" stroke-width="2"/>'
                 f'<path d="M288 476 L288 458 Q300 446 312 458 L312 476 Z" fill="#a89668"/>' + _hand(300, 506, skin))
    if "s6e06_jalebi" in P:
        o.append(f'<ellipse cx="220" cy="520" rx="130" ry="34" fill="#c9d0d8" stroke="{INK}" stroke-width="5"/>'
                 + "".join(f'<path d="M{x} 508 m-16 0 a16 12 0 1 0 32 0 a10 8 0 1 0 -20 0 a5 4 0 1 0 10 0" stroke="#f08a1c" stroke-width="7" fill="none"/>' for x in (150, 200, 250, 300))
                 + _hand(96, 530, skin) + _hand(344, 530, skin))
    return "".join(o)

INDIC = {"Satyameva": "सत्यमेव", "Jayate": "/ʤˈʌjəteː/", "Shaunaka": "/ʃˈaʊnəkə/", "Angiras": "अङ्गिरस",
         "Satyakama": "/sˌʌtjəkˈɑːmə/", "Ashoka": "अशोक"}
