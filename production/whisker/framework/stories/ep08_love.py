"""Episode 8: To Love Deeply Is to Be Brave (love). Tiger raises Chhotu the sparrow chick, then lets him fly.

Everything special to this episode (sparrow, nest, neem tree, big paw, bird sounds) lives in this file,
so the shared framework stays untouched.
"""
import random
from whisker.engine import *
import whisker.engine as _E
from whisker import voices as _V, score as _S

S = SPOTS
EP = Episode(
    id='ep08', title='To Love Deeply Is to Be Brave',
    nugget='Love that grips becomes a cage. Love that opens becomes a home.',
    nugget_sub='To love deeply takes courage: enough to protect what you love, and enough to let it fly.',
    source='Tao Te Ching, chapter 67', tod='morning', rain=False, seed=8)

# ---- say "Chhotu" properly while captions keep the real spelling
if not getattr(_V, '_ep08', False):
    _synth = _V.synth
    _V.synth = lambda text, vkey, *a, **k: _synth(text.replace('Chhotu', 'Choh-too'), vkey, *a, **k)
    _V._ep08 = True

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


# ---------------------------------------------------------------- episode sounds
if not getattr(_S.Mix, '_ep08', False):
    _sfx = _S.Mix.sfx_at

    def _cheep(m, t, f=3600, g=0.07, dur=0.13):
        n = int(dur * _S.SR)
        tm = np.arange(n) / _S.SR
        fr = f * (1 + 0.32 * np.sin(np.pi * tm / dur)) * (1 - 0.12 * tm / dur)
        ph = 2 * np.pi * np.cumsum(fr) / _S.SR
        m.add(m.sfx, t, (np.sin(ph) + 0.25 * np.sin(2 * ph)) * np.sin(np.pi * tm / dur) ** 1.5, g)

    def sfx_at(self, t, name):
        r = self.rng
        if name == 'cheep':
            _cheep(self, t)
            _cheep(self, t + 0.17, 3900, 0.05, 0.1)
        elif name == 'cheep1':
            _cheep(self, t, 3500, 0.075, 0.16)
        elif name == 'birds':      # sparrows calling in the tree
            tt = t
            while tt < t + 5.5:
                f = r.uniform(3000, 4600)
                for k in range(int(r.integers(1, 4))):
                    _cheep(self, tt + k * 0.14, f * r.uniform(0.95, 1.05), r.uniform(0.012, 0.03), 0.09)
                tt += r.uniform(0.25, 0.8)
        elif name == 'flutter':
            n = int(1.3 * _S.SR)
            tm = np.arange(n) / _S.SR
            s = _S.lp(r.standard_normal(n), 2600) * (0.5 + 0.5 * np.sin(2 * np.pi * 13 * tm)) ** 3 * np.sin(np.pi * tm / 1.3)
            self.add(self.sfx, t, s, 0.16)
        elif name == 'hiss':
            n = int(1.0 * _S.SR)
            tm = np.arange(n) / _S.SR
            w = r.standard_normal(n)
            s = (w - _S.lp(w, 2500)) * np.minimum(tm / 0.05, 1) * np.exp(-tm * 2.2)
            self.add(self.sfx, t, _S.lp(s, 9000), 0.11)
        else:
            _sfx(self, t, name)

    _S.Mix.sfx_at = sfx_at
    _S.Mix._ep08 = True


