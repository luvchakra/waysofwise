"""Episode 8: To Love Deeply Is to Be Brave (love). Tiger raises Chhotu the sparrow chick, then lets him fly. Remade
2026-12-22 like ep01/ep02: Whisker tells Tiger how he shook every time Tiger went out alone. Voices: ElevenLabs.
Everything special to this episode (sparrow, nest, neem tree, big paw) lives in this file, so the shared framework stays untouched.
"""
import random
from whisker.engine import *
from whisker.remake import *
import whisker.engine as _E

cry = tear                       # this episode has its own drawing called tear below
S = SPOTS
EP = Episode(
    id='ep08', title='To Love Deeply Is to Be Brave',
    nugget='Love that grips becomes a cage. Love that opens becomes a home.',
    nugget_sub='When you miss somebody, it is only because you love them.',
    source='Tao Te Ching, chapter 67', tod='morning', rain=False, seed=8, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[warmly] Have you ever loved somebody so much, that you never, ever wanted them to go? [softly] Tiger loved somebody very, very small.'),
    ('co2', 'tiger', "[panicked] Whisker, help me! He's going to fly away!"),
    ('co3', 'tiger', '[desperate] I could put him in the crate. [softly] Just until he stops wanting to.'),
    ('co4', 'narrator', '[whispers] Would you shut the lid? [softly] Let me tell you what Tiger did.'),
    ('n1', 'narrator', '[warmly] After a big storm, Tiger found a nest on the ground. And in the nest sat one tiny baby sparrow, shivering.'),
    ('n2', 'narrator', "[amused] Cheep! he said, as loud as he could, to a great big cat. [softly] And Tiger's heart went all soft."),
    ('t1', 'tiger', "[softly] Hello, little one. Did you lose your mummy? [warmly] I'll look after you. I'm going to call you Chhotu."),
    ('w1', 'whisker', "[warmly] You're being so gentle with him."),
    ('t2', 'tiger', "[whispers] He's so small, Whisker. I'm scared I'll drop him."),
    ('w2', 'whisker', '[chuckles] I felt just like that, when you came.'),
    ('n3', 'narrator', '[softly] Tiger fed him crumbs of roti. And every night he curled around him, to keep him warm.'),
    ('n4', 'narrator', "[worried] When hungry Kaalu came sniffing, little Tiger stood up as tall as he could. [confidently] And he didn't move."),
    ('t3', 'tiger', "[fiercely] You leave him alone! He's my family!"),
    ('n5', 'narrator', '[warmly] Chhotu grew feathers. He hopped. He fluttered. And one morning he flew right up to the top of the blue drum. In the neem tree, the other sparrows were singing.'),
    ('t4', 'tiger', '[worried] Why is he looking at them like that? [voice breaking] Whisker, he wants to go.'),
    ('w3', 'whisker', '[softly] Oh, Tiger. Come here.'),
    ('t5', 'tiger', "[crying] I gave him my crumbs. I kept him warm. [sad] Doesn't he love me?"),
    ('w4', 'whisker', "[gently] I think he loves you very much. [softly] Can I tell you something I've never told you?"),
    ('w5', 'whisker', '[softly] The first time you climbed on the roof all by yourself, I wanted to shout, come down! I wanted to keep you on this cardboard for ever.'),
    ('t6', 'tiger', '[surprised] You did? But you said, have fun!'),
    ('w6', 'whisker', '[chuckles] I said, have fun. [softly] And then I sat here, and I shook, until you came home.'),
    ('t7', 'tiger', '[softly] I always come home.'),
    ('w7', 'whisker', "[warmly] I know. [voice breaking] Every time, it's the best part of my day."),
    ('n6', 'narrator', '[softly] Tiger looked at his paw. It was squeezed up tight. [whispers] And very slowly, he opened it.'),
    ('t8', 'tiger', "[thoughtful] If I put him in the crate, he'd be safe. [sad] But he wouldn't be Chhotu any more."),
    ('n7', 'narrator', '[softly] So Tiger climbed up beside his little friend. And he did the bravest thing he had ever done.'),
    ('t9', 'tiger', "[voice breaking] Go on, Chhotu. It's all right. [softly] I'll be here."),
    ('n8', 'narrator', '[in awe] And Chhotu wobbled... and caught the wind... and he was gone, into the green leaves.'),
    ('t10', 'tiger', "[softly] Have you ever had to say goodbye to someone? [sad] It's really hard, isn't it?"),
    ('w8', 'whisker', "[gently] It is. I'm staying right here with you."),
    ('n9', 'narrator', '[softly] That evening, Tiger lay on the drum, feeling very empty. [whispers] And then, something small and brown landed right next to his nose.'),
    ('t11', 'tiger', '[gasps] Chhotu! [joyfully] You came home!'),
    ('n10', 'narrator', '[warmly] And he came back the next evening. And the one after that.'),
    ('t12', 'tiger', "[happy] Whisker! It's the best part of my day, too!"),
    ('w9', 'whisker', "[warmly] When you miss somebody, little one, it's only because you love them. [softly] Shall we miss them together?"),
])

# ---- the blue drum is drawn by this episode (so cats can sit ON it), not by the shared foreground
_E.foreground = lambda ctx, t: None
DRUM = ('drum', 120, 1720, 1.05)
LID_Y = 1500


