"""Background scenes (SVG, 810x1440 so the camera can pan inside a 720x1280 frame)."""
import random
W, H = 810, 1440
INK = "#2b1f24"

def _wrap(body, defs=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{defs}</defs>{body}</svg>'

def _skyline(lit, seed=3, base=900, col="#1c1830"):
    r = random.Random(seed); out = []; x = -20
    while x < W:
        w = r.randint(80, 170); h = r.randint(180, 420); top = base - h
        out.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h+600}" fill="{col}" stroke="#120f1f" stroke-width="3"/>')
        if r.random() < .4: out.append(f'<rect x="{x+w*0.6}" y="{top-50}" width="6" height="50" fill="{col}"/><path d="M{x+w*0.6-20} {top-46} L{x+w*0.6+26} {top-46}" stroke="{col}" stroke-width="4"/>')
        for wy in range(top + 24, base - 20, 46):
            for wx in range(int(x) + 16, int(x + w) - 20, 34):
                on = lit and r.random() < .55
                c = "#ffd77a" if on else "#2a2540"
                out.append(f'<rect x="{wx}" y="{wy}" width="18" height="24" rx="2" fill="{c}"/>')
        x += w + r.randint(0, 14)
    return "".join(out)

def rooftop(lit=False):
    defs = ('<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#07081c"/><stop offset=".55" stop-color="#1b1847"/><stop offset="1" stop-color="#3a2a5c"/></linearGradient>'
            '<radialGradient id="glow" cx=".5" cy="1" r=".8"><stop offset="0" stop-color="#ffb35c" stop-opacity=".55"/><stop offset="1" stop-color="#ffb35c" stop-opacity="0"/></radialGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
    b.append('<path d="M0 360 C200 300 420 420 810 330 L810 470 C500 520 260 420 0 500 Z" fill="#8f7fd8" opacity=".07"/>')
    b.append('<path d="M660 170 a46 46 0 1 0 30 80 a40 40 0 1 1 -30 -80 Z" fill="#fff4cf"/>')
    if lit: b.append(f'<rect x="0" y="600" width="{W}" height="500" fill="url(#glow)"/>')
    b.append(_skyline(lit, 7, 930, "#171428"))
    b.append(_skyline(lit, 11, 1010, "#221d38"))
    # roof floor
    b.append(f'<path d="M0 1010 L810 1010 L810 1440 L0 1440 Z" fill="#5c5368" stroke="{INK}" stroke-width="4"/>')
    for y in range(1060, 1440, 70): b.append(f'<path d="M0 {y} L810 {y}" stroke="#4e465a" stroke-width="3"/>')
    # parapet
    b.append(f'<rect x="-10" y="930" width="830" height="90" fill="#857a8e" stroke="{INK}" stroke-width="5"/>')
    b.append(f'<rect x="-10" y="918" width="830" height="20" fill="#9d93a5" stroke="{INK}" stroke-width="4"/>')
    # black water tank + antenna + clothesline
    b.append(f'<rect x="590" y="760" width="170" height="170" rx="20" fill="#26252b" stroke="{INK}" stroke-width="5"/><path d="M590 800 L760 800 M590 850 L760 850 M590 900 L760 900" stroke="#3a3940" stroke-width="5"/><rect x="640" y="736" width="70" height="30" rx="8" fill="#26252b" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<path d="M110 930 L110 640 M60 680 L160 680 M75 720 L145 720 M88 755 L132 755" stroke="#9aa0ad" stroke-width="6" stroke-linecap="round"/>')
    b.append(f'<path d="M160 760 Q380 800 590 780" stroke="#c9c2b7" stroke-width="3" fill="none"/>')
    b.append(f'<path d="M300 784 L300 870 L370 872 L372 790 Z" fill="#d8524b" stroke="{INK}" stroke-width="3"/><path d="M300 806 L371 808 M300 830 L371 832" stroke="#f0d36b" stroke-width="5"/>')
    b.append(f'<path d="M430 792 L426 860 L476 862 L478 792 Z" fill="#7bb3c9" stroke="{INK}" stroke-width="3"/>')
    # potted tulsi
    b.append(f'<path d="M40 1000 L120 1000 L110 1060 L50 1060 Z" fill="#b9643a" stroke="{INK}" stroke-width="4"/><path d="M80 1000 Q60 940 70 900 M80 1000 Q100 930 96 890 M80 1000 Q80 950 82 910" stroke="#3f7a3c" stroke-width="7" fill="none" stroke-linecap="round"/>')
    # shital pati mat
    b.append(f'<path d="M60 1180 L760 1180 L800 1440 L20 1440 Z" fill="#d9b86a" stroke="{INK}" stroke-width="5"/>')
    for i in range(0, 14): b.append(f'<path d="M{60+i*50} 1180 L{20+i*56} 1440" stroke="#bf9a4c" stroke-width="3"/>')
    b.append(f'<path d="M60 1180 L760 1180" stroke="#9a3a2a" stroke-width="10"/>')
    return _wrap("".join(b), defs)

def bedroom():
    b = [f'<rect width="{W}" height="{H}" fill="#f0b676"/>', f'<rect y="1080" width="{W}" height="360" fill="#a86a43"/>']
    for y in range(1100, 1440, 60): b.append(f'<path d="M0 {y} L810 {y}" stroke="#94593a" stroke-width="3"/>')
    b.append(f'<path d="M0 1080 L810 1080" stroke="{INK}" stroke-width="5"/>')
    # window with night
    b.append(f'<rect x="450" y="330" width="280" height="340" fill="#1d1d46" stroke="{INK}" stroke-width="8"/><path d="M590 330 L590 670 M450 500 L730 500" stroke="#e7d2a8" stroke-width="10"/>')
    for (x, y) in ((490, 380), (660, 420), (520, 560), (700, 600), (620, 370)): b.append(f'<circle cx="{x}" cy="{y}" r="3" fill="#fff"/>')
    b.append(f'<path d="M430 320 L750 320" stroke="#7a4b2e" stroke-width="10" stroke-linecap="round"/><path d="M440 320 Q470 520 450 700 L430 700 Z M740 320 Q710 520 730 700 L750 700 Z" fill="#3f8f7b" stroke="{INK}" stroke-width="4"/>')
    # fan
    b.append(f'<rect x="398" y="0" width="14" height="110" fill="#d9d4cc" stroke="{INK}" stroke-width="3"/><ellipse cx="405" cy="118" rx="38" ry="16" fill="#ece6dc" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M405 118 L170 150 L176 168 Z M405 118 L640 150 L634 168 Z" fill="#ece6dc" stroke="{INK}" stroke-width="4"/>')
    # poster + shelf
    b.append(f'<rect x="80" y="300" width="200" height="260" rx="6" fill="#7e57c2" stroke="{INK}" stroke-width="5"/><circle cx="180" cy="400" r="58" fill="#ffd34d" stroke="{INK}" stroke-width="4"/><path d="M110 520 L250 520" stroke="#fff" stroke-width="10" stroke-linecap="round"/>')
    b.append(f'<rect x="60" y="640" width="260" height="16" fill="#7a4b2e" stroke="{INK}" stroke-width="3"/>')
    for i, c in enumerate(("#e8465a", "#4aa3df", "#ffd34d", "#5cbf7a", "#f08a3c")): b.append(f'<rect x="{80+i*30}" y="{570 - (i%2)*12}" width="24" height="{70 + (i%2)*12}" fill="{c}" stroke="{INK}" stroke-width="3"/>')
    # bed
    b.append(f'<rect x="20" y="960" width="780" height="300" rx="24" fill="#4f6fbf" stroke="{INK}" stroke-width="6"/><rect x="20" y="900" width="780" height="90" rx="20" fill="#e9e1f2" stroke="{INK}" stroke-width="6"/>')
    for x in range(60, 800, 90): b.append(f'<circle cx="{x}" cy="1110" r="16" fill="#ffd34d" opacity=".8"/>')
    return _wrap("".join(b))

def cosmos():
    defs = ('<radialGradient id="neb" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#6b3fa0" stop-opacity=".9"/><stop offset=".5" stop-color="#2b1b5c" stop-opacity=".6"/><stop offset="1" stop-color="#05040f" stop-opacity="1"/></radialGradient>'
            '<radialGradient id="core" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff3d6"/><stop offset=".3" stop-color="#ffb86b" stop-opacity=".6"/><stop offset="1" stop-color="#ff7a59" stop-opacity="0"/></radialGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="#05040f"/><rect width="{W}" height="{H}" fill="url(#neb)"/>']
    for k in range(4):
        b.append(f'<path d="M405 640 C{405+260} {640-120+k*30} {405+200} {640+260} 405 {640+180} C{405-200} {640+120} {405-160} {640-160} 405 {640-120}" fill="none" stroke="#c8a6ff" stroke-opacity="{.25-k*.05}" stroke-width="{24-k*5}" transform="rotate({k*45} 405 640)"/>')
    b.append('<circle cx="405" cy="640" r="150" fill="url(#core)"/>')
    return _wrap("".join(b), defs)

def card():
    b = [f'<rect width="{W}" height="{H}" fill="#140f2b"/>']
    for r in range(120, 900, 70):
        b.append(f'<circle cx="405" cy="720" r="{r}" fill="none" stroke="#d6a648" stroke-opacity=".07" stroke-width="2"/>')
    for k in range(24):
        b.append(f'<path d="M405 720 L405 40" stroke="#d6a648" stroke-opacity=".05" stroke-width="2" transform="rotate({k*15} 405 720)"/>')
    return _wrap("".join(b))

def stairs():
    """Apartment stairwell (Shanti Apartments), afternoon light."""
    b = [f'<rect width="{W}" height="{H}" fill="#cfe3c8"/>', f'<rect y="0" width="{W}" height="120" fill="#b9d2b0"/>']
    b.append(f'<rect y="760" width="{W}" height="20" fill="#9fbf95" stroke="{INK}" stroke-width="3"/>')   # dado line
    b.append(f'<rect y="780" width="{W}" height="660" fill="#a9c79e"/>')
    # window with afternoon sky + grill
    b.append(f'<rect x="470" y="210" width="250" height="330" fill="#ffe3a3" stroke="{INK}" stroke-width="8"/><circle cx="640" cy="300" r="46" fill="#fff4cf"/>'
             f'<path d="M470 420 Q560 380 720 430 L720 540 L470 540 Z" fill="#f4b86a"/>')
    for x in range(500, 720, 40): b.append(f'<path d="M{x} 210 L{x} 540" stroke="#4a4a52" stroke-width="5"/>')
    b.append(f'<path d="M470 375 L720 375" stroke="#4a4a52" stroke-width="5"/>')
    b.append(f'<path d="M490 540 L720 900" stroke="#ffe7b0" stroke-width="0"/><path d="M470 540 L720 540 L810 1000 L360 1000 Z" fill="#fff3c4" opacity=".25"/>')
    # meter boxes + switch
    b.append(f'<rect x="70" y="250" width="200" height="150" rx="8" fill="#6a7d8c" stroke="{INK}" stroke-width="5"/>')
    for i in range(3): b.append(f'<circle cx="{115+i*55}" cy="310" r="18" fill="#e6eef2" stroke="{INK}" stroke-width="3"/><rect x="{100+i*55}" y="345" width="30" height="16" fill="#1f2a33"/>')
    b.append(f'<path d="M170 400 L170 560 M190 400 L190 560" stroke="#2e2e34" stroke-width="5"/>')
    b.append(f'<text x="170" y="640" font-family="Baloo 2" font-weight="800" font-size="44" fill="#4f6b48" text-anchor="middle">3rd</text>')
    # steps going up to the right
    for i in range(9):
        x = -40 + i * 100; y = 1440 - i * 70
        b.append(f'<path d="M{x} {y} L{x} {y-70} L{x+100} {y-70} L{x+100} {y} Z" fill="#b8a99a" stroke="{INK}" stroke-width="4"/>')
        b.append(f'<path d="M{x} {y-70} L{x+100} {y-70}" stroke="#d9ccbd" stroke-width="8"/>')
    b.append(f'<path d="M-40 1440 L860 810 L860 1440 Z" fill="#8f8275"/>')
    for i in range(9):
        x = -40 + i * 100; y = 1440 - i * 70
        b.append(f'<rect x="{x}" y="{y-70}" width="100" height="70" fill="#c9bcae" stroke="{INK}" stroke-width="4"/><path d="M{x} {y-70} L{x+100} {y-70}" stroke="#e5dacd" stroke-width="8"/>')
    # railing
    b.append(f'<path d="M-40 1180 L860 550" stroke="#5a3b2a" stroke-width="16" stroke-linecap="round"/>')
    for i in range(10):
        x = -20 + i * 95; y0 = 1166 - i * 66.5; b.append(f'<path d="M{x} {y0} L{x} {y0+200}" stroke="#3b3b40" stroke-width="6"/>')
    return _wrap("".join(b))

def ancient():
    """Story-telling scene for the verses: a fire-lit night of long ago, with honey-dripping dice."""
    defs = ('<radialGradient id="fire" cx=".5" cy=".62" r=".55"><stop offset="0" stop-color="#ffb347" stop-opacity=".9"/><stop offset=".45" stop-color="#a1441f" stop-opacity=".55"/><stop offset="1" stop-color="#1a0d0a" stop-opacity="1"/></radialGradient>'
            '<linearGradient id="hon" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffcf4a"/><stop offset="1" stop-color="#e08a12"/></linearGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="#1a0d0a"/><rect width="{W}" height="{H}" fill="url(#fire)"/>']
    r = random.Random(4)
    for _ in range(60): b.append(f'<circle cx="{r.uniform(0,W):.0f}" cy="{r.uniform(0,420):.0f}" r="{r.uniform(1,2.5):.1f}" fill="#ffe9c4" opacity="{r.uniform(.3,.8):.2f}"/>')
    # distant hills + huts
    b.append('<path d="M0 820 C150 720 300 760 420 700 C560 640 680 720 810 680 L810 1000 L0 1000 Z" fill="#3a1d14"/>')
    for x in (120, 620): b.append(f'<path d="M{x-60} 840 L{x} 780 L{x+60} 840 Z" fill="#5a2e1a" stroke="{INK}" stroke-width="4"/><rect x="{x-48}" y="840" width="96" height="70" fill="#7a4325" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<rect y="980" width="{W}" height="460" fill="#4a2615"/>')
    # fire
    b.append(f'<path d="M330 1160 L480 1160 L460 1185 L350 1185 Z" fill="#5a3320" stroke="{INK}" stroke-width="4"/>'
             '<path d="M405 1160 C350 1120 360 1060 395 1010 C392 1060 430 1060 425 1010 C470 1060 470 1120 405 1160 Z" fill="#ff9a2e"/>'
             '<path d="M405 1158 C380 1130 384 1095 404 1066 C410 1100 432 1110 405 1158 Z" fill="#ffe27a"/>')
    # three big dice with honey
    for (x, y, rot, pips) in ((170, 520, -14, 5), (405, 430, 6, 3), (640, 540, 16, 6)):
        g = [f'<rect x="-80" y="-80" width="160" height="160" rx="26" fill="#f4e4c4" stroke="{INK}" stroke-width="7"/>']
        pos = {1: [(0, 0)], 3: [(-40, -40), (0, 0), (40, 40)], 5: [(-40, -40), (40, -40), (0, 0), (-40, 40), (40, 40)], 6: [(-40, -45), (-40, 0), (-40, 45), (40, -45), (40, 0), (40, 45)]}[pips]
        for (px, py) in pos: g.append(f'<circle cx="{px}" cy="{py}" r="13" fill="#7a1f1f"/>')
        g.append('<path d="M-80 -60 C-80 -84 -60 -84 -40 -82 L40 -82 C64 -82 82 -80 80 -52 C70 -40 62 -6 56 -40 C50 -20 44 26 34 -38 C24 -30 18 -10 8 -44 C-4 -30 -10 4 -20 -42 C-30 -30 -40 -16 -48 -44 C-58 -30 -66 -24 -80 -60 Z" fill="url(#hon)" stroke="#a65e0c" stroke-width="3"/>')
        g.append('<path d="M-30 -70 Q0 -78 30 -70" stroke="#fff3b0" stroke-width="6" fill="none" stroke-linecap="round" opacity=".8"/>')
        # hook
        g.append('<path d="M80 60 C110 60 116 20 96 10" stroke="#9aa0ad" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M96 10 L88 24" stroke="#9aa0ad" stroke-width="8" stroke-linecap="round"/>')
        b.append(f'<g transform="translate({x} {y}) rotate({rot})">{"".join(g)}</g>')
    return _wrap("".join(b), defs)

def kitchen(day=False):
    """Kitchen with the fridge and Baby's drawing: a golden dragon in a cabbage hat. day=True: daylight, steam pot."""
    b = [f'<rect width="{W}" height="{H}" fill="#f3d9a6"/>']
    for x in range(0, W, 60):
        for y in range(560, 900, 60): b.append(f'<rect x="{x}" y="{y}" width="58" height="58" fill="#fbf2dc" stroke="#e2d3b2" stroke-width="2"/>')
    b.append(f'<rect y="900" width="{W}" height="60" fill="#6b4a33" stroke="{INK}" stroke-width="5"/><rect y="960" width="{W}" height="480" fill="#8a6244"/>')
    b.append(f'<rect x="20" y="1000" width="230" height="300" fill="#7a5539" stroke="{INK}" stroke-width="4"/><rect x="560" y="1000" width="230" height="300" fill="#7a5539" stroke="{INK}" stroke-width="4"/>')
    # steel utensils on a shelf
    b.append(f'<rect x="20" y="470" width="300" height="14" fill="#6b4a33" stroke="{INK}" stroke-width="3"/>')
    for i, w in enumerate((60, 80, 50, 70)): b.append(f'<rect x="{30+i*72}" y="{470-w}" width="{w*0.8:.0f}" height="{w}" rx="8" fill="#c9d0d8" stroke="{INK}" stroke-width="3"/>')
    # window at night
    sky = "#9fd8f2" if day else "#1d1d46"
    b.append(f'<rect x="60" y="150" width="220" height="250" fill="{sky}" stroke="{INK}" stroke-width="7"/><path d="M170 150 L170 400 M60 275 L280 275" stroke="#e7d2a8" stroke-width="8"/>')
    if day:  # stove with a bubbling pot on the counter
        b.append(f'<rect x="40" y="860" width="300" height="40" rx="6" fill="#3a3a40" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M90 860 L100 760 L280 760 L290 860 Z" fill="#c9d0d8" stroke="{INK}" stroke-width="5"/><path d="M80 760 L300 760" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M140 740 q-14 -30 0 -60 q14 -30 0 -60 M190 740 q-14 -30 0 -60 q14 -30 0 -60 M240 740 q-14 -30 0 -60 q14 -30 0 -60" stroke="#fff" stroke-width="6" fill="none" opacity=".7" stroke-linecap="round"/>')
    # fridge
    b.append(f'<rect x="400" y="160" width="330" height="760" rx="30" fill="#e8eef3" stroke="{INK}" stroke-width="7"/><path d="M400 430 L730 430" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="690" y="240" width="16" height="120" rx="8" fill="#9aa4ae"/><rect x="690" y="470" width="16" height="160" rx="8" fill="#9aa4ae"/>')
    # drawing taped on fridge
    b.append(f'<g transform="rotate(-3 565 620)"><rect x="440" y="470" width="250" height="300" fill="#fffdf6" stroke="{INK}" stroke-width="4"/>'
             '<rect x="530" y="458" width="70" height="24" fill="#f3e3a0" opacity=".8"/>'
             '<path d="M480 690 C470 620 520 580 560 600 C590 560 640 580 640 620 C680 610 690 660 660 690 Z" fill="#f2b632" stroke="#8a5a10" stroke-width="4"/>'
             '<path d="M640 620 C660 590 680 600 676 580" stroke="#8a5a10" stroke-width="4" fill="none"/><circle cx="600" cy="612" r="6" fill="#2b1f24"/>'
             '<path d="M520 600 L540 560 L556 600 M560 596 L578 552 L594 594" fill="#f2b632" stroke="#8a5a10" stroke-width="3"/>'
             '<ellipse cx="596" cy="572" rx="40" ry="22" fill="#9ed36a" stroke="#4d7a2a" stroke-width="4"/><path d="M566 570 Q596 552 626 570 M580 562 Q596 580 612 562" stroke="#4d7a2a" stroke-width="3" fill="none"/>'
             '<text x="565" y="740" font-family="Kalam" font-weight="700" font-size="27" fill="#c0392b" text-anchor="middle">Don\'t spin. Grow.</text></g>')
    # magnets
    for (x, y, c) in ((450, 240, "#e8465a"), (520, 300, "#4aa3df"), (600, 230, "#5cbf7a")): b.append(f'<circle cx="{x}" cy="{y}" r="16" fill="{c}" stroke="{INK}" stroke-width="3"/>')
    if not day: b.append(f'<rect width="{W}" height="{H}" fill="#1a1030" opacity=".18"/>')   # night
    return _wrap("".join(b))

def chariot():
    """For the hymn on giving: a great chariot wheel rolling along a golden road at sunset."""
    defs = ('<linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3d2a6b"/><stop offset=".5" stop-color="#e0774a"/><stop offset="1" stop-color="#ffc56b"/></linearGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#sun)"/>', '<circle cx="405" cy="700" r="150" fill="#ffe08a" opacity=".85"/>']
    b.append('<path d="M0 760 C180 700 300 740 420 720 C560 690 680 730 810 700 L810 1440 L0 1440 Z" fill="#7a4a3a"/>')
    b.append('<path d="M0 900 C200 860 600 880 810 850 L810 1440 L0 1440 Z" fill="#a8683e"/>')
    b.append(f'<path d="M300 1440 L380 880 L430 880 L520 1440 Z" fill="#e8b764" stroke="{INK}" stroke-width="3" opacity=".9"/>')
    # wheel
    cx, cy, R = 405, 560, 230
    sp = "".join(f'<path d="M{cx} {cy} L{cx} {cy-R+22}" stroke="#7a4b23" stroke-width="16" transform="rotate({k*30} {cx} {cy})"/>' for k in range(12))
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="40"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#b06a2c" stroke-width="30"/>{sp}'
             f'<circle cx="{cx}" cy="{cy}" r="44" fill="#d99a35" stroke="{INK}" stroke-width="6"/><circle cx="{cx}" cy="{cy}" r="14" fill="{INK}"/>')
    for k in range(8): b.append(f'<circle cx="{cx}" cy="{cy-R}" r="9" fill="#ffd34d" stroke="{INK}" stroke-width="2" transform="rotate({k*45} {cx} {cy})"/>')
    # motion lines + grain sacks and coins rolling with it
    b.append(f'<path d="M100 520 L40 520 M110 600 L30 600 M120 680 L50 680" stroke="#fff3c4" stroke-width="8" stroke-linecap="round" opacity=".7"/>')
    for (x, y) in ((690, 860), (150, 900)): b.append(f'<path d="M{x-40} {y+60} C{x-50} {y} {x-20} {y-20} {x} {y-30} C{x+20} {y-20} {x+50} {y} {x+40} {y+60} Z" fill="#e9d6a6" stroke="{INK}" stroke-width="4"/><path d="M{x-14} {y-26} L{x+14} {y-26}" stroke="#a0522d" stroke-width="6"/>')
    for (x, y) in ((560, 960), (600, 990), (250, 1000)): b.append(f'<circle cx="{x}" cy="{y}" r="20" fill="#ffd34d" stroke="{INK}" stroke-width="4"/>')
    return _wrap("".join(b), defs)