# ---------------------------------------------------------------- script
EP.lines([
    ('n1', 'narrator', 'After the storm, Tiger found a fallen nest behind the dustbins.'),
    ('n2', 'narrator', 'In it sat one tiny sparrow chick, too young to fly.'),
    ('n3', 'narrator', 'Every cat in the alley knew what a sparrow chick was for. Tiger knew it too.'),
    ('n4', 'narrator', 'It cheeped, as if to scare away a whole cat. Tiger sat down.'),
    ('t1', 'tiger', "I'm going to keep him. His name is Chhotu. He's mine now."),
    ('w1', 'whisker', 'Is he?'),
    ('n5', 'narrator', 'Tiger fed Chhotu crumbs of roti.'),
    ('n5b', 'narrator', 'And curled around him all night, to keep him warm.'),
    ('n6', 'narrator', 'Then Kaalu came sniffing, with a hungry look.'),
    ('n6b', 'narrator', "Tiger, half his size, hissed so fiercely that Kaalu stepped back."),
    ('w2', 'whisker', 'Love does that. It makes small cats very large.'),
    ('n7', 'narrator', 'Chhotu grew feathers. He began to hop, and then to flutter.'),
    ('n7b', 'narrator', 'One morning, he flew up to the edge of the blue drum. In the neem tree, other sparrows were calling.'),
    ('t3', 'tiger', "He's going to leave. Whisker, help me!"),
    ('t3b', 'tiger', "I could put him in the crate. I'd keep him safe forever."),
    ('w3b', 'whisker', 'Hold out your paw. Now make it a fist. Hold on tight.'),
    ('w4', 'whisker', 'Can anything land on it?'),
    ('n8', 'narrator', 'Tiger looked at the clenched paw. Then slowly opened it.'),
    ('w5b', 'whisker', 'Love is not a crate, little one. A crate keeps a bird. An open paw is where a bird chooses to come back to.'),
    ('n9', 'narrator', 'Tiger climbed up beside the sparrow, and did the bravest thing of all.'),
    ('t4', 'tiger', "Go on. It's okay. Go."),
    ('n10', 'narrator', 'Chhotu lifted, wobbled, caught the wind, and was gone into the green of the neem tree.'),
    ('n11', 'narrator', "That evening, as Tiger lay on the drum feeling hollow, something small and brown landed beside Tiger's nose."),
    ('n12', 'narrator', 'It came back the next evening too. And the one after that.'),
    ('w6', 'whisker', 'Love that grips becomes a cage. Love that opens becomes a home.'),
])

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

# 1 ---- title: the morning after the storm
EP.shot('title', dur=6.2, cam=move((520, 760, 1.05), (470, 1180, 1.25)), music='intro', **NOPUD, rays=0.3, wet=1.0,
        props_back=[NEEM, NESTP, chick(NEST[0] + 4, NEST[1] - 12, 0.5, shiver=1)], props_front=[DRUM],
        actors=[W_CURL()])
# 2 ---- Tiger finds the nest
EP.shot('found', lines=['n1'], pre=0.5, post=0.6, music='calm', **NOPUD, wet=1.0, sfx=[(0.6, 'drips')],
        cam=move((440, 1330, 1.5), (430, 1400, 2.3)),
        props_back=[NEEM, NESTP, chick(NEST[0] + 4, NEST[1] - 12, 0.5, shiver=1)], props_front=[DRUM],
        actors=[Actor('tiger', 'walk', at=(900, 1560), to=(560, 1500), move=(1.0, 5.5), then='sit', look=(-0.7, 0.5),
                      brows=0.3, face=-1)])
# 3 ---- the chick
EP.shot('chick', lines=['n2'], pre=0.4, gap=0.5, post=0.4, **NOPUD, wet=1.0,
        cam=move((NEST[0] + 10, NEST[1] - 40, 4.2), (NEST[0] + 10, NEST[1] - 45, 5.2)),
        props_back=[NESTP, chick(NEST[0] + 4, NEST[1] - 12, 0.5, shiver=1, look_up=0.5)], props_front=[DRUM])
# 4 ---- what a sparrow chick is for
EP.shot('knows', lines=['n3'], pre=0.4, post=0.3, music='tension', **NOPUD, wet=1.0,
        cam=move((480, 1420, 3.0), (485, 1410, 3.4)),
        props_back=[NESTP, chick(NEST[0] + 4, NEST[1] - 12, 0.5, shiver=1, look_up=0.6)], props_front=[DRUM],
        actors=[Actor('tiger', 'sit', at=(560, 1500), look=(-0.8, 0.6), eye=0.6, mood='alert', brows=0.9, head_dx=-10,
                      head_dy=10, tilt=-0.1)])