# ---------------------------------------------------------------- episode art
def bird(ctx, x, y, s=1.0, t=0.0, grown=0.0, beak=0.0, flap=None, face=1, hop=0.0, tilt=0.0, shiver=0.0, look_up=0.0):
    """Sparrow. grown 0 = fluffy chick, 1 = fledged. flap = wing phase (radians) when flying, else folded."""
    ctx.save()
    ctx.translate(x + math.sin(t * 43) * shiver * 1.6 * s, y - abs(math.sin(t * 7)) * hop * 9 * s)
    ctx.scale(s * face, s)
    ctx.rotate(tilt)
    g = grown
    body = mix('#b9987a', '#a57548', g)
    dark = mix('#9a7a5c', '#6f4424', g)
    cream = '#f1e4cb'
    line = (0.2, 0.13, 0.09)
    flying = flap is not None
    # tail
    tl_ = 10 + 22 * g
    poly(ctx, [(-14, -22), (-16 - tl_, -30 - 4 * g), (-18 - tl_, -18), (-14, -12)])
    fill_stroke(ctx, dark, 2.2, line)
    # legs
    if not flying:
        setc(ctx, '#c58a5e')
        ctx.set_line_width(2.4)
        for lx in (-5, 5):
            ctx.move_to(lx, -6)
            ctx.line_to(lx + 1, 0)
            ctx.line_to(lx + 5, 0)
        ctx.stroke()
    # far wing when flying
    if flying:
        a = math.sin(flap)
        ctx.save()
        ctx.translate(-2, -28)
        ctx.rotate(-0.5 - a * 1.0)
        ellipse(ctx, -4, -17, 9, 20)
        fill_stroke(ctx, mix(dark, '#000000', 0.15), 2.2, line)
        ctx.restore()
    # body
    ellipse(ctx, 0, -21, 21 - 2 * g, 18 - 1.5 * g)
    fill_stroke(ctx, body, 2.6, line)
    setc(ctx, cream)
    ellipse(ctx, 5, -15, 13, 10)
    ctx.fill()
    # head
    hx, hy = 13 - 1 * g, -39 - 2 * look_up
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(-0.45 * look_up)
    ellipse(ctx, 0, 0, 13.5 - 1.5 * g, 12.5 - 1.5 * g)
    fill_stroke(ctx, body, 2.6, line)
    if g > 0.05:   # chestnut cap, pale cheek, little black bib
        ctx.save()
        ellipse(ctx, 0, 0, 12 - 1.5 * g, 11 - 1.5 * g)
        ctx.clip()
        setc(ctx, '#74421f', g)
        ctx.rectangle(-16, -16, 32, 11)
        ctx.fill()
        setc(ctx, cream, g)
        ellipse(ctx, 0, 5, 9, 5)
        ctx.fill()
        setc(ctx, '#2a1a12', g * 0.9)
        ellipse(ctx, 8, 9, 5, 4)
        ctx.fill()
        ctx.restore()
    else:
        setc(ctx, cream, 0.8)
        ellipse(ctx, 2, 5, 8, 4.5)
        ctx.fill()
    if g < 0.6:    # baby fluff
        setc(ctx, body)
        ctx.set_line_width(2.2)
        for k in (-1, 0, 1):
            ctx.move_to(-2 + k * 4, -11)
            ctx.line_to(-3 + k * 6, -18 + abs(k) * 2)
        ctx.stroke()
    # eye
    setc(ctx, '#17100c')
    ellipse(ctx, 5, -2, 2.9, 3.1)
    ctx.fill()
    setc(ctx, '#ffffff')
    ellipse(ctx, 5.9, -3, 1.0, 1.0)
    ctx.fill()
    # beak (yellow gape on the chick)
    bk = mix('#f4b83a', '#4a3a30', g * 0.8)
    op = beak * (7 - 2 * g)
    poly(ctx, [(10.5, -3), (20 + 1 * g, -1 - op * 0.6), (11, 1)])
    fill_stroke(ctx, bk, 1.6, line)
    poly(ctx, [(10.5, 0.5), (18.5, 1 + op), (10.5, 4)])
    fill_stroke(ctx, mix(bk, '#ffd76a', 0.4 * (1 - g)), 1.6, line)
    ctx.restore()
    # near wing
    ctx.save()
    if flying:
        a = math.sin(flap)
        ctx.translate(-1, -27)
        ctx.rotate(-0.3 - a * 1.15)
        ellipse(ctx, -5, -19, 10, 23)
        fill_stroke(ctx, dark, 2.4, line)
        setc(ctx, mix(dark, '#000000', 0.3))
        ctx.set_line_width(1.6)
        for k in (-4, 1):
            ctx.move_to(-5 + k, -36)
            ctx.line_to(-5 + k * 1.2, -8)
        ctx.stroke()
    else:
        ctx.translate(-5, -23)
        ctx.rotate(0.35)
        ellipse(ctx, 0, 0, 8 + 6 * g, 6 + 3 * g)
        fill_stroke(ctx, dark, 2.2, line)
        if g > 0.3:
            setc(ctx, cream, g * 0.8)
            ctx.set_line_width(1.6)
            ctx.move_to(-8, -2)
            ctx.line_to(6, -4)
            ctx.stroke()
    ctx.restore()
    ctx.restore()