def school():
    """Classroom at lunch break: green board, desks, sunny windows."""
    b = [f'<rect width="{W}" height="{H}" fill="#f6e7c8"/>', f'<rect y="1000" width="{W}" height="440" fill="#c8a27a"/>']
    b.append(f'<rect x="60" y="150" width="690" height="330" rx="10" fill="#2f5d4a" stroke="#6b4a33" stroke-width="18"/>')
    b.append('<text x="405" y="260" font-family="Kalam" font-weight="700" font-size="48" fill="#f4f1e8" text-anchor="middle">LUNCH BREAK</text>'
             '<text x="405" y="340" font-family="Kalam" font-size="34" fill="#cfe8d8" text-anchor="middle">Class 5B  ·  Monday</text>'
             '<path d="M200 380 Q260 410 330 380" stroke="#f4f1e8" stroke-width="4" fill="none"/>')
    for x in (60, 470):
        b.append(f'<rect x="{x}" y="560" width="280" height="300" fill="#bfe6f5" stroke="{INK}" stroke-width="7"/><path d="M{x+140} 560 L{x+140} 860 M{x} 710 L{x+280} 710" stroke="#e7d2a8" stroke-width="8"/>')
        b.append(f'<path d="M{x} 860 L{x+280} 860 L{x+180} 1000 L{x-60} 1000 Z" fill="#fff6cf" opacity=".35"/>')
    b.append(f'<path d="M0 1000 L810 1000" stroke="{INK}" stroke-width="5"/>')
    # desks
    b.append(f'<rect x="-20" y="1150" width="850" height="60" rx="8" fill="#9a6b42" stroke="{INK}" stroke-width="5"/><rect x="-20" y="1210" width="850" height="240" fill="#7d5434"/>')
    return _wrap("".join(b))

def living():
    """Living room in the evening: front door, sofa, lamp, wall clock, Thakurda's photo."""
    b = [f'<rect width="{W}" height="{H}" fill="#e9c9a0"/>', f'<rect y="1040" width="{W}" height="400" fill="#9b6b48"/>']
    for y in range(1080, 1440, 70): b.append(f'<path d="M0 {y} L810 {y}" stroke="#87593a" stroke-width="3"/>')
    b.append(f'<rect x="80" y="380" width="220" height="660" fill="#7a4b2e" stroke="{INK}" stroke-width="7"/><circle cx="270" cy="720" r="12" fill="#f2c14e" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M80 380 L300 380 L300 1040 L80 1040" fill="none" stroke="#5a3520" stroke-width="10"/>')
    b.append(f'<circle cx="560" cy="250" r="64" fill="#fffaf0" stroke="{INK}" stroke-width="7"/><path d="M560 250 L560 205 M560 250 L594 262" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
    b.append(f'<rect x="420" y="400" width="150" height="190" fill="#d6c7a8" stroke="#6b4a33" stroke-width="10"/><circle cx="495" cy="470" r="34" fill="#8c8c8c"/><path d="M445 580 Q495 520 545 580 Z" fill="#8c8c8c"/>'
             f'<path d="M420 400 Q495 360 570 400" stroke="#f08a3c" stroke-width="6" fill="none"/>')
    b.append(f'<path d="M690 330 L740 330 L760 420 L670 420 Z" fill="#ffd27a" stroke="{INK}" stroke-width="4"/><path d="M715 420 L715 980" stroke="{INK}" stroke-width="7"/><circle cx="715" cy="380" r="110" fill="#ffd27a" opacity=".2"/>')
    b.append(f'<rect x="330" y="820" width="460" height="230" rx="30" fill="#3f8f7b" stroke="{INK}" stroke-width="6"/><rect x="350" y="760" width="420" height="110" rx="26" fill="#4ea38c" stroke="{INK}" stroke-width="6"/>')
    return _wrap("".join(b))

def parkstreet():
    """Park Street at Christmas: lights strung across the road, the old cathedral, shops."""
    defs = '<linearGradient id="ps" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0b26"/><stop offset="1" stop-color="#2a1d4a"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#ps)"/>']
    # cathedral (left): white gothic front with spire and rose window
    b.append(f'<path d="M40 1000 L40 560 L150 430 L260 560 L260 1000 Z" fill="#e9e2d0" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M130 430 L150 250 L170 430 Z" fill="#e9e2d0" stroke="{INK}" stroke-width="5"/><path d="M150 250 L150 210 M136 226 L164 226" stroke="#e9e2d0" stroke-width="6"/>'
             f'<circle cx="150" cy="640" r="46" fill="#4a6fbf" stroke="{INK}" stroke-width="5"/><path d="M150 594 L150 686 M104 640 L196 640 M118 608 L182 672 M182 608 L118 672" stroke="#f2c14e" stroke-width="4"/>'
             f'<path d="M110 1000 L110 820 Q150 760 190 820 L190 1000 Z" fill="#6b4a33" stroke="{INK}" stroke-width="5"/>')
    # shops (right) with glowing windows
    b.append(f'<rect x="300" y="520" width="520" height="480" fill="#4a3358" stroke="{INK}" stroke-width="5"/>')
    for (x, label, c) in ((330, "CAKES", "#ffd27a"), (580, "CAFE", "#ff9a8a")):
        b.append(f'<rect x="{x}" y="760" width="200" height="200" fill="{c}" stroke="{INK}" stroke-width="5"/><rect x="{x}" y="700" width="200" height="50" fill="#2b1f24"/>'
                 f'<text x="{x+100}" y="736" font-family="Baloo 2" font-weight="800" font-size="34" fill="{c}" text-anchor="middle">{label}</text>')
    for x in range(330, 790, 70): b.append(f'<rect x="{x}" y="570" width="40" height="60" fill="#ffd77a" opacity=".8"/>')
    # road
    b.append(f'<rect y="1000" width="{W}" height="440" fill="#3a3540"/><path d="M405 1440 L405 1000" stroke="#d9d4cc" stroke-width="10" stroke-dasharray="40 40"/>')
    # strings of lights (arches across the road)
    import math
    for k, (y0, sag) in enumerate(((120, 90), (260, 80), (400, 70))):
        pts = []
        for i in range(0, 41):
            x = i * W / 40; y = y0 + sag * math.sin(math.pi * i / 40)
            pts.append((x, y))
        b.append('<path d="M' + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + '" stroke="#555" stroke-width="2" fill="none"/>')
        cols = ("#ffd34d", "#ff6b8a", "#7fd1ff", "#9dff8a")
        for i, (x, y) in enumerate(pts[::2]):
            b.append(f'<circle cx="{x:.0f}" cy="{y+8:.0f}" r="9" fill="{cols[(i+k)%4]}"/><circle cx="{x:.0f}" cy="{y+8:.0f}" r="18" fill="{cols[(i+k)%4]}" opacity=".25"/>')
    # star in the middle
    b.append(f'<path d="M405 470 l18 40 44 5 -33 29 10 43 -39 -22 -39 22 10 -43 -33 -29 44 -5 Z" fill="#ffe27a" stroke="#c99a1f" stroke-width="4"/>')
    return _wrap("".join(b), defs)

def phuchka():
    """A phuchka stall at night: glass-box cart, kerosene lamp glow, street behind."""
    b = [f'<rect width="{W}" height="{H}" fill="#1c1838"/>', _skyline(True, 5, 820, "#262044")]
    b.append(f'<rect y="820" width="{W}" height="620" fill="#3a3540"/>')
    b.append('<circle cx="560" cy="700" r="260" fill="#ffcf7a" opacity=".22"/>')
    # cart
    b.append(f'<rect x="300" y="760" width="460" height="60" fill="#c0392b" stroke="{INK}" stroke-width="6"/><rect x="320" y="820" width="420" height="240" fill="#e8b764" stroke="{INK}" stroke-width="6"/>'
             f'<circle cx="380" cy="1080" r="40" fill="#2b1f24" stroke="#888" stroke-width="8"/><circle cx="700" cy="1080" r="40" fill="#2b1f24" stroke="#888" stroke-width="8"/>')
    b.append(f'<path d="M340 760 L370 560 L700 560 L730 760 Z" fill="#cfeaff" fill-opacity=".35" stroke="{INK}" stroke-width="6"/>')
    for (x, y) in ((420, 700), (470, 690), (520, 700), (570, 690), (620, 700), (445, 650), (495, 645), (545, 650), (595, 645), (520, 605)):
        b.append(f'<circle cx="{x}" cy="{y}" r="24" fill="#e0b36a" stroke="#8a5a20" stroke-width="3"/>')
    b.append(f'<path d="M560 560 L560 470" stroke="{INK}" stroke-width="5"/><path d="M536 470 L584 470 L576 420 L544 420 Z" fill="#ffd27a" stroke="{INK}" stroke-width="4"/><ellipse cx="560" cy="450" rx="10" ry="16" fill="#ff8a1f"/>')
    b.append(f'<text x="540" y="800" font-family="Baloo 2" font-weight="800" font-size="34" fill="#fff6d8" text-anchor="middle">PHUCHKA</text>')
    # string light on the cart
    for i in range(9): b.append(f'<circle cx="{320+i*52}" cy="550" r="7" fill="{("#ffd34d","#ff6b8a","#7fd1ff")[i%3]}"/>')
    return _wrap("".join(b))

def onelight():
    """One light, many names: a single sun, with the names of the gods along its rays."""
    defs = ('<radialGradient id="ol" cx=".5" cy=".42" r=".6"><stop offset="0" stop-color="#fff3d6"/><stop offset=".18" stop-color="#ffcf6b"/><stop offset=".5" stop-color="#7a3f8c"/><stop offset="1" stop-color="#140f2b"/></radialGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#ol)"/>']
    cx, cy = 405, 600
    names = ["INDRA", "MITRA", "VARUNA", "AGNI", "GARUTMAN", "YAMA", "MATARISHVAN", "TRUTH"]
    for k, n in enumerate(names):
        a = k * 45
        b.append(f'<path d="M{cx} {cy} L{cx} {cy-560}" stroke="#ffe7a8" stroke-opacity=".35" stroke-width="26" transform="rotate({a} {cx} {cy})"/>')
        import math
        tx, ty = cx + 250 * math.sin(math.radians(a)), cy - 250 * math.cos(math.radians(a))
        rot = a + 180 if 90 < a < 270 else a   # keep names readable
        b.append(f'<text x="{tx:.0f}" y="{ty:.0f}" font-family="Baloo 2" font-weight="800" font-size="34" fill="#fff6d8" text-anchor="middle" dominant-baseline="middle" opacity=".9" transform="rotate({rot} {tx:.0f} {ty:.0f})">{n}</text>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="110" fill="#fffaf0" stroke="#ffd27a" stroke-width="10"/><text x="{cx}" y="{cy+18}" font-family="Baloo 2" font-weight="800" font-size="56" fill="#c47a12" text-anchor="middle">ONE</text>')
    return _wrap("".join(b), defs)

