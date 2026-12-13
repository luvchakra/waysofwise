"""S5E8 Da Da Da: the April Kalbaishakhi storm over Shanti Apartments, the dark stairwell in the power cut (lantern and
phone torches), Prajapati teaching the gods, humans and asuras the one syllable "Da", the thundercloud with three bolts
(control / give / be kind), the gate next morning with Bhulu's full bowl. Mrs Chakraborty (81, second floor, no lines).
Props: THE ACTION MANUAL, Ma's poetry book. SFX: s5e08_thunder (rumble), s5e08_crack (close thunder). No new voices."""
import random
import numpy as np
from .. import backgrounds as B
from .. import characters as C
from .. import audio as A

INK = B.INK
W, H = B.W, B.H
F8 = 'font-family="Baloo 2" font-weight="800" text-anchor="middle"'
KAL = 'font-family="Kalam" font-weight="700" text-anchor="middle"'
DEV = 'font-family="Tiro Devanagari Sanskrit" text-anchor="middle"'


def _rain(seed, n=160, y1=1300, col="#c8d8f0", op=".5", x0=0, x1=W, y0=0):
    r = random.Random(seed)
    return "".join(f'<path d="M{(x := r.randint(x0, x1))} {(y := r.randint(y0, y1))} l-14 40" stroke="{col}" stroke-width="3" opacity="{op}"/>'
                   for _ in range(n))


def _bolt(x, y, k=1.0, col="#fff6c0"):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M0 0 L-40 120 L-6 116 L-50 260 L50 90 L12 96 L44 0 Z" '
            f'fill="{col}" stroke="#ffd84a" stroke-width="6"/></g>')


def _cloud(cx, cy, k=1.0, col="#3a3650", rim="#24203a"):
    return (f'<g transform="translate({cx} {cy}) scale({k})">'
            f'<path d="M-260 60 C-300 0 -240 -70 -170 -50 C-150 -120 -50 -140 0 -80 C40 -150 160 -130 170 -50 C250 -70 300 10 250 60 Z" '
            f'fill="{col}" stroke="{rim}" stroke-width="8"/></g>')


def storm():
    """The roof at 5:40 pm: a bruise-coloured sky, rain slanting in, lightning, a bedsheet flying past, Baby's plant pots."""
    defs = '<linearGradient id="s8s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2448"/><stop offset=".6" stop-color="#5a4a78"/><stop offset="1" stop-color="#8a6a7a"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#s8s)"/>']
    b.append(_cloud(200, 230, 1.3) + _cloud(620, 300, 1.1, "#332f48") + _cloud(420, 160, 1.0, "#2e2a44"))
    b.append(_bolt(560, 340, 1.1))
    b.append(B._skyline(False, 21, 960, "#1c1830"))
    # flying bedsheet
    b.append('<path d="M140 520 C200 470 260 560 330 500 C360 540 320 600 300 640 C240 600 190 660 130 610 C150 580 120 550 140 520 Z" fill="#f2e6c8" stroke="#2b1f24" stroke-width="5" opacity=".92"/>'
             '<path d="M170 560 L290 560 M160 590 L280 600" stroke="#c9465a" stroke-width="5" opacity=".7"/>')
    # roof floor + parapet
    b.append(f'<rect y="960" width="{W}" height="480" fill="#8a7a6e"/><rect y="940" width="{W}" height="40" fill="#a8988a" stroke="{INK}" stroke-width="5"/>')
    for x, c in ((120, "#3f8a4a"), (640, "#3f8a4a")):
        b.append(f'<path d="M{x-40} 1180 L{x+40} 1180 L{x+30} 1250 L{x-30} 1250 Z" fill="#b5652e" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M{x} 1180 C{x-50} 1110 {x-20} 1080 {x} 1120 C{x+20} 1070 {x+60} 1110 {x} 1180" fill="{c}" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<path d="M500 1300 l30 -16 M560 1320 l20 10" stroke="#b5652e" stroke-width="8"/>')   # a broken pot
    b.append(_rain(5808, 220, 1380, "#d8e4f8", ".55"))
    return B._wrap("".join(b), defs)


