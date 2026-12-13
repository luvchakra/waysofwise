"""S5E1 The Partridge Problem: Vaishampayana's hermitage (Yajnavalkya walks off, partridges peck up the glowing mantras),
the Sun as a horse teaching Yajnavalkya, the Black vs White Yajur Veda chart, and props (THE ACTION MANUAL notebook,
Baby's neat project, Rohan's messy project). No new voices."""
from .. import backgrounds as B
from .. import characters as C

INK = B.INK
W, H = B.W, B.H
F8 = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
KAL = 'font-family="Kalam" font-weight="700" text-anchor="middle"'
DEV = 'font-family="Tiro Devanagari Sanskrit" text-anchor="middle"'


def _partridge(x, y, k=1.0, flip=False, peck=False):
    """A small round brown-grey partridge (tittiri) with a speckled breast, at (x, y = feet)."""
    t = f'translate({x} {y}) scale({-k if flip else k} {k})'
    head = (-38, -40) if not peck else (-44, -14)
    o = [f'<g transform="{t}">',
         '<path d="M-6 0 L-10 12 M8 0 L6 12" stroke="#c0502a" stroke-width="4"/>',
         f'<ellipse cx="0" cy="-30" rx="40" ry="30" fill="#9a8a72" stroke="{INK}" stroke-width="4"/>',
         f'<path d="M30 -40 Q58 -54 54 -24 Q44 -26 32 -22 Z" fill="#7a6a54" stroke="{INK}" stroke-width="3"/>',
         '<path d="M-8 -44 Q12 -52 26 -36 Q10 -30 -8 -36 Z" fill="#b8865a"/>']
    for i in range(6):
        o.append(f'<circle cx="{-22 + (i % 3) * 10}" cy="{-24 + (i // 3) * 10}" r="3" fill="#5a4a3a"/>')
    hx, hy = head
    o.append(f'<circle cx="{hx}" cy="{hy}" r="17" fill="#c8864a" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="{hx-5}" cy="{hy-4}" r="3.5" fill="{INK}"/>'
             f'<path d="M{hx-16} {hy+2} L{hx-30} {hy+8} L{hx-15} {hy+10} Z" fill="#6a5a3a" stroke="{INK}" stroke-width="2"/>')
    o.append('</g>')
    return "".join(o)