def nest(ctx, x, y, s=1.0, t=0.0):
    rnd = random.Random(7)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(-0.08)
    ellipse(ctx, 0, -12, 52, 22)
    fill_stroke(ctx, '#7a5a38', 3)
    setc(ctx, '#4f3a22')
    ellipse(ctx, 0, -18, 36, 11)
    ctx.fill()
    ctx.set_line_width(2.6)
    for _ in range(46):
        a = rnd.uniform(0, math.pi * 2)
        r = rnd.uniform(0.75, 1.15)
        x0, y0 = math.cos(a) * 50 * r, -12 + math.sin(a) * 20 * r
        b = a + math.pi / 2 + rnd.uniform(-0.5, 0.5)
        ln = rnd.uniform(14, 34)
        setc(ctx, rnd.choice(['#9a7648', '#b8935e', '#6a4c2c', '#c9a873']))
        ctx.move_to(x0 - math.cos(b) * ln / 2, y0 - math.sin(b) * ln / 2 * 0.5)
        ctx.line_to(x0 + math.cos(b) * ln / 2, y0 + math.sin(b) * ln / 2 * 0.5)
        ctx.stroke()
    for _ in range(9):     # twigs and wet leaves knocked loose by the storm
        xx, yy = rnd.uniform(-120, 130), rnd.uniform(-4, 22)
        b = rnd.uniform(-0.5, 0.5)
        setc(ctx, rnd.choice(['#8a6a44', '#6a4c2c']))
        ctx.move_to(xx, yy)
        ctx.line_to(xx + math.cos(b) * 30, yy + math.sin(b) * 12)
        ctx.stroke()
    ctx.restore()
    for k in range(4):
        leaflet(ctx, x + (-100 + k * 62) * s, y + (14 if k % 2 else -2) * s, 0.4 + k * 1.3, 26 * s, '#6aa24a')


def leaflet(ctx, x, y, ang, ln, col):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.move_to(0, 0)
    ctx.curve_to(ln * 0.3, -ln * 0.24, ln * 0.75, -ln * 0.16, ln, 0)
    ctx.curve_to(ln * 0.7, ln * 0.14, ln * 0.3, ln * 0.2, 0, 0)
    setc(ctx, col)
    ctx.fill_preserve()
    setc(ctx, (0.13, 0.25, 0.1, 0.55))
    ctx.set_line_width(1.2)
    ctx.stroke()
    ctx.restore()


GREENS = ['#5c9641', '#77b350', '#4a7f36', '#8cc063', '#659f47']


def spray(ctx, x, y, ang, ln, rnd, sway):
    """One neem leaf: a thin stem with pairs of slender leaflets."""
    ang += sway
    dx, dy = math.cos(ang), math.sin(ang)
    setc(ctx, '#6f7a3a')
    ctx.set_line_width(2.2)
    ctx.move_to(x, y)
    ctx.line_to(x + dx * ln, y + dy * ln)
    ctx.stroke()
    n = int(ln / 13)
    for k in range(1, n + 1):
        px, py = x + dx * ln * k / n, y + dy * ln * k / n
        size = (26 + 10 * math.sin(math.pi * k / (n + 1))) * rnd.uniform(0.85, 1.1)
        for sd in (-1, 1):
            leaflet(ctx, px, py, ang + sd * rnd.uniform(0.75, 1.05), size, rnd.choice(GREENS))
    leaflet(ctx, x + dx * ln, y + dy * ln, ang, 30, GREENS[1])


def _bez(p, u):
    a, b, c, d = p
    v = 1 - u
    return (v ** 3 * a[0] + 3 * v * v * u * b[0] + 3 * v * u * u * c[0] + u ** 3 * d[0],
            v ** 3 * a[1] + 3 * v * v * u * b[1] + 3 * v * u * u * c[1] + u ** 3 * d[1])


BRANCHES = [  # (bezier, width0, width1) in tree-local units; tree origin is where it leaves the wall top
    (((-80, 60), (90, -40), (250, -30), (470, 80)), 30, 7),
    (((120, -18), (200, -120), (300, -150), (400, -120)), 16, 5),
    (((230, -12), (300, 60), (340, 130), (330, 210)), 13, 4),
    (((-20, 30), (30, -90), (90, -170), (180, -210)), 18, 5),
]


def neem(ctx, x, y, s=1.0, t=0.0, layer='all'):
    """Neem branches reaching over the alley from behind the left wall. layer: 'all' | 'back' | 'front'."""
    rnd = random.Random(11)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    items = []
    for bi, (bz, w0, w1) in enumerate(BRANCHES):
        if layer != 'front':
            for k in range(24):
                u0, u1 = k / 24, (k + 1.15) / 24
                p0, p1 = _bez(bz, u0), _bez(bz, min(u1, 1))
                ctx.move_to(*p0)
                ctx.line_to(*p1)
                ctx.set_line_width(lerp(w0, w1, u0))
                ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                setc(ctx, mix('#6b4a30', '#8a6644', u0))
                ctx.stroke()
        for k in range(9 if bi == 0 else 6):
            u = rnd.uniform(0.25, 1.0)
            px, py = _bez(bz, u)
            ang = rnd.uniform(0.9, 2.2) if rnd.random() < 0.75 else rnd.uniform(-0.6, 0.5)
            items.append((px, py, ang, rnd.uniform(70, 125), rnd.random()))
    for i, (px, py, ang, ln, r) in enumerate(items):
        front = i % 3 == 0
        r2 = random.Random(i)
        if layer == 'all' or (layer == 'front') == front:
            spray(ctx, px, py, ang, ln, r2, math.sin(t * 1.3 + i * 1.7) * 0.06)
    ctx.restore()