def stairs_dark():
    """The Shanti Apartments stairwell in the power cut: storm in the window, a camping lantern glowing on the steps."""
    svg = B.stairs()
    svg = (svg.replace('fill="#ffe3a3"', 'fill="#2a2a4a"').replace('<circle cx="640" cy="300" r="46" fill="#fff4cf"/>', '')
              .replace('fill="#f4b86a"', 'fill="#3a3456"').replace('fill="#fff3c4" opacity=".25"', 'fill="#000" opacity="0"'))
    extra = ('<g>' + _rain(5809, 40, 530, "#c8d8f0", ".7", 480, 720, 220) + _bolt(600, 230, 0.55) + '</g>'
             f'<rect width="{W}" height="{H}" fill="#0e0c1c" opacity=".55"/>'
             '<radialGradient id="s8l" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd27a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'
             '<circle cx="405" cy="1000" r="460" fill="url(#s8l)"/>'
             '<g transform="translate(640 1180)"><rect x="-34" y="-90" width="68" height="90" rx="10" fill="#ffe7a0" stroke="#2b1f24" stroke-width="5"/>'
             '<path d="M-34 -90 L34 -90 M-20 -110 Q0 -136 20 -110" stroke="#2b1f24" stroke-width="5" fill="none"/>'
             '<rect x="-40" y="0" width="80" height="16" rx="4" fill="#3a5a3a" stroke="#2b1f24" stroke-width="4"/></g>')
    return svg.replace('</svg>', extra + '</svg>')


def _figure(x, y, k, body, skin, kind):
    """Small standing figure for the story scene: kind god (halo, crown), human (plain), asura (horns, dark red)."""
    o = [f'<g transform="translate({x} {y}) scale({k})">']
    if kind == "god":
        o.append('<circle cx="0" cy="-170" r="64" fill="#ffe7a0" opacity=".55"/>')
    o.append(f'<path d="M-44 0 L-36 -120 Q0 -140 36 -120 L44 0 Z" fill="{body}" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<circle cx="0" cy="-160" r="36" fill="{skin}" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<circle cx="-12" cy="-162" r="4" fill="{INK}"/><circle cx="12" cy="-162" r="4" fill="{INK}"/>'
             f'<path d="M-10 -144 Q0 -136 10 -144" stroke="{INK}" stroke-width="4" fill="none"/>')
    if kind == "god":
        o.append(f'<path d="M-28 -190 L-20 -222 L-8 -200 L0 -228 L8 -200 L20 -222 L28 -190 Z" fill="#f2c14e" stroke="{INK}" stroke-width="4"/>')
    elif kind == "asura":
        o.append(f'<path d="M-26 -188 Q-44 -220 -30 -236 Q-26 -210 -12 -194 Z M26 -188 Q44 -220 30 -236 Q26 -210 12 -194 Z" fill="#f4ead2" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M-22 -176 L-6 -168 M22 -176 L6 -168" stroke="{INK}" stroke-width="5"/>')
    else:
        o.append(f'<path d="M-36 -176 Q0 -214 36 -176 Q20 -196 0 -196 Q-20 -196 -36 -176 Z" fill="#2a1b1e" stroke="{INK}" stroke-width="3"/>')
    o.append('</g>')
    return "".join(o)