def hall(done=False):
    """Community hall of Shanti Apartments. done=True: decorated for Saraswati Puja (planets, beige drapes, marigolds, pink lotus)."""
    b = [f'<rect width="{W}" height="{H}" fill="#efe2c6"/>', f'<rect y="1020" width="{W}" height="420" fill="#b99a7a"/>']
    for x in range(0, W, 90): b.append(f'<path d="M{x} 1020 L{x-60} 1440" stroke="#a88a6a" stroke-width="3"/>')
    b.append(f'<path d="M0 1020 L810 1020" stroke="{INK}" stroke-width="5"/>')
    if not done:   # chaos: boxes, tangled garlands, a ladder
        b.append(f'<rect x="80" y="860" width="160" height="160" fill="#c9a06a" stroke="{INK}" stroke-width="5"/><rect x="560" y="900" width="180" height="120" fill="#c9a06a" stroke="{INK}" stroke-width="5"/>')
        b.append(f'<path d="M330 1020 L380 520 M450 1020 L500 520" stroke="#8a6a3a" stroke-width="12"/>' + "".join(f'<path d="M{338+i*5} {960-i*55} L{458+i*5} {960-i*55}" stroke="#8a6a3a" stroke-width="10"/>' for i in range(8)))
        b.append('<path d="M60 300 C200 420 260 200 400 360 C520 480 600 240 760 380" stroke="#ff9f1c" stroke-width="18" fill="none" stroke-dasharray="4 18" stroke-linecap="round"/>')
        b.append(f'<text x="405" y="220" font-family="Baloo 2" font-weight="800" font-size="40" fill="#9a7a5a" text-anchor="middle">COMMUNITY HALL</text>')
        return _wrap("".join(b))
    # drapes
    for x in range(0, W, 120): b.append(f'<path d="M{x} 0 Q{x+60} 260 {x+120} 0 L{x+120} 1020 Q{x+60} 980 {x} 1020 Z" fill="#e6d3b3" stroke="#cdb48e" stroke-width="3"/>')
    # planets on the ceiling
    for (x, y, r, c) in ((120, 140, 46, "#f2c14e"), (300, 90, 30, "#e8465a"), (520, 150, 56, "#4aa3df"), (700, 100, 34, "#8bc34a")):
        b.append(f'<path d="M{x} 0 L{x} {y-r}" stroke="#555" stroke-width="2"/><circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="4"/>')
    b.append('<ellipse cx="520" cy="150" rx="84" ry="16" fill="none" stroke="#2b1f24" stroke-width="4"/>')
    # marigold garlands
    for k in range(3):
        y = 300 + k * 30
        b.append("".join(f'<circle cx="{x}" cy="{y + 40*__import__("math").sin(x/129)}" r="13" fill="{("#ff9f1c","#ffbf3c")[(x//26)%2]}"/>' for x in range(0, W, 26)))
    # pink lotus altar
    b.append(f'<rect x="230" y="880" width="350" height="140" fill="#fff4e0" stroke="{INK}" stroke-width="5"/>')
    for k, (dx, h) in enumerate(((-150, 150), (-90, 220), (0, 280), (90, 220), (150, 150))):
        b.append(f'<path d="M405 880 C{405+dx-70} {880-h*0.5} {405+dx-20} {880-h} {405+dx} {880-h} C{405+dx+20} {880-h} {405+dx+70} {880-h*0.5} 405 880 Z" fill="#ff6fa8" stroke="#b0306a" stroke-width="4"/>')
    # Veena + speaker
    b.append(f'<rect x="660" y="880" width="90" height="140" rx="10" fill="#333" stroke="{INK}" stroke-width="4"/><circle cx="705" cy="930" r="26" fill="#555"/><circle cx="705" cy="990" r="16" fill="#555"/>')
    # chart paper by the door
    b.append(f'<rect x="30" y="520" width="170" height="220" fill="#fffdf6" stroke="{INK}" stroke-width="4"/><text x="115" y="580" font-family="Baloo 2" font-weight="800" font-size="22" fill="#c0392b" text-anchor="middle">SAM</text>'
             f'<text x="115" y="610" font-family="Baloo 2" font-weight="800" font-size="20" fill="#c0392b" text-anchor="middle">GACCHADHVAM</text><text x="115" y="660" font-family="Baloo 2" font-size="18" fill="#333" text-anchor="middle">Same vibe,</text><text x="115" y="686" font-family="Baloo 2" font-size="18" fill="#333" text-anchor="middle">same team!</text>')
    return _wrap("".join(b))

def circle():
    """Moving together: friends in a ring around one lamp, under the stars."""
    import math
    defs = '<radialGradient id="cl" cx=".5" cy=".55" r=".6"><stop offset="0" stop-color="#ffcf6b" stop-opacity=".9"/><stop offset=".35" stop-color="#7a3f8c" stop-opacity=".7"/><stop offset="1" stop-color="#140f2b"/></radialGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="#140f2b"/><rect width="{W}" height="{H}" fill="url(#cl)"/>']
    cx, cy = 405, 760
    cols = ("#e8465a", "#4aa3df", "#ffd34d", "#8bc34a", "#9d8de4", "#ff9f1c", "#3f8f7b", "#ff6fa8")
    pts = [(cx + 300 * math.cos(math.radians(a)), cy + 150 * math.sin(math.radians(a))) for a in range(0, 360, 45)]
    for i, (x, y) in enumerate(pts):
        nx, ny = pts[(i + 1) % 8]
        b.append(f'<path d="M{x:.0f} {y-40:.0f} L{nx:.0f} {ny-40:.0f}" stroke="#ffe7a8" stroke-width="6" opacity=".8"/>')
    for i, (x, y) in sorted(enumerate(pts), key=lambda t: t[1][1]):
        s = 1.3 + 0.5 * (y - (cy - 150)) / 300
        b.append(f'<path d="M{x-40*s:.0f} {y+70*s:.0f} C{x-40*s:.0f} {y-30*s:.0f} {x+40*s:.0f} {y-30*s:.0f} {x+40*s:.0f} {y+70*s:.0f} Z" fill="{cols[i]}" stroke="#2b1f24" stroke-width="4"/>'
                 f'<circle cx="{x:.0f}" cy="{y-48*s:.0f}" r="{30*s:.0f}" fill="#c98d60" stroke="#2b1f24" stroke-width="4"/>')
    b.append(f'<path d="M385 780 L425 780 L418 740 L392 740 Z" fill="#d99a35" stroke="#2b1f24" stroke-width="4"/><path d="M405 740 C390 712 398 690 405 676 C412 690 420 712 405 740 Z" fill="#ffd34d"/>')
    return _wrap("".join(b), defs)

def ghat(stage="grey"):
    """Prinsep Ghat on the Hooghly with Vidyasagar Setu. stage: grey (before dawn) | dawn (Ushas, pink-gold) | sun (sunrise, gold water)."""
    sky = {"grey": ("#3a3f55", "#6b6f80", "#8a8d99"), "dawn": ("#2e2a5c", "#e77fa0", "#ffc36b"), "sun": ("#6fa8d8", "#ffb35c", "#ffe08a")}[stage]
    water = {"grey": "#5a5f70", "dawn": "#9a6f8a", "sun": "#e0a040"}[stage]
    defs = f'<linearGradient id="gs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset=".6" stop-color="{sky[1]}"/><stop offset="1" stop-color="{sky[2]}"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#gs)"/>']
    if stage == "sun": b.append('<circle cx="560" cy="700" r="90" fill="#ff9a2e"/><circle cx="560" cy="700" r="160" fill="#ffcf6b" opacity=".35"/>')
    if stage == "dawn": b.append('<ellipse cx="560" cy="760" rx="420" ry="120" fill="#ffd27a" opacity=".45"/>')
    # cable-stayed bridge silhouette
    bc = "#2b2838" if stage != "sun" else "#5a4a5a"
    b.append(f'<rect x="0" y="690" width="{W}" height="16" fill="{bc}"/>')
    for px in (250, 620):
        b.append(f'<path d="M{px-14} 760 L{px} 420 L{px+14} 760 Z" fill="{bc}"/>')
        for k in range(1, 8): b.append(f'<path d="M{px} {440+k*6} L{px-k*34} 692 M{px} {440+k*6} L{px+k*34} 692" stroke="{bc}" stroke-width="2"/>')
    # river
    b.append(f'<rect y="760" width="{W}" height="300" fill="{water}"/>')
    for y in range(790, 1050, 40): b.append(f'<path d="M{(y*7)%200} {y} l120 0 M{(y*7)%200+300} {y+14} l160 0" stroke="#ffffff" stroke-opacity=".25" stroke-width="4"/>')
    if stage == "sun": b.append('<path d="M520 770 L600 770 L640 1050 L480 1050 Z" fill="#ffe7a8" opacity=".55"/>')
    # boat
    b.append(f'<path d="M80 860 Q170 900 260 860 L240 890 L100 890 Z" fill="#5a3b2a" stroke="#2b1f24" stroke-width="4"/>')
    # ghat steps + pavilion
    st = {"grey": "#8a8578", "dawn": "#c9a58a", "sun": "#e8d3b0"}[stage]
    for i in range(6): b.append(f'<rect x="-10" y="{1050+i*66}" width="830" height="66" fill="{st}" stroke="#2b1f24" stroke-width="3"/>')
    b.append(f'<path d="M640 1050 L640 860 M790 1050 L790 860" stroke="#f4f1e8" stroke-width="18"/><path d="M620 860 L810 860 L790 820 L640 820 Z" fill="#f4f1e8" stroke="#2b1f24" stroke-width="4"/>')
    return _wrap("".join(b), defs)

def street_dawn():
    """Empty Kolkata street before dawn: a yellow taxi, a milkman on a cycle, one sleepy dog."""
    b = [f'<rect width="{W}" height="{H}" fill="#3b3f63"/>', _skyline(False, 9, 900, "#2a2c4a")]
    b.append(f'<rect y="900" width="{W}" height="540" fill="#4a4a55"/><path d="M0 1120 L810 1120" stroke="#e8e2d0" stroke-width="10" stroke-dasharray="60 50"/>')
    for x in (120, 520): b.append(f'<path d="M{x} 900 L{x} 520 L{x+80} 520" stroke="#2b2838" stroke-width="10" fill="none"/><circle cx="{x+80}" cy="530" r="22" fill="#ffe08a"/><circle cx="{x+80}" cy="530" r="70" fill="#ffe08a" opacity=".18"/>')
    # taxi
    b.append(f'<path d="M200 1000 L240 920 L520 920 L580 1000 L640 1010 L640 1080 L160 1080 L160 1010 Z" fill="#f5c518" stroke="#2b1f24" stroke-width="6"/>'
             f'<path d="M260 930 L380 930 L380 995 L230 995 Z M395 930 L510 930 L555 995 L395 995 Z" fill="#9fc6e0" stroke="#2b1f24" stroke-width="4"/>'
             f'<rect x="340" y="896" width="80" height="24" rx="4" fill="#2b1f24"/><text x="380" y="914" font-family="Baloo 2" font-weight="800" font-size="16" fill="#f5c518" text-anchor="middle">TAXI</text>'
             f'<circle cx="260" cy="1080" r="38" fill="#2b1f24" stroke="#888" stroke-width="8"/><circle cx="540" cy="1080" r="38" fill="#2b1f24" stroke="#888" stroke-width="8"/>')
    # milkman on cycle + dog
    b.append(f'<circle cx="690" cy="1060" r="34" fill="none" stroke="#2b1f24" stroke-width="6"/><circle cx="780" cy="1060" r="34" fill="none" stroke="#2b1f24" stroke-width="6"/><path d="M690 1060 L730 1010 L780 1060 M730 1010 L720 960" stroke="#2b1f24" stroke-width="6" fill="none"/>'
             f'<rect x="700" y="1000" width="30" height="40" fill="#c9d0d8" stroke="#2b1f24" stroke-width="3"/><circle cx="722" cy="930" r="20" fill="#8d5a3b"/><path d="M722 950 L728 1000" stroke="#f4f1e8" stroke-width="18"/>')
    b.append(f'<ellipse cx="80" cy="1200" rx="60" ry="22" fill="#b07a4a" stroke="#2b1f24" stroke-width="4"/><circle cx="130" cy="1186" r="20" fill="#b07a4a" stroke="#2b1f24" stroke-width="4"/><path d="M124 1186 l8 0" stroke="#2b1f24" stroke-width="3"/>')
    return _wrap("".join(b))

def ferry():
    """On the Hooghly ferry: deck rail, brown river, Howrah Bridge (steel truss) across a hazy afternoon sky."""
    defs = '<linearGradient id="fs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9cc6e0"/><stop offset="1" stop-color="#f1dcb0"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#fs)"/>', '<g opacity=".35">' + _skyline(False, 5, 760, "#8f8aa0").replace('fill="#2a2540"', 'fill="#8f8aa0"') + '</g>']
    c = "#55606b"
    # Howrah Bridge: deck, two tall towers, truss top chord (high at towers, dips mid-span), lattice
    b.append(f'<rect x="-10" y="640" width="{W+20}" height="22" fill="{c}"/>')
    top = lambda x: 430 + 0.00055 * (x - 405) ** 2 * (-1) + 160 if 170 < x < 640 else 430 + abs(x - (150 if x < 405 else 660)) * 0.9
    pts = []
    for x in range(-10, W + 20, 30):
        if 150 <= x <= 660: y = 470 + 120 * (1 - ((x - 405) / 255) ** 2) * 0.0 + 60 * (1 - abs(x - 405) / 255)
        else: y = 420 + abs(x - (150 if x < 405 else 660)) * 1.1
        pts.append((x, min(y, 640)))
    b.append('<path d="' + " ".join(("M" if i == 0 else "L") + f"{x} {y:.0f}" for i, (x, y) in enumerate(pts)) + f'" stroke="{c}" stroke-width="12" fill="none"/>')
    for i, (x, y) in enumerate(pts[:-1]):
        x2, y2 = pts[i + 1]
        b.append(f'<path d="M{x} {y:.0f} L{x2} 640 M{x} 640 L{x2} {y2:.0f} M{x} {y:.0f} L{x} 640" stroke="{c}" stroke-width="4"/>')
    for px in (150, 660):
        b.append(f'<path d="M{px-24} 760 L{px-16} 400 L{px+16} 400 L{px+24} 760" fill="{c}" stroke="#3a424a" stroke-width="4"/>')
    # river
    b.append(f'<rect y="760" width="{W}" height="360" fill="#9b7a52"/>')
    for y in range(790, 1110, 36): b.append(f'<path d="M{(y*11)%260} {y} l140 0 M{(y*11)%260+360} {y+12} l120 0" stroke="#f4e3c0" stroke-opacity=".35" stroke-width="4"/>')
    b.append('<path d="M560 840 Q600 860 660 840 L650 860 L570 860 Z" fill="#5a3b2a" stroke="#2b1f24" stroke-width="3"/>')
    # ferry deck + rail + roof posts
    b.append(f'<rect y="1120" width="{W}" height="320" fill="#c96a3a" stroke="#2b1f24" stroke-width="5"/>')
    for x in range(0, W, 28): b.append(f'<rect x="{x}" y="1120" width="28" height="320" fill="none" stroke="#a8552c" stroke-width="2"/>')
    b.append(f'<path d="M0 1010 L{W} 1010 M0 1060 L{W} 1060" stroke="#f4f1e8" stroke-width="10"/>')
    for x in range(30, W, 90): b.append(f'<path d="M{x} 1010 L{x} 1120" stroke="#f4f1e8" stroke-width="8"/>')
    b.append(f'<path d="M30 0 L30 1120 M780 0 L780 1120" stroke="#2e7d6b" stroke-width="18"/><rect x="0" y="0" width="{W}" height="70" fill="#2e7d6b" stroke="#2b1f24" stroke-width="5"/>')
    return _wrap("".join(b), defs)

def rivermap():
    """Map quest: the ten rivers of RV 10.75.5 from east to west. The Sarasvati is a dotted red line marked MISSING."""
    b = [f'<rect width="{W}" height="{H}" fill="#efe6c8"/>']
    for x in range(0, W, 60): b.append(f'<path d="M{x} 0 L{x} {H}" stroke="#d8cca6" stroke-width="2"/>')
    for y in range(0, H, 60): b.append(f'<path d="M0 {y} L{W} {y}" stroke="#d8cca6" stroke-width="2"/>')
    b.append('<path d="M60 300 Q200 220 380 260 Q560 220 760 330 L780 1200 Q560 1260 380 1180 Q200 1240 40 1150 Z" fill="#dfe8c0" stroke="#9a8a60" stroke-width="4"/>')
    blue = "#3a8fd0"; F = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
    def lbl(x, y, t, sub, col="#2b1f24"):
        return (f'<rect x="{x-len(t)*10-10}" y="{y-30}" width="{len(t)*20+20}" height="64" rx="14" fill="#fffaf0" opacity=".9"/>'
                f'<text x="{x}" y="{y}" {F} font-size="30" fill="{col}">{t}</text>'
                f'<text x="{x}" y="{y+26}" {F} font-size="20" fill="#6a5a40">{sub}</text>')
    # Ganga (east, right) and Yamuna
    b.append(f'<path d="M520 420 Q560 640 640 760 Q700 860 780 900" stroke="{blue}" stroke-width="12" fill="none"/>')
    b.append(f'<path d="M470 420 Q480 620 560 700 Q600 740 640 760" stroke="{blue}" stroke-width="9" fill="none"/>')
    b.append(lbl(690, 700, "GANGA", "Ganga") + lbl(440, 560, "YAMUNA", "Yamuna"))
    # Sarasvati, missing
    b.append('<path d="M380 400 Q370 600 330 780 Q300 900 250 1020" stroke="#e8243a" stroke-width="8" stroke-dasharray="18 14" fill="none"/>')
    b.append(lbl(440, 960, "SARASVATI", "MISSING?", "#c41a30"))
    # Punjab rivers
    for x0, x1, name, mod in ((300, 220, "SHUTUDRI", "Sutlej"), (230, 160, "PARUSHNI", "Ravi"), (170, 110, "ASIKNI", "Chenab"), (110, 70, "VITASTA", "Jhelum")):
        b.append(f'<path d="M{x0} 380 Q{x0-10} 560 {x1} 740 Q{x1-20} 820 {x1+40} 900" stroke="{blue}" stroke-width="7" fill="none"/>')
    b.append(lbl(260, 360, "SHUTUDRI", "Sutlej") + lbl(150, 480, "PARUSHNI", "Ravi"))
    b.append(lbl(120, 600, "ASIKNI", "Chenab") + lbl(100, 1060, "VITASTA", "Jhelum"))
    # arrow east to west
    b.append(f'<path d="M640 1240 L170 1240" stroke="#2b1f24" stroke-width="8"/><path d="M170 1240 l30 -18 l0 36 Z" fill="#2b1f24"/>')
    b.append(f'<text x="405" y="1290" {F} font-size="28" fill="#2b1f24">EAST  to  WEST</text>')
    b.append(f'<text x="405" y="200" {F} font-size="36" fill="#2b1f24">RV 10.75.5</text>')
    return _wrap("".join(b))