def crumbs(ctx, x, y, s=1.0, t=0.0, eaten=0.0):
    rnd = random.Random(5)
    for k in range(7):
        if k / 7 < eaten:
            continue
        setc(ctx, rnd.choice(['#e6c58e', '#d9b070', '#f0d6a6']))
        ellipse(ctx, x + rnd.uniform(-22, 22) * s, y + rnd.uniform(-5, 5) * s, rnd.uniform(3, 5.5) * s, rnd.uniform(2, 3.5) * s)
        ctx.fill()


def bottlecap(ctx, x, y, s=1.0, t=0.0):
    ellipse(ctx, x, y, 15 * s, 6 * s)
    fill_stroke(ctx, '#c9453a', 2)
    ellipse(ctx, x, y - 1.5 * s, 11.5 * s, 3.8 * s)
    setc(ctx, '#bfe6f5')
    ctx.fill()
    setc(ctx, '#ffffff', 0.8)
    ellipse(ctx, x - 3 * s, y - 2.2 * s, 4 * s, 1.1 * s)
    ctx.fill()


def bigpaw(ctx, x, y, s=1.0, t=0.0, open=0.0, shake=0.0):
    """Tiger's paw seen close, pads toward us. open 0 = tight fist, 1 = flat and soft."""
    o = open
    ctx.save()
    ctx.translate(x + math.sin(t * 41) * shake * 3, y + math.cos(t * 37) * shake * 2)
    ctx.scale(s, s)
    ctx.rotate(-0.1)
    line = (0.25, 0.13, 0.06)
    # forearm
    ctx.move_to(-58, 30)
    ctx.curve_to(-64, 200, -76, 380, -84, 560)
    ctx.line_to(84, 560)
    ctx.curve_to(74, 380, 64, 200, 58, 30)
    ctx.close_path()
    arm = ctx.copy_path()
    setc(ctx, '#ee9440')
    ctx.fill()
    ctx.save()
    ctx.append_path(arm)
    ctx.clip()
    setc(ctx, '#c8692a')
    ctx.set_line_width(15)
    for k in range(4):
        yy = 150 + k * 95
        ctx.move_to(-95, yy)
        ctx.curve_to(-50, yy + 20, -25, yy + 22, -8, yy + 8)
        ctx.stroke()
    ctx.restore()
    ctx.append_path(arm)
    setc(ctx, line)
    ctx.set_line_width(5)
    ctx.stroke()
    # toes (behind the palm when clenched, fanned out when open)
    for k, a in enumerate((-1.5, -0.5, 0.5, 1.5)):
        ang = a * lerp(0.2, 0.42, o) - math.pi / 2
        r = lerp(66, 92, o)
        tx, ty = math.cos(ang) * r, math.sin(ang) * r * lerp(0.75, 1, o)
        ellipse(ctx, tx, ty, lerp(21, 27, o), lerp(19, 31, o))
        fill_stroke(ctx, '#fbe8c4', 4.5, line)
        if o > 0.05:
            setc(ctx, '#f2a0a6', o)
            ellipse(ctx, tx, ty - 2, 15 * o + 2, 17 * o + 2)
            ctx.fill()
    # palm
    ellipse(ctx, 0, 6, lerp(74, 80, o), lerp(60, 66, o))
    fill_stroke(ctx, '#fbe8c4', 5, line)
    if o < 0.95:   # knuckle creases of the fist
        setc(ctx, line, (1 - o) * 0.75)
        ctx.set_line_width(4)
        for k in (-1, 0, 1):
            ctx.move_to(k * 30, -44)
            ctx.curve_to(k * 31, -28, k * 30, -12, k * 26, -2)
        ctx.stroke()
        ctx.move_to(-56, 8)
        ctx.curve_to(-20, 24, 20, 24, 56, 8)
        ctx.stroke()
    if o > 0.05:   # big pad
        setc(ctx, '#f2a0a6', o)
        ctx.move_to(-40, 26)
        ctx.curve_to(-46, -12, -16, -22, 0, -10)
        ctx.curve_to(16, -22, 46, -12, 40, 26)
        ctx.curve_to(24, 46, -24, 46, -40, 26)
        ctx.fill()
    ctx.restore()


def neemleaf(ctx, x, y, s=1.0, t=0.0, rot=0.0):
    leaflet(ctx, x, y, rot, 46 * s, '#7ab555')


def tear(ctx, x, y, s=1.0, t=0.0, a=1.0):
    setc(ctx, '#cfeeff', 0.85 * a)
    ctx.move_to(x, y - 9 * s)
    ctx.curve_to(x + 7 * s, y, x + 5 * s, y + 7 * s, x, y + 7 * s)
    ctx.curve_to(x - 5 * s, y + 7 * s, x - 7 * s, y, x, y - 9 * s)
    ctx.fill()