EP.shot('cheep', dur=1.9, music='none', **NOPUD, wet=1.0, sfx=[(0.5, 'cheep'), (1.2, 'cheep')],
        cam=move((NEST[0] + 10, NEST[1] - 45, 5.2), (NEST[0] + 10, NEST[1] - 45, 5.6)),
        props_back=[NESTP, chick(NEST[0] + 4, NEST[1] - 12, 0.5, shiver=0.6, look_up=1, beak=cheeps(0.5, 0.67, 1.2, 1.37))],
        props_front=[DRUM])
EP.shot('sits', lines=['n4'], pre=0.3, post=0.5, music='playful', **NOPUD, wet=1.0,
        cam=move((485, 1410, 3.2), (480, 1415, 2.8)),
        props_back=[NESTP, chick(NEST[0] + 4, NEST[1] - 12, 0.5, shiver=0.4, look_up=0.8)], props_front=[DRUM],
        actors=[Actor('tiger', 'sit', at=(560, 1500), look=(-0.8, 0.6), eye=ease(1.15, 1.0), brows=ease(0.6, -0.2, 0.5, 3),
                      smile=ease(0, 1, 3.5, 5.5), tilt=ease(-0.1, 0.18, 1, 4), head_dx=-6)])
# 5 ---- "He's mine now"
CARRY_X = lambda tl, d: lerp(980, T_AT[0], min(max(tl / 2.2, 0), 1))
EP.shot('mine', lines=['t1'], pre=1.9, post=0.5, **NOPUD, sfx=[(0.1, 'footsteps')],
        cam=move((560, 1640, 1.6), (500, 1650, 1.95)),
        props_back=[NEEM],
        props_front=[chick(lambda tl, d: CARRY_X(tl, d) - 70 if tl < 2.2 else lerp(T_AT[0] - 70, HOME[0], smooth((tl - 2.2) / 0.5)),
                           lambda tl, d: 1785 - 64 + math.sin(tl * 14) * 3 if tl < 2.2 else lerp(1721, HOME[1], smooth((tl - 2.2) / 0.5)),
                           0.55, shiver=0.3, face=-1), DRUM],
        actors=[W_CARD(look=(0.7, 0.1), eye=0.6, smile=0.3),
                Actor('tiger', 'walk', at=(980, T_AT[1]), to=T_AT, move=(0, 2.2), then='sit', look=(-0.7, 0.1), smile=0.9,
                      brows=-0.2, face=-1)])
EP.shot('is_he', lines=['w1'], pre=0.9, post=0.8, music='wise', **NOPUD,
        cam=move(frame_on(W_AT, 'whisker', zoom=2.4), frame_on(W_AT, 'whisker', zoom=2.75)),
        props_front=[chick(HOME[0], HOME[1], 0.72, shiver=0.2, face=-1, look_up=0.6), DRUM],
        actors=[W_CARD(look=(0.7, 0.5), eye=0.55, smile=0.35, tilt=0.06),
                Actor('tiger', 'sit', at=T_AT, look=(-0.8, 0.2), smile=0.8)])
# 6 ---- caring
EP.shot('feeds', lines=['n5'], pre=0.4, post=0.6, music='playful', **NOPUD,
        cam=move((560, 1730, 2.7), (550, 1740, 3.1)),
        props_back=[('crumbs', 545, 1822, 1.0, dict(eaten=ease(0, 0.8))), ('bottlecap', 468, 1826, 1.0)],
        props_front=[chick(HOME[0], HOME[1], 0.72, face=1, hop=0.5, beak=lambda tl, d: abs(math.sin(tl * 5)) * 0.8,
                           tilt=lambda tl, d: 0.25 + 0.2 * math.sin(tl * 5)), DRUM],
        actors=[Actor('tiger', 'sit', at=T_AT, look=(-0.8, 0.7), smile=1, tilt=-0.12, head_dx=-8, head_dy=6)])