def camp():
    """Sundarbans eco-camp at night: bamboo porch, rules board, creek, black mangrove forest, a fisherman's lantern, stars."""
    r = random.Random(146)
    b = [f'<rect width="{W}" height="{H}" fill="#0b1026"/>']
    for _ in range(90): b.append(f'<circle cx="{r.randint(0, W)}" cy="{r.randint(0, 560)}" r="{r.choice((1.5, 2, 2.5))}" fill="#fff" opacity="{r.uniform(.4, .95):.2f}"/>')
    b.append('<circle cx="660" cy="170" r="44" fill="#f4ecd0"/><circle cx="680" cy="160" r="44" fill="#0b1026"/>')
    # mangrove forest across the creek
    for k in range(26):
        x = k * 34 - 20; h = r.randint(160, 300)
        b.append(f'<ellipse cx="{x}" cy="{780-h/2}" rx="{r.randint(50, 80)}" ry="{h/2+30}" fill="#0f2418"/>')
    b.append(f'<rect y="700" width="{W}" height="120" fill="#0f2418"/>')
    for x in range(10, W, 46): b.append(f'<path d="M{x} 820 L{x+12} 780 L{x+24} 820 M{x+12} 820 L{x+12} 780" stroke="#1d3a26" stroke-width="4" fill="none"/>')
    # fireflies
    for _ in range(14): b.append(f'<circle cx="{r.randint(20, 790)}" cy="{r.randint(560, 800)}" r="4" fill="#e8ff8a" opacity=".85"/>')
    # creek + fisherman's lantern boat
    b.append(f'<rect y="820" width="{W}" height="190" fill="#14203a"/>')
    for y in range(840, 1000, 34): b.append(f'<path d="M{(y*13)%300} {y} l110 0 M{(y*13)%300+380} {y+10} l90 0" stroke="#8fa8d8" stroke-opacity=".25" stroke-width="3"/>')
    b.append('<path d="M520 900 Q580 930 650 900 L636 922 L534 922 Z" fill="#2a1e18"/><path d="M600 900 L600 858" stroke="#2a1e18" stroke-width="4"/><circle cx="600" cy="852" r="9" fill="#ffd77a"/><circle cx="600" cy="852" r="28" fill="#ffc84a" opacity=".3"/>'
             '<path d="M590 920 L610 990" stroke="#ffd77a" stroke-opacity=".3" stroke-width="10"/>')
    # fence
    for x in range(0, W, 60): b.append(f'<path d="M{x} 1010 L{x} 940" stroke="#4a3a2a" stroke-width="8"/>')
    b.append(f'<path d="M0 960 L{W} 960 M0 990 L{W} 990" stroke="#4a3a2a" stroke-width="5"/>')
    # bamboo porch
    b.append(f'<rect y="1010" width="{W}" height="430" fill="#7a5a32"/>')
    for x in range(0, W, 36): b.append(f'<rect x="{x}" y="1010" width="36" height="430" fill="none" stroke="#5a4020" stroke-width="3"/><path d="M{x} {1060+(x%3)*40} l36 0" stroke="#5a4020" stroke-width="3"/>')
    # hut wall + window (right) and rules board (left)
    b.append('<rect x="690" y="560" width="140" height="460" fill="#6a4a2a" stroke="#2b1f24" stroke-width="5"/><path d="M670 570 L830 470 L830 570 Z" fill="#a88a4a" stroke="#2b1f24" stroke-width="5"/>'
             '<rect x="716" y="660" width="80" height="90" fill="#ffcf7a" opacity=".55" stroke="#2b1f24" stroke-width="4"/>')
    F = 'font-family="Baloo 2" font-weight="800"'
    b.append(f'<path d="M80 1010 L80 820 M250 1010 L250 820" stroke="#5a4020" stroke-width="10"/><rect x="50" y="620" width="230" height="210" rx="8" fill="#c9a86a" stroke="#2b1f24" stroke-width="5"/>'
             f'<text x="165" y="660" {F} font-size="24" fill="#2b1f24" text-anchor="middle">CAMP RULES</text>'
             f'<text x="66" y="704" {F} font-size="18" fill="#2b1f24">1. Stay inside the</text><text x="86" y="726" {F} font-size="18" fill="#2b1f24">fence after dark</text>'
             f'<text x="66" y="756" {F} font-size="18" fill="#2b1f24">2. No loud music</text>'
             f'<text x="66" y="786" {F} font-size="18" fill="#2b1f24">3. Respect the forest.</text><text x="86" y="808" {F} font-size="18" fill="#2b1f24">It was here first.</text>')
    return _wrap("".join(b))

def _frog(x, y, k, sing=False):
    """A cartoon frog; k = size. sing=True puffs the throat sac."""
    g = "#5fae4a"
    sac = f'<ellipse cx="{x}" cy="{y+18*k}" rx="{22*k}" ry="{16*k}" fill="#e8f0a0" stroke="#2b1f24" stroke-width="3"/>' if sing else ""
    return (f'<ellipse cx="{x}" cy="{y}" rx="{46*k}" ry="{30*k}" fill="{g}" stroke="#2b1f24" stroke-width="4"/>'
            f'<circle cx="{x-24*k}" cy="{y-26*k}" r="{14*k}" fill="{g}" stroke="#2b1f24" stroke-width="4"/><circle cx="{x+24*k}" cy="{y-26*k}" r="{14*k}" fill="{g}" stroke="#2b1f24" stroke-width="4"/>'
            f'<circle cx="{x-24*k}" cy="{y-27*k}" r="{6*k}" fill="#2b1f24"/><circle cx="{x+24*k}" cy="{y-27*k}" r="{6*k}" fill="#2b1f24"/>'
            f'<path d="M{x-20*k} {y-2*k} Q{x} {y+10*k} {x+20*k} {y-2*k}" stroke="#2b1f24" stroke-width="3" fill="none"/>{sac}')

def monsoon():
    """Monsoon night from the balcony of Shanti Apartments: rain, the flooded pond behind the building, a frog choir on lily pads."""
    r = random.Random(7103)
    b = [f'<rect width="{W}" height="{H}" fill="#1c2a44"/>', _skyline(True, 11, 640, "#16203a")]
    b.append(f'<rect y="640" width="{W}" height="800" fill="#24405a"/>')
    # pond
    b.append('<ellipse cx="405" cy="900" rx="430" ry="190" fill="#2e5a6a" stroke="#1a3040" stroke-width="6"/>')
    for x, y in ((180, 880), (420, 940), (640, 870), (300, 1010), (560, 1020)):
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="70" ry="22" fill="#3f8a4a" stroke="#1e4a26" stroke-width="3"/>')
    b.append(_frog(420, 915, 1.25, True) + _frog(180, 860, 0.9, True) + _frog(640, 852, 0.85) + _frog(560, 1006, 0.5, True) + _frog(300, 996, 0.6))
    for x, y in ((300, 760), (520, 770)): b.append(f'<ellipse cx="{x}" cy="{y}" rx="40" ry="10" fill="none" stroke="#8fb8d8" stroke-width="3" opacity=".5"/>')
    # rain
    for _ in range(140):
        x = r.randint(0, W); y = r.randint(0, 1100)
        b.append(f'<path d="M{x} {y} l-10 34" stroke="#bcd4f0" stroke-width="3" opacity=".45"/>')
    # balcony railing + floor
    b.append(f'<rect y="1120" width="{W}" height="320" fill="#b9a07a" stroke="#2b1f24" stroke-width="5"/>')
    b.append(f'<path d="M0 1060 L{W} 1060" stroke="#3a3a48" stroke-width="12"/>')
    for x in range(10, W, 44): b.append(f'<path d="M{x} 1060 L{x} 1120" stroke="#3a3a48" stroke-width="6"/>')
    b.append(f'<rect x="0" y="0" width="{W}" height="40" fill="#2b2838"/><path d="M0 40 L{W} 40" stroke="#1a1824" stroke-width="6"/>')
    return _wrap("".join(b))

def loft():
    """Dusty loft: slanted roof beams, one bulb, boxes, and Grandpa's black tin trunk with his name on the lid, open."""
    b = [f'<rect width="{W}" height="{H}" fill="#3a2c26"/>']
    b.append(f'<path d="M0 0 L{W} 0 L{W} 260 L0 520 Z" fill="#2a1e1a"/>')
    for x in range(-200, W + 200, 130): b.append(f'<path d="M{x} 0 L{x-160} 560" stroke="#5a4030" stroke-width="16"/>')
    b.append('<path d="M420 0 L420 200" stroke="#222" stroke-width="4"/><circle cx="420" cy="220" r="22" fill="#ffe7a0"/><circle cx="420" cy="230" r="230" fill="#ffd27a" opacity=".16"/>')
    b.append(f'<rect y="1040" width="{W}" height="400" fill="#5a4234"/>')
    for y in range(1080, 1440, 60): b.append(f'<path d="M0 {y} L{W} {y}" stroke="#4a3428" stroke-width="3"/>')
    for x, y, w, h in ((20, 760, 200, 280), (60, 600, 150, 160), (620, 820, 180, 220)):
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#a8845a" stroke="#2b1f24" stroke-width="5"/><path d="M{x} {y+40} L{x+w} {y+40}" stroke="#8a6a44" stroke-width="5"/>')
    # dust specks in the light
    r = random.Random(11)
    for _ in range(40): b.append(f'<circle cx="{r.randint(250, 600)}" cy="{r.randint(250, 900)}" r="2.5" fill="#fff3c0" opacity=".6"/>')
    # trunk
    b.append('<rect x="250" y="880" width="320" height="180" rx="10" fill="#1f1f24" stroke="#0d0d10" stroke-width="6"/>'
             '<path d="M250 880 L290 760 L610 760 L570 880 Z" fill="#2b2b33" stroke="#0d0d10" stroke-width="6"/>'
             '<path d="M250 880 L262 892 M570 880 L558 892 M250 1060 L262 1048 M570 1060 L558 1048" stroke="#a0582a" stroke-width="14"/>'
             '<rect x="395" y="930" width="30" height="40" rx="4" fill="#c9a25a" stroke="#2b1f24" stroke-width="3"/>'
             '<text x="450" y="830" font-family="Baloo 2" font-weight="800" font-size="26" fill="#e8e2d0" opacity=".8" text-anchor="middle" transform="skewX(-14) translate(205 0)">S. K. CHATTOPADHYAY</text>')
    return _wrap("".join(b))

def shrine():
    """The prayer corner: Grandpa's black-and-white photo with a marigold garland, a brass lamp burning in front, and the old clue paper under its stand."""
    b = [f'<rect width="{W}" height="{H}" fill="#e9c9a0"/>', f'<rect y="1000" width="{W}" height="440" fill="#9b6b48"/>']
    b.append('<rect x="200" y="300" width="410" height="700" fill="#d9b98a" stroke="#7a5a3a" stroke-width="6"/>')
    b.append('<rect x="275" y="380" width="260" height="330" fill="#e8e2d0" stroke="#4a3020" stroke-width="16"/><rect x="300" y="405" width="210" height="280" fill="#9a9a9a"/>'
             '<circle cx="405" cy="510" r="62" fill="#c8c8c8"/><path d="M330 685 Q405 590 480 685 Z" fill="#6a6a6a"/>'
             '<circle cx="380" cy="505" r="18" fill="none" stroke="#333" stroke-width="5"/><circle cx="430" cy="505" r="18" fill="none" stroke="#333" stroke-width="5"/><path d="M398 505 L412 505" stroke="#333" stroke-width="4"/>'
             '<path d="M385 545 Q405 560 425 545" stroke="#333" stroke-width="4" fill="none"/>')
    for i in range(15):
        t = i / 14; x = 275 + 260 * t; y = 380 + 120 * (1 - (2 * t - 1) ** 2) * 1.0 + 300 * (t if t < .5 else 1 - t)
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="16" fill="{"#f08a3c" if i % 2 else "#ffc23a"}" stroke="#a0501a" stroke-width="2"/>')
    # shelf, lamp stand, paper, lamp
    b.append('<rect x="180" y="840" width="450" height="30" fill="#7a4b2e" stroke="#2b1f24" stroke-width="4"/>')
    b.append('<rect x="360" y="806" width="90" height="34" rx="6" fill="#8a5a2e" stroke="#2b1f24" stroke-width="4"/><path d="M340 840 L470 840 L462 830 L348 830 Z" fill="#f3e3b0" stroke="#b8a070" stroke-width="2"/>')
    b.append('<path d="M370 806 Q405 760 440 806 Z" fill="#d4a032" stroke="#2b1f24" stroke-width="4"/><path d="M395 772 L415 772 L410 740 L400 740 Z" fill="#d4a032" stroke="#2b1f24" stroke-width="3"/>'
             '<path d="M405 738 Q392 712 405 690 Q418 712 405 738 Z" fill="#ffb02e"/><path d="M405 734 Q399 720 405 706 Q411 720 405 734 Z" fill="#fff3a0"/>'
             '<circle cx="405" cy="715" r="90" fill="#ffd27a" opacity=".22"/>')
    b.append('<circle cx="250" cy="820" r="16" fill="#f08a3c"/><circle cx="560" cy="820" r="16" fill="#ffc23a"/><circle cx="275" cy="826" r="12" fill="#ffc23a"/>')
    return _wrap("".join(b))

def rooftop_fire():
    """Rooftop at night with a small fire in an old iron bucket, sweet potatoes roasting."""
    svg = rooftop(True)
    fire = ('<ellipse cx="405" cy="1180" rx="260" ry="200" fill="#ff9a3c" opacity=".14"/>'
            '<path d="M340 1140 L470 1140 L455 1250 L355 1250 Z" fill="#3a3a44" stroke="#15151a" stroke-width="6"/><path d="M340 1160 L470 1160" stroke="#55555f" stroke-width="5"/>'
            '<path d="M352 1140 Q370 1060 392 1120 Q405 1030 422 1110 Q442 1060 458 1140 Z" fill="#ff7a1a"/><path d="M375 1140 Q392 1090 405 1125 Q418 1085 435 1140 Z" fill="#ffd84a"/>'
            '<ellipse cx="380" cy="1142" rx="16" ry="9" fill="#8a3a5a"/><ellipse cx="428" cy="1144" rx="16" ry="9" fill="#8a3a5a"/>')
    return svg.replace("</svg>", fire + "</svg>")

def palmleaf():
    """Close-up: an old palm-leaf manuscript on red cloth, wooden covers, string through the leaves, scratched script lines."""
    b = [f'<rect width="{W}" height="{H}" fill="#3a2c26"/>', '<rect x="40" y="420" width="730" height="620" rx="30" fill="#a8322e" stroke="#2b1f24" stroke-width="6"/>']
    b.append('<path d="M40 470 Q400 430 770 480 M40 980 Q400 1020 770 990" stroke="#c8504a" stroke-width="6" fill="none"/>')
    b.append('<rect x="90" y="520" width="630" height="70" rx="10" fill="#6a4426" stroke="#2b1f24" stroke-width="5"/>')
    for i in range(5):
        y = 610 + i * 62
        b.append(f'<rect x="{90+i*3}" y="{y}" width="630" height="54" rx="10" fill="#d8b878" stroke="#8a6a3a" stroke-width="3"/>')
        for k in range(3): b.append(f'<path d="M{120+i*3} {y+14+k*13} L{380} {y+14+k*13} M{440} {y+14+k*13} L{690-k*30} {y+14+k*13}" stroke="#4a3020" stroke-width="3" stroke-dasharray="7 4 12 3"/>')
        b.append(f'<circle cx="405" cy="{y+27}" r="8" fill="#3a2c26"/>')
    b.append('<rect x="90" y="925" width="630" height="70" rx="10" fill="#6a4426" stroke="#2b1f24" stroke-width="5"/><path d="M405 520 L405 995" stroke="#e8d8a8" stroke-width="5"/>')
    b.append('<circle cx="405" cy="760" r="300" fill="#ffe7a0" opacity=".08"/>')
    return _wrap("".join(b))

def bookpiles():
    """Living-room floor: two piles of books with sticky-note labels SHRUTI (heard) and SMRITI (remembered)."""
    b = [f'<rect width="{W}" height="{H}" fill="#e9c9a0"/>', f'<rect y="760" width="{W}" height="680" fill="#9b6b48"/>']
    for y in range(800, 1440, 70): b.append(f'<path d="M0 {y} L810 {y}" stroke="#87593a" stroke-width="3"/>')
    b.append('<rect x="560" y="200" width="200" height="420" fill="#7a4b2e" stroke="#2b1f24" stroke-width="5"/>')
    for y in (260, 360, 460, 560): b.append(f'<path d="M560 {y} L760 {y}" stroke="#2b1f24" stroke-width="5"/>')
    F = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
    cols = ["#a8322e", "#2e5a8a", "#2e7d6b", "#c98a2a", "#6a3a7a", "#8a6a3a"]
    def pile(cx, n, seed):
        r = random.Random(seed); out = []; y = 1090
        for i in range(n):
            w = r.randint(180, 250); h = r.randint(36, 56); x = cx - w / 2 + r.randint(-14, 14)
            out.append(f'<rect x="{x:.0f}" y="{y-h}" width="{w}" height="{h}" rx="5" fill="{cols[(i+seed)%6]}" stroke="#2b1f24" stroke-width="4"/><path d="M{x+12:.0f} {y-h/2:.0f} L{x+w-12:.0f} {y-h/2:.0f}" stroke="#f3e3b0" stroke-width="3" opacity=".6"/>')
            y -= h
        return "".join(out), y
    p1, t1 = pile(220, 4, 1); p2, t2 = pile(590, 6, 3)
    b.append(p1 + p2)
    b.append(f'<g transform="rotate(-5 220 {t1-60})"><rect x="120" y="{t1-120}" width="200" height="90" fill="#ffe46a" stroke="#2b1f24" stroke-width="3"/><text x="220" y="{t1-82}" {F} font-size="34" fill="#2b1f24">SHRUTI</text><text x="220" y="{t1-50}" {F} font-size="20" fill="#2b1f24">heard</text></g>')
    b.append(f'<g transform="rotate(4 590 {t2-60})"><rect x="490" y="{t2-120}" width="200" height="90" fill="#8ae0ff" stroke="#2b1f24" stroke-width="3"/><text x="590" y="{t2-82}" {F} font-size="34" fill="#2b1f24">SMRITI</text><text x="590" y="{t2-50}" {F} font-size="20" fill="#2b1f24">remembered</text></g>')
    return _wrap("".join(b))