def prajapati():
    """Prajapati, father of all creatures, seated on a great cloud in a starry sky; below him three groups of his
    children (gods with halos, humans, horned asuras); a glowing golden syllable द floats from him."""
    defs = '<radialGradient id="s8p" cx=".5" cy=".35" r=".8"><stop offset="0" stop-color="#5a3f8a"/><stop offset=".6" stop-color="#241a4a"/><stop offset="1" stop-color="#0a0818"/></radialGradient>'
    r = random.Random(52)
    b = [f'<rect width="{W}" height="{H}" fill="url(#s8p)"/>']
    for _ in range(70):
        b.append(f'<circle cx="{r.randint(0, W)}" cy="{r.randint(0, 900)}" r="{r.choice((2, 2, 3, 4))}" fill="#fff6d8" opacity="{r.choice((".5", ".8", "1"))}"/>')
    b.append(_cloud(405, 700, 1.5, "#d8d4ec", "#8a86aa"))
    # Prajapati: big seated sage, four-armed hint by a golden aura
    b.append('<circle cx="405" cy="470" r="190" fill="#ffd76a" opacity=".22"/>')
    b.append(f'<ellipse cx="405" cy="680" rx="150" ry="40" fill="#f2c14e" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M305 680 Q312 520 405 500 Q498 520 505 680 Z" fill="#f2c14e" stroke="{INK}" stroke-width="5"/>'
             f'<circle cx="405" cy="440" r="62" fill="#c8865a" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M360 456 Q405 590 450 456 Z" fill="#f4f4f4" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M372 432 l16 0 M422 432 l16 0" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M365 392 L372 350 L390 380 L405 340 L420 380 L438 350 L445 392 Z" fill="#ffd84a" stroke="{INK}" stroke-width="4"/>')
    # the syllable
    b.append('<circle cx="640" cy="330" r="92" fill="#ffd76a" opacity=".3"/>'
             f'<text x="640" y="372" {DEV} font-size="128" fill="#ffe7a0" stroke="#c97a10" stroke-width="3">द</text>')
    for k in range(3):
        b.append(f'<path d="M{480+k*22} {420-k*16} q30 -20 60 -10" stroke="#ffe7a0" stroke-width="4" fill="none" opacity=".7"/>')
    # ground of cloud + three groups
    b.append(f'<path d="M0 1060 C150 1000 300 1040 405 1010 C520 980 680 1030 {W} 1000 L{W} {H} L0 {H} Z" fill="#b8b4d4" stroke="#8a86aa" stroke-width="6"/>')
    for i, (x, kind, body, skin) in enumerate(((150, "god", "#f2c14e", "#e8b48a"), (405, "human", "#5a8ac8", "#b97c54"), (660, "asura", "#8a2a3a", "#6a4a5a"))):
        for j, dx in enumerate((-50, 50, 0)):
            b.append(_figure(x + dx, 1180 + (j == 2) * 60, 0.9 if j < 2 else 1.0, body, skin, kind))
        lab = ("GODS", "HUMANS", "ASURAS")[i]
        b.append(f'<text x="{x}" y="1330" {F8} font-size="34" fill="#fff6d8" stroke="#2b1f24" stroke-width="2">{lab}</text>')
    return B._wrap("".join(b), defs)


def three():
    """A black thundercloud over the Kolkata night; three lightning bolts strike down to three labelled panels:
    DAMYATA control yourselves / DATTA give / DAYADHVAM be kind."""
    b = [f'<rect width="{W}" height="{H}" fill="#14122a"/>', B._skyline(False, 33, 1260, "#1c1830")]
    b.append(_cloud(405, 300, 1.6, "#2e2a44", "#46406a"))
    b.append(_rain(5810, 90, 1250, "#9ab0d8", ".35"))
    panels = (("dāmyata", "DAMYATA", "control yourselves", "#f2c14e", "GODS"),
              ("datta", "DATTA", "give", "#7ac8a0", "HUMANS"),
              ("dayadhvam", "DAYADHVAM", "be kind", "#f08aa0", "ASURAS"))
    for i, x in enumerate((230, 405, 580)):
        b.append(_bolt(x + 20, 400, 0.6))
    for i, (ia, lat, m, col, who) in enumerate(panels):
        y = 640 + i * 150
        b.append(f'<rect x="150" y="{y}" width="510" height="130" rx="20" fill="#fff8e6" stroke="{col}" stroke-width="8"/>'
                 f'<text x="405" y="{y+52}" {F8} font-size="40" fill="#2b1f24">{lat}</text>'
                 f'<text x="405" y="{y+100}" {KAL} font-size="34" fill="#6a3a3a">{m}</text>'
                 f'<text x="190" y="{y+30}" font-family="Baloo 2" font-weight="800" font-size="18" fill="{col}">{who}</text>')
    return B._wrap("".join(b))