def _sage(x, y, k=1.0, beard="#f4f4f4", robe="#f0e8d0", seated=True, skin="#8d5a3b", hands=False, angry=False, young=False):
    """A sage figure, seated (cross-legged) or standing, anchored at (x, y = base)."""
    o = [f'<g transform="translate({x} {y}) scale({k})">']
    if seated:
        o.append(f'<ellipse cx="0" cy="0" rx="110" ry="32" fill="{robe}" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M-72 0 Q-66 -130 0 -150 Q66 -130 72 0 Z" fill="{robe}" stroke="{INK}" stroke-width="4"/>')
        top = -150
    else:
        o.append(f'<path d="M-60 0 L-50 -240 Q0 -270 50 -240 L60 0 Z" fill="{robe}" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M-50 -230 L40 -110" stroke="#d8b060" stroke-width="10"/>')
        top = -250
    hy = top - 46
    o.append(f'<circle cx="0" cy="{hy}" r="46" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    if not young:
        o.append(f'<path d="M-34 {hy+14} Q0 {hy+110} 34 {hy+14} Z" fill="{beard}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<circle cx="0" cy="{hy-50}" r="20" fill="{INK}"/>')
    if angry:
        o.append(f'<path d="M-26 {hy-16} L-8 {hy-8} M26 {hy-16} L8 {hy-8}" stroke="{INK}" stroke-width="5"/>'
                 f'<circle cx="-16" cy="{hy}" r="4" fill="{INK}"/><circle cx="16" cy="{hy}" r="4" fill="{INK}"/>')
    else:
        o.append(f'<path d="M-24 {hy-4} l12 0 M12 {hy-4} l12 0" stroke="{INK}" stroke-width="4"/>')
        if young:
            o.append(f'<path d="M-14 {hy+20} Q0 {hy+30} 14 {hy+20}" stroke="{INK}" stroke-width="4" fill="none"/>')
    if hands:  # palms joined in prayer
        o.append(f'<path d="M-14 {top+70} L0 {top+20} L14 {top+70} Z" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def _glyphs(cx, cy, n=11, seed=1):
    """Glowing golden syllables (the Yajus mantras) scattered on the ground."""
    import random
    r = random.Random(seed)
    sy = ["यजुः", "ॐ", "स्वाहा", "इषे", "त्वा", "ऊर्जे", "वायवः", "स्थ", "देवः", "सविता", "अग्ने"]
    o = []
    for i in range(n):
        x = cx + r.randint(-260, 260); y = cy + r.randint(-60, 70)
        o.append(f'<circle cx="{x}" cy="{y-10}" r="34" fill="#ffd76a" opacity=".35"/>'
                 f'<text x="{x}" y="{y}" {DEV} font-size="{r.randint(28, 40)}" fill="#c97a10" stroke="#fff3c0" stroke-width="1">{sy[i % len(sy)]}</text>')
    return "".join(o)


def ashram(birds=False):
    """Vaishampayana's forest hermitage. Without birds: the angry teacher under a tree, golden mantras on the ground,
    young Yajnavalkya walking away. With birds: the same ground, partridges pecking up the mantras."""
    defs = '<linearGradient id="s5a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6c66a"/><stop offset="1" stop-color="#f3e3b0"/></linearGradient>'
    o = [f'<rect width="{W}" height="{H}" fill="url(#s5a)"/>',
         '<ellipse cx="260" cy="300" rx="360" ry="190" fill="#3f7a3a"/><ellipse cx="120" cy="360" rx="190" ry="110" fill="#4f8a44"/><ellipse cx="420" cy="380" rx="200" ry="110" fill="#4f8a44"/>',
         '<path d="M230 380 L220 900 L300 900 L290 380 Z" fill="#6a4a2a"/>',
         '<rect x="560" y="680" width="230" height="220" fill="#c9a060" stroke="#2b1f24" stroke-width="5"/><rect x="640" y="770" width="70" height="130" fill="#5a3a22" stroke="#2b1f24" stroke-width="4"/>',
         '<path d="M530 690 L675 560 L820 690 Z" fill="#a8843a" stroke="#2b1f24" stroke-width="5"/>',
         '<path d="M560 670 L675 580 M600 680 L690 590 M650 685 L720 610" stroke="#7a5a2a" stroke-width="3"/>',
         f'<rect y="900" width="{W}" height="540" fill="#c9a86a"/>']
    for i in range(14):
        o.append(f'<path d="M{(i*61)%W} {960+(i*37)%400} l10 -18 l10 18" stroke="#8a7a4a" stroke-width="3" fill="none"/>')
    o.append(_glyphs(405, 1150, 11 if not birds else 7, seed=2))
    if not birds:
        o.append(_sage(250, 960, 1.15, angry=True))
        o.append(_sage(600, 1040, 1.0, seated=False, young=True, skin="#a8704a", robe="#f2e2bc"))
        o.append(f'<path d="M690 800 l70 0 m-20 -16 l20 16 l-20 16" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    else:
        for (x, y, k, fl, pk) in ((180, 1120, 1.1, False, True), (330, 1210, 0.95, True, True), (470, 1100, 1.0, False, True),
                                  (600, 1230, 1.15, True, True), (700, 1100, 0.85, False, False), (110, 1290, 0.9, True, False),
                                  (420, 1330, 1.05, False, True)):
            o.append(_partridge(x, y, k, fl, pk))
        o.append(f'<rect x="135" y="930" width="540" height="70" rx="14" fill="#fff3c0" stroke="{INK}" stroke-width="4"/>'
                 f'<text x="405" y="980" {F8} font-size="42" fill="#6a3a10">TITTIRI = PARTRIDGE</text>')
    return B._wrap("".join(o), defs)


def _horse(x, y, k=1.0):
    """A glowing golden horse (the Sun as Vaji), standing, facing left, at (x, y = hooves)."""
    G = 'stroke="#2b1f24" stroke-width="5" fill="#ffd25a"'
    o = [f'<g transform="translate({x} {y}) scale({k})">',
         '<path d="M110 -190 Q190 -180 175 -50 Q150 -120 112 -150 Z" fill="#f28a1a" stroke="#2b1f24" stroke-width="4"/>',
         f'<rect x="-92" y="-130" width="24" height="130" rx="9" {G}/><rect x="-52" y="-130" width="24" height="130" rx="9" {G}/>',
         f'<rect x="58" y="-130" width="24" height="130" rx="9" {G}/><rect x="92" y="-130" width="24" height="130" rx="9" {G}/>',
         '<path d="M-92 -6 l24 0 M-52 -6 l24 0 M58 -6 l24 0 M92 -6 l24 0" stroke="#8a5a2a" stroke-width="10"/>',
         f'<ellipse cx="10" cy="-170" rx="135" ry="62" {G}/>',
         f'<path d="M-80 -200 L-140 -320 L-96 -340 L-40 -215 Z" {G}/>',
         f'<path d="M-150 -330 Q-130 -362 -96 -346 L-112 -300 Q-160 -268 -200 -280 Q-214 -300 -196 -312 Z" {G}/>',
         '<path d="M-100 -344 Q-60 -300 -40 -214 L-26 -226 Q-50 -300 -92 -352 Z" fill="#f28a1a" stroke="#2b1f24" stroke-width="4"/>',
         '<path d="M-128 -350 L-118 -380 L-108 -346 Z" fill="#ffd25a" stroke="#2b1f24" stroke-width="4"/>',
         '<circle cx="-150" cy="-318" r="6" fill="#2b1f24"/><circle cx="-192" cy="-292" r="3" fill="#2b1f24"/>',
         '<path d="M-180 -282 Q-170 -276 -160 -280" stroke="#2b1f24" stroke-width="3" fill="none"/>',
         '</g>']
    return "".join(o)


def sunhorse():
    """Dawn: a huge sun with rays, the Sun as a golden horse in front of it, young Yajnavalkya praying below."""
    defs = ('<radialGradient id="s5s" cx=".5" cy=".3" r=".8"><stop offset="0" stop-color="#fff2b0"/><stop offset=".4" stop-color="#ffb84a"/>'
            '<stop offset="1" stop-color="#d8562a"/></radialGradient>')
    o = [f'<rect width="{W}" height="{H}" fill="url(#s5s)"/>']
    for i in range(24):
        import math
        a = i * math.pi / 12
        o.append(f'<path d="M{405+math.cos(a)*190} {420+math.sin(a)*190} L{405+math.cos(a)*420} {420+math.sin(a)*420}" stroke="#fff6c8" stroke-width="10" opacity=".55" stroke-linecap="round"/>')
    o.append('<circle cx="405" cy="420" r="170" fill="#fff1a0" stroke="#f2a03a" stroke-width="8"/>')
    o.append(_horse(470, 880, 1.2))
    o.append('<path d="M0 1000 Q200 950 405 980 T810 960 L810 1440 L0 1440 Z" fill="#8a5a3a" stroke="#2b1f24" stroke-width="5"/>')
    o.append(_sage(230, 1220, 1.0, seated=True, young=True, skin="#a8704a", robe="#f2e2bc", hands=True))
    o.append(f'<text x="405" y="1340" {F8} font-size="44" fill="#ffe7b0">VAJI = HORSE</text>')
    return B._wrap("".join(o), defs)


def twoyajur():
    """Chart: two notebooks side by side. BLACK YAJUR (partridge): mantra lines mixed with explanation lines;
    Taittiriya, Maitrayani, Kathaka. WHITE YAJUR (horse): clean mantra lines; Vajasaneyi, 40 chapters, Madhyandina, Kanva."""
    o = [f'<rect width="{W}" height="{H}" fill="#2e5a6a"/>',
         f'<text x="405" y="250" {F8} font-size="52" fill="#fff3c0">TWO YAJUR VEDAS</text>']
    # black book
    o.append(f'<rect x="50" y="330" width="340" height="560" rx="14" fill="#2b2630" stroke="#120f14" stroke-width="6"/>'
             f'<text x="220" y="390" {F8} font-size="38" fill="#fff">BLACK</text>'
             f'<rect x="80" y="410" width="280" height="440" rx="8" fill="#f4ecd8" stroke="{INK}" stroke-width="4"/>')
    for i in range(8):
        y = 450 + i * 50
        if i % 2 == 0:
            o.append(f'<path d="M100 {y} L340 {y}" stroke="#c97a10" stroke-width="9" stroke-linecap="round"/>')
        else:
            o.append(f'<path d="M110 {y-6} L300 {y-6} M110 {y+8} L250 {y+8}" stroke="#7a7a8a" stroke-width="4"/>')
    # white book
    o.append(f'<rect x="420" y="330" width="340" height="560" rx="14" fill="#fbfbf6" stroke="{INK}" stroke-width="6"/>'
             f'<text x="590" y="390" {F8} font-size="38" fill="#2b1f24">WHITE</text>'
             f'<rect x="450" y="410" width="280" height="440" rx="8" fill="#fffdf4" stroke="{INK}" stroke-width="4"/>')
    for i in range(8):
        y = 450 + i * 50
        o.append(f'<path d="M470 {y} L710 {y}" stroke="#c97a10" stroke-width="9" stroke-linecap="round"/>')
    o.append(f'<text x="220" y="935" {KAL} font-size="28" fill="#ffe7b0">mantras + why, mixed</text>'
             f'<text x="590" y="935" {KAL} font-size="28" fill="#ffe7b0">mantras, clean</text>')
    o.append(_partridge(220, 1060, 1.0, False, False))
    o.append(f'<g transform="translate(600 1080) scale(0.3)">' + _horse(0, 0, 1.0) + '</g>')
    for i, t in enumerate(("Taittiriya", "Maitrayani", "Kathaka")):
        o.append(f'<text x="220" y="{1130+i*44}" {F8} font-size="30" fill="#fff">{t}</text>')
    for i, t in enumerate(("Vajasaneyi", "40 chapters", "Madhyandina · Kanva")):
        o.append(f'<text x="590" y="{1130+i*44}" {F8} font-size="30" fill="#fff">{t}</text>')
    return B._wrap("".join(o))


SCENES = {"s5e01_ashram": ashram, "s5e01_partridges": lambda: ashram(True), "s5e01_sunhorse": sunhorse,
          "s5e01_twoyajur": twoyajur}


def props(P, skin):
    o = []
    h = lambda x, y: C._hand(x, y, skin)
    if "s5e01_manual" in P:   # fat brown notebook THE ACTION MANUAL
        o.append(f'<g transform="rotate(-6 220 530)"><rect x="118" y="460" width="204" height="150" rx="8" fill="#8a5a32" stroke="{INK}" stroke-width="6"/>'
                 f'<rect x="118" y="460" width="22" height="150" fill="#6a4426" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="150" y="498" width="160" height="70" rx="4" fill="#f4ecd8" stroke="{INK}" stroke-width="3"/>'
                 f'<text x="230" y="526" {F8} font-size="20" fill="#2b1f24">THE ACTION</text><text x="230" y="552" {F8} font-size="20" fill="#2b1f24">MANUAL</text></g>'
                 + h(118, 566) + h(326, 556))
    if "s5e01_neat" in P:     # Baby's neat project: numbered answers in blue
        o.append(f'<g transform="rotate(-5 220 530)"><rect x="128" y="450" width="184" height="160" rx="4" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
                 f'<text x="220" y="478" {F8} font-size="16" fill="#2e5a8a">TIGERS · BABY</text>'
                 + "".join(f'<text x="146" y="{506+i*24}" font-family="Kalam" font-weight="700" font-size="16" fill="#2e5a8a">{i+1}. ______</text>' for i in range(4))
                 + '</g>' + h(124, 566) + h(318, 560))
    if "s5e01_messy" in P:    # Rohan's messy project: arrows, bubbles, tiger doodle, tea ring
        o.append(f'<g transform="rotate(6 220 530)"><rect x="128" y="450" width="184" height="160" rx="4" fill="#fffbe8" stroke="{INK}" stroke-width="5"/>'
                 f'<text x="220" y="478" {F8} font-size="16" fill="#a8322e">TIGERS · ROHAN</text>'
                 '<path d="M146 500 L230 500 M146 524 L200 524 M150 560 L210 560" stroke="#5a5a6a" stroke-width="4"/>'
                 '<path d="M236 498 Q270 486 280 520" stroke="#a8322e" stroke-width="3" fill="none"/><path d="M274 512 l6 8 l6 -10" stroke="#a8322e" stroke-width="3" fill="none"/>'
                 '<ellipse cx="270" cy="562" rx="30" ry="18" fill="none" stroke="#5a5a6a" stroke-width="3"/>'
                 '<path d="M150 590 q20 -18 40 0 q20 -18 40 0" stroke="#e8902a" stroke-width="5" fill="none"/>'
                 '<circle cx="290" cy="590" r="16" fill="none" stroke="#a8743a" stroke-width="4" opacity=".7"/></g>'
                 + h(124, 572) + h(318, 580))
    return "".join(o)


INDIC = {
    "Yajnavalkya": "/jˈaːɡjəvˈəlkjə/",
    "Taittiriya": "/tˈaɪtɪɾˈiːjə/",
    "Tittiri": "/tˈɪtɪɾiː/",
    "Vajasaneyi": "/vˈaːʤə sənˈeːjiː/",
    "Vaji": "/vˈaːʤiː/",
    "Maitrayani": "/mˈɛtɾaːjəɳˈiː/",
    "Kathaka": "/kˈaːʈəkə/",
    "Kali Puja": "काली पूजा",
    "Madhyandina": "/mˈədjəndˈɪnə/",
    "Kanva": "/kˈəɳvə/",
}