def seers():
    """Long ago: a rishi sits in meditation under a great tree at dawn; rings of sound come down to him from the sky."""
    defs = '<linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1840"/><stop offset=".6" stop-color="#6a4a8a"/><stop offset="1" stop-color="#e8a86a"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#sg)"/>']
    for k in range(1, 7): b.append(f'<path d="M{405-k*70} {200+k*60} Q405 {120+k*60} {405+k*70} {200+k*60}" stroke="#ffe7a0" stroke-width="5" fill="none" opacity="{1-k*0.12:.2f}"/>')
    b.append('<path d="M0 900 Q200 820 405 860 Q600 820 810 900 L810 1440 L0 1440 Z" fill="#2a3a2a"/>')
    b.append('<path d="M620 900 L640 520 L670 900 Z" fill="#3a2a1a"/><ellipse cx="640" cy="500" rx="220" ry="150" fill="#1e3a26"/><ellipse cx="560" cy="560" rx="120" ry="80" fill="#24482e"/>')
    # rishi silhouette, cross-legged, with topknot
    b.append('<ellipse cx="405" cy="985" rx="110" ry="34" fill="#1a1414"/><path d="M330 985 Q340 880 405 860 Q470 880 480 985 Z" fill="#1a1414"/><circle cx="405" cy="830" r="38" fill="#1a1414"/><circle cx="405" cy="786" r="16" fill="#1a1414"/>')
    b.append('<circle cx="405" cy="830" r="90" fill="#ffe7a0" opacity=".18"/>')
    return _wrap("".join(b), defs)

def party():
    """Rhea's birthday: living room with balloons, a HAPPY BIRTHDAY RHEA banner, a cake on a table, kids' carpet."""
    svg = living()
    F = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
    extra = ['<path d="M40 100 Q405 160 770 100" stroke="#2b1f24" stroke-width="3" fill="none"/>']
    for i, ch in enumerate("HAPPY BIRTHDAY RHEA"):
        if ch == " ": continue
        x = 60 + i * 38; y = 100 + 50 * (1 - ((x - 405) / 345) ** 2)
        extra.append(f'<path d="M{x-17} {y-8} L{x+17} {y-8} L{x} {y+40} Z" fill="{["#ff6b8b", "#ffd34d", "#6bc4ff", "#8ae08a"][i % 4]}" stroke="#2b1f24" stroke-width="2"/><text x="{x}" y="{y+16}" {F} font-size="20" fill="#2b1f24">{ch}</text>')
    for x, y, c in ((90, 330, "#ff6b8b"), (150, 300, "#6bc4ff"), (700, 330, "#ffd34d"), (640, 300, "#8ae08a"), (760, 470, "#c48aff")):
        extra.append(f'<path d="M{x} {y+52} Q{x+10} {y+120} {x-6} {y+200}" stroke="#2b1f24" stroke-width="2" fill="none"/><ellipse cx="{x}" cy="{y}" rx="40" ry="52" fill="{c}" stroke="#2b1f24" stroke-width="4"/><ellipse cx="{x-12}" cy="{y-18}" rx="9" ry="14" fill="#fff" opacity=".5"/>')
    extra.append('<ellipse cx="405" cy="1180" rx="380" ry="120" fill="#c94a6a" opacity=".85"/><ellipse cx="405" cy="1180" rx="300" ry="80" fill="none" stroke="#ffd34d" stroke-width="6" stroke-dasharray="20 14"/>')
    return svg.replace("</svg>", "".join(extra) + "</svg>")

def pathas():
    """Baba's notebook page: the first words of the Rig Veda written in five chanting patterns, level 1 to 5."""
    b = [f'<rect width="{W}" height="{H}" fill="#3a2c26"/>', '<rect x="30" y="180" width="750" height="1080" rx="14" fill="#fbf6e6" stroke="#2b1f24" stroke-width="6"/>']
    for y in range(260, 1240, 48): b.append(f'<path d="M30 {y} L780 {y}" stroke="#a8c8e8" stroke-width="2"/>')
    b.append('<path d="M90 180 L90 1260" stroke="#e88a8a" stroke-width="3"/>')
    F = 'font-family="Baloo 2" font-weight="800"'
    rows = [("1 SAMHITA", "agnim īḷe purohitaṃ", "#2b1f24"), ("2 PADA", "agnim | īḷe | puraḥ-hitam", "#2e5a8a"),
            ("3 KRAMA", "agnim īḷe | īḷe purohitam", "#2e7d6b"), ("4 JATA", "agnim īḷe īḷe agnim agnim īḷe", "#a0582a"),
            ("5 GHANA", "agnim īḷe īḷe agnim agnim īḷe purohitam", "#a8322e"), ("", "purohitam īḷe agnim agnim īḷe purohitam", "#a8322e")]
    y = 580
    for lab, txt, c in rows:
        if lab:
            b.append(f'<text x="110" y="{y}" {F} font-size="22" fill="{c}">{lab}</text>'); y += 40
        b.append(f'<text x="110" y="{y}" {F} font-size="24" fill="{c}" font-style="italic">{txt}</text>'); y += 54
    return _wrap("".join(b))

def twosides():
    """Baby and Rohan's project poster: THE TRADITION (a rishi listening to the sky) vs THE HISTORIANS (timeline + magnifying glass)."""
    F = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
    b = [f'<rect width="{W}" height="{H}" fill="#3f8f7b"/>', '<rect x="60" y="300" width="690" height="760" rx="12" fill="#fbf6e6" stroke="#2b1f24" stroke-width="6"/>']
    b.append(f'<path d="M405 330 L405 1030" stroke="#2b1f24" stroke-width="4" stroke-dasharray="14 10"/>')
    b.append(f'<text x="235" y="380" {F} font-size="34" fill="#a0582a">THE</text><text x="235" y="420" {F} font-size="34" fill="#a0582a">TRADITION</text>')
    b.append(f'<text x="575" y="380" {F} font-size="34" fill="#2e5a8a">THE</text><text x="575" y="420" {F} font-size="34" fill="#2e5a8a">HISTORIANS</text>')
    for k in range(1, 5): b.append(f'<path d="M{235-k*34} {520+k*26} Q235 {470+k*26} {235+k*34} {520+k*26}" stroke="#e0a040" stroke-width="5" fill="none"/>')
    b.append('<ellipse cx="235" cy="780" rx="80" ry="24" fill="#3a2a2a"/><path d="M180 780 Q188 700 235 686 Q282 700 290 780 Z" fill="#3a2a2a"/><circle cx="235" cy="660" r="30" fill="#3a2a2a"/><circle cx="235" cy="624" r="12" fill="#3a2a2a"/>')
    b.append(f'<text x="235" y="870" {F} font-size="24" fill="#2b1f24">Not made by</text><text x="235" y="902" {F} font-size="24" fill="#2b1f24">any person.</text><text x="235" y="934" {F} font-size="24" fill="#2b1f24">Heard by rishis.</text>')
    b.append('<path d="M450 600 L700 600" stroke="#2b1f24" stroke-width="6"/>')
    for x, t1, t2 in ((470, "1500-1200", "BCE"), (585, "800-300", "BCE"), (690, "300-1500", "CE")):
        b.append(f'<circle cx="{x}" cy="600" r="10" fill="#2e5a8a"/><text x="{x}" y="560" {F} font-size="17" fill="#2b1f24">{t1}</text><text x="{x}" y="580" {F} font-size="15" fill="#2b1f24">{t2}</text>')
    for x, t in ((470, "Rig Veda"), (585, "Upanishads"), (690, "Puranas")): b.append(f'<text x="{x}" y="640" {F} font-size="16" fill="#2e5a8a">{t}</text>')
    b.append('<circle cx="560" cy="760" r="60" fill="#cfe8ff" opacity=".6" stroke="#2b1f24" stroke-width="10"/><path d="M604 804 L660 860" stroke="#2b1f24" stroke-width="18" stroke-linecap="round"/>')
    b.append(f'<text x="575" y="930" {F} font-size="24" fill="#2b1f24">Language, places,</text><text x="575" y="962" {F} font-size="24" fill="#2b1f24">evidence, debate.</text>')
    # poster sits lower (the founder's safe zone + captions at the top must not cover THE TRADITION / THE HISTORIANS)
    return _wrap(b[0] + '<g transform="translate(0,130)">' + "".join(b[1:]) + '</g>')

def vyasa():
    """Long ago, under a banyan: the sage Vyasa hands four bundles (RIG, YAJUR, SAMA, ATHARVA) and a scroll of stories to five students."""
    F = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
    defs = '<linearGradient id="vg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6c66a"/><stop offset="1" stop-color="#f3e3b0"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#vg)"/>', '<ellipse cx="405" cy="300" rx="420" ry="200" fill="#3f7a3a"/><ellipse cx="200" cy="360" rx="200" ry="120" fill="#4f8a44"/><ellipse cx="620" cy="360" rx="200" ry="120" fill="#4f8a44"/>']
    for x in (140, 260, 560, 680): b.append(f'<path d="M{x} 400 L{x+6} 900" stroke="#6a4a2a" stroke-width="8"/>')
    b.append('<path d="M370 380 L360 900 L450 900 L440 380 Z" fill="#6a4a2a"/>')
    b.append(f'<rect y="900" width="{W}" height="540" fill="#c9a86a"/>')
    # Vyasa: seated sage with long beard
    b.append('<ellipse cx="405" cy="900" rx="120" ry="36" fill="#e8e2d0" stroke="#2b1f24" stroke-width="4"/><path d="M330 900 Q336 770 405 750 Q474 770 480 900 Z" fill="#f0e8d0" stroke="#2b1f24" stroke-width="4"/>'
             '<circle cx="405" cy="700" r="46" fill="#8d5a3b" stroke="#2b1f24" stroke-width="4"/><path d="M370 715 Q405 820 440 715 Z" fill="#f4f4f4" stroke="#2b1f24" stroke-width="3"/><circle cx="405" cy="648" r="20" fill="#2b1f24"/>'
             '<path d="M385 692 l10 0 M415 692 l10 0" stroke="#2b1f24" stroke-width="4"/>')
    labels = [("RIG", 130, 1020, "#a8322e"), ("YAJUR", 290, 1060, "#2e5a8a"), ("SAMA", 520, 1060, "#2e7d6b"), ("ATHARVA", 680, 1020, "#6a3a7a")]
    for t, x, y, c in labels:
        b.append(f'<rect x="{x-62}" y="{y-34}" width="124" height="64" rx="10" fill="{c}" stroke="#2b1f24" stroke-width="4"/><path d="M{x-62} {y-4} L{x+62} {y-4}" stroke="#f3e3b0" stroke-width="3"/>'
                 f'<text x="{x}" y="{y+52}" {F} font-size="24" fill="#2b1f24">{t}</text>')
    b.append(f'<rect x="355" y="1110" width="100" height="40" rx="20" fill="#e8d8a8" stroke="#2b1f24" stroke-width="4"/><text x="405" y="1180" {F} font-size="22" fill="#2b1f24">STORIES</text>')
    return _wrap("".join(b), defs)

def building():
    """Cutaway of Shanti Apartments as a Veda: four floors labelled SAMHITA (ground), BRAHMANA, ARANYAKA (plants), UPANISHAD (roof), with a staircase."""
    F = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
    b = [f'<rect width="{W}" height="{H}" fill="#9cc6e0"/>', '<circle cx="660" cy="150" r="50" fill="#ffe08a"/>']
    floors = [("UPANISHAD", "the big questions", "#c9b6e8", 300), ("ARANYAKA", "the forest books", "#bfe3b0", 510), ("BRAHMANA", "how to do it + stories", "#f9dca4", 720), ("SAMHITA", "the hymns", "#f7c9b8", 930)]
    b.append('<rect x="80" y="280" width="650" height="880" fill="#e8d8c0" stroke="#2b1f24" stroke-width="8"/>')
    for name, sub, c, y in floors:
        b.append(f'<rect x="90" y="{y}" width="630" height="200" fill="{c}" stroke="#2b1f24" stroke-width="4"/><text x="300" y="{y+90}" {F} font-size="40" fill="#2b1f24">{name}</text><text x="300" y="{y+130}" {F} font-size="24" fill="#4a3a2a">{sub}</text>')
        b.append(''.join(f'<path d="M{560+k*24} {y+190-k*30} l24 0 l0 -30" stroke="#2b1f24" stroke-width="4" fill="none"/>' for k in range(6)))
    b.append('<path d="M100 300 L100 260 L720 260 L720 300" stroke="#2b1f24" stroke-width="6" fill="none"/><path d="M130 300 L130 230 M690 300 L690 230" stroke="#2b1f24" stroke-width="4"/><path d="M130 236 L690 236" stroke="#2b1f24" stroke-width="3"/>')
    for x in (120, 160, 200, 440, 480): b.append(f'<ellipse cx="{x}" cy="{690}" rx="22" ry="30" fill="#3f8a4a"/><rect x="{x-14}" y="690" width="28" height="20" fill="#a0582a"/>')
    b.append(f'<rect y="1160" width="{W}" height="280" fill="#7a7a80"/><rect x="150" y="1040" width="90" height="120" fill="#7a4b2e" stroke="#2b1f24" stroke-width="4"/>')
    b.append(f'<text x="405" y="1240" {F} font-size="28" fill="#fff">SHANTI APARTMENTS</text>')
    return _wrap("".join(b))

def postoffice():
    """Kolkata post office counter: glass windows, red letter box, notice board, fans, afternoon light."""
    F = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
    b = [f'<rect width="{W}" height="{H}" fill="#e9dcc0"/>', f'<rect y="1040" width="{W}" height="400" fill="#8a7a66"/>']
    for x in range(0, 810, 90): b.append(f'<path d="M{x} 1040 L{x} 1440" stroke="#7a6a58" stroke-width="3"/>')
    b.append(f'<rect x="0" y="120" width="{W}" height="90" fill="#a8322e"/><text x="405" y="182" {F} font-size="46" fill="#ffe7a0">INDIA POST</text>')
    b.append('<path d="M405 230 L405 280" stroke="#2b1f24" stroke-width="5"/><ellipse cx="405" cy="290" rx="120" ry="14" fill="#5a5a60"/><circle cx="405" cy="290" r="16" fill="#2b1f24"/>')
    b.append(f'<rect x="40" y="420" width="730" height="420" fill="#7a4b2e" stroke="{INK}" stroke-width="6"/>')
    for i, t in enumerate(("STAMPS", "SPEED POST", "LETTERS")):
        x = 70 + i * 240
        b.append(f'<rect x="{x}" y="450" width="200" height="300" fill="#cfe6ee" fill-opacity=".7" stroke="{INK}" stroke-width="5"/><rect x="{x}" y="420" width="200" height="40" fill="#f2c14e" stroke="{INK}" stroke-width="4"/>'
                 f'<text x="{x+100}" y="449" {F} font-size="22" fill="#2b1f24">{t}</text><rect x="{x+50}" y="720" width="100" height="30" fill="#3a2a20"/>')
    b.append(f'<rect x="20" y="840" width="770" height="60" fill="#9b6b48" stroke="{INK}" stroke-width="5"/>')
    # red letter box on the right
    b.append(f'<rect x="640" y="900" width="120" height="200" rx="12" fill="#d8283a" stroke="{INK}" stroke-width="6"/><ellipse cx="700" cy="900" rx="64" ry="28" fill="#e8465a" stroke="{INK}" stroke-width="6"/><rect x="665" y="950" width="70" height="12" rx="6" fill="#2b1f24"/>')
    b.append(f'<rect x="60" y="250" width="200" height="140" fill="#c9a27a" stroke="{INK}" stroke-width="5"/><rect x="80" y="270" width="70" height="50" fill="#fff"/><rect x="170" y="280" width="70" height="40" fill="#ffe46a"/><rect x="100" y="330" width="120" height="40" fill="#bfe3ff"/>')
    return _wrap("".join(b))

def shelf10():
    """The Rig Veda as ten volumes on the floor, labelled 1-10: 2-7 FAMILY BOOKS, 9 SOMA, 10 BIG QUESTIONS."""
    F = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
    b = [f'<rect width="{W}" height="{H}" fill="#e9c9a0"/>', f'<rect y="760" width="{W}" height="680" fill="#9b6b48"/>']
    for y in range(800, 1440, 70): b.append(f'<path d="M0 {y} L810 {y}" stroke="#87593a" stroke-width="3"/>')
    cols = {1: "#a8322e", 2: "#2e7d6b", 3: "#2e7d6b", 4: "#2e7d6b", 5: "#2e7d6b", 6: "#2e7d6b", 7: "#2e7d6b", 8: "#a8322e", 9: "#6a3a7a", 10: "#c98a2a"}
    for i in range(1, 11):
        x = 30 + (i - 1) * 75; h = 300 + (i * 37 % 60)
        b.append(f'<rect x="{x}" y="{1000-h}" width="66" height="{h}" rx="6" fill="{cols[i]}" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M{x} {1000-h+30} L{x+66} {1000-h+30} M{x} {1000-40} L{x+66} {1000-40}" stroke="#f2c14e" stroke-width="4"/>'
                 f'<text x="{x+33}" y="{1000-h/2+14}" {F} font-size="40" fill="#ffe7a0">{i}</text>')
    b.append(f'<path d="M110 600 L110 570 L555 570 L555 600" stroke="#2e7d6b" stroke-width="6" fill="none"/><text x="332" y="555" {F} font-size="30" fill="#2e7d6b">FAMILY BOOKS</text>')
    b.append(f'<text x="640" y="520" {F} font-size="30" fill="#6a3a7a">9: SOMA</text><path d="M663 530 L663 600" stroke="#6a3a7a" stroke-width="4"/><text x="680" y="410" {F} font-size="28" fill="#a0582a">10: BIG</text><text x="680" y="442" {F} font-size="28" fill="#a0582a">QUESTIONS</text><path d="M738 452 L738 600" stroke="#a0582a" stroke-width="4"/>')
    return _wrap("".join(b))