EP.shot('night', lines=['n5b'], pre=0.7, post=0.7, music='calm', tod='night', fade=True, **NOPUD,
        cam=move((600, 1700, 2.2), (585, 1715, 2.7)),
        props_front=[chick(548, 1794, 0.62, face=-1), DRUM],
        actors=[W_CURL(), Actor('tiger', 'curl', at=(620, 1800), eye=ease(0.5, 0.0, 1.5, 4.5), smile=0.8, head_lift=0.05)])
# 7 ---- Kaalu
K_IN, K_NEAR, K_BACK = (1260, 1800), (905, 1800), (1020, 1800)
GUARD = (610, 1800)
EP.shot('kaalu', lines=['n6'], pre=0.5, post=0.4, music='tension', fade=True, **NOPUD,
        cam=move((640, 1640, 1.55), (680, 1660, 1.8)), sfx=[(0.8, 'footsteps')],
        props_front=[chick(HOME[0] - 30, HOME[1], 0.72, shiver=lambda tl, d: 1.0 if tl > 2.5 else 0, face=1), DRUM],
        actors=[W_CURL(eye=0.3, eye_open_r=0.5),
                Actor('tiger', 'sit', at=GUARD, look=lambda tl, d: (lerp(-0.5, 0.9, smooth((tl - 1.5) / 1.0)), 0), brows=ease(0, 0.9, 1.5, 3), mood='alert'),
                Actor('kaalu', 'walk', at=K_IN, to=K_NEAR, move=(0.8, 4.6), then=None, head_down=0.35, swagger=0.6)])
EP.shot('hiss', lines=['n6b'], pre=0.9, post=0.4, **NOPUD, sfx=[(3.4, 'hiss'), (3.9, 'thud')],
        cam=FnCam(lambda tl, d: (lerp(660, 700, smooth((tl - 3.3) / 0.5)), 1688, lerp(2.1, 1.9, smooth((tl - 3.3) / 0.5))), shake=0.0),
        props_front=[chick(HOME[0] - 30, HOME[1], 0.72, shiver=1, face=1), DRUM],
        actors=[Actor('tiger', 'sit', at=GUARD, look=(0.9, -0.1), brows=ease(0.8, 1.4, 3.1, 3.5), mood='alert', fur_spiky=ease(0.2, 1, 3.2, 3.5), tilt=0.08,
                      mouth=lambda tl, d: max(0.0, 1 - abs(tl - 3.8) / 0.6), scale=ease(0.84, 0.98, 3.2, 3.5)),
                Actor('kaalu', 'walk', at=K_NEAR, to=K_BACK, move=(3.9, 5.2), then=None, face=-1)])
# 8 ---- "It makes small cats very large"
EP.shot('large', lines=['w2'], pre=0.9, post=0.6, music='wise', **NOPUD,
        cam=move((500, 1650, 1.95), (480, 1650, 2.2)),
        props_front=[chick(HOME[0], HOME[1], 0.72, face=1, hop=0.3), DRUM],
        actors=[W_CARD(look=(0.7, 0.2), eye=0.5, smile=0.6),
                Actor('tiger', 'sit', at=T_AT, look=(-0.8, 0.0), smile=ease(0, 0.8, 2, 4), eye=1.1, brows=-0.3, tilt=0.1)])
