"""The Ways of Superstitions, Season 3, Episode 26 (S3E6): Fish, Milk and Mean Words (the myth that fish with milk causes
white patches, and the stigma it puts on people with vitiligo).

Everything new for this episode (Meher, the wedding aunty, the wedding tent, buffet, round table, flower pot, the
sepia village flashback, four Lab boards, Meher's patches, the new voices and Hindi words) is registered from this
file into the framework's tables at import time, so the shared framework code is untouched.
"""
import math
import cairo
from wos.engine import *
from wos import scisets, voices, hindi, people
from wos.scisets import ctext, chalk_line, _rng, CHALK

# ------------------------------------------------------------------ new Hindi words (said the everyday way)
hindi.WORDS.update({'aur': 'और', 'doodh': 'दूध', 'safed': 'सफ़ेद', 'daag': 'दाग़', 'jayenge': 'जाएँगे',
                    'lassi': 'लस्सी', 'meher': 'मेहर', 'aunty': 'आंटी', 'hai': 'हाय', 'naach': 'नाच',
                    'machli': 'मछली'})
hindi.EDGE.update({'meher': 'May-her', 'lassi': 'luss-ee'})

# ------------------------------------------------------------------ guests: Meher (11) and the wedding aunty
# Meher: Tara's new classmate. A second real child voice, distinct from Tara (UK Maisie, a touch lower).
voices.VOICES['meher'] = dict(engine='edge', voice='en-GB-MaisieNeural', hz=-6, rate=-2, speed=1.0, pitch=1.0,
                              formant='preserved', eq='highpass=f=120,equalizer=f=3000:t=q:w=1.4:g=1.5,lowpass=f=11000',
                              gain_db=0.5)
voices.VOICES['aunty'] = dict(voice='hf_alpha', accent='in', speed=1.06, pitch=1.0, formant='preserved',
                              eq='highpass=f=90,equalizer=f=2800:t=q:w=1.2:g=2', gain_db=1)

MEHER = dict(people.TARA, name='meher', head=116, skin='#9c6440', skin_shade='#7a4a2c', skin_light='#bd8158',
             blush='#d0685a', hair='#1c120e', hair_light='#4a3226', style='bun', ribbon='#f2c230',
             top='#2fa58e', top_shade='#1f7d6a', top_print='#f2c230', bottom='#f2c230', bottom_shade='#d09a18',
             shoe='#f4efe6', shoe2='#2fa58e', iris='#3a2214', eye_size=1.16, patches=True)
AUNTY = dict(people.DADI, name='aunty', height=800, head=104, hunch=0.0, wrinkles=False, glasses=False,
             hair='#1a1210', hair_light='#3e2e26', skin='#c48c60', skin_shade='#9c6a44', skin_light='#e0aa80',
             top='#c2185b', top_shade='#8e1043', top_print='#c2185b', saree_col='#e94f8a', saree_shade='#c2366e',
             border='#f2c230', border2='#7b1fa2', brow='#1a1210', iris='#2a1a10')
for _k, _P in (('meher', MEHER), ('aunty', AUNTY)):
    people.PEOPLE[_k] = _P
    PEOPLE[_k] = _P
CAST['meher'] = dict(pal=None, kind='human', voice='meher', size=CAST['tara']['size'], sub='#9ff0dc')
CAST['aunty'] = dict(pal=None, kind='human', voice='aunty', size=CAST['dadi']['size'], sub='#ffb3d1')

PATCH = '#f1d9c6'   # the depigmented skin: pale, a little pink