def gate():
    """The Shanti Apartments gate the morning after the storm: puddles, fallen leaves and a branch, and Bhulu's steel
    food bowl, still full, by the gatepost. No Bhulu."""
    defs = '<linearGradient id="s8g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bcd4e8"/><stop offset="1" stop-color="#eef2e8"/></linearGradient>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#s8g)"/>', B._skyline(False, 7, 820, "#8a98a8")]
    b.append(f'<rect y="820" width="{W}" height="620" fill="#9a9488"/>')
    for x, y, rx in ((200, 1100, 160), (560, 1240, 200), (420, 980, 110)):
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx//5}" fill="#9ec0dc" stroke="#7a9ab8" stroke-width="3" opacity=".85"/>')
    # gateposts + iron gate
    for x in (80, 650):
        b.append(f'<rect x="{x}" y="520" width="80" height="420" fill="#e8dcc8" stroke="{INK}" stroke-width="6"/><rect x="{x-10}" y="500" width="100" height="30" fill="#d8ccb8" stroke="{INK}" stroke-width="5"/>')
    for x in range(170, 650, 36): b.append(f'<path d="M{x} 600 L{x} 930" stroke="#3a3a48" stroke-width="7"/>')
    b.append('<path d="M160 620 L650 620 M160 900 L650 900" stroke="#3a3a48" stroke-width="10"/>')
    b.append(f'<rect x="250" y="530" width="310" height="60" rx="8" fill="#f4ecd8" stroke="{INK}" stroke-width="4"/><text x="405" y="572" {F8} font-size="30" fill="#2e5a8a">SHANTI APARTMENTS</text>')
    # fallen branch + leaves
    b.append('<path d="M420 1060 L700 1000 M520 1040 L560 990 M600 1020 L650 1060" stroke="#5a3b2a" stroke-width="12" stroke-linecap="round"/>')
    r = random.Random(808)
    for _ in range(24):
        x, y = r.randint(40, 760), r.randint(940, 1380)
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="7" fill="#4f8a44" transform="rotate({r.randint(0, 180)} {x} {y})"/>')
    # the full steel bowl by the left gatepost
    b.append(f'<ellipse cx="170" cy="1000" rx="70" ry="22" fill="#c8ccd4" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M100 1000 Q110 1040 170 1044 Q230 1040 240 1000" fill="#a8acb4" stroke="{INK}" stroke-width="5"/>'
             '<ellipse cx="170" cy="996" rx="58" ry="15" fill="#e8d8a8"/>' + "".join(
                 f'<circle cx="{140+i*12}" cy="{992+(i%2)*6}" r="5" fill="#c8a868"/>' for i in range(6)))
    return B._wrap("".join(b), defs)


SCENES = {"s5e08_storm": storm, "s5e08_stairs": stairs_dark, "s5e08_prajapati": prajapati, "s5e08_three": three,
          "s5e08_gate": gate}

# Mrs Chakraborty, 81, second floor: white hair in a bun, glasses, white sari with a red border, a shawl. No lines.
CHARS = {"s5e08_chakra": C.make_adult2("#c89a78", "#ecE8e4", "#f4f1e8", "bun", glasses=True, sari="#c0302a")}