def address():
    """Decoder: an envelope PIN code next to a Rig Veda address RV 10.129.6, with BOOK / HYMN / VERSE labels."""
    F = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
    b = [f'<rect width="{W}" height="{H}" fill="#3a2c26"/>', '<rect x="60" y="330" width="690" height="330" rx="14" fill="#fff6d8" stroke="#2b1f24" stroke-width="6"/>']
    b.append('<path d="M60 330 L405 520 L750 330" fill="none" stroke="#c9b27a" stroke-width="5"/><rect x="640" y="350" width="80" height="96" fill="#e8465a" stroke="#2b1f24" stroke-width="3"/>')
    b.append(f'<text x="405" y="600" {F} font-size="34" fill="#2b1f24">PIN  7 · 31 · 235</text><text x="405" y="640" {F} font-size="20" fill="#7a6a58">region · district · post office</text>')
    b.append('<rect x="60" y="720" width="690" height="420" rx="14" fill="#fbf6e6" stroke="#2b1f24" stroke-width="6"/>')
    b.append(f'<text x="405" y="800" {F} font-size="36" fill="#a8322e">RIG VEDA</text><text x="405" y="910" {F} font-size="96" fill="#2b1f24">10 · 129 · 6</text>')
    for x, t, sub, c in ((210, "BOOK", "Mandala", "#2e7d6b"), (405, "HYMN", "Sukta", "#2e5a8a"), (610, "VERSE", "Rik", "#a0582a")):
        b.append(f'<path d="M{x} 930 L{x} 980" stroke="{c}" stroke-width="5"/><text x="{x}" y="1030" {F} font-size="34" fill="{c}">{t}</text><text x="{x}" y="1070" {F} font-size="24" fill="#7a6a58">{sub}</text>')
    b.append(f'<text x="405" y="1115" {F} font-size="22" fill="#2b1f24">10 Books · 1,028 Hymns · about 10,550 Verses</text>')
    return _wrap("".join(b))

def vedabody():
    """Ma's picture: the Veda as a friendly giant with the six helpers on its body (Paniniya Shiksha)."""
    F = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
    b = [f'<rect width="{W}" height="{H}" fill="#f3e3b0"/>']
    for k in range(10): b.append(f'<circle cx="405" cy="700" r="{120+k*60}" fill="none" stroke="#e8cf8a" stroke-width="3"/>')
    # body
    b.append(f'<circle cx="405" cy="470" r="110" fill="#f0c48a" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M300 600 Q405 560 510 600 L540 940 L270 940 Z" fill="#e8823a" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M300 610 L200 800 M510 610 L610 800" stroke="#e8823a" stroke-width="44" stroke-linecap="round"/><path d="M300 610 L200 800 M510 610 L610 800" stroke="{INK}" stroke-width="4" fill="none" opacity=".0"/>'
             f'<circle cx="200" cy="810" r="30" fill="#f0c48a" stroke="{INK}" stroke-width="5"/><circle cx="610" cy="810" r="30" fill="#f0c48a" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M340 940 L330 1110 M470 940 L480 1110" stroke="#c9b27a" stroke-width="50" stroke-linecap="round"/><ellipse cx="320" cy="1125" rx="50" ry="24" fill="#6a4426"/><ellipse cx="490" cy="1125" rx="50" ry="24" fill="#6a4426"/>'
             f'<circle cx="365" cy="455" r="12" fill="{INK}"/><circle cx="445" cy="455" r="12" fill="{INK}"/><path d="M380 520 Q405 545 430 520" stroke="{INK}" stroke-width="6" fill="none"/>'
             f'<ellipse cx="290" cy="470" rx="16" ry="26" fill="#f0c48a" stroke="{INK}" stroke-width="5"/><ellipse cx="520" cy="470" rx="16" ry="26" fill="#f0c48a" stroke="{INK}" stroke-width="5"/>'
             f'<text x="405" y="800" {F} font-size="40" fill="#fff6d8">VEDA</text>')
    labels = [("EYES: Jyotisha", "calendar", 610, 330, 445, 455), ("NOSE: Shiksha", "sounds", 170, 330, 405, 490), ("EARS: Nirukta", "meanings", 140, 560, 290, 470),
              ("MOUTH: Vyakarana", "grammar", 640, 560, 430, 525), ("HANDS: Kalpa", "rule book", 140, 920, 200, 830), ("FEET: Chandas", "meter", 660, 1220, 490, 1130)]
    for t, sub, x, y, tx, ty in labels:
        b.append(f'<path d="M{x} {y+14} L{tx} {ty}" stroke="#7a4b2e" stroke-width="3" stroke-dasharray="8 6"/>'
                 f'<rect x="{x-128}" y="{y-36}" width="256" height="74" rx="12" fill="#fffaf0" stroke="{INK}" stroke-width="4"/><text x="{x}" y="{y}" {F} font-size="24" fill="#a8322e">{t}</text><text x="{x}" y="{y+28}" {F} font-size="20" fill="#4a3a2a">{sub}</text>')
    return _wrap(b[0] + '<g transform="translate(0,170) scale(1,0.92)">' + "".join(b[1:]) + '</g>')

def asiatic():
    """The Asiatic Society on Park Street, Kolkata: tall old building with pillars and a sign, winter morning."""
    F = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
    defs = '<linearGradient id="as" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9cc6e0"/><stop offset="1" stop-color="#f3e3c0"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#as)"/>']
    b.append(f'<rect x="40" y="300" width="730" height="760" fill="#e8dcc8" stroke="{INK}" stroke-width="6"/><path d="M20 300 L405 170 L790 300 Z" fill="#f2e8d6" stroke="{INK}" stroke-width="6"/>')
    for x in range(90, 760, 110):
        b.append(f'<rect x="{x}" y="420" width="44" height="560" fill="#fbf6ea" stroke="{INK}" stroke-width="4"/><rect x="{x-10}" y="405" width="64" height="20" fill="#d8ccb4" stroke="{INK}" stroke-width="3"/>')
    for x in range(145, 700, 110): b.append(f'<rect x="{x}" y="500" width="40" height="90" rx="20" fill="#4a5a6a" stroke="{INK}" stroke-width="3"/><rect x="{x}" y="700" width="40" height="90" rx="20" fill="#4a5a6a" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<rect x="120" y="320" width="570" height="70" fill="#2e5a8a" stroke="{INK}" stroke-width="4"/><text x="405" y="368" {F} font-size="38" fill="#fff6d8">THE ASIATIC SOCIETY</text>')
    b.append(f'<text x="405" y="270" {F} font-size="30" fill="#7a4b2e">1784</text>')
    b.append(f'<rect x="340" y="860" width="130" height="200" fill="#6a4426" stroke="{INK}" stroke-width="5"/>')
    b.append(f'<rect y="1060" width="{W}" height="380" fill="#9a9aa0"/><path d="M0 1120 L810 1120" stroke="#f4f1e8" stroke-width="6" stroke-dasharray="40 30"/>')
    b.append(f'<rect x="600" y="1000" width="160" height="40" fill="#f2c14e" stroke="{INK}" stroke-width="4"/><text x="680" y="1028" {F} font-size="22" fill="#2b1f24">PARK STREET</text><path d="M680 1040 L680 1110" stroke="{INK}" stroke-width="6"/>')
    # building sits lower so the captions at the top don't cover the sign
    return _wrap(b[0] + f'<rect y="1200" width="{W}" height="240" fill="#9a9aa0"/><g transform="translate(0,190)">' + "".join(b[1:]) + '</g>', defs)

def readingroom():
    """Old library reading room: tall shelves of old books, a long table with a green lamp, ceiling fans, a palm-leaf bundle on the table."""
    b = [f'<rect width="{W}" height="{H}" fill="#e6d2b0"/>']
    cols = ["#a8322e", "#2e5a8a", "#2e7d6b", "#7a4b2e", "#6a3a7a", "#8a6a3a"]
    for sx in (20, 420):
        b.append(f'<rect x="{sx}" y="260" width="370" height="760" fill="#5a3520" stroke="{INK}" stroke-width="6"/>')
        for r in range(5):
            y = 280 + r * 150; x = sx + 12; i = r
            while x < sx + 350:
                w = 18 + (i * 7) % 16; h = 100 + (i * 13) % 30
                b.append(f'<rect x="{x}" y="{y+120-h}" width="{w}" height="{h}" fill="{cols[i%6]}" stroke="{INK}" stroke-width="2"/>'); x += w + 3; i += 1
            b.append(f'<rect x="{sx}" y="{y+120}" width="370" height="14" fill="#3a2214"/>')
    b.append('<path d="M405 100 L405 170" stroke="#2b1f24" stroke-width="5"/><ellipse cx="405" cy="176" rx="130" ry="12" fill="#5a5a60"/><circle cx="405" cy="176" r="14" fill="#2b1f24"/>')
    b.append(f'<rect x="-20" y="1040" width="850" height="70" fill="#7a4b2e" stroke="{INK}" stroke-width="5"/><rect x="-20" y="1110" width="850" height="330" fill="#5a3520"/>')
    b.append('<path d="M640 1040 L640 960" stroke="#2b1f24" stroke-width="6"/><path d="M590 960 L690 960 L670 910 L610 910 Z" fill="#2e7d4a" stroke="#2b1f24" stroke-width="4"/><ellipse cx="640" cy="1000" rx="120" ry="50" fill="#fff2b0" opacity=".35"/>')
    b.append('<rect x="120" y="1010" width="200" height="34" rx="6" fill="#a8322e" stroke="#2b1f24" stroke-width="4"/><rect x="130" y="1000" width="180" height="14" rx="4" fill="#d8b878" stroke="#8a6a3a" stroke-width="2"/>')
    return _wrap("".join(b))

SCENES = {"rooftop": lambda: rooftop(False), "rooftop_lit": lambda: rooftop(True), "bedroom": bedroom, "cosmos": cosmos, "card": card,
          "stairs": stairs, "ancient": ancient, "kitchen": kitchen,
          "kitchen_day": lambda: kitchen(True), "chariot": chariot, "school": school, "living": living,
          "parkstreet": parkstreet, "phuchka": phuchka, "onelight": onelight,
          "hall": hall, "hall_done": lambda: hall(True), "circle": circle,
          "ghat_grey": lambda: ghat("grey"), "ghat_dawn": lambda: ghat("dawn"), "ghat_sun": lambda: ghat("sun"), "street_dawn": street_dawn,
          "ferry": ferry, "rivermap": rivermap, "camp": camp, "monsoon": monsoon, "loft": loft, "shrine": shrine, "rooftop_fire": rooftop_fire, "palmleaf": palmleaf, "bookpiles": bookpiles, "seers": seers, "party": party, "pathas": pathas, "twosides": twosides, "vyasa": vyasa, "building": building, "postoffice": postoffice, "shelf10": shelf10, "address": address, "vedabody": vedabody, "asiatic": asiatic, "readingroom": readingroom}

# ================= Season 3 + 4 scenes (2026-12-12) =================
F8 = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'

def rooftop_day(evening=False, vine=False):
    """Shanti Apartments roof by day (or sunset): water tank, clothes line, parapet. vine=True: the cucumber vine in a
    paint bucket climbing the railing and clothes-line pole, with four cucumbers (S3E8)."""
    top, mid, low = ("#f6a04a", "#f6c27a", "#ffe0a8") if evening else ("#8cc8ec", "#b6dcf2", "#e8f4fa")
    defs = f'<linearGradient id="dsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset=".6" stop-color="{mid}"/><stop offset="1" stop-color="{low}"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#dsky)"/>']
    b.append(f'<circle cx="{620 if evening else 640}" cy="{620 if evening else 200}" r="{70 if evening else 52}" fill="{"#ffdf8a" if evening else "#fff6c8"}"/>')
    b.append(_skyline(False, 7, 930, "#b9a9b8" if not evening else "#8a6a7a").replace("#2a2540", "#d8d0d8" if not evening else "#a88a98"))
    b.append(f'<path d="M0 1010 L810 1010 L810 1440 L0 1440 Z" fill="#b8aab0" stroke="{INK}" stroke-width="4"/>')
    for y in range(1060, 1440, 70): b.append(f'<path d="M0 {y} L810 {y}" stroke="#a6979e" stroke-width="3"/>')
    b.append(f'<rect x="-10" y="930" width="830" height="90" fill="#d8ccc8" stroke="{INK}" stroke-width="5"/><rect x="-10" y="918" width="830" height="20" fill="#e8dcd8" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<rect x="590" y="760" width="170" height="170" rx="20" fill="#2f2e36" stroke="{INK}" stroke-width="5"/><path d="M590 800 L760 800 M590 850 L760 850 M590 900 L760 900" stroke="#45444c" stroke-width="5"/><rect x="640" y="736" width="70" height="30" rx="8" fill="#2f2e36" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<path d="M110 930 L110 640" stroke="#9aa0ad" stroke-width="8" stroke-linecap="round"/><path d="M110 680 Q350 720 590 700" stroke="#ddd" stroke-width="3" fill="none"/>')
    for x, c in ((180, "#e8465a"), (260, "#f2c14e"), (340, "#6bc4ff"), (420, "#8ae08a")):
        y = 690 + (x - 110) * 0.04
        b.append(f'<path d="M{x} {y} L{x-4} {y+80} L{x+50} {y+82} L{x+52} {y+4} Z" fill="{c}" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<path d="M40 1000 L120 1000 L110 1060 L50 1060 Z" fill="#b9643a" stroke="{INK}" stroke-width="4"/><path d="M80 1000 Q60 940 70 900 M80 1000 Q100 930 96 890" stroke="#3f7a3c" stroke-width="7" fill="none" stroke-linecap="round"/>')
    if vine:
        b.append(f'<path d="M450 1000 L540 1000 L530 1070 L460 1070 Z" fill="#6a8ac0" stroke="{INK}" stroke-width="4"/><text x="495" y="1045" {F8} font-size="16" fill="#fff">PAINT</text>')
        b.append('<path d="M495 1000 C480 960 470 930 440 920 C380 900 300 930 220 916 C160 905 130 860 116 800 C110 760 112 720 110 690" stroke="#3f7a3c" stroke-width="9" fill="none"/>')
        for x, y in ((470, 950), (400, 905), (330, 922), (260, 912), (180, 890), (130, 830), (114, 760)):
            b.append(f'<path d="M{x} {y} q-30 -40 0 -60 q30 20 0 60 Z" fill="#4f9a44" stroke="#2a5a2a" stroke-width="3"/><path d="M{x+6} {y} q14 -10 8 -22 q-8 -6 -4 -14" stroke="#3f7a3c" stroke-width="3" fill="none"/>')
        for x, y, r in ((360, 950, 1.0), (240, 945, 0.85), (150, 860, 0.7), (420, 940, 0.55)):
            b.append(f'<ellipse cx="{x}" cy="{y+40*r}" rx="{16*r+4}" ry="{46*r}" fill="#4f8a3a" stroke="{INK}" stroke-width="4"/><path d="M{x} {y} l0 -10" stroke="#3f7a3c" stroke-width="4"/>')
    return _wrap("".join(b), defs)

def cave():
    """Long ago, at night: the Panis' cave beyond the wide river Rasa; cows' eyes glint inside; Sarama stands on the near bank."""
    defs = '<linearGradient id="cv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0c24"/><stop offset="1" stop-color="#2a2050"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#cv)"/>', '<circle cx="150" cy="180" r="40" fill="#fff4cf"/>']
    b.append('<path d="M300 700 C340 420 520 360 640 420 C760 480 820 600 830 700 Z" fill="#3a3050" stroke="#120f1f" stroke-width="6"/>')
    b.append('<path d="M470 700 C470 600 520 560 570 560 C620 560 660 600 660 700 Z" fill="#05040c"/>')
    for x, y in ((520, 640), (545, 642), (600, 655), (622, 657), (560, 680), (582, 682)): b.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#ffd77a"/>')
    b.append('<path d="M0 700 L810 700 L810 900 L0 900 Z" fill="#1e3a6a"/>')
    for y in range(720, 900, 34): b.append(f'<path d="M0 {y} Q200 {y-14} 405 {y} T810 {y}" stroke="#4a7ab0" stroke-width="4" fill="none" opacity=".6"/>')
    b.append(f'<text x="470" y="870" {F8} font-size="28" fill="#9ec4f0" opacity=".8">the river Rasa</text>')
    b.append('<path d="M0 900 L810 900 L810 1440 L0 1440 Z" fill="#2a2a3a"/>')
    # Sarama: a proud dog silhouette on a rock, ears up
    b.append('<path d="M120 1000 L360 1000 L330 940 L150 940 Z" fill="#3a3a4a"/>'
             '<path d="M180 940 L190 860 C200 820 250 810 280 830 L300 800 L310 760 L322 790 L336 770 L340 810 C350 830 340 850 320 856 L300 870 L300 940 Z M180 900 C150 880 140 860 150 840" fill="#c9a46a" stroke="#120f1f" stroke-width="4"/>')
    b.append('<circle cx="330" cy="810" r="70" fill="#ffd77a" opacity=".12"/>')
    return _wrap("".join(b), defs)