def _blob(ctx, x, y, r, seed, squash=1.0):
    rr = _rng(seed)
    n = 9
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = r * rr.uniform(0.7, 1.15)
        pts.append((x + math.cos(a) * k, y + math.sin(a) * k * squash))
    ctx.move_to((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2)
    for i in range(n):
        p, q = pts[i], pts[(i + 1) % n]
        ctx.curve_to(p[0], p[1], p[0], p[1], (p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    ctx.close_path()


_head0 = people.head


def _head(ctx, P, hx, hy, hr, s, t, eye_open, mouth, look, br, ba, sm, pup, turn, tilt, lw, glasses_k=1.0,
          sweat=0.0, cheeks=None):
    """Meher's patches: around her left eye and a little on the cheek (drawn under the eye and brow)."""
    _head0(ctx, P, hx, hy, hr, s, t, eye_open, mouth, look, br, ba, sm, pup, turn, tilt, lw, glasses_k, sweat, cheeks)
    if not P.get('patches'):
        return
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(tilt)
    ctx.translate(-hx, -hy)
    fx = turn * hr * 0.22
    es = P['eye_size']
    ex, ey = hx + fx + hr * 0.36, hy + hr * 0.05
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    _blob(ctx, ex + hr * 0.1, ey - hr * 0.02, hr * 0.42, 7, 1.15)        # around the eye
    ellipse(ctx, ex, ey, hr * 0.2 * es * 1.12, hr * 0.25 * es * 1.12)   # ...but not over the eye itself
    setc(ctx, PATCH, 0.92)
    ctx.fill()
    ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    _blob(ctx, hx + fx + hr * 0.52, hy + hr * 0.5, hr * 0.14, 3)          # small cheek patch
    setc(ctx, PATCH, 0.9)
    ctx.fill()
    ctx.restore()


people.head = _head


def hand_patches(ctx, hands, s, lw, t):
    for i, (hx, hy) in enumerate(hands):
        _blob(ctx, hx + (6 if i else -6) * s, hy - 4 * s, 15 * s, 11 + i, 0.8)
        setc(ctx, PATCH, 0.95)
        ctx.fill()
        _blob(ctx, hx + (-14 if i else 12) * s, hy - 30 * s, 9 * s, 21 + i, 1.2)   # wrist
        setc(ctx, PATCH, 0.9)
        ctx.fill()


def meher_hands(tl, d):
    return hand_patches


# ------------------------------------------------------------------ props: fish curry, lassi, flower pot, tables
def plate_curry(ctx, x, y, s, lw):
    ellipse(ctx, x, y, 62 * s, 20 * s)
    fill_stroke(ctx, '#f6f4ee', lw, LINE)
    ellipse(ctx, x, y - 3 * s, 44 * s, 12 * s)
    setc(ctx, '#e0782a')
    ctx.fill()
    for dx in (-18, 4, 22):   # fish pieces
        ellipse(ctx, x + dx * s, y - 6 * s, 11 * s, 7 * s)
        fill_stroke(ctx, '#f2c98a', 2 * s, LINE)
    ellipse(ctx, x - 30 * s, y - 2 * s, 14 * s, 6 * s)   # rice
    setc(ctx, '#fffbef')
    ctx.fill()


def lassi_glass(ctx, x, y, s, lw, tip=0.0, full=1.0):
    """Tall steel-rimmed glass, base at (x, y); tip 0 upright .. 1 tipped over (pouring to screen right)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(tip * 2.0)
    poly(ctx, [(-22 * s, -96 * s), (22 * s, -96 * s), (17 * s, 0), (-17 * s, 0)])
    setc(ctx, (0.95, 0.97, 1.0, 0.55))
    ctx.fill()
    lv = -96 * s * full * 0.85
    if full > 0.02:
        poly(ctx, [(-20 * s, lv), (20 * s, lv), (17 * s, 0), (-17 * s, 0)])
        setc(ctx, '#fbf3df')
        ctx.fill()
        ellipse(ctx, 0, lv, 20 * s, 5 * s)
        setc(ctx, '#ffffff')
        ctx.fill()
    poly(ctx, [(-22 * s, -96 * s), (22 * s, -96 * s), (17 * s, 0), (-17 * s, 0)])
    setc(ctx, LINE)
    ctx.set_line_width(lw * 0.8)
    ctx.stroke()
    ctx.restore()


def pappu_buffet(pour_t0=None):
    """Pappu holds the plate (left) and the lassi (right); from pour_t0 he tips the lassi into the pot."""
    def make(tl, d):
        def p(ctx, hands, s, lw, t):
            plate_curry(ctx, hands[0][0] + 10 * s, hands[0][1] - 6 * s, s, lw)
            tip, full = 0.0, 1.0
            if pour_t0 is not None:
                tip = smooth((tl - pour_t0) / 0.5)
                full = 1 - smooth((tl - pour_t0 - 0.4) / 1.6)
            gx, gy = hands[1][0], hands[1][1] + 30 * s
            lassi_glass(ctx, gx, gy, s, lw, tip=tip, full=full)
            if tip > 0.8 and 0.02 < full < 0.99:   # the stream into the pot
                ox, oy = gx + math.sin(2.0) * 96 * s, gy - math.cos(2.0) * 96 * s
                ctx.move_to(ox, oy)
                ctx.curve_to(ox + 20 * s, oy + 40 * s, ox + 22 * s, oy + 140 * s, ox + 18 * s, oy + 260 * s)
                setc(ctx, '#fbf3df')
                ctx.set_line_width((7 + 3 * math.sin(t * 20)) * s)
                ctx.stroke()
        return p
    return make


def pappu_happy(tl, d):
    def p(ctx, hands, s, lw, t):
        plate_curry(ctx, hands[0][0] + 10 * s, hands[0][1] - 6 * s, s, lw)
        lassi_glass(ctx, hands[1][0], hands[1][1] + 30 * s, s, lw, full=1.0 - 0.3 * ((t * 0.3) % 1))
    return p


def flower_pot(ctx, x, y, sc, t=0.0, wet=0.0):
    for k in range(7):   # leaves
        a = -math.pi / 2 + (k - 3) * 0.32
        ctx.save()
        ctx.translate(x, y - 150 * sc)
        ctx.rotate(a + math.pi / 2 + 0.05 * math.sin(t * 2 + k))
        ellipse(ctx, 0, -70 * sc, 20 * sc, 72 * sc)
        fill_stroke(ctx, '#4f9a3f' if k % 2 else '#3f8433', 3 * sc, LINE)
        ctx.restore()
    for k in range(3):   # marigolds
        ellipse(ctx, x + (k - 1) * 46 * sc, y - 270 * sc + abs(k - 1) * 40 * sc, 22 * sc, 22 * sc)
        fill_stroke(ctx, '#f39a1e', 3 * sc, LINE)
    poly(ctx, [(x - 80 * sc, y - 160 * sc), (x + 80 * sc, y - 160 * sc), (x + 60 * sc, y), (x - 60 * sc, y)])
    ctx.set_source(lin_grad(x - 80 * sc, 0, x + 80 * sc, 0, [(0, '#d2693c'), (1, '#9e4626')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * sc)
    ctx.stroke()
    ctx.rectangle(x - 90 * sc, y - 180 * sc, 180 * sc, 28 * sc)
    fill_stroke(ctx, '#c45f34', 4 * sc, LINE)
    if wet > 0.01:   # lassi pooling on the soil, a drip down the side
        ellipse(ctx, x, y - 168 * sc, 70 * sc * wet, 9 * sc)
        setc(ctx, '#fbf3df', 0.95)
        ctx.fill()
        ctx.move_to(x + 70 * sc, y - 155 * sc)
        ctx.line_to(x + 64 * sc, y - 155 * sc + 90 * sc * wet)
        setc(ctx, '#fbf3df', 0.9)
        ctx.set_line_width(8 * sc)
        ctx.stroke()


def buffet(ctx, x, y, sc, t=0.0):
    """Long buffet table, top edge at y."""
    ctx.rectangle(x - 520 * sc, y, 1040 * sc, 320 * sc)
    ctx.set_source(lin_grad(0, y, 0, y + 320 * sc, [(0, '#fbf7ee'), (1, '#e6dccb')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    for k in range(12):   # skirt pleats + a gold band
        xx = x - 520 * sc + k * 90 * sc
        ctx.move_to(xx, y + 60 * sc)
        ctx.line_to(xx + 10 * sc, y + 320 * sc)
        setc(ctx, (0.6, 0.5, 0.4, 0.25))
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.rectangle(x - 520 * sc, y + 40 * sc, 1040 * sc, 20 * sc)
    setc(ctx, '#e3a92c')
    ctx.fill()
    for k in range(4):   # steel chafing dishes with steam
        cx = x - 390 * sc + k * 260 * sc
        ellipse(ctx, cx, y - 4 * sc, 100 * sc, 22 * sc)
        fill_stroke(ctx, '#c9ced6', 3, LINE)
        ctx.arc(cx, y - 10 * sc, 90 * sc, math.pi, 2 * math.pi)
        ctx.close_path()
        ctx.set_source(lin_grad(cx - 90 * sc, 0, cx + 90 * sc, 0, [(0, '#e6eaf0'), (0.5, '#aeb6c2'), (1, '#e6eaf0')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(3)
        ctx.stroke()
        for j in range(2):
            ph = (t * 0.6 + k * 0.3 + j * 0.5) % 1
            ellipse(ctx, cx + (j - 0.5) * 40 * sc + math.sin(t * 2 + k) * 10, y - 120 * sc - ph * 120 * sc, 18 * sc, 26 * sc)
            setc(ctx, (1, 1, 1, 0.25 * (1 - ph)))
            ctx.fill()


def round_table(ctx, x, y, sc, t=0.0, plates=2):
    """Round table with a white cloth, top at y (drawn in front of seated people)."""
    ctx.rectangle(x - 300 * sc, y, 600 * sc, 420 * sc)
    ctx.set_source(lin_grad(x - 300 * sc, 0, x + 300 * sc, 0, [(0, '#e9e1d2'), (0.4, '#fbf8f1'), (1, '#d9cfbe')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ellipse(ctx, x, y, 300 * sc, 50 * sc)
    fill_stroke(ctx, '#fdfaf4', 4, LINE)
    for k in range(5):
        ctx.move_to(x - 240 * sc + k * 120 * sc, y + 50 * sc)
        ctx.line_to(x - 250 * sc + k * 125 * sc, y + 420 * sc)
        setc(ctx, (0.5, 0.45, 0.4, 0.18))
        ctx.set_line_width(3)
        ctx.stroke()
    for k in range(plates):
        px = x + (k - (plates - 1) / 2) * 260 * sc
        ellipse(ctx, px, y + 4 * sc, 60 * sc, 14 * sc)
        fill_stroke(ctx, '#ffffff', 3, LINE)
        ellipse(ctx, px, y + 2 * sc, 34 * sc, 7 * sc)
        setc(ctx, '#e8b040')
        ctx.fill()
    ellipse(ctx, x, y - 30 * sc, 22 * sc, 22 * sc)   # marigold centrepiece
    fill_stroke(ctx, '#f39a1e', 3, LINE)


def chair(ctx, x, y, sc, t=0.0):
    """Gold banquet chair back (seat top at y), drawn behind a seated person."""
    ctx.rectangle(x - 80 * sc, y - 250 * sc, 160 * sc, 250 * sc)
    ctx.set_source(lin_grad(x - 80 * sc, 0, x + 80 * sc, 0, [(0, '#e7b84a'), (0.5, '#fbe08a'), (1, '#c8922a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(x - 62 * sc, y - 232 * sc, 124 * sc, 214 * sc)
    fill_stroke(ctx, '#c0303a', 3, LINE)


PROPS.update(pot=flower_pot, buffet=buffet, rtable=round_table, chair=chair)


# ------------------------------------------------------------------ the wedding tent at night
def shaadi(ctx, t, stage=True, **kw):
    ctx.rectangle(-400, -600, W + 800, H + 1200)
    ctx.set_source(lin_grad(0, -300, 0, 1300, [(0, '#140f2e'), (1, '#3a2048')]))
    ctx.fill()
    r = _rng(26)
    # back wall of the tent: deep red fabric with gold stripes
    ctx.rectangle(-400, 380, W + 800, 1000)
    ctx.set_source(lin_grad(0, 380, 0, 1380, [(0, '#7a1630'), (1, '#4a0c20')]))
    ctx.fill()
    for k in range(-4, 16):
        ctx.rectangle(k * 110, 380, 18, 1000)
        setc(ctx, (0.95, 0.72, 0.25, 0.22))
        ctx.fill()
    if stage:   # the stage: a marigold arch and two thrones
        ctx.rectangle(140, 1040, 800, 120)
        ctx.set_source(lin_grad(0, 1040, 0, 1160, [(0, '#f6e2b0'), (1, '#caa66a')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(4)
        ctx.stroke()
        for k in range(60):
            a = math.pi * k / 59
            ellipse(ctx, 540 - math.cos(a) * 340, 1040 - math.sin(a) * 520, 24, 24)
            setc(ctx, '#f39a1e' if k % 3 else '#ffd23a')
            ctx.fill()
        for dx in (-110, 110):
            ctx.rectangle(540 + dx - 70, 820, 140, 220)
            fill_stroke(ctx, '#d4a030', 4, LINE)
            ctx.rectangle(540 + dx - 54, 840, 108, 140)
            fill_stroke(ctx, '#b0263a', 3, LINE)
    # garlands hanging down the tent poles
    for gx in (40, 1040):
        for k in range(24):
            ellipse(ctx, gx + 6 * math.sin(k * 0.8 + t), 420 + k * 40, 20, 20)
            setc(ctx, '#f39a1e' if k % 2 else '#ffd23a')
            ctx.fill()
    # the canopy: striped fabric with a scalloped edge
    for k in range(-4, 16):
        ctx.rectangle(k * 100, -600, 100, 980)
        setc(ctx, '#d43a2a' if k % 2 else '#f2b630')
        ctx.fill()
    for k in range(-4, 16):
        ctx.arc(k * 100 + 50, 380, 50, 0, math.pi)
        setc(ctx, '#d43a2a' if k % 2 else '#f2b630')
        ctx.fill()
    ctx.move_to(-400, 382)
    ctx.line_to(W + 400, 382)
    setc(ctx, (0, 0, 0, 0.25))
    ctx.set_line_width(6)
    ctx.stroke()
    # fairy lights
    for row in range(3):
        y0 = 470 + row * 110
        pts = [(x, y0 + 60 * math.sin((x / 270) * math.pi) ** 2) for x in range(-200, W + 220, 45)]
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        setc(ctx, (0.1, 0.08, 0.08, 0.6))
        ctx.set_line_width(2)
        ctx.stroke()
        for i, (x, y) in enumerate(pts):
            tw = 0.55 + 0.45 * math.sin(t * 3 + i * 1.7 + row)
            col = ((1, 0.85, 0.4), (1, 0.5, 0.6), (0.6, 0.85, 1))[(i + row) % 3]
            ctx.set_source(rad_grad(x, y, 1, 22, [(0, col + (0.8 * tw,)), (1, col + (0,))]))
            ctx.arc(x, y, 22, 0, 2 * math.pi)
            ctx.fill()
            ellipse(ctx, x, y, 5, 5)
            setc(ctx, col + (0.9,))
            ctx.fill()
    # floor: carpet
    ctx.rectangle(-400, 1360, W + 800, 1200)
    ctx.set_source(lin_grad(0, 1360, 0, 2000, [(0, '#8a2a2a'), (1, '#5e1a1c')]))
    ctx.fill()
    for k in range(8):
        ctx.move_to(-400, 1400 + k * 80)
        ctx.line_to(W + 400, 1400 + k * 80)
        setc(ctx, (0.95, 0.7, 0.3, 0.08))
        ctx.set_line_width(4)
        ctx.stroke()


# ------------------------------------------------------------------ the sepia village flashback (long ago)
VILLAGER = dict(people.PAPPU, name='villager', belly=0.3, top='#d8c8a8', top_shade='#b8a888', check=False, pen=False,
                style=None, hair='#3a2a20', mustache=False)
VILLAGER2 = dict(people.DADI, name='villager2', glasses=False, wrinkles=False, hair='#2a2018', saree_col='#c8b48e')
people.PEOPLE['villager'] = PEOPLE['villager'] = VILLAGER
people.PEOPLE['villager2'] = PEOPLE['villager2'] = VILLAGER2
LONELY = dict(VILLAGER, name='lonely', patches=True, top='#b8a080')
people.PEOPLE['lonely'] = PEOPLE['lonely'] = LONELY
for _k in ('villager', 'villager2', 'lonely'):
    CAST[_k] = dict(pal=None, kind='human', voice='pappu', size=1.0, sub='#ffffff')


def village(ctx, t, **kw):
    ctx.rectangle(-400, -600, W + 800, H + 1200)
    ctx.set_source(lin_grad(0, -200, 0, 1300, [(0, '#e9d7b0'), (1, '#cdb183')]))
    ctx.fill()
    ellipse(ctx, 820, 330, 90, 90)
    setc(ctx, (1, 0.95, 0.8, 0.7))
    ctx.fill()
    for (hx, hy, w) in ((60, 1180, 360), (720, 1150, 420)):   # mud huts with thatch
        ctx.rectangle(hx, hy, w, 280)
        fill_stroke(ctx, '#b48a5a', 4, LINE)
        poly(ctx, [(hx - 50, hy + 10), (hx + w / 2, hy - 170), (hx + w + 50, hy + 10)])
        fill_stroke(ctx, '#8c6a3a', 4, LINE)
        ctx.rectangle(hx + w / 2 - 45, hy + 120, 90, 160)
        fill_stroke(ctx, '#4a3424', 3, LINE)
    ctx.move_to(420, 1460)   # a big neem tree
    ctx.curve_to(440, 1200, 400, 1000, 430, 880)
    ctx.line_to(500, 880)
    ctx.curve_to(480, 1000, 520, 1200, 520, 1460)
    ctx.close_path()
    fill_stroke(ctx, '#6a4a2e', 4, LINE)
    for k in range(9):
        ellipse(ctx, 460 + math.cos(k * 0.7) * 220, 800 + math.sin(k * 1.3) * 110, 150, 110)
        setc(ctx, (0.45, 0.5, 0.3, 0.85))
        ctx.fill()
    ctx.rectangle(-400, 1440, W + 800, 1200)
    ctx.set_source(lin_grad(0, 1440, 0, 2000, [(0, '#c4a070'), (1, '#9c7a50')]))
    ctx.fill()


def sepia(ctx, tl, tg, d):
    """Old-photo look: keep the light and shade, take the colour from warm brown, add a vignette."""
    ctx.save()
    ctx.identity_matrix()
    ctx.set_operator(cairo.OPERATOR_HSL_COLOR)
    ctx.rectangle(0, 0, W, H)
    setc(ctx, '#a0784a')
    ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.set_source(rad_grad(W / 2, H / 2, 500, 1150, [(0, (0.2, 0.12, 0.05, 0)), (1, (0.2, 0.12, 0.05, 0.6))]))
    ctx.paint()
    ctx.restore()


scisets.SETS['shaadi'] = (shaadi, None)
scisets.SETS['village'] = (village, None)

# ------------------------------------------------------------------ Kaalu's Lab boards
YEL, BLU, PNK, GRN, BRN = (0.98, 0.86, 0.45), (0.6, 0.85, 0.95), (1, 0.6, 0.6), (0.6, 0.95, 0.6), (0.85, 0.62, 0.4)


def _skin(ctx, k, attack=None, t=0.0):
    """Chalk skin cross-section. attack: 0..1 progress of immune cells hitting cells 1 and 3."""
    a = smooth(k * 5)
    chalk_line(ctx, [(140, 760), (940, 760)], a, 6)                            # skin surface
    chalk_line(ctx, [(140, 1180), (940, 1180)], a, 5, col=(0.8, 0.8, 0.8))    # base layer
    ctext(ctx, 'skin surface', 540, 660, 40, a)
    hit = (1, 3)
    for i in range(5):
        cx, cy = 220 + i * 160, 1160
        b = smooth(k * 6 - 0.8 - i * 0.25)
        gone = smooth((attack - 0.5) / 0.4) if attack is not None and i in hit else 0.0
        col = mix(BRN + (1,), (0.8, 0.8, 0.8, 1), gone)[:3]
        for j in range(6):   # star-shaped melanocyte with dendrites
            ang = -math.pi / 2 + (j - 2.5) * 0.45
            chalk_line(ctx, [(cx, cy), (cx + math.cos(ang) * 70, cy + math.sin(ang) * 70)], b, 5, col=col)
        ellipse(ctx, cx, cy, 24, 18)
        setc(ctx, col + (0.9 * b,))
        ctx.fill()
        for j in range(5):   # pigment rising to the surface
            ph = (t * 0.35 + j / 5 + i * 0.13) % 1
            if b > 0.5 and gone < 0.5:
                ellipse(ctx, cx + math.sin(j * 2.1 + i) * 40, cy - 90 - ph * 300, 7, 7)
                setc(ctx, BRN + ((1 - ph) * 0.9,))
                ctx.fill()
        # colour on the surface above each cell
        ctx.rectangle(cx - 80, 700, 160, 56)
        setc(ctx, mix((0.55, 0.36, 0.22, 1), (0.95, 0.86, 0.8, 1), gone)[:3] + (0.75 * b,))
        ctx.fill()
    return hit


def board_skin(ctx, t, k):
    ctext(ctx, 'WHERE SKIN COLOUR COMES FROM', 540, 460, 50, smooth(k * 6))
    _skin(ctx, k, None, t)
    ctext(ctx, 'melanocytes', 540, 1320, 70, smooth(k * 5 - 2.2), col=YEL)
    ctext(ctx, '= pigment makers', 540, 1400, 50, smooth(k * 5 - 2.8))


def board_guards(ctx, t, k):
    ctext(ctx, 'VITILIGO', 540, 440, 76, smooth(k * 6), col=YEL)
    hit = _skin(ctx, 1.0, k, t)
    for n, i in enumerate(hit):   # immune "guards" march in and attack by mistake
        cx = 220 + i * 160
        p = smooth((k - 0.1 - n * 0.08) / 0.4)
        gx, gy = lerp(-120 if n == 0 else 1200, cx, p), 1270 - 40 * p
        ellipse(ctx, gx, gy, 40, 40)
        setc(ctx, BLU + (0.95,))
        ctx.set_line_width(6)
        ctx.stroke()
        for side in (-1, 1):   # angry brows + eyes
            ellipse(ctx, gx + side * 14, gy - 4, 5, 5)
            setc(ctx, BLU)
            ctx.fill()
            chalk_line(ctx, [(gx + side * 24, gy - 22), (gx + side * 6, gy - 14)], 1, 4, col=BLU)
        if 0.4 < p < 1 and k < 0.7:
            ctext(ctx, 'zap!', cx, 1080, 40, 1, col=PNK)
    ctext(ctx, "immune system: \"oops!\"", 540, 1420, 54, smooth((k - 0.45) * 5), col=BLU)
    ctext(ctx, 'AUTOIMMUNE', 540, 1520, 66, smooth((k - 0.65) * 5), col=PNK)
    ctext(ctx, '(the body attacks its own pigment cells)', 540, 1590, 36, smooth((k - 0.7) * 5))


def _fish(ctx, x, y, s, a):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    pts = [(-110, 0), (-60, -50), (40, -50), (90, 0), (130, -40), (130, 40), (90, 0), (40, 50), (-60, 50), (-110, 0)]
    ctx.restore()
    chalk_line(ctx, [(x + px * s, y + py * s) for px, py in pts], a, 6, col=BLU)
    ellipse(ctx, x - 70 * s, y - 10 * s, 7 * s, 7 * s)
    setc(ctx, BLU + (a,))
    ctx.fill()


def board_food(ctx, t, k):
    ctext(ctx, 'FISH + MILK = WHITE PATCHES?', 540, 460, 54, smooth(k * 6))
    _fish(ctx, 330, 800, 1.4, smooth(k * 5 - 0.5))
    ctext(ctx, '+', 540, 820, 90, smooth(k * 5 - 1.0))
    g = smooth(k * 5 - 1.2)
    chalk_line(ctx, [(680, 680), (820, 680), (800, 940), (700, 940), (680, 680)], g, 6)
    chalk_line(ctx, [(690, 740), (810, 740)], g, 4, col=(0.95, 0.95, 0.95))
    ctext(ctx, 'milk', 750, 1010, 44, g)
    x = smooth((k - 0.45) * 4)
    chalk_line(ctx, [(200, 600), (880, 1060)], x, 16, col=PNK)
    chalk_line(ctx, [(880, 600), (200, 1060)], x, 16, col=PNK)
    ctext(ctx, 'NO LINK', 540, 1220, 110, smooth((k - 0.55) * 5), col=PNK)
    ctext(ctx, 'not caused by fish, milk', 540, 1360, 50, smooth((k - 0.7) * 5))
    ctext(ctx, '...or any food at all', 540, 1430, 50, smooth((k - 0.78) * 5), col=YEL)


def _hand(ctx, x, y, side, a, col=CHALK):
    pts = [(x, y + 120), (x, y - 20)]
    for f in range(4):
        fx = x + side * (f * 26 - 30)
        pts += [(fx, y - 20), (fx, y - 110 + abs(f - 1.5) * 18), (fx + side * 20, y - 110 + abs(f - 1.5) * 18), (fx + side * 20, y - 20)]
    pts += [(x + side * 80, y - 20), (x + side * 80, y + 120)]
    chalk_line(ctx, pts, a, 6, col=col)


def board_touch(ctx, t, k):
    ctext(ctx, 'YOU CAN\'T CATCH IT', 540, 460, 62, smooth(k * 6))
    a = smooth(k * 5 - 0.4)
    _hand(ctx, 430, 740, 1, a)
    _hand(ctx, 650, 740, -1, a, col=(0.95, 0.86, 0.8))
    tk = smooth((k - 0.3) * 5)
    chalk_line(ctx, [(760, 560), (810, 620), (920, 480)], tk, 14, col=GRN)
    ctext(ctx, 'NOT CONTAGIOUS', 540, 960, 76, tk, col=GRN)
    g = smooth((k - 0.45) * 4)
    for i in range(100):   # 1 to 2 people in every 100
        cx, cy = 300 + (i % 10) * 53, 1060 + (i // 10) * 40
        ellipse(ctx, cx, cy, 11, 11)
        setc(ctx, (YEL if i in (44, 67) else CHALK) + (g * (1 if i in (44, 67) else 0.6),))
        ctx.fill()
    ctext(ctx, '1 to 2 people in every 100', 540, 1500, 52, smooth((k - 0.6) * 5), col=YEL)
    ctext(ctx, "doesn't hurt · not unlucky", 540, 1580, 48, smooth((k - 0.75) * 5))


scisets.BOARDS.update(skin=board_skin, guards=board_guards, food=board_food, touch=board_touch)


def both(*fs):
    def f(ctx, tl, tg, d):
        for g in fs:
            g(ctx, tl, tg, d)
    return f


# ------------------------------------------------------------------ the episode
EP = Episode(
    id='wos26', title='Fish, Milk & Mean Words', subtitle='The Ways of Superstitions · Episode 26',
    nugget="Hands can be two colours. Friends are friends.",
    nugget_sub="Kaalu's Rule #26. Vitiligo isn't catching, and no food causes it.",
    source='', tod='night', rain=False, seed=26,
    quotes=[("Vitiligo is an autoimmune condition: the immune system attacks melanocytes, the skin's pigment cells.",
             "NIH (NIAMS); American Academy of Dermatology"),
            ("It affects about 0.5 to 2% of people worldwide. It is not contagious and is not caused by food.",
             "NIAMS; World Vitiligo Day, 25 June")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu_wed', "[shock]Fish aur doodh? [scared]Together? [upset]Arre baap re! Safed daag ho jayenge!"),
    ('k1', 'kaalu', "[sarcastic]He just watered a plant... with lassi."),
    ('a1', 'aunty', "[sure]Arre, don't sit so close, beta. [scared]It spreads!"),
    ('t1', 'tara_wed', "[question]Spreads? [curious]Aunty... how do we know?"),
    ('m1', 'meher', "[small]It doesn't."),
    ('k2', 'kaalu', "Your skin colour comes from tiny cells called melanocytes. [sure]They make pigment and send it up."),
    ('k3', 'kaalu', "In vitiligo, the body's own immune system attacks some of them... [surprised]by mistake. [neutral]So those patches lose their colour. That's it."),
    ('k4', 'kaalu', "[sure]It's not an infection. You can't catch it. [sarcastic]And it's not caused by fish and milk... or any food at all."),
    ('k5', 'kaalu', "About one or two people in every hundred have it, all over the world. [kind]It doesn't hurt. And it doesn't make anyone unlucky."),
    ('d1', 'dadi_wed', "[kind]Beta, long ago, people confused white patches with leprosy... and they feared leprosy."),
    ('d2', 'dadi_wed', "[sad]And when something can't be explained, people look for someone to blame. Even the food you ate."),
    ('k6', 'kaalu', "The food rule was a guess. The fear was a mistake. [sad]But the cruelty was real... and it still happens."),
    ('k7', 'kaalu', "[disappointed]People with vitiligo have been left out of weddings, jobs, even friendships. Because of a myth."),
    ('m2', 'meher', "[joy]Your Chacha drinks a lot of lassi!"),
    ('t2', 'tara_wed', "[sarcastic]He's making up for the flower pot."),
    ('k8', 'kaalu', "Kaalu's Rule number twenty-six. A myth that blames people hurts real people."),
    ('k9', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0), tod='dusk')
WARM = (1.04, 0.97, 0.92)

# ---- title: the wedding tent at night, Kaalu under a table of sweets
EP.shot('title', dur=7.0, set='shaadi', tod='night', tint=WARM, cam=move((540, 1000, 0.95), (540, 1080, 1.05)), music='intro',
        actors=[Actor('kaalu', 'sit', at=(860, 1800), scale=0.8, eye=0.6, smile=0.3, look=(-0.4, -0.4))])

# ---- cold open: Pappu at the buffet with fish curry and lassi; panic; the lassi goes into the flower pot
EP.shot('buffet', lines=['p1', 'k1'], pre=1.2, post=1.0, set='shaadi', stage=False, tod='night', tint=WARM, music='playful',
        cam=move((540, 1300, 1.0), (580, 1340, 1.1), shake=lambda tl, d: 0.5 if 1.4 < tl < 2.0 else 0),
        sfx=[(1.4, 'boing')],
        props_back=[('buffet', 540, 1330, 1.0)],
        props_front=[('pot', 840, 1930, 1.1, {'wet': lambda tl, d: smooth((tl - (d - 3.2)) / 1.5)})],
        actors=[Actor('pappu_wed', 'stand', at=(560, 1900), scale=1.0, arms=lambda tl, d: 'give' if tl < d - 3.6 else ((0.5, 0.9), (1.25, 0.15)),
                      prop=lambda tl, d: pappu_buffet(d - 3.4)(tl, d),
                      expr=lambda tl, d: 'happy' if tl < 1.3 else ('shock' if tl < d - 3.6 else 'worried'),
                      jump=lambda tl, d: 0.3 if 1.4 < tl < 1.8 else 0, sweat=lambda tl, d: 1.0 if tl > 1.4 else 0,
                      look=lambda tl, d: (0, -0.6) if tl < 1.3 else ((0.3, 0.8) if tl < d - 3.6 else (0.8, 0.5)), turn=0.15),
                Actor('kaalu', 'sit', at=(150, 1820), scale=0.75, eye=0.6, smile=0.3, look=(0.6, -0.4))])

# ---- the belief: the aunty gets up and steps away from Meher; Tara marches over and stands right next to her
TARA_IN = 3.0
EP.shot('aunty', lines=['a1', 't1', 'm1'], pre=1.2, post=1.0, set='shaadi', tod='night', tint=WARM, music='tension',
        cam=move((540, 1400, 1.08), (560, 1410, 1.14)), sfx=[(0.6, 'reverse')],
        props_front=[('rtable', 600, 1660, 1.15, {'plates': 3})],
        actors=[Actor('aunty', 'walk', at=(430, 1880), to=(150, 1880), move=(0.6, 1.8), scale=0.95,
                      arms=lambda tl, d: 'hips' if tl < 3 else 'fan', wave=1.0,
                      expr=lambda tl, d: 'worried' if tl < d - 1.5 else 'shock', look=(0.6, 0.0), turn=0.2),
                Actor('meher', 'stand', at=(660, 1900), scale=0.95, arms='relax', prop=meher_hands,
                      expr=lambda tl, d: 'happy' if tl < 0.8 else ('worried' if tl < d - 2.4 else 'kind'),
                      look=lambda tl, d: (-0.6, 0.2) if tl < d - 2.4 else (0.6, 0.1), turn=-0.1),
                Actor('tara_wed', 'walk', at=(1250, 1900), to=(870, 1900), move=(TARA_IN, TARA_IN + 1.6), scale=0.95,
                      arms='hips', expr=lambda tl, d: 'angry' if tl < TARA_IN + 2.2 else 'curious', look=(-0.6, 0.0), turn=-0.2)])

# ---- Kaalu's Lab
EP.shot('lab_skin', lines=['k2'], pre=1.0, post=1.2, board='skin', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_guards', lines=['k3'], pre=0.4, post=1.0, board='guards', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_food', lines=['k4'], pre=0.4, post=1.0, board='food', k=FILL, sfx=[(0.5, 'chalk'), (2.6, 'stamp')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_touch', lines=['k5'], pre=0.4, post=1.2, board='touch', k=FILL, sfx=[(0.5, 'chalk')],
        card='Vitiligo: autoimmune · Not contagious · Not caused by food',
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi sits with Meher and Tara
EP.shot('dadi', lines=['d1', 'd2'], pre=0.6, post=0.6, set='shaadi', tod='night', tint=WARM, music='calm', fade=True,
        cam=move((540, 1420, 1.1), (540, 1430, 1.2)),
        props_back=[('chair', 230, 1660, 1.0), ('chair', 540, 1660, 1.0), ('chair', 850, 1660, 1.0)],
        props_front=[('rtable', 540, 1720, 1.4, {'plates': 3})],
        actors=[Actor('tara_wed', 'sit', at=(230, 1800), scale=0.95, arms='relax', expr='curious', look=(0.6, -0.1), turn=0.2),
                Actor('dadi_wed', 'sit', at=(540, 1800), scale=0.95, arms='shell', expr='kind', look=(0.4, 0.0)),
                Actor('meher', 'sit', at=(850, 1800), scale=0.95, arms='relax', prop=meher_hands, expr='kind',
                      look=(-0.6, -0.1), turn=-0.2)])
EP.shot('village', lines=['k6', 'k7'], pre=0.6, post=0.8, set='village', tod='day', tint=(1, 1, 1), music='sad', fade=True,
        card='Old confusion with leprosy → stigma', cam=move((540, 1300, 1.0), (500, 1320, 1.12)),
        fx=sepia, props_front=[('charpai', 470, 1450, 0.85)],
        actors=[Actor('lonely', 'sit', at=(470, 1700), scale=0.85, arms='give', hold=None, expr='worried', look=(0, 0.5),
                      eye=0.8, talk=False),
                Actor('villager', 'stand', at=(820, 1880), scale=0.9, arms='chin', expr='worried', look=(-0.8, 0), turn=-0.3,
                      talk=False, lean=-0.06),
                Actor('villager2', 'stand', at=(980, 1900), scale=0.9, arms='fan', wave=1.0, expr='tense', look=(-0.8, 0),
                      turn=-0.3, talk=False),
                Actor('villager', 'stand', at=(120, 1900), scale=0.9, arms='point_r', expr='angry', look=(0.8, 0), turn=0.3,
                      talk=False)])

# ---- punchline: Meher and Tara dance on the stage; the aunty claps along; Pappu digs in with a fresh lassi
CLAP = lambda tl, d: 'pray' if int(tl * 4) % 2 else 'give'
EP.shot('dance', lines=['m2', 't2'], pre=2.2, post=1.0, set='shaadi', tod='night', tint=WARM, music='finale',
        cam=move((540, 1280, 0.92), (540, 1260, 0.98)),
        actors=[Actor('meher', 'stand', at=(430, 1300), scale=0.62, arms=lambda tl, d: 'cheer' if int(tl * 2) % 2 else 'up',
                      prop=meher_hands, expr='joy', jump=lambda tl, d: 0.15 * abs(math.sin(tl * 6.3)), turn=lambda tl, d: 0.3 * math.sin(tl * 3),
                      look=(0.5, 0)),
                Actor('tara_wed', 'stand', at=(650, 1300), scale=0.62, arms=lambda tl, d: 'up' if int(tl * 2) % 2 else 'cheer',
                      expr='joy', jump=lambda tl, d: 0.15 * abs(math.sin(tl * 6.3 + 1)), turn=lambda tl, d: -0.3 * math.sin(tl * 3),
                      look=(-0.5, 0)),
                Actor('aunty', 'stand', at=(200, 1930), scale=0.95, arms=CLAP, expr=lambda tl, d: 'worried' if tl < 1.0 else 'happy',
                      look=(0.6, -0.5), turn=0.2, front=True),
                Actor('pappu_wed', 'stand', at=(860, 1940), scale=1.0, arms='give', prop=pappu_happy, expr='joy',
                      look=(-0.3, -0.5), turn=-0.2, front=True)])

# ---- Meher pats Kaalu; Kaalu's Rule
EP.shot('end', lines=['k8', 'k9'], pre=0.8, post=3.0, set='shaadi', tod='night', tint=WARM, music='wise',
        cam=move((620, 1150, 1.0), (620, 1100, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('meher', 'stand', at=(640, 1950), scale=0.95, arms=((0.3, 0.1), (0.9, 0.5)), prop=meher_hands,
                      expr='joy', look=(0.6, 0.5), turn=0.2),
                Actor('kaalu', 'sit', at=(930, 1790), scale=0.95, glasses=1.0, smile=0.6, eye=0.35, look=(-0.4, -0.2))])