PROPS.update(bird=bird, nest=nest, neem=neem, crumbs=crumbs, bottlecap=bottlecap, bigpaw=bigpaw, neemleaf=neemleaf,
             tear=tear)

# ---------------------------------------------------------------- staging
NOPUD = dict(puddle_on=False)
TREE = (0, 1010)
NEEM = ('neem', TREE[0], TREE[1], 1.0)
NEEM_B = ('neem', TREE[0], TREE[1], 1.0, dict(layer='back'))
NEEM_F = ('neem', TREE[0], TREE[1], 1.0, dict(layer='front'))
NEST = (400, 1470)
NESTP = ('nest', NEST[0], NEST[1], 0.8)
W_AT = (330, 1790)
T_AT = (660, 1785)
HOME = (510, 1815)          # where Chhotu lives, between the two cats
RIM = (212, LID_Y - 2)      # edge of the blue drum
T_DRUM = (92, LID_Y + 6)
LEAVES = (318, 1068)        # where he vanishes into the neem
W_CARD = lambda **k: Actor('whisker', 'sit', at=W_AT, **k)
W_CURL = lambda **k: Actor('whisker', 'curl', at=S['CARD'], **k)


def chick(x, y, s=0.62, **k):
    return ('bird', x, y, s, k)


def cheeps(*ts):
    """Beak opens around each time (seconds into the shot)."""
    return lambda tl, d: max([max(0.0, 1 - abs(tl - (t + 0.12)) / 0.2) for t in ts] + [0.0])


def fly(p0, p1, t0, t1, arc=90, wob=14):
    """Animated x and y for a flight from p0 to p1 with an arc and a wobble."""
    def k(tl):
        return smooth((tl - t0) / max(t1 - t0, 1e-6))
    fx = lambda tl, d: lerp(p0[0], p1[0], k(tl)) + math.sin(tl * 9) * wob * math.sin(math.pi * k(tl))
    fy = lambda tl, d: lerp(p0[1], p1[1], k(tl)) - math.sin(math.pi * k(tl)) * arc + math.sin(tl * 13) * wob * 0.6 * math.sin(math.pi * k(tl))
    return fx, fy


def flapping(t0, t1):
    return lambda tl, d: (tl * 30) if t0 <= tl <= t1 else None


SP1 = ('bird', 250, 962, 0.5, dict(grown=1, hop=0.4, face=-1))
SP2 = ('bird', 368, 1030, 0.5, dict(grown=1, hop=0.25))
SP3 = ('bird', 150, 968, 0.46, dict(grown=1, face=1))

T_S = lambda **k: Actor('tiger', 'sit', at=T_AT, **k)
two = lambda z0=1.8, z1=2.0: move((500, 1630, z0), (500, 1625, z1))
cw = lambda k0=1.9, k1=2.3: close('whisker', W_AT, k0, k1)
ct = lambda k0=1.9, k1=2.3: close('tiger', T_AT, k0, k1)
D1 = dict(props_front=[DRUM])
# for scenes up on the drum it stands further in, so faces fit the safe zones
DRUM2, RIM2, TD2, TLIE2, NOSE2 = ('drum', 275, 1720, 1.05), (372, LID_Y - 2), (240, LID_Y + 6), (320, LID_Y + 4), (186, LID_Y)
T_D = lambda **k: Actor('tiger', 'sit', at=TD2, scale=0.78, **k)
UP = dict(props_front=[NEEM_F], rays=0.4, **NOPUD)
big = lambda x, y, s=0.72, **k: chick(x, y, s, grown=1, **k)

# ---- cold open
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.2, music='calm', **NOPUD, rays=0.3, cam=move((600, 1690, 2.0), (600, 1695, 2.4)), props_front=[big(HOME[0] + 10, HOME[1], face=1, hop=0.3, look_up=0.4), DRUM],
        actors=[T_S(look=(-0.8, 0.6), eye=0.9, smile=1.1, tilt=-0.1)])
EP.shot('cold2', lines=['co2', 'co3'], pre=0.1, gap=0.4, post=0.4, **NOPUD, cam=ct(), props_back=[('crate', 850, 1800, 1.5)], **D1,
        actors=[W_CARD(look=TO_R), T_S(look=ease_look((-0.8, -0.2), (0.8, 0.3), 3.2, 4), eye=1.1, brows=-1, smile=-1.3, head_dx=shaky(1.5))])
EP.shot('cliffhanger', lines=['co4'], pre=0.3, post=0.9, **UP, sfx=[(0.4, 'chirp')], cam=move((370, 1420, 2.2), (340, 1380, 2.6)), props_back=[NEEM_B, DRUM2, big(300, LID_Y, face=1, look_up=0.9, tilt=-0.15, hop=0.2)])
intro_slot(EP, **NOPUD)
EP.shot('title', dur=4.2, cam=move((520, 760, 1.05), (500, 1100, 1.2)), music='intro', **NOPUD, rays=0.3, wet=1.0, props_back=[NEEM, NESTP, chick(NEST[0] + 4, NEST[1] - 12, 0.5, shiver=1)], props_front=[DRUM], actors=[W_CURL()])