def lane_flood():
    """Morning after a Kolkata downpour, seen from the 4th-floor window: the lane is a brown river with a slipper and a cabbage."""
    b = [f'<rect width="{W}" height="{H}" fill="#9aa6b2"/>', _skyline(True, 21, 520, "#7a8494").replace("#ffd77a", "#c8ccd4").replace("#2a2540", "#5a6070")]
    b.append('<path d="M0 520 L810 520 L810 1000 L0 1000 Z" fill="#8a6a44"/>')
    for y in range(560, 1000, 50): b.append(f'<path d="M0 {y} Q200 {y-12} 405 {y} T810 {y}" stroke="#a88a5a" stroke-width="4" fill="none"/>')
    b.append('<path d="M240 700 C250 680 300 680 310 700 C300 712 250 712 240 700 Z" fill="#3a6ab0" stroke="#2b1f24" stroke-width="3"/>')
    b.append('<circle cx="540" cy="800" r="34" fill="#9ad06a" stroke="#2b1f24" stroke-width="4"/><path d="M520 790 q20 -20 40 0 M516 810 q24 -14 48 0" stroke="#5a9a3a" stroke-width="4" fill="none"/>')
    b.append('<path d="M640 600 l0 -90 M610 520 l60 0" stroke="#3a3a48" stroke-width="10"/><rect x="620" y="440" width="44" height="70" fill="#d8524b" stroke="#2b1f24" stroke-width="3"/>')
    # window frame + grill + sill
    b.append(f'<rect x="0" y="0" width="{W}" height="1440" fill="none" stroke="#e9c9a0" stroke-width="160"/><rect x="70" y="70" width="670" height="980" fill="none" stroke="{INK}" stroke-width="8"/>')
    for x in range(150, 740, 110): b.append(f'<path d="M{x} 70 L{x} 1050" stroke="#3a3a48" stroke-width="6"/>')
    b.append(f'<rect y="1050" width="{W}" height="390" fill="#e9c9a0"/><rect y="1040" width="{W}" height="40" fill="#c9a07a" stroke="{INK}" stroke-width="5"/>')
    return _wrap("".join(b))

def rivers():
    """Long ago: two rivers in flood rush out of the mountains and meet (Vipash and Shutudri); wagons wait on the bank."""
    defs = '<linearGradient id="rv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a9ac8"/><stop offset="1" stop-color="#e8d8b8"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#rv)"/>']
    b.append('<path d="M0 520 L140 300 L260 460 L380 260 L520 470 L650 320 L810 520 Z" fill="#5a6a8a" stroke="#2b2b3a" stroke-width="5"/><path d="M120 330 L140 300 L165 334 Z M360 292 L380 260 L402 296 Z M630 350 L650 320 L672 352 Z" fill="#fff"/>')
    b.append('<path d="M0 520 L810 520 L810 1440 L0 1440 Z" fill="#9aa86a"/>')
    b.append('<path d="M150 500 C200 640 300 760 380 900 L470 900 C420 760 300 620 260 500 Z" fill="#4a8ac0" stroke="#2b3a5a" stroke-width="5"/>')
    b.append('<path d="M660 500 C620 640 520 760 470 900 L380 900 C440 760 540 620 560 500 Z" fill="#5a9ad0" stroke="#2b3a5a" stroke-width="5"/>')
    b.append('<path d="M380 900 L470 900 L520 1100 L330 1100 Z" fill="#4a8ac0" stroke="#2b3a5a" stroke-width="5"/>')
    for i in range(8): b.append(f'<path d="M{220+i*22} {560+i*44} q14 -10 28 0 M{600-i*22} {560+i*44} q14 -10 28 0" stroke="#e8f4ff" stroke-width="4" fill="none"/>')
    b.append(f'<text x="190" y="640" {F8} font-size="28" fill="#2b3a5a">VIPASH</text><text x="640" y="640" {F8} font-size="28" fill="#2b3a5a">SHUTUDRI</text>')
    b.append(f'<text x="190" y="672" {F8} font-size="20" fill="#2b3a5a">(Beas)</text><text x="640" y="672" {F8} font-size="20" fill="#2b3a5a">(Sutlej)</text>')
    for x in (80, 640):   # wagons
        b.append(f'<rect x="{x}" y="960" width="110" height="60" rx="8" fill="#8a5a2a" stroke="#2b1f24" stroke-width="4"/><path d="M{x} 960 Q{x+55} 900 {x+110} 960" fill="#e8d8b8" stroke="#2b1f24" stroke-width="4"/><circle cx="{x+20}" cy="1030" r="22" fill="none" stroke="#2b1f24" stroke-width="6"/><circle cx="{x+90}" cy="1030" r="22" fill="none" stroke="#2b1f24" stroke-width="6"/>')
    # the rishi on the bank, arms raised, singing to the rivers
    b.append('<path d="M250 1060 Q256 960 290 950 Q324 960 330 1060 Z" fill="#f0e8d0" stroke="#2b1f24" stroke-width="4"/><circle cx="290" cy="920" r="28" fill="#8d5a3b" stroke="#2b1f24" stroke-width="4"/><circle cx="290" cy="884" r="12" fill="#2b1f24"/>'
             '<path d="M262 980 L230 920 M318 980 L350 920" stroke="#8d5a3b" stroke-width="12" stroke-linecap="round"/>')
    for k in (1, 2, 3): b.append(f'<path d="M{350+k*20} {900-k*16} q16 16 0 34" stroke="#fff6c8" stroke-width="4" fill="none"/>')
    return _wrap("".join(b), defs)

def tugfield():
    """Neighbourhood ground on a winter afternoon: a banner, buildings with balconies, the rope with a red ribbon on the line."""
    b = [f'<rect width="{W}" height="{H}" fill="#cfe6f4"/>', _skyline(True, 31, 860, "#c9a88a").replace("#ffd77a", "#fff0c8").replace("#2a2540", "#a8886a")]
    b.append(f'<rect x="120" y="330" width="570" height="110" rx="10" fill="#fff6d8" stroke="{INK}" stroke-width="5"/><text x="405" y="380" {F8} font-size="34" fill="#a8322e">WINTER SPORTS</text><text x="405" y="420" {F8} font-size="28" fill="#2e5a8a">TUG OF WAR · 4 P.M.</text>')
    b.append('<path d="M140 330 L140 860 M670 330 L670 860" stroke="#6a4a2a" stroke-width="8"/>')
    b.append('<path d="M0 860 L810 860 L810 1440 L0 1440 Z" fill="#9ac06a"/>')
    b.append('<path d="M405 860 L405 1440" stroke="#fff" stroke-width="8" stroke-dasharray="30 20"/>')
    b.append('<path d="M0 980 C200 970 610 990 810 980" stroke="#c9a46a" stroke-width="24" fill="none"/><path d="M0 980 C200 970 610 990 810 980" stroke="#8a6a3a" stroke-width="24" fill="none" stroke-dasharray="6 16"/>')
    b.append('<path d="M396 976 l18 0 l6 40 l-30 0 Z" fill="#e8243a" stroke="#2b1f24" stroke-width="3"/>')
    return _wrap("".join(b))

def tenkings():
    """Long ago, by the river Parushni: ten kings' banners on one side, a small white-robed band singing together on the other."""
    defs = '<linearGradient id="tk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8a86a"/><stop offset="1" stop-color="#f6e2b0"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#tk)"/>', '<path d="M0 600 L810 600 L810 1440 L0 1440 Z" fill="#c9b07a"/>']
    b.append('<path d="M380 600 C360 800 440 1000 400 1440 L470 1440 C510 1000 430 800 450 600 Z" fill="#4a8ac0" stroke="#2b3a5a" stroke-width="4"/>')
    b.append(f'<text x="420" y="1180" {F8} font-size="24" fill="#e8f4ff" transform="rotate(-80 420 1180)">PARUSHNI</text>')
    cols = ["#a8322e", "#2e5a8a", "#6a3a7a", "#2e7d6b", "#a0582a", "#c0182c", "#3a6a3a", "#8a6a2a", "#5a3a8a", "#2a5a7a"]
    for i, c in enumerate(cols):
        x = 40 + (i % 5) * 64; y = 660 + (i // 5) * 170
        b.append(f'<path d="M{x} {y} L{x} {y+150}" stroke="#3a2a1a" stroke-width="5"/><path d="M{x} {y} L{x+50} {y+16} L{x} {y+34} Z" fill="{c}" stroke="#2b1f24" stroke-width="3"/>')
        b.append(f'<circle cx="{x+16}" cy="{y+120}" r="16" fill="#5a3a2a"/><path d="M{x} {y+150} Q{x+16} {y+120} {x+32} {y+150} Z" fill="{c}"/>')
    for i in range(6):   # the Tritsus, white robes, singing as one
        x = 520 + (i % 3) * 90; y = 720 + (i // 3) * 200
        b.append(f'<path d="M{x-30} {y+150} Q{x-26} {y+60} {x} {y+50} Q{x+26} {y+60} {x+30} {y+150} Z" fill="#fbf6e6" stroke="#2b1f24" stroke-width="4"/><circle cx="{x}" cy="{y+30}" r="22" fill="#8d5a3b" stroke="#2b1f24" stroke-width="3"/>'
                 f'<path d="M{x+22} {y+16} q14 14 0 28" stroke="#2b1f24" stroke-width="3" fill="none"/><ellipse cx="{x}" cy="{y+40}" rx="7" ry="5" fill="#2b1f24"/>')
    for k in range(1, 4): b.append(f'<path d="M{560-k*40} {640-k*20} Q{650} {580-k*30} {740+k*30} {640-k*20}" stroke="#fff6c8" stroke-width="5" fill="none" opacity=".8"/>')
    return _wrap("".join(b), defs)

def lift_dark():
    """Inside the old Shanti Apartments lift: grille door, MAX 4 PERSONS sign, a dead bulb. Use with "dark" for the blackout."""
    b = [f'<rect width="{W}" height="{H}" fill="#6a5a4a"/>', '<rect x="60" y="160" width="690" height="1100" fill="#8a7a64" stroke="#2b1f24" stroke-width="8"/>']
    for x in range(80, 740, 40): b.append(f'<path d="M{x} 300 L{x} 1100" stroke="#3a3a40" stroke-width="6"/>')
    for y in (300, 1100): b.append(f'<path d="M70 {y} L740 {y}" stroke="#3a3a40" stroke-width="10"/>')
    for x in range(80, 740, 80): b.append(f'<path d="M{x} 320 L{x+40} 360 L{x} 400 L{x+40} 440 L{x} 480" stroke="#3a3a40" stroke-width="4" fill="none"/>')
    b.append(f'<rect x="280" y="190" width="250" height="70" rx="6" fill="#d8ccb0" stroke="{INK}" stroke-width="4"/><text x="405" y="236" {F8} font-size="28" fill="#a8322e" opacity=".55">MAX 4 PERSONS</text>')
    b.append(f'<circle cx="660" cy="220" r="26" fill="#d8d0b0" stroke="{INK}" stroke-width="4"/><rect x="640" y="660" width="50" height="120" rx="6" fill="#c9c0a0" stroke="{INK}" stroke-width="4"/>' + "".join(f'<circle cx="665" cy="{690+i*24}" r="8" fill="#a8322e"/>' for i in range(4)))
    b.append('<rect x="60" y="1100" width="690" height="340" fill="#4a3a2a"/>')
    return _wrap("".join(b))

def post_dawn():
    """Long ago, at dawn: a wooden post with its ropes falling away as the boy sings; Ushas, the Dawn, lights the sky."""
    defs = '<linearGradient id="pd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2a6a"/><stop offset=".5" stop-color="#e8806a"/><stop offset="1" stop-color="#ffd8a0"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#pd)"/>', '<circle cx="405" cy="820" r="150" fill="#ffe7a0" opacity=".9"/><circle cx="405" cy="820" r="260" fill="#ffe7a0" opacity=".25"/>']
    b.append('<path d="M0 860 L810 860 L810 1440 L0 1440 Z" fill="#6a4a3a"/>')
    b.append('<rect x="200" y="520" width="34" height="360" fill="#5a3a1a" stroke="#2b1f24" stroke-width="4"/>')
    for i, (y, rot) in enumerate(((600, 30), (700, -40), (800, 60))):
        b.append(f'<path d="M190 {y} Q217 {y+20} 244 {y}" stroke="#c9a46a" stroke-width="8" fill="none"/><path d="M{260+i*40} {960+i*20} q30 -{20+i*6} 60 0" stroke="#c9a46a" stroke-width="7" fill="none" transform="rotate({rot} {290+i*40} 960)"/>')
    # the boy, free, arms raised to the dawn
    b.append('<path d="M480 980 Q486 880 520 870 Q554 880 560 980 Z" fill="#f2c14e" stroke="#2b1f24" stroke-width="4"/><circle cx="520" cy="840" r="26" fill="#8d5a3b" stroke="#2b1f24" stroke-width="4"/>'
             '<path d="M494 900 L462 830 M546 900 L578 830" stroke="#8d5a3b" stroke-width="11" stroke-linecap="round"/>')
    for k in range(1, 4): b.append(f'<path d="M{580+k*18} {820-k*14} q18 18 0 38" stroke="#fff6c8" stroke-width="4" fill="none"/>')
    return _wrap("".join(b), defs)

def living_box():
    """Living room on Saturday: the giant science-lab fridge box lies on the floor, with pencils, a ruler and glue."""
    svg = living()
    extra = ('<path d="M120 1060 L620 1060 L700 1180 L200 1180 Z" fill="#c9965a" stroke="#2b1f24" stroke-width="6"/><path d="M200 1180 L700 1180 L700 1260 L200 1260 Z" fill="#b07f48" stroke="#2b1f24" stroke-width="6"/>'
             '<text x="450" y="1235" font-family="Baloo 2" font-weight="800" font-size="30" fill="#7a4f2a" text-anchor="middle">THIS SIDE UP ↑</text>'
             '<rect x="80" y="1300" width="220" height="20" fill="#f2c14e" stroke="#2b1f24" stroke-width="3"/><path d="M560 1310 L680 1290" stroke="#e8465a" stroke-width="10" stroke-linecap="round"/>')
    return svg.replace("</svg>", extra + "</svg>")

def ribhus():
    """Long ago: the three Ribhu brothers in their workshop turn the gods' one cup into four; a horseless chariot behind them."""
    b = [f'<rect width="{W}" height="{H}" fill="#3a2a2a"/>', '<rect x="0" y="0" width="810" height="900" fill="#5a3a2a"/><circle cx="405" cy="520" r="300" fill="#f6a04a" opacity=".22"/>']
    b.append('<path d="M0 900 L810 900 L810 1440 L0 1440 Z" fill="#7a5a3a"/>')
    b.append('<circle cx="160" cy="560" r="90" fill="none" stroke="#c9a46a" stroke-width="14"/><path d="M160 470 L160 650 M70 560 L250 560 M96 496 L224 624 M224 496 L96 624" stroke="#c9a46a" stroke-width="6"/><path d="M160 470 L330 470 L360 560 L250 560" fill="#8a5a2a" stroke="#2b1f24" stroke-width="5"/>')
    b.append(f'<path d="M560 520 L620 520 L612 600 L568 600 Z" fill="#f2c14e" stroke="{INK}" stroke-width="5"/><ellipse cx="590" cy="520" rx="30" ry="9" fill="#ffe08a" stroke="{INK}" stroke-width="3"/><text x="590" y="480" {F8} font-size="26" fill="#ffe7a0">1</text>')
    b.append('<path d="M640 560 L690 560" stroke="#ffe7a0" stroke-width="6"/><path d="M680 546 L700 560 L680 574" fill="none" stroke="#ffe7a0" stroke-width="6"/>')
    for i, x in enumerate((560, 620, 680, 740)):
        b.append(f'<path d="M{x-24} 640 L{x+24} 640 L{x+18} 704 L{x-18} 704 Z" fill="#f2c14e" stroke="{INK}" stroke-width="4"/><ellipse cx="{x}" cy="640" rx="24" ry="7" fill="#ffe08a" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<text x="650" y="750" {F8} font-size="26" fill="#ffe7a0">4</text>')
    for i, (x, c) in enumerate(((240, "#2e5a8a"), (405, "#a8322e"), (570, "#2e7d6b"))):
        y = 900
        b.append(f'<path d="M{x-50} {y+120} Q{x-44} {y} {x} {y-10} Q{x+44} {y} {x+50} {y+120} Z" fill="{c}" stroke="#2b1f24" stroke-width="4"/><circle cx="{x}" cy="{y-40}" r="32" fill="#8d5a3b" stroke="#2b1f24" stroke-width="4"/><circle cx="{x}" cy="{y-80}" r="13" fill="#2b1f24"/>'
                 f'<path d="M{x+40} {y+30} L{x+80} {y-10}" stroke="#8d5a3b" stroke-width="12" stroke-linecap="round"/>')
    b.append('<path d="M310 870 l20 -20 l10 10 l-20 20 Z M470 860 l26 0 0 12 -26 0 Z" fill="#c9d0d8" stroke="#2b1f24" stroke-width="3"/>')
    return _wrap("".join(b))

def craftfair():
    """School hall craft fair: the team's table with a puppet theatre, desk organiser, bird feeder and a box jigsaw."""
    b = [f'<rect width="{W}" height="{H}" fill="#f2e6c8"/>', f'<rect x="0" y="0" width="{W}" height="120" fill="#a8322e"/><text x="405" y="80" {F8} font-size="44" fill="#ffe7a0">CRAFT FAIR</text>']
    for x in (90, 300, 510, 720): b.append(f'<path d="M{x} 120 l-30 40 l60 0 Z" fill="{["#ffd34d", "#6bc4ff", "#8ae08a", "#ff6b8b"][x % 4]}"/>')
    b.append('<rect x="40" y="760" width="730" height="40" fill="#7a4b2e" stroke="#2b1f24" stroke-width="5"/><path d="M60 800 L60 1100 M750 800 L750 1100" stroke="#5a3520" stroke-width="14"/>')
    b.append('<rect x="70" y="560" width="190" height="200" fill="#c9965a" stroke="#2b1f24" stroke-width="5"/><rect x="100" y="590" width="130" height="90" fill="#3a2a4a"/><path d="M100 590 Q130 640 100 680 M230 590 Q200 640 230 680" fill="#e8465a"/>')
    b.append('<rect x="290" y="660" width="140" height="100" fill="#b07f48" stroke="#2b1f24" stroke-width="5"/><path d="M336 660 L336 760 M384 660 L384 760" stroke="#2b1f24" stroke-width="4"/><path d="M310 640 L312 690 M350 630 L352 690 M400 636 L402 690" stroke="#2e5a8a" stroke-width="8"/>')
    b.append('<path d="M460 600 L520 560 L580 600 Z" fill="#a8322e" stroke="#2b1f24" stroke-width="4"/><rect x="470" y="600" width="100" height="100" fill="#c9965a" stroke="#2b1f24" stroke-width="4"/><circle cx="520" cy="640" r="18" fill="#3a2a1a"/><path d="M490 680 L550 680" stroke="#f2c14e" stroke-width="7"/><path d="M520 700 L520 760" stroke="#5a3520" stroke-width="8"/>')
    for i in range(6): b.append(f'<path d="M{610+(i%3)*44} {680+(i//3)*40} l40 0 l0 36 l-14 0 q0 -10 -6 -10 q-6 0 -6 10 l-14 0 Z" fill="{["#f2c14e", "#9fd0ff", "#e8a0c0"][i % 3]}" stroke="#2b1f24" stroke-width="3"/>')
    b.append(f'<rect x="250" y="440" width="310" height="70" rx="8" fill="#fff" stroke="#2b1f24" stroke-width="4"/><text x="405" y="485" {F8} font-size="26" fill="#2e7d6b">FOUR FROM ONE</text>')
    b.append(f'<rect y="1100" width="{W}" height="340" fill="#b99a7a"/>')
    return _wrap("".join(b))

def rishikas():
    """Baby's school poster WOMEN SEERS OF THE RIG VEDA: Ghosha, Apala, Lopamudra, Vishvavara and, bigger, Vak with a crown of letters."""
    b = [f'<rect width="{W}" height="{H}" fill="#3f6b8a"/>', '<rect x="50" y="330" width="710" height="860" rx="14" fill="#fbf6e6" stroke="#2b1f24" stroke-width="7"/>']
    b.append(f'<text x="405" y="400" {F8} font-size="34" fill="#a8322e">WOMEN SEERS</text><text x="405" y="440" {F8} font-size="26" fill="#2b1f24">OF THE RIG VEDA</text>')
    def face(x, y, r, c):
        return (f'<circle cx="{x}" cy="{y}" r="{r+6}" fill="{c}" stroke="#2b1f24" stroke-width="4"/><circle cx="{x}" cy="{y-r*0.15}" r="{r*0.62}" fill="#c98d60" stroke="#2b1f24" stroke-width="3"/>'
                f'<path d="M{x-r*0.62} {y-r*0.2} Q{x} {y-r*1.05} {x+r*0.62} {y-r*0.2}" fill="#2a1b1e"/><path d="M{x-r*0.2} {y+r*0.1} q{r*0.2} {r*0.15} {r*0.4} 0" stroke="#2b1f24" stroke-width="3" fill="none"/>')
    for (x, y, name, ref, c) in ((170, 560, "GHOSHA", "10.39-40", "#9fd0ff"), (640, 560, "APALA", "8.91", "#a0e0a0"), (170, 900, "LOPAMUDRA", "1.179", "#e8a0c0"), (640, 900, "VISHVAVARA", "5.28", "#ffd34d")):
        b.append(face(x, y, 70, c) + f'<text x="{x}" y="{y+110}" {F8} font-size="24" fill="#2b1f24">{name}</text><text x="{x}" y="{y+138}" {F8} font-size="20" fill="#6a4a2a">RV {ref}</text>')
    b.append(face(405, 740, 110, "#e0b0ff") + f'<text x="405" y="890" {F8} font-size="34" fill="#6a3a7a">VAK</text><text x="405" y="924" {F8} font-size="22" fill="#6a4a2a">RV 10.125 "I am the queen"</text>')
    for i, ch in enumerate("अआइईउऊ"): b.append(f'<text x="{335+i*28}" y="{630 - abs(i-2.5)*8}" font-family="Tiro Devanagari Sanskrit" font-size="30" fill="#c9a227" text-anchor="middle">{ch}</text>')
    b.append(f'<text x="405" y="1150" {F8} font-size="18" fill="#2b1f24">SOURCES: Rig Veda · Anukramani · My Ma</text>')
    return _wrap("".join(b))

def thread_ceremony():
    """Bumba's sacred-thread ceremony: a small sacred fire, marigold garlands, banana leaves, smoke curling up, family seated behind."""
    b = [f'<rect width="{W}" height="{H}" fill="#f6d8a0"/>', f'<rect y="1000" width="{W}" height="440" fill="#c9965a"/>']
    for i in range(12): b.append(f'<circle cx="{40+i*68}" cy="{200+abs(i-5.5)*10}" r="22" fill="{("#ff9f1c", "#ffbf3c")[i % 2]}" stroke="#b5651d" stroke-width="3"/>')
    b.append('<path d="M0 190 Q405 280 810 190" stroke="#3f7a3c" stroke-width="6" fill="none"/>')
    for x in (60, 750): b.append(f'<path d="M{x} 1000 C{x-60} 700 {x+40} 500 {x} 300 C{x+60} 500 {x+80} 700 {x+20} 1000 Z" fill="#4f9a44" stroke="#2a5a2a" stroke-width="4"/>')
    for i in range(7): b.append(f'<circle cx="{150+i*85}" cy="760" r="30" fill="#5a3a2a"/><path d="M{110+i*85} 860 Q{150+i*85} 780 {190+i*85} 860 Z" fill="{["#e8465a", "#2e5a8a", "#f2c14e", "#6a3a7a", "#2e7d6b", "#a0582a", "#c0182c"][i]}"/>')
    b.append('<rect x="320" y="900" width="170" height="90" fill="#a8522e" stroke="#2b1f24" stroke-width="5"/><path d="M340 900 Q370 800 405 760 Q440 800 470 900 Z" fill="#ff9f1c"/><path d="M370 900 Q390 830 405 800 Q420 830 440 900 Z" fill="#ffe08a"/>')
    for k in range(4): b.append(f'<path d="M{405+(k%2)*20-10} {740-k*80} q30 -30 0 -60 q-30 -30 0 -60" stroke="#ffffff" stroke-width="6" fill="none" opacity="{0.35-k*0.07:.2f}"/>')
    return _wrap("".join(b))

def gayatri24():
    """The Gayatri decoder: three lines of eight syllable beads under a rising sun (24 in all); va-re-ni-yam stretched to make eight."""
    defs = '<linearGradient id="g24" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1a4a"/><stop offset=".6" stop-color="#c8605a"/><stop offset="1" stop-color="#f6c66a"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#g24)"/>', '<circle cx="405" cy="1180" r="200" fill="#ffe08a"/><circle cx="405" cy="1180" r="300" fill="#ffe08a" opacity=".25"/>']
    lines = [["tat", "sa", "vi", "tur", "va", "re", "ni", "yam"], ["bhar", "go", "de", "vas", "ya", "dhī", "ma", "hi"], ["dhi", "yo", "yo", "naḥ", "pra", "co", "da", "yāt"]]
    for r, sy in enumerate(lines):
        y = 560 + r * 150
        for i, s in enumerate(sy):
            x = 80 + i * 93; hot = r == 0 and i in (5, 6)
            b.append(f'<circle cx="{x}" cy="{y}" r="40" fill="{"#ffd34d" if hot else "#fbf6e6"}" stroke="#2b1f24" stroke-width="4"/><text x="{x}" y="{y+10}" font-family="Baloo 2" font-weight="800" font-size="26" fill="#2b1f24" text-anchor="middle">{s}</text>')
        b.append(f'<text x="770" y="{y-50}" {F8} font-size="24" fill="#ffe7a0">8</text>')
    b.append(f'<text x="405" y="1010" {F8} font-size="44" fill="#2b1f24">3 × 8 = 24</text>')
    return _wrap("".join(b), defs)

