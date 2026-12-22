"""Episode 15: Clang! Tiger's Dustbin Trap (was: Heaven's Net Is Wide) (justice). Remade 2026-12-22 like season 1: Tiger is angry for Mithu, Whisker tells
him about the crow and the stone, the lid comes back, and Tiger makes room for Kaalu. Voices: ElevenLabs (tts='eleven').
The saucer, ledge, lid, tipped drum, scooter and star net are episode props, registered here only."""
import numpy as np
from whisker.engine import *
from whisker.remake import *
from whisker import score as _score

S = SPOTS
EP = Episode(
    id='ep15', title="Clang! Tiger's Dustbin Trap",
    nugget='Careful! Sneaky traps love tails.',
    source='Tao Te Ching, chapter 73', tod='morning', rain=False, seed=15, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', "[warmly] Every night, somebody left a little saucer of milk out for Mithu. [sad] And every morning, the saucer was empty."),
    ('co2', 'mithu', '[sad] Somebody drank it. Again.'),
    ('co3', 'tiger', "[angry] I know who it was. And I'm going to GET him!"),
    ('co4', 'narrator', '[whispers] So Tiger made a plan, with a big, heavy dustbin lid. [playful] But the lid had a plan of its own.'),
    ('n1', 'narrator', '[softly] Tiger had hidden behind a sack, and he had seen the thief. [whispers] It was Kaalu. Lap, lap, lap. All gone.'),
    ('t1', 'tiger', "[angry] It's not FAIR! Mithu's so little! And Kaalu can catch his own dinner!"),
    ('w1', 'whisker', "[gently] You're very angry."),
    ('t2', 'tiger', "[huffy] I'm so angry, my ears are hot."),
    ('w2', 'whisker', "[softly] I'd be angry too. It isn't fair. [curious] What do you want to do?"),
    ('t3', 'tiger', '[excited] I want to push the big lid on top of him. CLANG!'),
    ('w3', 'whisker', '[thoughtful] Hmm. A crow stole my fish once. I was so cross, I threw a stone at him. [amused] It bounced off the wall, and it hit me on the nose.'),
    ('t4', 'tiger', '[giggles] On the nose?'),
    ('w4', 'whisker', '[chuckles] Right here. That crow laughed until sunset.'),
    ('t5', 'tiger', "[stubborn] Well, I won't miss."),
    ('n2', 'narrator', '[whispers] And before the sun was up, there was Tiger, on the ledge, with the lid. And along came Kaalu. [softly] And Tiger pushed.'),
    ('t6', 'tiger', '[crying out] Owww! My tail!'),
    ('n3', 'narrator', "[softly] Kaalu ran one way. The milk ran the other way. [sad] And little Mithu had no breakfast at all."),
    ('t7', 'tiger', "[crying] It didn't help, Whisker. It made everything worse."),
    ('w5', 'whisker', '[gently] Oh, come here. Does it hurt?'),
    ('t8', 'tiger', "[sad] My tail hurts. [voice breaking] And Mithu's still hungry."),
    ('w6', 'whisker', "[softly] I'm not cross with you. You wanted to look after her. [warmly] That's a good thing to want."),
    ('t9', 'tiger', '[quietly] But what do we do about Kaalu?'),
    ('w7', 'whisker', "[softly] Look up. They say there's a net up there, as wide as the sky. The holes look very big. [whispers] But nothing ever slips through. Let's just wait, and watch."),
    ('n4', 'narrator', '[thoughtful] So Tiger watched. And he saw something. When Kaalu came to sit in the sun, everybody else got up and went away.'),
    ('n5', 'narrator', '[softly] And when the rain came, they all squeezed into the old blue drum. And nobody called Kaalu.'),
    ('n6', 'narrator', '[sad] Tiger found him under a scooter. He was dripping wet. And he looked very small.'),
    ('k1', 'kaalu', '[bitterly] Go on, then. Laugh.'),
    ('t10', 'tiger', '[softly] I was going to. But you look sad.'),
    ('k2', 'kaalu', '[quietly] Nobody keeps a place for me any more.'),
    ('t11', 'tiger', "[gently] There's a place in the drum. [firmly] But Mithu's milk is Mithu's."),
    ('k3', 'kaalu', "[softly] All right. [quietly] I'm sorry about the milk."),
    ('n7', 'narrator', '[warmly] And the next morning, somebody was sitting beside the saucer, to keep it safe. It was Kaalu. And Mithu drank every single drop.'),
    ('t12', 'tiger', "[surprised] Whisker, I'm not angry any more. [curious] Where did it go?"),
    ('w8', 'whisker', '[warmly] I think you let it in, out of the rain.'),
    ('t13', 'tiger', '[curious] Have you ever been so angry that your ears got hot? [softly] What did you do?'),
    ('w9', 'whisker', "[gently] It's all right to be angry. Just come and tell somebody, before you pick up the lid."),
    ('t14', 'tiger', "[sleepy] Whisker? Move up a bit. [softly] Kaalu's cold."),
    ('w10', 'whisker', "[warmly] The big lid didn't help anybody, little one. [softly] Making room did."),
])