# ---- Chhotu
NESTB = lambda **k: [NESTP, chick(NEST[0] + 4, NEST[1] - 12, 0.5, **k)]
EP.shot('found', lines=['n1'], pre=0.4, post=0.3, music='morning', fade=True, **NOPUD, wet=1.0, cam=move((470, 1340, 1.7), (460, 1400, 2.4)), props_back=[NEEM, *NESTB(shiver=1, look_up=0.4)], **D1,
        actors=[Actor('tiger', 'walk', at=(900, 1560), to=(570, 1500), move=(0.6, 4.2), then='sit', look=(-0.7, 0.6), brows=-0.4, face=-1)])
EP.shot('cheep', lines=['n2'], pre=0.3, post=0.3, music='playful', **NOPUD, wet=1.0, sfx=[(0.3, 'chirp')], cam=cuts((0, (NEST[0] + 10, NEST[1] - 45, 4.6), (NEST[0] + 10, NEST[1] - 45, 5.0)), (4.0, (530, 1400, 2.5), (530, 1405, 2.7)), by_hand=True), props_back=NESTB(shiver=0.6, look_up=1, beak=cheeps(0.4, 0.6, 1.3)), **D1,
        actors=[during(Actor('tiger', 'sit', at=(570, 1500), look=(-0.8, 0.6), eye=1.1, brows=-0.7, smile=ease(0, 1.1, 4.2, 6), tilt=ease(-0.05, 0.14, 4.5, 6.5)), 4.0)])
EP.shot('call_you', lines=['t1'], pre=0.2, post=0.4, **NOPUD, wet=1.0, cam=move((510, 1400, 2.7), (505, 1405, 3.0)), props_back=NESTB(shiver=0.3, look_up=1), **D1,
        actors=[Actor('tiger', 'sit', at=(570, 1500), look=(-0.8, 0.6), eye=0.9, brows=-0.5, smile=1, head_dx=ease(0, -10, 1, 3), head_dy=ease(0, 8, 1, 3))])
CH = lambda **k: chick(HOME[0], HOME[1], 0.72, **{**dict(face=1, shiver=0.2), **k})
EP.shot('gentle', lines=['w1', 't2', 'w2'], pre=0.4, gap=0.4, post=0.5, music='calm', fade=True, **NOPUD, cam=two(1.8, 2.0), props_front=[CH(look_up=0.5), DRUM],
        actors=[W_CARD(look=ease_look((0.7, 0.4), (0.8, 0), 5, 6), eye=0.8, smile=1), T_S(look=ease_look((-0.8, 0.6), (-0.8, 0), 2.8, 3.6), eye=0.9, brows=-0.6, smile=0.4)])
EP.shot('warm', lines=['n3'], pre=0.5, post=0.5, tod='night', fade=True, **NOPUD, cam=move((600, 1690, 2.1), (595, 1700, 2.5)), props_front=[chick(640, 1822, 0.62, face=-1), DRUM],
        actors=[Actor('tiger', 'curl', at=(620, 1800), eye=ease(0.7, 0.0, 3.5, 6), smile=1, head_lift=0.05)])
K_IN, K_NEAR, GUARD = (1260, 1800), (850, 1795), (560, 1800)
EP.shot('kaalu', lines=['n4'], pre=0.4, post=0.3, music='tension', fade=True, **NOPUD, sfx=[(0.6, 'tiptoe')], cam=move((610, 1620, 1.5), (620, 1640, 1.65)), props_front=[chick(420, 1815, 0.72, shiver=1, face=1), DRUM],
        actors=[Actor('tiger', 'sit', at=GUARD, look=(0.9, 0), brows=ease(-0.5, 1.2, 3.5, 5), smile=-1, scale=ease(0.8, 0.95, 3.5, 5), fur_spiky=ease(0, 0.8, 3.5, 5)),
                Actor('kaalu', 'walk', at=K_IN, to=K_NEAR, move=(0.4, 3.4), then='sit', face=-1, look=(-0.8, 0.3), brows=0.6)])
EP.shot('my_family', lines=['t3'], pre=0.1, post=0.5, **NOPUD, cam=close('tiger', GUARD, 1.8, 2.1, 0.95), props_front=[chick(400, 1815, 0.72, shiver=0.6, face=1), DRUM], actors=[Actor('tiger', 'sit', at=GUARD, scale=0.95, look=(0.8, -0.1), fur_spiky=0.9, **CROSS)])
FX, FY = fly((470, 1800), (300, LID_Y), 5.2, 7.2, arc=150, wob=10)
EP.shot('grows', lines=['n5'], pre=0.5, post=0.6, card='The days passed', fade=True, music='playful', **NOPUD, sfx=[(9.4, 'chirp'), (10.4, 'chirp')],
        cam=cuts((0, (600, 1680, 2.0), (570, 1670, 2.0)), (5.0, (400, 1520, 1.7), (370, 1440, 1.8)), (9.0, (290, 1200, 2.0), (290, 1190, 2.1)), by_hand=True),
        props_back=[NEEM_B, DRUM2, SP1, SP2, SP3, chick(FX, FY, 0.72, grown=ease(0, 1, 0.6, 2.8), flap=lambda tl, d: tl * 30 if 3.4 < tl < 4.4 or 5.2 < tl < 7.2 else None, hop=lambda tl, d: 1 if tl < 3.4 else 0, look_up=ease(0, 1, 7.6, 8.6), face=lambda tl, d: 1 if tl < 5.2 or tl > 7.4 else -1)],
        props_front=[NEEM_F], actors=[during(T_S(look=(-0.8, 0.5), smile=1), 0, 5)])