def stage():
    """School fest stage: curtains, a big speaker, a microphone stand, lights, a banner SCHOOL FEST."""
    b = [f'<rect width="{W}" height="{H}" fill="#2a1a3a"/>']
    for x in (0, 610): b.append(f'<rect x="{x}" y="0" width="200" height="1100" fill="#a8223a" stroke="#2b1f24" stroke-width="5"/>' + "".join(f'<path d="M{x+30+k*40} 0 L{x+30+k*40} 1100" stroke="#8a1a2a" stroke-width="6"/>' for k in range(4)))
    b.append(f'<rect x="160" y="140" width="490" height="90" rx="10" fill="#ffd34d" stroke="#2b1f24" stroke-width="5"/><text x="405" y="200" {F8} font-size="44" fill="#a8223a">SCHOOL FEST</text>')
    for x in (260, 405, 550): b.append(f'<path d="M{x} 240 L{x-120} 1000 L{x+120} 1000 Z" fill="#fff6c8" opacity=".12"/>')
    b.append('<rect x="620" y="760" width="140" height="240" rx="10" fill="#2b2b30" stroke="#111" stroke-width="5"/><circle cx="690" cy="830" r="40" fill="#45454c" stroke="#111" stroke-width="5"/><circle cx="690" cy="930" r="50" fill="#45454c" stroke="#111" stroke-width="5"/>')
    b.append('<path d="M140 1000 L140 760" stroke="#2b2b30" stroke-width="8"/><ellipse cx="140" cy="748" rx="14" ry="20" fill="#5a5a60"/>')
    b.append('<path d="M0 1000 L810 1000 L810 1440 L0 1440 Z" fill="#6a4a2a"/>' + "".join(f'<path d="M0 {y} L810 {y}" stroke="#5a3a1a" stroke-width="3"/>' for y in range(1040, 1440, 60)))
    return _wrap("".join(b))

def samasingers():
    """Long ago: Sama singers at a fire, one hand tracing the melody; the plain Rig verse becomes a wavy, stretched song (with ha-u, o-va)."""
    defs = '<linearGradient id="ss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1840"/><stop offset="1" stop-color="#8a5a6a"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#ss)"/>']
    b.append(f'<text x="405" y="420" {F8} font-size="30" fill="#c9c0e8">RIG: agna ā yāhi vītaye</text>')
    b.append('<path d="M120 440 L690 440" stroke="#c9c0e8" stroke-width="4"/>')
    b.append('<path d="M80 560 C140 480 200 640 260 560 S380 480 440 580 S560 640 620 540 S720 500 740 560" stroke="#ffd34d" stroke-width="8" fill="none"/>')
    b.append(f'<text x="405" y="660" {F8} font-size="30" fill="#ffd34d">SAMA: a-gnā-i ā-yā-hi... hā-u!</text>')
    b.append('<path d="M0 960 L810 960 L810 1440 L0 1440 Z" fill="#3a2a2a"/>')
    b.append('<rect x="350" y="900" width="110" height="60" fill="#8a4a2a" stroke="#2b1f24" stroke-width="4"/><path d="M360 900 Q380 820 405 790 Q430 820 450 900 Z" fill="#ff9f1c"/>')
    for x in (180, 630):
        b.append(f'<path d="M{x-60} 1010 Q{x-54} 900 {x} 890 Q{x+54} 900 {x+60} 1010 Z" fill="#fbf6e6" stroke="#2b1f24" stroke-width="4"/><circle cx="{x}" cy="850" r="32" fill="#8d5a3b" stroke="#2b1f24" stroke-width="4"/><circle cx="{x}" cy="812" r="13" fill="#2b1f24"/>'
                 f'<path d="M{x+(40 if x < 405 else -40)} 930 L{x+(90 if x < 405 else -90)} 860" stroke="#8d5a3b" stroke-width="12" stroke-linecap="round"/>')
    for k in range(1, 4): b.append(f'<path d="M{240+k*24} {840-k*20} q20 20 0 40 M{570-k*24} {840-k*20} q-20 20 0 40" stroke="#fff6c8" stroke-width="4" fill="none"/>')
    return _wrap("".join(b), defs)

def musicroom():
    """Shuktara-di's music room on a Saturday morning: carpet, an old harmonium, a tanpura, and a SA RE GA MA chart on the wall."""
    b = [f'<rect width="{W}" height="{H}" fill="#f0dcc0"/>', f'<rect y="1000" width="{W}" height="440" fill="#a8322e"/>']
    for y in range(1030, 1440, 46): b.append(f'<path d="M0 {y} L810 {y}" stroke="#c94a3a" stroke-width="4" stroke-dasharray="20 12"/>')
    b.append(f'<rect x="150" y="300" width="510" height="300" rx="10" fill="#fbf6e6" stroke="#2b1f24" stroke-width="6"/><text x="405" y="356" {F8} font-size="28" fill="#2e5a8a">THE SEVEN NOTES</text>')
    for i, (n, c) in enumerate(zip(["SA", "RE", "GA", "MA", "PA", "DHA", "NI"], ["#e8465a", "#f29a4a", "#f2c14e", "#7ac47a", "#4aa3df", "#6a5ad8", "#b05ad8"])):
        x = 200 + i * 68; y = 560 - i * 26
        b.append(f'<circle cx="{x}" cy="{y}" r="28" fill="{c}" stroke="#2b1f24" stroke-width="4"/><text x="{x}" y="{y+9}" {F8} font-size="20" fill="#fff">{n}</text>')
    b.append('<path d="M700 1000 L720 420" stroke="#7a4b2e" stroke-width="14"/><ellipse cx="700" cy="960" rx="60" ry="70" fill="#c9965a" stroke="#2b1f24" stroke-width="5"/><path d="M712 420 L700 940 M722 420 L712 940" stroke="#ddd" stroke-width="2"/>')
    b.append('<circle cx="100" cy="200" r="54" fill="#fffaf0" stroke="#2b1f24" stroke-width="6"/><path d="M100 200 L100 166 M100 200 L124 212" stroke="#2b1f24" stroke-width="5"/>')
    b.append('<rect x="60" y="860" width="250" height="140" rx="10" fill="#7a4b2e" stroke="#2b1f24" stroke-width="6"/><rect x="76" y="874" width="218" height="34" fill="#fbf6e6" stroke="#2b1f24" stroke-width="3"/>'
             + "".join(f'<rect x="{82+i*15}" y="874" width="8" height="20" fill="#2b1f24"/>' for i in range(14) if i % 7 not in (2, 6)))
    return _wrap("".join(b))

def natya():
    """Brahma makes the fifth Veda, drama: four streams (words, song, acting, feeling) flow from the four Vedas into a stage."""
    defs = '<radialGradient id="nt" cx=".5" cy=".4" r=".8"><stop offset="0" stop-color="#ffe7a0"/><stop offset="1" stop-color="#6a3a7a"/></radialGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#nt)"/>']
    srcs = [("RIG", "words", "#a8322e", 120), ("SAMA", "song", "#2e7d6b", 310), ("YAJUR", "acting", "#2e5a8a", 500), ("ATHARVA", "feeling", "#6a3a7a", 690)]
    for name, gift, c, x in srcs:
        b.append(f'<rect x="{x-70}" y="400" width="140" height="70" rx="10" fill="{c}" stroke="#2b1f24" stroke-width="4"/><text x="{x}" y="446" {F8} font-size="24" fill="#fff">{name}</text>')
        b.append(f'<path d="M{x} 470 C{x} 620 405 620 405 820" stroke="{c}" stroke-width="12" fill="none" opacity=".8"/><text x="{x}" y="520" {F8} font-size="22" fill="#2b1f24">{gift}</text>')
    b.append('<path d="M160 820 L650 820 L700 1000 L110 1000 Z" fill="#a8223a" stroke="#2b1f24" stroke-width="6"/><path d="M110 1000 L700 1000 L700 1050 L110 1050 Z" fill="#7a4b2e" stroke="#2b1f24" stroke-width="5"/>')
    b.append(f'<text x="405" y="920" {F8} font-size="36" fill="#ffe7a0">NATYA VEDA</text><text x="405" y="962" {F8} font-size="22" fill="#ffe7a0">the fifth Veda: drama</text>')
    b.append('<circle cx="405" cy="250" r="60" fill="#f2c14e" stroke="#2b1f24" stroke-width="4"/>' + "".join(f'<circle cx="{405+dx}" cy="250" r="26" fill="#d9a37a" stroke="#2b1f24" stroke-width="3"/>' for dx in (-40, 0, 40)))
    b.append(f'<text x="405" y="350" {F8} font-size="24" fill="#2b1f24">BRAHMA</text>')
    b.append(f'<rect y="1050" width="{W}" height="390" fill="#4a2a4a"/>')
    return _wrap("".join(b), defs)

SCENES.update({"rooftop_day": rooftop_day, "rooftop_eve": lambda: rooftop_day(True), "rooftop_vine": lambda: rooftop_day(True, True),
               "cave": cave, "lane_flood": lane_flood, "rivers": rivers, "tugfield": tugfield, "tenkings": tenkings,
               "lift_dark": lift_dark, "post_dawn": post_dawn, "living_box": living_box, "ribhus": ribhus, "craftfair": craftfair,
               "rishikas": rishikas, "thread_ceremony": thread_ceremony, "gayatri24": gayatri24, "stage": stage,
               "samasingers": samasingers, "musicroom": musicroom, "natya": natya})