# 9 ---- Chhotu grows
GROW = ease(0.0, 1.0, 0.5, 3.5)
EP.shot('grows', lines=['n7'], pre=0.5, gap=0.5, post=0.5, card='The days passed', fade=True, music='playful', **NOPUD,
        cam=move((560, 1720, 2.5), (540, 1700, 2.2)),
        props_front=[chick(lambda tl, d: HOME[0] + 60 * math.sin(tl * 0.9),
                           lambda tl, d: HOME[1] - (abs(math.sin(tl * 3.2)) * 46 * smooth((tl - 3.8) / 1.5) if tl > 3.8 else 0),
                           0.72, grown=GROW, hop=lambda tl, d: 1.0 if tl < 3.8 else 0.0,
                           face=lambda tl, d: 1 if math.cos(tl * 0.9) > 0 else -1,
                           flap=lambda tl, d: tl * 30 if tl > 4.0 else None), DRUM],
        actors=[Actor('tiger', 'sit', at=T_AT, look=lambda tl, d: (-0.8 + 0.25 * math.sin(tl * 0.9), 0.5), smile=1,
                      tilt=lambda tl, d: 0.08 * math.sin(tl * 0.9))])
FX, FY = fly((430, 1800), RIM, 1.2, 3.4, arc=150, wob=10)
EP.shot('to_drum', lines=['n7b'], pre=0.5, post=0.5, music='calm', **NOPUD, sfx=[(1.2, 'flutter'), (5.0, 'birds')],
        cam=FnCam(lambda tl, d: tuple(lerp(lerp(a, b, smooth((tl - 1.0) / 3.0)), c, smooth((tl - 4.6) / 3.0)) for a, b, c in zip((330, 1640, 1.9), (220, 1470, 2.5), (300, 1250, 1.8)))),
        props_back=[NEEM_B, DRUM, SP1, SP2, SP3, chick(FX, FY, 0.72, grown=1, flap=flapping(1.2, 3.4), face=-1,
                                        look_up=ease(0, 1, 4.2, 5.5), tilt=ease(0, -0.15, 4.2, 5.5))],
        props_front=[NEEM_F],
        actors=[Actor('tiger', 'sit', at=(500, 1800), look=lambda tl, d: (-0.8, -0.6 * smooth((tl - 1) / 2)), smile=ease(0.9, 0.2, 3.5, 5))])
# 10 ---- the fear
EP.shot('leave', lines=['t3'], pre=0.5, gap=0.5, post=0.3, music='sad', **NOPUD,
        cam=move(frame_on(T_AT, 'tiger', zoom=2.7), frame_on(T_AT, 'tiger', zoom=3.1)),
        props_front=[DRUM],
        actors=[W_CARD(look=(0.7, 0.1), eye=0.55),
                Actor('tiger', 'sit', at=T_AT, look=(-0.8, -0.2), eye=1.15, brows=-0.9, smile=-0.6,
                      tilt=-0.08, fur_spiky=0.3)])
EP.shot('crate', lines=['t3b'], pre=0.3, gap=0.5, post=0.6, music='tension', **NOPUD,
        cam=move((500, 1650, 1.9), (510, 1660, 2.1)),
        props_back=[('crate', 850, 1800, 1.5)], props_front=[DRUM],
        actors=[W_CARD(look=(0.7, 0.1), eye=0.5),
                Actor('tiger', 'sit', at=T_AT, look=lambda tl, d: (0.9 if 0.8 < tl < 3.2 else -0.8, 0.1), brows=-0.8,
                      smile=-0.5, eye=1.1, paw_raise=lambda tl, d: 0.5 * smooth((tl - 0.6) / 0.5) * (1 - smooth((tl - 3.0) / 0.5)))])
# 11 ---- the paw
PAW = (640, 1790)
def shade(ctx, x, y, s=1.0, t=0.0):
    ctx.rectangle(-200, 800, 1500, 1500)
    setc(ctx, (0.1, 0.05, 0.08, 0.5))
    ctx.fill()