# ---- the best part of my day
EP.shot('wants_to_go', lines=['t4'], pre=0.3, post=0.3, music='sad', **NOPUD, cam=ct(1.9, 2.4), **D1, actors=[W_CARD(look=TO_R), T_S(look=ease_look((-0.6, -0.9), (-0.8, 0), 3, 3.8), eye=1, **SAD)])
EP.shot('come_here', lines=['w3'], pre=0.1, post=0.3, **NOPUD, cam=two(), **D1, actors=[W_CARD(look=TO_R, eye=0.85, brows=-0.8, smile=0.2, head_dx=ease(0, 12, 0.5, 2)), T_S(look=TO_L, **SAD)])
EP.shot('crumbs', lines=['t5'], pre=0.2, post=0.4, **NOPUD, cam=ct(1.9, 2.4), props_front=[DRUM, cry('tiger', T_AT), cry('tiger', T_AT, side=-1, a=ease(0, 1, 3, 4))], actors=[W_CARD(look=TO_R), T_S(look=ease_look((0, 0.7), (-0.7, 0), 3.4, 4.2), eye=0.9, **SAD)])
EP.shot('loves_you', lines=['w4'], pre=0.2, post=0.3, **NOPUD, cam=cw(), **D1, actors=[W_CARD(look=TO_R, eye=0.8, brows=-0.6, smile=0.7, tilt=0.08), T_S(look=TO_L)])
EP.shot('the_roof', lines=['w5'], pre=0.3, post=0.2, music='wise', **NOPUD, cam=cw(1.9, 2.4), **D1, actors=[W_CARD(look=ease_look((0.6, 0), (-0.2, -0.8), 1.4, 2.4), eye=0.85, brows=-0.9, smile=0), T_S(look=TO_L)])
EP.shot('have_fun', lines=['t6', 'w6'], pre=0.1, gap=0.3, post=0.4, **NOPUD, cam=two(1.85, 2.05), **D1, actors=[W_CARD(look=ease_look((0.8, 0), (0.2, 0.7), 5.0, 6.0), eye=0.8, brows=-0.5, smile=0.7), T_S(look=TO_L, eye=1.05, brows=-0.7, smile=0.2)])
EP.shot('always_home', lines=['t7', 'w7'], pre=0.3, gap=0.4, post=0.8, music='home', **NOPUD, cam=cuts((0, (650, 1620, 2.3), (650, 1618, 2.4)), (2.3, (345, 1600, 2.1), (345, 1600, 2.4)), by_hand=True), props_front=[DRUM, cry('whisker', W_AT, a=ease(0, 1, 5, 6))],
        actors=[during(W_CARD(look=TO_R, eye=0.8, brows=-0.7, smile=1.1), 2.3), during(T_S(look=TO_L, eye=0.95, brows=-0.5, smile=0.7), 0, 2.3)])
PAW = (560, 1790)
def shade(ctx, x, y, s=1.0, t=0.0):
    ctx.rectangle(-200, 800, 1500, 1500)
    setc(ctx, (0.1, 0.05, 0.08, 0.5))
    ctx.fill()


PROPS['shade'] = shade
SHADE = ('shade', 0, 0, 1)

PAWCAM = move((560, 1690, 2.2), (560, 1680, 2.4))
EP.shot('opens', lines=['n6'], pre=0.4, post=0.9, music='calm', **NOPUD, cam=PAWCAM, props_front=[SHADE, ('bigpaw', PAW[0], PAW[1], 1.0, dict(open=ease(0, 1, 5.0, 7.6), shake=lambda tl, d: 1 - smooth((tl - 3.5) / 1.5)))])
EP.shot('not_chhotu', lines=['t8'], pre=0.3, post=0.6, **NOPUD, cam=ct(1.9, 2.3), props_back=[('crate', 850, 1800, 1.5)], **D1, actors=[W_CARD(look=TO_R), T_S(look=ease_look((0.8, 0.3), (-0.4, -0.6), 3.2, 4.2), eye=0.9, brows=-0.8, smile=-0.5)])

# ---- the bravest thing
EP.shot('on_drum', lines=['n7'], pre=0.4, post=0.4, fade=True, **UP, cam=move((360, 1420, 1.9), (330, 1410, 2.3)), props_back=[NEEM_B, DRUM2, big(*RIM2, face=-1, look_up=ease(0.9, 0.2, 2, 3.5))],
        actors=[T_D(look=(0.8, 0.3), brows=-0.7, smile=-0.2)])
EP.shot('go_on', lines=['t9'], pre=0.4, post=0.9, music='reveal', **UP, cam=move((310, 1410, 2.4), (300, 1405, 2.8)), props_back=[NEEM_B, DRUM2, big(*RIM2, face=-1, look_up=0.3, hop=0.2)],
        actors=[T_D(look=(0.8, 0.3), brows=-0.9, smile=0.4, eye=0.9, tilt=0.1, head_dx=6)])