def props(P, skin):
    o = []
    h = lambda x, y: C._hand(x, y, skin)
    if "s5e08_manual" in P:   # fat brown notebook THE ACTION MANUAL (same look as S5E1)
        o.append(f'<g transform="rotate(-6 220 530)"><rect x="118" y="460" width="204" height="150" rx="8" fill="#8a5a32" stroke="{INK}" stroke-width="6"/>'
                 f'<rect x="118" y="460" width="22" height="150" fill="#6a4426" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="150" y="498" width="160" height="70" rx="4" fill="#f4ecd8" stroke="{INK}" stroke-width="3"/>'
                 f'<text x="230" y="526" {F8} font-size="20" fill="#2b1f24">THE ACTION</text><text x="230" y="552" {F8} font-size="20" fill="#2b1f24">MANUAL</text></g>'
                 + h(118, 566) + h(326, 556))
    if "s5e08_poem" in P:     # Ma's old poetry book, open: THE WASTE LAND 1922
        o.append(f'<g transform="rotate(4 220 530)"><path d="M120 470 L220 486 L320 470 L320 600 L220 614 L120 600 Z" fill="#fffaf0" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M220 486 L220 614" stroke="{INK}" stroke-width="4"/>'
                 f'<text x="170" y="520" {KAL} font-size="15" fill="#2b1f24">The Waste</text><text x="170" y="540" {KAL} font-size="15" fill="#2b1f24">Land, 1922</text>'
                 f'<text x="270" y="520" {KAL} font-size="14" fill="#a8322e">Datta.</text><text x="270" y="540" {KAL} font-size="14" fill="#a8322e">Dayadhvam.</text>'
                 f'<text x="270" y="560" {KAL} font-size="14" fill="#a8322e">Damyata.</text><text x="270" y="584" {KAL} font-size="13" fill="#2e5a8a">Shantih x3</text></g>'
                 + h(118, 580) + h(324, 576))
    return "".join(o)


INDIC = {
    "Prajapati": "/pɾəʤˈaːpəti/",
    "Prajapati's": "/pɾəʤˈaːpətiz/",
    "Kalbaishakhi": "/kˈɑːl bɔɪʃˈɑːki/",
    "khichuri": "/kˈɪʧʊɹi/",
    "asuras": "/ˈʌsʊɹəz/",
    "asura": "/ˈʌsʊɹə/",
    "damyata": "/dˈɑːmjətə/",
    "datta": "/dˈʌt tʌ/",
    "dayadhvam": "/dʌjˈʌdvʌm/",
    "Damyata": "/dˈɑːmjətə/",
    "Datta": "/dˈʌt tʌ/",
    "Dayadhvam": "/dʌjˈʌdvʌm/",
    "Shantih": "/ʃˈɑːntiː/",
    "Chakraborty": "/ʧˈɑːkɹəbɔːɹti/",
    "Bhowanipore": "/bʰˈoʊwɑːnipɔːɹ/",
    "Janaka": "/ʤˈʌnəkə/",
    "Yajnavalkya": "/jˈaːɡjəvˈəlkjə/",
    "Brihadaranyaka": "/bɹˈɪhədˌɑːɹʌɳjəkə/",
    "Om": "/ˈoːm/",
}


# --- thunder SFX (wraps audio.sfx for this episode only) ---
def _thunder(dur=4.5, crack=False, seed=0):
    rng = np.random.default_rng(5808 + seed)
    n = int(dur * A.SR); t = np.arange(n) / A.SR
    x = rng.standard_normal(n)
    # low rumble: heavy smoothing = low-pass, slow random swells
    for k in (120, 60):
        x = np.convolve(x, np.ones(k) / k, "same")
    sw = np.convolve(rng.standard_normal(n), np.ones(int(.25 * A.SR)) / int(.25 * A.SR), "same")
    sw = 0.6 + 0.4 * sw / (np.abs(sw).max() + 1e-9)
    env = (1 - np.exp(-t / 0.15)) * np.exp(-t / (dur * 0.45))
    y = x * sw * env
    y = y / (np.abs(y).max() + 1e-9) * 0.55
    if crack:
        m = int(0.25 * A.SR); c = rng.standard_normal(m) * np.exp(-np.arange(m) / A.SR / 0.05)
        c = np.convolve(c, np.ones(6) / 6, "same"); y[:m] += c * 0.35
    return y


_orig_sfx = A.sfx


def _sfx(name):
    if name == "s5e08_thunder": return _thunder(4.5, False, 1)
    if name == "s5e08_crack": return _thunder(3.5, True, 2)
    return _orig_sfx(name)


if getattr(A.sfx, "__name__", "") != "_sfx":
    A.sfx = _sfx