# ------------------------------------------------------------------ episode props
def saucer(ctx, x, y, s=1.0, t=0.0, milk=1.0, tip=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(tip * 0.5)
    if tip > 0.05:   # spilled milk
        setc(ctx, '#fffaf0', 0.85 * tip)
        ellipse(ctx, -50 * s, 10 * s, 70 * s * tip, 16 * s * tip)
        ctx.fill()
    ellipse(ctx, 0, 0, 46 * s, 15 * s)
    fill_stroke(ctx, '#e9e2d4', 3.5)
    ellipse(ctx, 0, -2 * s, 36 * s, 10 * s)
    fill_stroke(ctx, '#cfc6b4', 2.5)
    if milk > 0.03:
        ellipse(ctx, 0, -2 * s, 34 * s * (0.35 + 0.65 * milk), 9 * s * (0.35 + 0.65 * milk))
        setc(ctx, '#fffdf6')
        ctx.fill()
    ellipse(ctx, 0, 0, 46 * s, 15 * s)   # blue rim line
    setc(ctx, '#4f7fb8', 0.9)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    ctx.restore()


def ledge(ctx, x, y, s=1.0, t=0.0):
    """Stone ledge on the left wall with a drainpipe at its right end. (x, y) = left end, top surface."""
    w = 250 * s
    ctx.rectangle(x + w - 4, y - 430, 22, 470)           # drainpipe
    ctx.set_source(lin_grad(x + w - 4, 0, x + w + 18, 0, [(0, hexc('#5c6670')), (0.4, hexc('#aab4bc')), (1, hexc('#4a525a'))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    for yy in (y - 300, y - 120):
        ctx.rectangle(x + w - 8, yy, 30, 12)
        fill_stroke(ctx, '#6c7680', 3)
    for bx in (x + 30, x + w - 50):                      # brackets
        poly(ctx, [(bx, y + 14), (bx + 16, y + 14), (bx + 4, y + 60), (bx, y + 60)])
        fill_stroke(ctx, '#7a5a40', 3)
    poly(ctx, [(x - 6, y), (x + w + 2, y), (x + w - 8, y + 18), (x - 14, y + 18)])
    fill_stroke(ctx, '#d9b98a', 4)
    ctx.move_to(x, y + 5)
    ctx.line_to(x + w - 6, y + 5)
    setc(ctx, '#fff0d0', 0.6)
    ctx.set_line_width(3)
    ctx.stroke()


def lid(ctx, x, y, s=1.0, t=0.0, rot=0.0, flat=0.0):
    """Dustbin lid: rolls on its edge (rot), then flops flat (flat 0..1). (x, y) = point touching the ledge."""
    R = 52 * s
    ry = R * (1 - 0.74 * flat)
    cy = y - ry
    ctx.save()
    ctx.translate(x, cy)
    ctx.scale(1, ry / R)
    ctx.arc(0, 0, R, 0, math.tau)
    ctx.set_source(rad_grad(-R * 0.3, -R * 0.3, 4, R * 1.2, [(0, hexc('#8fc79a')), (0.6, hexc('#4c8f5a')), (1, hexc('#2c5a38'))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rotate(rot)
    ctx.arc(0, 0, R * 0.72, 0, math.tau)
    setc(ctx, '#2c5a38', 0.8)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.rectangle(-R * 0.34, -7 * s, R * 0.68, 14 * s)   # handle
    fill_stroke(ctx, '#c9d2cc', 3)
    for a in (0.7, 2.3, 4.0, 5.4):                        # dents so the roll reads
        setc(ctx, '#244a2e', 0.7)
        ellipse(ctx, math.cos(a) * R * 0.52, math.sin(a) * R * 0.52, 5 * s, 5 * s)
        ctx.fill()
    ctx.restore()


def sack(ctx, x, y, s=1.0, t=0.0):
    ctx.move_to(x - 80 * s, y)
    ctx.curve_to(x - 100 * s, y - 70 * s, x - 70 * s, y - 150 * s, x - 22 * s, y - 158 * s)
    ctx.line_to(x - 30 * s, y - 185 * s)
    ctx.line_to(x + 28 * s, y - 188 * s)
    ctx.line_to(x + 20 * s, y - 158 * s)
    ctx.curve_to(x + 78 * s, y - 150 * s, x + 100 * s, y - 60 * s, x + 82 * s, y)
    ctx.close_path()
    ctx.set_source(lin_grad(x - 90 * s, 0, x + 90 * s, 0, [(0, hexc('#b08a58')), (0.45, hexc('#dcbf8c')), (1, hexc('#96744a'))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.move_to(x - 26 * s, y - 158 * s)
    ctx.line_to(x + 24 * s, y - 158 * s)
    setc(ctx, '#7a4a2a')
    ctx.set_line_width(6 * s)
    ctx.stroke()
    for k in range(4):
        ctx.move_to(x - 60 * s + k * 36 * s, y - 110 * s)
        ctx.line_to(x - 54 * s + k * 36 * s, y - 20 * s)
        setc(ctx, '#8a6a44', 0.45)
        ctx.set_line_width(2.5)
        ctx.stroke()


def drum_hole(ctx, x, y, s=1.0, t=0.0):
    """Old blue drum lying on its side, open end facing us. (x, y) = ground point under the opening."""
    R = 170 * s
    cy = y - R
    col = '#2f6fa8'
    ctx.save()                                            # body going back
    ellipse(ctx, x - 70 * s, cy - 34 * s, R * 0.86, R * 0.86)
    fill_stroke(ctx, mix(col, '#0a1530', .35), 4)
    poly(ctx, [(x - R * 0.72, cy - R * 0.7), (x + R * 0.60, cy - R * 0.80), (x + R * 0.9, cy - R * 0.44), (x - R, cy)])
    setc(ctx, mix(col, '#0a1530', .2))
    ctx.fill()
    ctx.restore()
    ctx.arc(x, cy, R, 0, math.tau)                        # rim
    fill_stroke(ctx, mix(col, '#ffffff', .12), 5)
    ctx.arc(x, cy, R * 0.9, 0, math.tau)                  # dark, dry inside
    ctx.set_source(rad_grad(x, cy + R * 0.5, 10, R * 1.3, [(0, hexc('#5a4a52')), (0.6, hexc('#2c2734')), (1, hexc('#17141e'))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    rnd = random.Random(7)
    for _ in range(9):                                    # rust on the rim
        a = rnd.uniform(0, math.tau)
        setc(ctx, '#9a5a2c', 0.5)
        ellipse(ctx, x + math.cos(a) * R * 0.95, cy + math.sin(a) * R * 0.95, rnd.uniform(5, 12) * s, rnd.uniform(4, 8) * s)
        ctx.fill()


def drum_lip(ctx, x, y, s=1.0, t=0.0):
    """Front lip of the tipped drum, drawn over the paws of the cats inside."""
    R = 170 * s
    cy = y - R
    ctx.arc(x, cy, R * 0.95, math.radians(28), math.radians(152))
    setc(ctx, mix('#2f6fa8', '#ffffff', .12))
    ctx.set_line_width(R * 0.11)
    ctx.stroke()
    for rr in (R, R * 0.9):
        ctx.arc(x, cy, rr, math.radians(27), math.radians(153))
        setc(ctx, LINE)
        ctx.set_line_width(3.5)
        ctx.stroke()
    for k in (-1, 1):                                     # wedge stones
        ellipse(ctx, x + k * R * 0.78, y - 8 * s, 34 * s, 18 * s)
        fill_stroke(ctx, '#8d8478', 3.5)


def scooter(ctx, x, y, s=1.0, t=0.0, part='all'):
    """Parked scooter, side view. (x, y) = ground under its middle. part: 'all' | 'front' (wheels only)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    def wheel(wx):
        ctx.arc(wx, -52, 52, 0, math.tau)
        fill_stroke(ctx, '#2a2a30', 5)
        ctx.arc(wx, -52, 26, 0, math.tau)
        fill_stroke(ctx, '#b9bec6', 3.5)
    if part == 'all':
        # body
        ctx.move_to(-190, -120)
        ctx.curve_to(-200, -190, -120, -215, -40, -205)
        ctx.line_to(20, -205)
        ctx.curve_to(40, -150, 60, -110, 110, -100)
        ctx.line_to(170, -100)
        ctx.line_to(150, -250)
        ctx.line_to(182, -256)
        ctx.line_to(222, -110)
        ctx.curve_to(220, -80, 200, -72, 170, -72)
        ctx.line_to(-110, -72)
        ctx.curve_to(-170, -72, -188, -90, -190, -120)
        ctx.close_path()
        ctx.set_source(lin_grad(0, -260, 0, -70, [(0, hexc('#e2604a')), (0.6, hexc('#c8452f')), (1, hexc('#8c2c1e'))]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(5)
        ctx.stroke()
        # seat
        ctx.move_to(-175, -208)
        ctx.curve_to(-170, -240, -60, -244, 18, -226)
        ctx.line_to(16, -204)
        ctx.line_to(-160, -200)
        ctx.close_path()
        fill_stroke(ctx, '#3a2c28', 4)
        # handlebar, mirror, headlamp
        ctx.move_to(166, -254)
        ctx.line_to(140, -300)
        ctx.line_to(190, -310)
        setc(ctx, LINE)
        ctx.set_line_width(8)
        ctx.stroke()
        ellipse(ctx, 128, -322, 16, 12)
        fill_stroke(ctx, '#cfd8e0', 3)
        ellipse(ctx, 196, -228, 15, 20)
        fill_stroke(ctx, '#ffe9a8', 3.5)
        # stand
        ctx.move_to(-20, -72)
        ctx.line_to(-44, -4)
        ctx.move_to(-20, -72)
        ctx.line_to(4, -4)
        setc(ctx, LINE)
        ctx.set_line_width(7)
        ctx.stroke()
        # drips from the footboard
        for k in range(5):
            ph = (t * 0.8 + k * 0.37) % 1
            dx = -90 + k * 52
            setc(ctx, '#cfe6ff', 0.75 * (1 - ph))
            ellipse(ctx, dx, -70 + ph * 62, 3, 6 + 5 * ph)
            ctx.fill()
    wheel(-150)
    wheel(170)
    ctx.restore()


_NET = None


def star_net(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """A wide net of starlight thrown over the sky between the rooftops."""
    global _NET
    if a <= 0.01:
        return
    if _NET is None:
        rnd = random.Random(73)
        rows = []
        for r in range(7):
            yy = 30 + r * 78
            L = 70 + yy / 520 * 330 + 14
            Rr = 1030 - yy / 520 * 350 - 14
            n = 8 - r if r < 5 else 3
            rows.append([(L + (Rr - L) * (i / max(n - 1, 1)) + rnd.uniform(-14, 14), yy + rnd.uniform(-16, 16)) for i in range(n)])
        segs = []
        for r, row in enumerate(rows):
            segs += list(zip(row, row[1:]))
            if r + 1 < len(rows):
                nx = rows[r + 1]
                for i, p in enumerate(row):
                    j = round(i / max(len(row) - 1, 1) * (len(nx) - 1))
                    segs.append((p, nx[j]))
                    if j + 1 < len(nx) and i + 1 < len(row):
                        segs.append((p, nx[j + 1]) if (i + r) % 2 else (row[i + 1], nx[j]))
        _NET = (rows, segs)
    rows, segs = _NET
    n = len(segs)
    for i, (p, q) in enumerate(segs):
        k = smooth(a * 1.6 - i / n * 0.6)                 # the net is cast from the top down
        if k <= 0:
            continue
        for lw, al in ((7, 0.10), (2.2, 0.55)):
            ctx.move_to(*p)
            ctx.line_to(lerp(p[0], q[0], k), lerp(p[1], q[1], k))
            setc(ctx, '#dfe8ff', al * k)
            ctx.set_line_width(lw)
            ctx.stroke()
    i = 0
    for row in rows:
        for (sx, sy) in row:
            i += 1
            tw = 0.7 + 0.3 * math.sin(t * 2.3 + i * 1.7)
            ctx.set_source(rad_grad(sx, sy, 0, 22, [(0, hexc('#ffffff', 0.9 * a * tw)), (0.3, hexc('#cfe0ff', 0.45 * a * tw)), (1, hexc('#cfe0ff', 0))]))
            ellipse(ctx, sx, sy, 22, 22)
            ctx.fill()
            setc(ctx, '#ffffff', a)
            ellipse(ctx, sx, sy, 3.4, 3.4)
            ctx.fill()


def rainfall(ctx, x, y, s=1.0, t=0.0, a=1.0):
    rnd = random.Random(5)
    ctx.set_line_width(2.4)
    for i in range(150):
        px, sp, ln, ph = rnd.uniform(-100, 1180), rnd.uniform(1500, 2300), rnd.uniform(30, 70), rnd.uniform(0, 1)
        yy = ((ph + t * sp / 2000) % 1) * 2100 - 100
        if yy < 420 and not (330 < px < 760):
            pass
        setc(ctx, '#dcecff', 0.30 * a)
        ctx.move_to(px, yy)
        ctx.line_to(px - ln * 0.18, yy + ln)
        ctx.stroke()


def chisel(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Whisker's thought: the carpenter's chisel, in a soft bubble."""
    if a <= 0.01:
        return
    bob = math.sin(t * 1.3) * 4
    for (dx, dy, r) in ((-88, 96, 9), (-66, 72, 14)):
        ellipse(ctx, x + dx * s, y + dy * s, r * s, r * s)
        setc(ctx, '#fff8ea', 0.9 * a)
        ctx.fill()
    ellipse(ctx, x, y + bob, 96 * s, 66 * s)
    setc(ctx, '#fff8ea', 0.92 * a)
    ctx.fill_preserve()
    setc(ctx, '#3a2c28', 0.5 * a)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.save()
    ctx.translate(x, y + bob)
    ctx.rotate(-0.5)
    ctx.scale(s, s)
    ctx.rectangle(-66, -11, 62, 22)                        # wooden handle
    setc(ctx, '#b8793e', a)
    ctx.fill_preserve()
    setc(ctx, LINE, a)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.rectangle(-8, -13, 9, 26)                          # ferrule
    setc(ctx, '#d9b25a', a)
    ctx.fill()
    poly(ctx, [(0, -8), (52, -8), (70, 8), (0, 8)])        # blade
    setc(ctx, '#c9d2da', a)
    ctx.fill_preserve()
    setc(ctx, LINE, a)
    ctx.stroke()
    ctx.restore()


PROPS.update(saucer=saucer, ledge=ledge, lid=lid, sack=sack, drum_hole=drum_hole, drum_lip=drum_lip,
             scooter=scooter, star_net=star_net, rainfall=rainfall, chisel=chisel)

# ------------------------------------------------------------------ episode sound effects
_orig_sfx = _score.Mix.sfx_at


def _sfx_at(self, t, name):
    SR = _score.SR
    if name == 'clang':
        m = int(1.6 * SR); tm = np.arange(m) / SR
        s = sum(np.sin(2 * np.pi * f * tm) * np.exp(-tm * dk) * g for f, dk, g in
                ((412, 3.0, 1.0), (957, 4.5, 0.7), (1630, 6, 0.5), (2480, 8, 0.35), (3710, 11, 0.25)))
        s += _score.lp(self.rng.standard_normal(m), 5000) * np.exp(-tm * 30) * 1.2
        self.add(self.sfx, t, s, 0.13)
        for k, dt in enumerate((0.34, 0.56, 0.70)):       # clatter
            self.add(self.sfx, t + dt, s[:int(0.5 * SR)], 0.06 / (k + 1))
    elif name == 'yowl':
        m = int(0.95 * SR); tm = np.arange(m) / SR
        f = 620 + 520 * np.sin(np.pi * np.minimum(tm / 0.5, 1) * 0.9) + 25 * np.sin(2 * np.pi * 9 * tm)
        ph = 2 * np.pi * np.cumsum(f) / SR
        s = (np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.35 * np.sin(3 * ph)) * _score.adsr(m, 0.04, 0.3, 0.8, 0.2)
        self.add(self.sfx, t, _score.lp(s, 3400), 0.075)
    elif name == 'lap':
        for k in range(6):
            m = int(0.07 * SR); tm = np.arange(m) / SR
            self.add(self.sfx, t + k * 0.24, np.sin(2 * np.pi * (700 + 500 * tm / 0.07) * tm) * np.exp(-tm * 45), 0.045)
    else:
        _orig_sfx(self, t, name)


_score.Mix.sfx_at = _sfx_at

# ------------------------------------------------------------------ staging
NOPUD = dict(puddle_on=False)
W_AT, T_AT = (395, 1900), (630, 1905)
W = lambda **k: Actor('whisker', 'sit', at=W_AT, tail_side=-1, **k)
T = lambda **k: Actor('tiger', 'sit', at=T_AT, **k)
TWO = lambda z0=1.8, z1=1.95: move((510, 1760, z0), (510, 1755, z1))
cw = lambda k0=1.7, k1=2.0: close('whisker', W_AT, k0, k1)
ct = lambda k0=1.8, k1=2.2: close('tiger', T_AT, k0, k1)
SAUCER_AT = (455, 1425)
SAU = lambda **k: ('saucer', SAUCER_AT[0], SAUCER_AT[1], 0.95, k)
K_EAT = (545, 1432)                     # Kaalu at the saucer, facing left
M_BY = (350, 1436)                      # Mithu at the saucer
LX, LY = 124, 1050                      # ledge (left end, top surface)
LEDGE = ('ledge', LX, LY, 1.0)
T_LEDGE = (182, LY + 4)
LCAM = (318, 1130, 1.72)
HOLE = (500, 1660)
DRUM_B, DRUM_F = ('drum_hole', HOLE[0], HOLE[1], 1.15), ('drum_lip', HOLE[0], HOLE[1], 1.15)
IN = lambda dx: (HOLE[0] + dx, HOLE[1] - 24)
SCOOT = (500, 1640)
SC_B = ('scooter', SCOOT[0], SCOOT[1], 1.25)
SC_F = ('scooter', SCOOT[0], SCOOT[1], 1.25, dict(part='front'))
RAIN = ('rainfall', 0, 0, 1.0, dict(a=0.8))
K_SC, T_SC = (525, 1648), (835, 1735)
WET = dict(tod='night', rain=True, **NOPUD)
ANGRY = dict(brows=1.1, smile=-1, fur_spiky=0.6)

# the lid rolls away, meets the drainpipe, and comes back (its own shot, so the times are fixed)
R0, R1, R2, R3 = 0.3, 1.5, 3.0, 3.4      # push, hits the pipe, back at Tiger, flat
LID_X0, LID_XP, LID_X1 = 276, 314, 250


def lid_x(tl, d):
    if tl < R1:
        return lerp(LID_X0, LID_XP, smooth((tl - R0) / (R1 - R0)) ** 1.6)
    return lerp(LID_XP, LID_X1, min(max((tl - R1) / (R2 - R1), 0), 1))


def lid_y(tl, d):
    hop = math.sin(min(max((tl - R1) / (R2 - R1), 0), 1) * math.pi) * 46 if tl > R1 else 0
    return LY - hop


LID_ROLL = ('lid', lid_x, lid_y, 1.0, dict(rot=lambda tl, d: (lid_x(tl, d) - LID_X0) / 52,
                                           flat=lambda tl, d: smooth((tl - R2) / (R3 - R2))))
LID_FLAT = ('lid', LID_X1, LY, 1.0, dict(flat=1.0, rot=-0.5))
TL = lambda **k: Actor('tiger', 'sit', at=T_LEDGE, scale=0.72, **k)

# ---- cold open
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.2, music='calm', **NOPUD, rays=0.3, cam=move((440, 1330, 1.8), (440, 1370, 2.3)),
        props_back=[SAU(milk=0.0)],
        actors=[Actor('mithu', 'walk', at=(150, 1450), to=M_BY, move=(3.0, 5.8), look=(0.6, 0.8), eye=0.95, brows=-0.5, smile=ease(0.6, -1, 5.5, 6.5))])
EP.shot('cold2', lines=['co2', 'co3'], pre=0.1, gap=0.3, post=0.4, **NOPUD, cam=move((440, 1365, 2.2), (440, 1365, 2.35)), props_back=[SAU(milk=0.0)],
        actors=[Actor('mithu', 'sit', at=M_BY, look=ease_look((0.2, 0.9), (0.8, 0), 2.0, 2.8), brows=-0.7, smile=-1.1),
                Actor('tiger', 'sit', at=(565, 1440), look=ease_look((-0.8, 0), (0.7, -0.2), 2.6, 3.4), brows=ease(-0.3, 1.2, 2.2, 3), smile=-1.2, mood='alert', fur_spiky=ease(0, 0.9, 2.4, 3.2))])
EP.shot('cliffhanger', lines=['co4'], pre=0.3, post=0.9, tod='dusk', **NOPUD, cam=move((330, 1110, 1.6), (310, 1100, 2.0)),
        props_back=[LEDGE], props_front=[('lid', lambda tl, d: LID_X0 + 4 * math.sin(tl * 2.6) * ease(0, 1, 4, 5)(tl, d), LY, 1.0)], sfx=[(5.0, 'tiptoe')],
        actors=[TL(look=ease_look((0.7, 0.9), (0.9, 0.2), 4, 5), brows=ease(1.1, -0.4, 4.4, 5.4), smile=ease(0.8, -0.4, 4.4, 5.4), mood='alert')])
intro_slot(EP, **NOPUD)
EP.shot('title', dur=4.2, cam=move((540, 760, 1.02), (540, 960, 1.02)), music='intro', **NOPUD, rays=0.3, props_back=[SAU(milk=1.0)])

# ---- it isn't fair
EP.shot('caught', lines=['n1'], pre=0.5, post=0.4, fade=True, music='tension', **NOPUD, cam=move((430, 1340, 1.75), (470, 1350, 2.05)),
        props_back=[SAU(milk=ease(1.0, 0.0, 3.0, 9.0))], sfx=[(5.8, 'lap'), (7.4, 'lap')],
        props_front=[('sack', 235, 1475, 0.72)],
        actors=[Actor('tiger', 'sit', at=(292, 1408), look=(0.9, 0.3), mood='alert', brows=0.6, eye=1.0, smile=-0.8), Actor('kaalu', 'eat', at=K_EAT, face=-1)])
EP.shot('unfair', lines=['t1'], pre=0.3, post=0.3, fade=True, **NOPUD, cam=ct(1.7, 2.2),
        actors=[T(look=ease_look((0.7, 0), EYES, 1.5, 2.2), mood='alert', tail=0.8, head_dx=shaky(1.0), **ANGRY)])
EP.shot('hot_ears', lines=['w1', 't2'], pre=0.3, gap=0.4, post=0.3, music='calm', **NOPUD, cam=TWO(),
        actors=[W(look=TO_R, eye=0.8, brows=-0.4, smile=0.3, tilt=0.06), T(look=TO_L, **ANGRY)])
EP.shot('angry_too', lines=['w2'], pre=0.3, post=0.3, **NOPUD, cam=cw(), actors=[W(look=TO_R, eye=0.85, brows=-0.5, smile=0.4, tilt=ease(0, 0.08, 3, 4))])
EP.shot('clang', lines=['t3'], pre=0.2, post=0.5, music='playful', **NOPUD, cam=ct(1.9, 2.2), sfx=[(3.6, 'clang')],
        actors=[T(look=(-0.4, -0.5), brows=0.7, smile=1, mood='alert', eye=1, tilt=lambda tl, d: 0.08 * math.sin(tl * 3))])
EP.shot('crow', lines=['w3'], pre=0.4, post=0.3, **NOPUD, cam=cw(1.7, 2.1),
        actors=[W(look=ease_look((0.6, 0), (-0.3, -0.7), 0.8, 1.8), eye=0.8, brows=lambda tl, d: 0.5 if 3 < tl < 5 else -0.2, smile=ease(0, 1, 6, 7.5))])
EP.shot('nose', lines=['t4', 'w4', 't5'], pre=0.1, gap=0.3, post=0.5, **NOPUD, cam=TWO(1.85, 2.05),
        actors=[W(look=ease_look((0.7, 0), (0.1, 0.8), 1.8, 2.4), eye=0.75, smile=1.2),
                T(look=TO_L, eye=1, brows=ease(-0.2, 0.9, 5.4, 6.2), smile=lambda tl, d: 1.3 if tl < 5.4 else -0.3, tilt=lambda tl, d: 0.07 * math.sin(tl * 9) if tl < 1.6 else 0)])

# ---- the lid
EP.shot('ledge', lines=['n2'], pre=0.6, post=0.3, fade=True, music='tension', tod='dusk', card='Before sunrise', **NOPUD,
        cam=move((335, 1120, 1.68), LCAM), sfx=[(5.0, 'footsteps'), (7.6, 'lap')],
        props_back=[LEDGE, SAU(milk=1.0)], props_front=[('lid', LID_X0, LY, 1.0)],
        actors=[TL(look=(0.7, 0.9), brows=1.0, mood='alert'), Actor('kaalu', 'walk', at=(740, 1470), to=K_EAT, move=(4.8, 7.0), then='eat', swagger=1, tail_up=0.9)])
EP.shot('roll', dur=4.0, tod='dusk', music='none', **NOPUD, cam=move(LCAM, (300, 1115, 1.85)),
        sfx=[(R0, 'tap'), (R1, 'thud'), (R1 + 0.02, 'clang'), (R3 - 0.05, 'clang')],
        props_back=[LEDGE, SAU(milk=0.6)], props_front=[LID_ROLL],
        actors=[TL(mood='alert', tail=1.0, look=lambda tl, d: (0.8, 0.6 if tl < R1 else -0.2), brows=lambda tl, d: 1.0 if tl < R1 else -0.8,
                   smile=lambda tl, d: 0.8 if tl < R1 else -1.2, eye=1, fur_spiky=lambda tl, d: smooth((tl - R3 + 0.1) / 0.15), talk=False),
                Actor('kaalu', 'eat', at=K_EAT, face=-1)])
EP.shot('oww', lines=['t6'], pre=0.05, post=0.8, tod='dusk', **NOPUD, cam=move((300, 1115, 1.85), (345, 1150, 1.65), 0, 2), sfx=[(0.1, 'footsteps'), (1.0, 'splash')],
        props_back=[LEDGE, SAU(milk=0.6, tip=ease(0, 1, 0.3, 0.9))], props_front=[LID_FLAT],
        actors=[TL(mood='alert', fur_spiky=1, brows=-1, smile=-1.3, look=(0.3, 0.5), tail=1.0, tilt=lambda tl, d: 0.15 * math.sin(tl * 14) * (1 - smooth(tl / 2.4))),
                Actor('kaalu', 'run', at=K_EAT, to=(1250, 1560), move=(0.1, 1.5), then=None)])
EP.shot('no_breakfast', lines=['n3'], pre=0.4, post=0.8, fade=True, music='sad', tod='dusk', **NOPUD, cam=move((430, 1350, 1.8), (430, 1375, 2.2)),
        props_back=[SAU(milk=0.0, tip=1.0)],
        actors=[Actor('mithu', 'walk', at=(110, 1470), to=(330, 1440), move=(2.0, 4.4), look=(0.6, 0.8), brows=-0.8, smile=-1.2, head_down=0.2)])

# ---- it didn't help
EP.shot('worse', lines=['t7'], pre=0.5, post=0.4, fade=True, tod='sunset', **NOPUD, cam=ct(1.8, 2.2),
        actors=[T(look=ease_look((0, 0.9), (-0.6, 0.1), 0.8, 1.6), eye=0.95, head_dx=shaky(1.0), **SAD)], props_front=[tear('tiger', T_AT)])
EP.shot('come_here', lines=['w5', 't8'], pre=0.2, gap=0.3, post=0.4, tod='sunset', **NOPUD, cam=TWO(1.8, 1.95),
        actors=[W(look=TO_R, eye=0.9, brows=-0.8, smile=0.3, tilt=0.08), T(look=lambda tl, d: (-0.6, 0.1) if tl < 5 else (0, 0.9), eye=0.95, **SAD)])
EP.shot('not_cross', lines=['w6'], pre=0.3, post=0.4, music='calm', tod='sunset', **NOPUD, cam=cw(1.7, 2.05),
        actors=[W(look=TO_R, eye=0.8, brows=-0.5, smile=ease(0.2, 0.9, 3, 5), tilt=0.07)])
EP.shot('what_now', lines=['t9'], pre=0.2, post=0.4, tod='sunset', **NOPUD, cam=TWO(1.9, 2.0),
        actors=[W(look=TO_R, eye=0.8, smile=0.5), T(look=TO_L, eye=0.95, brows=-0.6, smile=-0.5)])


def net_cam(tl, d):
    k = smooth((tl - 1.2) / 4.0)
    a = (510, 1755, 1.8)
    b = (540, 1005, 1.0)
    return tuple(lerp(a[i], b[i], k) for i in range(3))


EP.shot('net', lines=['w7'], pre=0.6, post=1.4, fade=True, music='reveal', tod='night', **NOPUD, cam=FnCam(net_cam),
        props_front=[('star_net', 0, 0, 1.0, dict(a=lambda tl, d: smooth((tl - 2.6) / 4.5)))],
        actors=[W(look=(0.3, -0.9), eye=0.8, smile=0.7, head_dy=-6), T(look=(-0.2, -1.0), eye=1.0, brows=-0.3, head_dy=-8, smile=0.3)])

# ---- wait and watch
EP.shot('sun', lines=['n4'], pre=0.5, post=0.6, fade=True, music='calm', card='So they watched', **NOPUD, cam=move((560, 1420, 1.45), (560, 1440, 1.65)), rays=0.5,
        actors=[Actor('kaalu', 'walk', at=(790, 1480), to=(590, 1500), move=(2.6, 4.6), then='sit', look=(0, 0.2), brows=ease(0, -0.8, 6.5, 8), smile=ease(0.6, -1.0, 6.5, 8), eye=0.95),
                Actor('megh', 'walk', at=(420, 1510), to=(-120, 1560), move=(5.4, 8.2), then=None),
                Actor('mithu', 'walk', at=(300, 1540), to=(-220, 1580), move=(5.0, 7.8), then=None)])
EP.shot('rain', lines=['n5'], pre=0.5, post=0.8, fade=True, music='sad', tod='dusk', rain=True, tint=(0.8, 0.86, 1.0), **NOPUD,
        cam=move((520, 1510, 1.4), (540, 1520, 1.5)), props_back=[DRUM_B], props_front=[DRUM_F, RAIN],
        actors=[Actor('whisker', 'sit', at=IN(-88), scale=0.52, look=(0.6, 0.1), eye=0.7), Actor('mithu', 'sit', at=IN(4), scale=0.56, look=(0.6, 0.2)),
                Actor('tiger', 'sit', at=IN(92), scale=0.52, look=(0.9, 0.2), eye=1, brows=-0.4),
                Actor('kaalu', 'sit', at=(815, 1690), scale=0.72, look=(-0.8, -0.1), brows=-0.8, smile=-1, eye=0.8, head_dy=8)])
EP.shot('scooter', lines=['n6'], pre=0.6, post=0.5, fade=True, **WET, cam=move((540, 1480, 1.3), (600, 1560, 1.6)), sfx=[(0.6, 'footsteps')],
        props_back=[SC_B], props_front=[SC_F, RAIN],
        actors=[Actor('kaalu', 'curl', at=K_SC, scale=0.55, eye=0.7, head_lift=0.15, look=(0.3, 0.4), brows=-0.8, smile=-1),
                Actor('tiger', 'walk', at=(1200, 1745), to=T_SC, move=(0.5, 3.2), then='sit', scale=0.72, look=(-0.8, -0.1), brows=-0.6)])
SCO = lambda z0, z1, k, t: dict(cam=move((665, 1590, z0), (665, 1590, z1)), props_back=[SC_B], props_front=[SC_F, RAIN], actors=[k, t])
KS = lambda **k: Actor('kaalu', 'curl', at=K_SC, scale=0.55, **k)
TS = lambda **k: Actor('tiger', 'sit', at=T_SC, scale=0.72, **k)
EP.shot('go_on', lines=['k1', 't10'], pre=0.3, gap=0.6, post=0.4, **WET,
        **SCO(1.65, 1.8, KS(eye=0.8, head_lift=0.35, look=(0.8, 0), brows=ease(0.7, -0.6, 3.5, 5), smile=-1), TS(look=(-0.8, 0.1), eye=0.95, brows=-0.5, smile=-0.3)))
EP.shot('a_place', lines=['k2', 't11'], pre=0.3, gap=0.5, post=0.4, music='wise', **WET,
        **SCO(1.75, 1.85, KS(eye=0.85, head_lift=ease(0.2, 0.45, 3.5, 5), look=ease_look((0, 0.8), (0.8, 0), 3.2, 4.2), brows=-0.8, smile=ease(-1, 0.1, 4, 6)), TS(look=(-0.8, 0.1), eye=0.95, brows=-0.3, smile=0.7)))
EP.shot('sorry', lines=['k3'], pre=0.3, post=0.7, **WET,
        **SCO(1.8, 1.95, KS(eye=0.9, head_lift=0.45, look=(0.8, 0), brows=-0.8, smile=ease(-0.4, 0.8, 1, 3)), TS(look=(-0.8, 0.1), eye=0.9, brows=-0.2, smile=1)))

# ---- where it belongs
EP.shot('restored', lines=['n7'], pre=0.6, post=0.9, fade=True, music='reveal', card='The next morning', **NOPUD, rays=0.45,
        cam=move((460, 1330, 1.7), (450, 1360, 2.1)), sfx=[(6.6, 'lap'), (8.6, 'lap')], props_back=[SAU(milk=ease(1.0, 0.0, 6.4, 11))],
        actors=[Actor('kaalu', 'sit', at=(640, 1428), look=(-0.7, 0.4), eye=0.85, smile=0.9, brows=-0.3),
                Actor('mithu', 'walk', at=(170, 1450), to=(352, 1434), move=(4.2, 6.2), then='eat', face=1)])
EP.shot('where_go', lines=['t12', 'w8'], pre=0.4, gap=0.4, post=0.6, fade=True, music='calm', tod='sunset', **NOPUD, cam=TWO(1.85, 2.05),
        actors=[W(look=TO_R, eye=0.8, smile=1, tilt=0.07), T(look=ease_look((0, -0.4), (-0.7, 0), 1.6, 2.4), eye=1, brows=-0.4, smile=ease(0.4, 1, 5, 7))])
EP.shot('tiger_asks', lines=['t13'], pre=0.4, post=1.9, tod='sunset', **NOPUD, cam=ct(1.8, 2.3), actors=[T(look=EYES, eye=1, brows=-0.4, smile=0.4, tilt=ease(0, 0.13, 3, 4.4))])
EP.shot('tell_somebody', lines=['w9'], pre=0.2, post=0.7, tod='sunset', **NOPUD, cam=cw(1.7, 2.0), actors=[W(look=EYES, eye=0.85, brows=-0.3, smile=0.9, tilt=0.06)])
DRUM_IN = dict(tod='night', glow=1.0, **NOPUD, props_back=[DRUM_B], props_front=[DRUM_F])
EP.shot('move_up', lines=['t14'], pre=0.8, post=4.2, fade=True, music='home', **DRUM_IN, cam=move((500, 1560, 2.1), (500, 1500, 1.7), 3, 8),
        actors=[Actor('whisker', 'sit', at=IN(-104), scale=0.54, look=(0.7, 0.1), eye=0.7, smile=1), Actor('tiger', 'sit', at=IN(-6), scale=0.56, look=(-0.6, 0), eye=ease(0.8, 0.0, 3, 6), smile=1, tilt=ease(0, -0.12, 4, 6)),
                Actor('kaalu', 'sit', at=IN(96), scale=0.5, look=(-0.6, 0.1), eye=ease(0.8, 0.0, 4, 7), smile=0.9, brows=-0.4)])
story_end(EP, 't14')
EP.shot('end', lines=['w10'], pre=0.8, post=3.5, music='wise', **DRUM_IN, cam=move((500, 1400, 1.25), (500, 1390, 1.35)),
        actors=[Actor('whisker', 'sit', at=IN(-104), scale=0.54, look=EYES, eye=0.8, smile=1), Actor('tiger', 'sit', at=IN(-6), scale=0.56, eye=0.0, smile=1, tilt=-0.12),
                Actor('kaalu', 'sit', at=IN(96), scale=0.5, eye=0.0, smile=0.9)])

# the 2:59 download copy: the milk, the lid that came back, the net and the drum stay
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('caught', 'angry_too', 'crow', 'nose', 'no_breakfast', 'not_cross', 'what_now', 'tiger_asks', 'tell_somebody', 'where_go'),
               hold={'move_up': 2.2, 'end': 1.8})