GX, GY = fly(RIM2, LEAVES, 1.6, 6.4, arc=70, wob=26)
EP.shot('flies', lines=['n8'], pre=0.5, post=1.2, **UP, sfx=[(0.3, 'chirp')], cam=move((310, 1380, 2.2), (330, 1290, 1.8), 1.5, 6),
        props_back=[NEEM_B, DRUM2, SP1, SP2, chick(GX, GY, ease(0.72, 0.55, 1.6, 5.6), grown=1, face=lambda tl, d: -1 if tl < 1.3 else 1, flap=flapping(1.5, 6.5), show=lambda tl, d: 1 if tl < 6.5 else 0, tilt=lambda tl, d: -0.35 if 1.5 < tl else 0)],
        actors=[T_D(look=ease_look((0.8, 0.3), (0.5, -0.9), 1.6, 4), brows=-0.8, smile=0.3, eye=1)])
EP.shot('tiger_asks', lines=['t10'], pre=0.4, post=1.8, music='sad', **{**UP, 'props_front': [NEEM_F, cry('tiger', TD2, 0.78)]}, cam=close('tiger', TD2, 1.8, 2.3, 0.78), props_back=[NEEM_B, DRUM2], actors=[T_D(look=ease_look((0, 0.6), EYES, 0.4, 1.2), eye=0.95, brows=-0.9, smile=-0.4, tilt=ease(0, 0.1, 2, 3.4))])
EP.shot('right_here', lines=['w8'], pre=1.5, post=0.8, **UP, cam=move((420, 1500, 1.55), (420, 1510, 1.7)), props_back=[NEEM_B, DRUM2],
        actors=[T_D(look=(0.7, 0.3), eye=0.8, brows=-0.8, smile=ease(-0.8, 0.2, 2, 4)),
                Actor('whisker', 'walk', at=(1150, 1800), to=(560, 1790), move=(0, 1.5), face=-1, then='sit', look=(-0.7, -0.6), eye=0.8, brows=-0.6, smile=0.6)])

# ---- he comes back
LX, LY = fly(LEAVES, NOSE2, 7.0, 9.2, arc=-40, wob=10)
SUNSET = dict(tod='sunset', props_front=[NEEM_F], **NOPUD)
T_L = lambda **k: Actor('tiger', 'curl', at=TLIE2, scale=0.74, **k)
EP.shot('evening', lines=['n9'], pre=0.8, post=0.5, card='That evening', fade=True, **SUNSET, cam=move((330, 1400, 1.9), (300, 1430, 2.6), 4.5, 9), props_back=[NEEM_B, DRUM2, big(LX, LY, 0.66, face=1, flap=flapping(7.0, 9.2), show=lambda tl, d: 1 if tl > 7.0 else 0)],
        actors=[T_L(eye=ease(0.3, 1.1, 9.0, 9.5), look=(-0.8, 0.2), head_lift=ease(0, 0.45, 9.1, 9.8), brows=-0.8, smile=ease(-0.8, 0.8, 9.3, 9.9))])
EP.shot('came_home', lines=['t11'], pre=0.1, post=0.7, music='triumph', **SUNSET, sfx=[(0.2, 'chirp')], cam=move((290, 1430, 2.6), (280, 1430, 2.9)), props_back=[NEEM_B, DRUM2, big(*NOSE2, 0.66, face=1, hop=0.6)], actors=[T_L(eye=1.1, look=(-0.8, 0.1), head_lift=0.5, smile=1.4)])
EP.shot('again', lines=['n10'], pre=0.6, post=0.4, fade=True, **SUNSET, cam=move((330, 1420, 2.2), (380, 1500, 1.7)), props_back=[NEEM_B, DRUM2, big(*NOSE2, 0.66, face=1, hop=0.5)], actors=[Actor('whisker', 'sit', at=(560, 1790), look=(-0.7, -0.6), eye=0.7, smile=1), T_L(eye=0.7, look=(-0.8, 0.2), head_lift=0.4, smile=1.2)])
W_BY = (560, 1790)
EP.shot('mine_too', lines=['t12'], pre=0.3, post=4.2, **SUNSET, music='home', sfx=[(3.4, 'chirp')], cam=move((420, 1530, 1.7), (420, 1500, 1.5), 1.5, 6), props_back=[NEEM_B, DRUM2, big(*NOSE2, 0.66, face=1, hop=0.3)],
        actors=[T_L(eye=0.95, look=(0.8, 0.5), head_lift=0.6, smile=1.4), Actor('whisker', 'sit', at=W_BY, look=(-0.7, -0.6), eye=0.8, smile=1.3)])
story_end(EP, 't12')
EP.shot('end', lines=['w9'], pre=0.8, post=3.5, **SUNSET, music='wise', cam=move((470, 1330, 1.35), (470, 1325, 1.42)), props_back=[NEEM_B, DRUM2, big(*NOSE2, 0.66, face=1)],
        actors=[T_L(eye=0.0, head_lift=0.1, smile=1), Actor('whisker', 'sit', at=W_BY, look=EYES, eye=0.8, smile=0.9)])

# the 2:59 download copy: no Kaalu scene; the talk about letting go and coming home stays
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('gentle', 'kaalu', 'my_family', 'tiger_asks', 'right_here'),
               hold={'mine_too': 2.5, 'end': 2.0})