PROPS['shade'] = shade
SHADE = ('shade', 0, 0, 1)
PAWCAM = move((640, 1700, 2.3), (640, 1690, 2.5))
EP.shot('fist', lines=['w3b', 'w4'], pre=0.7, gap=0.9, post=0.6, music='wise', **NOPUD, cam=PAWCAM,
        props_front=[SHADE, ('bigpaw', PAW[0], ease(2100, PAW[1], 1.2, 2.3), 1.0,
                      dict(open=lambda tl, d: 0.75 * (1 - smooth((tl - 3.3) / 1.2)), shake=lambda tl, d: smooth((tl - 4.8) / 0.8)))])
LEAF_K = lambda tl: smooth((tl - 4.2) / 2.3)
EP.shot('opens', lines=['n8'], pre=0.5, gap=0.5, post=1.3, music='reveal', **NOPUD, cam=PAWCAM,
        props_front=[SHADE, ('bigpaw', PAW[0], PAW[1], 1.0, dict(open=ease(0, 1, 3.2, 5.0), shake=lambda tl, d: 1 - smooth((tl - 1.5) / 1.2))),
                     ('neemleaf', lambda tl, d: lerp(560, 622, LEAF_K(tl)) + math.sin(tl * 3) * 40 * (1 - LEAF_K(tl)),
                      lambda tl, d: lerp(1380, 1786, LEAF_K(tl)), 1.0,
                      dict(rot=lambda tl, d: 0.2 + math.sin(tl * 3) * 0.7 * (1 - LEAF_K(tl)), show=lambda tl, d: 1 if tl > 4.0 else 0))])
EP.shot('open_paw', lines=['w5b'], pre=0.5, post=0.6, music='wise', **NOPUD,
        cam=move((480, 1640, 1.9), (330, 1560, 1.75)),
        props_back=[NEEM_B, DRUM, chick(RIM[0], RIM[1], 0.72, grown=1, face=-1, look_up=0.9, tilt=-0.15)],
        props_front=[NEEM_F],
        actors=[W_CARD(look=(0.7, 0.1), eye=0.5, smile=0.6),
                Actor('tiger', 'sit', at=T_AT, look=(-0.9, -0.3), brows=-0.5, eye=1.05,
                      head_dy=ease(0, -6, 3, 5))])
# 12 ---- the bravest thing
DRUMCAM_A, DRUMCAM_B = (238, 1420, 2.3), (200, 1410, 2.75)
EP.shot('on_drum', lines=['n9'], pre=0.6, post=0.5, **NOPUD, rays=0.4,
        cam=move((320, 1460, 1.7), DRUMCAM_A),
        props_back=[NEEM_B, DRUM, chick(RIM[0], RIM[1], 0.72, grown=1, face=-1, look_up=ease(0.9, 0.2, 2, 3.5), tilt=-0.1)],
        props_front=[NEEM_F],
        actors=[Actor('tiger', 'sit', at=T_DRUM, scale=0.78, look=(0.8, 0.3), brows=-0.5, smile=ease(-0.3, 0.2))])
EP.shot('go', lines=['t4'], pre=0.6, gap=0.9, post=1.0, music='reveal', **NOPUD, rays=0.4,
        cam=move(DRUMCAM_A, DRUMCAM_B),
        props_back=[NEEM_B, DRUM, chick(RIM[0], RIM[1], 0.72, grown=1, face=-1, look_up=0.2, hop=0.2)],
        props_front=[NEEM_F],
        actors=[Actor('tiger', 'sit', at=T_DRUM, scale=0.78, look=(0.8, 0.3), brows=-0.6, smile=0.5, eye=0.85,
                      tilt=0.1, head_dx=6)])
GX, GY = fly(RIM, LEAVES, 2.6, 7.6, arc=70, wob=26)
EP.shot('flies', lines=['n10'], pre=1.5, post=1.3, music='finale', **NOPUD, rays=0.5,
        sfx=[(0.5, 'cheep1'), (2.6, 'flutter'), (3.8, 'flutter'), (5.0, 'flutter'), (7.2, 'birds')],
        cam=FnCam(lambda tl, d: (lerp(200, 312, smooth((tl - 2.4) / 5.0)), lerp(1410, 1230, smooth((tl - 2.4) / 5.0)),
                                 lerp(2.75, 1.75, smooth((tl - 2.4) / 5.0)))),
        props_back=[NEEM_B, DRUM, SP1, SP2,
                    chick(GX, GY, lambda tl, d: lerp(0.72, 0.55, smooth((tl - 2.6) / 4)), grown=1,
                          face=lambda tl, d: -1 if tl < 2.3 else 1, flap=flapping(2.5, 7.7), beak=cheeps(0.5), show=lambda tl, d: 1 if tl < 7.7 else 0,
                          look_up=lambda tl, d: smooth((tl - 1.0) / 1.2) if tl < 2.5 else 0,
                          tilt=lambda tl, d: -0.35 if 2.5 < tl < 7.7 else 0.0)],
        props_front=[NEEM_F],
        actors=[Actor('tiger', 'sit', at=T_DRUM, scale=0.78, look=lambda tl, d: (0.8, lerp(0.3, -0.9, smooth((tl - 2.6) / 2.5))),
                      brows=-0.6, smile=0.3, eye=0.95, head_dy=lambda tl, d: -8 * smooth((tl - 2.6) / 2.5))])
# 13 ---- he comes back
T_LIE = (176, LID_Y + 4)
NOSE = (40, LID_Y)
LX, LY = fly(LEAVES, NOSE, 5.6, 7.6, arc=-40, wob=10)
EP.shot('evening', lines=['n11'], pre=0.9, post=1.3, card='That evening', fade=True, tod='sunset', **NOPUD,
        sfx=[(5.7, 'flutter'), (8.6, 'cheep')], cam=move((275, 1400, 2.0), (185, 1440, 3.0), 4.5, 8.5),
        props_back=[NEEM_B, DRUM,
                    chick(LX, LY, 0.66, grown=1, face=1, flap=flapping(5.6, 7.6), show=lambda tl, d: 1 if tl > 5.6 else 0,
                          beak=cheeps(8.6, 8.77), hop=lambda tl, d: 0.6 if tl > 7.7 else 0,
                          tilt=lambda tl, d: -0.2 * smooth((tl - 8.3) / 0.4))],
        props_front=[NEEM_F],
        actors=[Actor('tiger', 'curl', at=T_LIE, scale=0.74, eye=ease(0.25, 1.1, 7.6, 8.1), look=(-0.8, 0.2),
                      head_lift=ease(0, 0.45, 7.7, 8.4), smile=ease(-0.3, 1, 8.6, 9.6))])
EP.shot('again', lines=['n12'], pre=0.6, gap=0.6, post=1.0, music='finale', tod='sunset', **NOPUD,
        cam=move((228, 1420, 2.4), (362, 1560, 1.5)),
        props_back=[NEEM_B, DRUM, chick(NOSE[0], NOSE[1], 0.66, grown=1, face=1, hop=0.5)],
        props_front=[NEEM_F],
        actors=[W_CURL(eye=0.0, eye_open_r=0.6, smile=1),
                Actor('tiger', 'curl', at=T_LIE, scale=0.74, eye=0.75, look=(-0.8, 0.2), head_lift=0.4, smile=1)])
EP.shot('end', lines=['w6'], pre=0.8, gap=0.6, post=4.0, tod='sunset', **NOPUD,
        cam=move((375, 1500, 1.45), (340, 1470, 1.6)),
        props_back=[NEEM_B, DRUM, chick(NOSE[0], NOSE[1], 0.66, grown=1, face=1)],
        props_front=[NEEM_F],
        actors=[W_CURL(eye=0.0, eye_open_r=0.0, smile=1),
                Actor('tiger', 'curl', at=T_LIE, scale=0.74, eye=0.0, head_lift=0.1, smile=1)])
