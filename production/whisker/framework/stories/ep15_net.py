"""Episode 15: Heaven's Net Is Wide (justice).
Episode-only props (saucer, ledge, lid, sack, tipped drum, scooter, star net, rainfall) and two extra
sound effects (clang, yowl) live in this file, so the shared framework is untouched."""
import random
from whisker.engine import *
from whisker import score as _score, voices as _voices

S = SPOTS
EP = Episode(
    id='ep15', title="Heaven's Net Is Wide",
    nugget='Justice puts things back where they belong.',
    nugget_sub="Revenge is a tool you don't know how to use; it cuts your own paw. "
               "True justice restores, and leaves room for the wrongdoer to come back.",
    source='Tao Te Ching, chapters 73 and 74', tod='morning', rain=False, seed=15)

EP.lines([
    ('n1', 'narrator', "For a week, someone had been stealing little Mithu's milk. Every morning, the saucer was licked clean."),
    ('n2', 'narrator', 'On the fourth day, Tiger hid behind a sack, and saw the thief. Kaalu. The best hunter in the alley.'),
    ('t1', 'tiger', "It's not fair! Mithu's tiny, and always hungry. Kaalu doesn't even need it!"),
    ('t2', 'tiger', "So I'll punish him. Tomorrow, I'll push the big dustbin lid right on top of him. Clang!"),
    ('w2', 'whisker', 'The carpenter has used his chisel for forty years, and never cut himself. His apprentice picked it up once, and cut his own hand.'),
    ('n3', 'narrator', "Tiger didn't want to understand. Before sunrise, Tiger was on the ledge. Kaalu came. Tiger pushed."),
    ('n4', 'narrator', "The lid rolled, bounced off a pipe, and came clattering back. Right onto Tiger's own tail."),
    ('t3', 'tiger', "Don't say it."),
    ('n5', 'narrator', "Whisker didn't. He just made room."),
    ('t4', 'tiger', 'But then what do I do? Let him get away with it?'),
    ('w4', 'whisker', 'Nobody gets away with anything.'),
    ('w4b', 'whisker', "Heaven's net is very wide, little one. The holes look big. But nothing slips through. Watch."),
    ('n6', 'narrator', 'So Tiger watched. Nobody punished Kaalu. Nobody needed to.'),
    ('n6b', 'narrator', 'When Kaalu came to sit in the sun, the others drifted away.'),
    ('n6c', 'narrator', 'When the rain came, there was no room for him in the old blue drum.'),
    ('n7', 'narrator', 'Kaalu had more food than anyone. But he ate it alone.'),
    ('n8', 'narrator', 'On the fifth evening, Tiger found him under a dripping scooter, looking very small.'),
    ('t5', 'tiger', "There's room in the drum. But Mithu eats first. Mithu's saucer is Mithu's."),
    ('n9', 'narrator', 'Kaalu stared. Then, slowly, he nodded.'),
    ('n10', 'narrator', "The next morning, Kaalu sat by the tailor's door, while Mithu lapped up every drop."),
    ('t6', 'tiger', "I didn't punish him. But it all came right anyway."),
    ('w5', 'whisker', "Justice isn't paying back the hurt, little one. The saucer, to the kitten. The lonely cat, back in the drum."),
    ('w6', 'whisker', 'Justice puts things back where they belong.'),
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
SAUCER_AT = (455, 1425)
SAU = lambda **k: ('saucer', SAUCER_AT[0], SAUCER_AT[1], 0.95, k)
K_EAT = (545, 1432)                     # Kaalu at the saucer, facing left
LX, LY = 110, 1050                      # ledge (left end, top surface)
LEDGE = ('ledge', LX, LY, 1.0)
T_LEDGE = (168, LY + 4)
LCAM = (318, 1130, 1.72)
W_AT = (330, 1790)
T_BY_W = (640, 1780)
W_SIT = lambda **k: Actor('whisker', 'sit', at=W_AT, **k)
HOLE = (640, 1660)
DRUM_B, DRUM_F = ('drum_hole', HOLE[0], HOLE[1], 1.0), ('drum_lip', HOLE[0], HOLE[1], 1.0)
IN = lambda dx: (HOLE[0] + dx, HOLE[1] - 22)
SCOOT = (520, 1640)
DOOR = (935, 1500)
SAU2 = lambda **k: ('saucer', 800, 1560, 1.05, k)

# n4's length sets the timing of the rolling lid
_d4 = _voices.synth(EP.L['n4']['text'], 'narrator')[1]
D_ROLL = 0.4 + EXTRA_PRE + _d4 + 0.5 + EXTRA_POST
R0, R1, R2, R3 = 0.20 * D_ROLL, 0.42 * D_ROLL, 0.66 * D_ROLL, 0.74 * D_ROLL   # push, hits pipe, back at Tiger, flat
LID_X0, LID_XP, LID_X1 = 262, 300, 236


def lid_x(tl, d):
    if tl < R1:
        return lerp(LID_X0, LID_XP, smooth((tl - R0) / (R1 - R0)) ** 1.6)
    return lerp(LID_XP, LID_X1, min(max((tl - R1) / (R2 - R1), 0), 1))


def lid_y(tl, d):
    hop = math.sin(min(max((tl - R1) / (R2 - R1), 0), 1) * math.pi) * 46 if tl > R1 else 0
    return LY - hop


LID_ROLL = ('lid', lid_x, lid_y, 1.0, dict(rot=lambda tl, d: (lid_x(tl, d) - LID_X0) / 52,
                                           flat=lambda tl, d: smooth((tl - R2) / (R3 - R2))))

# ------------------------------------------------------------------ shots
EP.shot('title', dur=4.0, cam=move((540, 760, 1.02), (540, 940, 1.02)), music='intro', **NOPUD, rays=0.3,
        props_back=[SAU(milk=1.0)],
        actors=[Actor('whisker', 'curl', at=S['CARD'])])

EP.shot('empty', lines=['n1'], pre=0.5, post=0.7, music='sad', **NOPUD, cam=move((430, 1330, 1.9), (450, 1360, 2.3)),
        props_back=[SAU(milk=0.0)],
        actors=[Actor('mithu', 'walk', at=(120, 1450), to=(350, 1436), move=(0.3, 3.2), look=(0.7, 0.8), eye=0.9,
                      brows=-0.4, tilt=0.15)])

EP.shot('caught', lines=['n2'], pre=0.4, post=0.6, music='tension', **NOPUD,
        cam=move((420, 1340, 1.75), (470, 1350, 2.05)),
        props_back=[SAU(milk=ease(1.0, 0.0, 0.5, 6.0))], sfx=[(0.6, 'lap'), (2.4, 'lap')],
        props_front=[('sack', 235, 1475, 0.72)],
        actors=[Actor('tiger', 'sit', at=(292, 1408), look=(0.9, 0.3), mood='alert', brows=1.0, eye=1.0),
                Actor('kaalu', 'eat', at=K_EAT, face=-1)])

EP.shot('unfair', lines=['t1'], pre=0.3, post=0.4, music='calm', **NOPUD,
        cam=move((470, 1610, 1.6), (490, 1640, 1.8)),
        actors=[W_SIT(look=(0.6, 0.1), eye=0.55, smile=0.3),
                Actor('tiger', 'walk', at=(860, 1700), to=T_BY_W, move=(0, 1.5), brows=1.2, mood='alert', fur_spiky=0.8,
                      look=(-0.8, -0.1), tail=0.8)])

EP.shot('plan', lines=['t2'], pre=0.3, post=0.4, music='tension', **NOPUD,
        cam=move(frame_on(T_BY_W, 'tiger', zoom=2.5), frame_on(T_BY_W, 'tiger', zoom=2.9)),
        actors=[W_SIT(look=(0.6, 0.1), eye=0.5),
                Actor('tiger', 'sit', at=T_BY_W, look=(-0.6, -0.5), brows=1.3, mood='alert', smile=0.6,
                      paw_raise=lambda tl, d: 0.9 * smooth((tl - 3.2) / 0.5), tilt=lambda tl, d: 0.1 * math.sin(tl * 3))])

EP.shot('carpenter', lines=['w2'], pre=0.5, post=0.5, music='wise', **NOPUD,
        cam=move(frame_on(W_AT, 'whisker', zoom=2.2), frame_on(W_AT, 'whisker', zoom=2.5)),
        props_front=[('chisel', 440, 1505, 0.9, dict(a=lambda tl, d: smooth((tl - 0.8) / 0.8) * (1 - smooth((tl - (d - 0.9)) / 0.6))))],
        actors=[W_SIT(look=(0.5, -0.3), eye=0.5, smile=0.3), Actor('tiger', 'sit', at=T_BY_W, look=(-0.8, 0))])

EP.shot('ledge', lines=['n3'], pre=0.6, post=0.3, fade=True, music='tension', tod='dusk', card='Before sunrise',
        **NOPUD, cam=move((362, 1090, 1.5), LCAM), sfx=[(3.4, 'footsteps'), (5.6, 'lap')],
        props_back=[LEDGE, SAU(milk=1.0)], props_front=[('lid', LID_X0, LY, 1.0)],
        actors=[Actor('tiger', 'sit', at=T_LEDGE, scale=0.72, look=(0.7, 0.9), brows=1.2, mood='alert',
                      paw_raise=lambda tl, d: 0.9 * smooth((tl - (d - 1.6)) / 0.5)),
                Actor('kaalu', 'walk', at=(860, 1500), to=K_EAT, move=(3.0, 5.4), then='eat', swagger=1, tail_up=0.9)])

EP.shot('roll', lines=['n4'], pre=0.4, post=0.5, tod='dusk', **NOPUD,
        cam=move(LCAM, (300, 1115, 1.85), shake=0.25),
        sfx=[(R0, 'tap'), (R1, 'thud'), (R1 + 0.02, 'clang'), (R3 - 0.05, 'clang'), (R3 + 0.1, 'yowl')],
        props_back=[LEDGE, SAU(milk=0.6)], props_front=[LID_ROLL],
        actors=[Actor('tiger', 'sit', at=T_LEDGE, scale=0.72, mood='alert', tail=1.0,
                      look=lambda tl, d: (0.8, 0.6 if tl < R1 else -0.2),
                      brows=lambda tl, d: 1.2 if tl < R1 else -0.6,
                      fur_spiky=lambda tl, d: smooth((tl - R3 + 0.1) / 0.15),
                      mouth=lambda tl, d: 0.9 * smooth((tl - R3 + 0.05) / 0.12) * (1 - smooth((tl - R3 - 1.0) / 0.4)),
                      tilt=lambda tl, d: 0.18 * math.sin(tl * 22) * smooth((tl - R3) / 0.1), talk=False),
                Actor('kaalu', 'eat', at=K_EAT, face=-1)])

EP.shot('chaos', dur=2.9, tod='dusk', **NOPUD, cam=move((300, 1115, 1.85), (345, 1150, 1.6), shake=0.5),
        sfx=[(0.05, 'footsteps'), (0.5, 'meow'), (1.2, 'splash')],
        props_back=[LEDGE, SAU(milk=0.3, tip=ease(0, 1, 0.3, 0.9))],
        props_front=[('lid', LID_X1, LY, 1.0, dict(flat=1.0, rot=-0.5))],
        actors=[Actor('tiger', 'sit', at=T_LEDGE, scale=0.72, mood='alert', fur_spiky=1, brows=-0.8, look=(0.5, 0.6),
                      tail=1.0, mouth=lambda tl, d: 0.5 * abs(math.sin(tl * 9)) * (1 - smooth(tl / 2.2)),
                      tilt=lambda tl, d: 0.2 * math.sin(tl * 14) * (1 - smooth(tl / 2.6)), talk=False),
                Actor('kaalu', 'run', at=K_EAT, to=(1250, 1560), move=(0.1, 1.3), then=None),
                Actor('mithu', 'walk', at=(60, 1470), to=(330, 1440), move=(1.2, 2.8), look=(0.6, 0.7), brows=-0.5)])

EP.shot('dont', lines=['t3', 'n5'], pre=0.5, gap=0.6, post=0.6, fade=True, music='calm', tod='sunset', **NOPUD,
        cam=move((500, 1640, 1.6), (480, 1650, 1.85)),
        actors=[Actor('whisker', 'curl', at=S['CARD'], eye=0.5, eye_open_r=0.5, smile=0.5, head_lift=0.25),
                Actor('tiger', 'walk', at=(900, 1720), to=(650, 1785), move=(0, 2.6), look=(-0.5, 0.8), brows=-0.7,
                      tail=-0.6, tail_up=0.1, head_down=0.35, eye=0.7)])

EP.shot('whatdo', lines=['t4', 'w4'], pre=0.3, gap=0.7, post=0.5, tod='sunset', **NOPUD,
        cam=move((490, 1640, 1.9), (480, 1640, 2.1)),
        actors=[W_SIT(look=(0.7, 0.1), eye=0.5, smile=0.4),
                Actor('tiger', 'sit', at=T_BY_W, look=(-0.8, -0.2), brows=-0.5, tilt=0.2, head_dy=6, tail=-0.4)])


def net_cam(tl, d):
    k = smooth((tl - 1.2) / 4.0)
    a = frame_on(W_AT, 'whisker', zoom=2.1)
    b = (540, 800, 1.0)
    return tuple(lerp(a[i], b[i], k) for i in range(3))


EP.shot('net', lines=['w4b'], pre=0.6, post=1.2, fade=True, music='reveal', tod='night', **NOPUD, cam=FnCam(net_cam),
        props_front=[('star_net', 0, 0, 1.0, dict(a=lambda tl, d: smooth((tl - 2.6) / 4.5)))],
        actors=[W_SIT(look=(0.3, -0.9), eye=0.6, smile=0.5, head_dy=-6),
                Actor('tiger', 'sit', at=T_BY_W, look=(-0.2, -1.0), eye=1.0, brows=-0.3, head_dy=-8)])

EP.shot('word', lines=['n6'], pre=0.5, post=0.5, fade=True, music='calm', card='So Tiger watched', **NOPUD,
        cam=move((560, 1450, 1.35), (600, 1480, 1.6)), rays=0.3,
        actors=[Actor('megh', 'sit', at=(520, 1500), look=(0.8, 0.1), tilt=0.2, eye=0.8),
                Actor('bruno', 'sit', at=(690, 1510), look=(-0.8, 0.1), tilt=-0.15, eye=0.7, brows=0.5,
                      mouth=lambda tl, d: 0.4 * abs(math.sin(tl * 6)) * (1 if 3 < tl < 6 else 0)),
                Actor('tiger', 'sit', at=(300, 1640), look=(0.7, -0.4), eye=0.9),
                Actor('kaalu', 'walk', at=(1250, 1500), to=(840, 1395), move=(1.0, 5.5), then='sit', swagger=1, tail_up=0.9)])

EP.shot('sun', lines=['n6b'], pre=0.4, post=0.7, **NOPUD, cam=move((560, 1420, 1.5), (560, 1440, 1.7)), rays=0.5,
        actors=[Actor('kaalu', 'walk', at=(880, 1470), to=(560, 1500), move=(0, 1.6), look=(0, 0.2),
                      brows=lambda tl, d: -0.6 * smooth((tl - 3.5) / 1), eye=0.9),
                Actor('megh', 'walk', at=(420, 1510), to=(-120, 1560), move=(2.2, 5.0), then=None),
                Actor('bruno', 'walk', at=(700, 1520), to=(1250, 1600), move=(2.6, 5.6), then=None, tail_up=0.6)])

EP.shot('rain', lines=['n6c'], pre=0.4, post=0.8, music='sad', tod='dusk', rain=True, tint=(0.8, 0.86, 1.0), **NOPUD,
        cam=move((600, 1520, 1.45), (660, 1540, 1.58)), sfx=[(0.5, 'drips')],
        props_back=[DRUM_B],
        props_front=[DRUM_F, ('rainfall', 0, 0, 1.0)],
        actors=[Actor('whisker', 'sit', at=IN(-70), scale=0.5, look=(0.6, 0.1), eye=0.5),
                Actor('bruno', 'sit', at=IN(48), scale=0.46, look=(0.8, 0.2), eye=0.6, brows=0.6),
                Actor('megh', 'sit', at=IN(-8), scale=0.5, look=(0.8, 0.3), eye=0.6),
                Actor('tiger', 'sit', at=IN(100), scale=0.5, look=(0.8, 0.3), eye=0.9, brows=-0.3),
                Actor('kaalu', 'sit', at=(890, 1690), look=(-0.8, -0.1), brows=-0.8, eye=0.7, head_dy=10, tail=-0.5)])

EP.shot('alone', lines=['n7'], pre=0.5, post=1.0, tod='sunset', **NOPUD, cam=move((540, 1250, 1.25), (540, 1150, 1.0)),
        props_back=[('fish', 500, 1508, 1.0), ('fish', 430, 1520, 0.8), ('fish', 590, 1524, 0.8)],
        actors=[Actor('kaalu', 'eat', at=(590, 1500), face=-1)])

EP.shot('scooter', lines=['n8'], pre=0.6, post=0.6, fade=True, tod='night', rain=True, card='The fifth evening',
        **NOPUD, cam=move((520, 1480, 1.35), (540, 1520, 1.8)), sfx=[(1.0, 'drips'), (5.0, 'footsteps')],
        props_back=[('scooter', SCOOT[0], SCOOT[1], 1.25)],
        props_front=[('scooter', SCOOT[0], SCOOT[1], 1.25, dict(part='front')), ('rainfall', 0, 0, 1.0)],
        actors=[Actor('kaalu', 'curl', at=(545, 1648), scale=0.55, eye=0.6, head_lift=0.15, look=(0.3, 0.4)),
                Actor('tiger', 'walk', at=(1200, 1740), to=(800, 1730), move=(4.6, 7.4), look=(-0.8, 0), tail_up=0.3)])

EP.shot('offer', lines=['t5'], pre=0.5, post=0.5, music='wise', tod='night', rain=True, **NOPUD,
        cam=move(frame_on((800, 1730), 'tiger', zoom=2.2), frame_on((800, 1730), 'tiger', zoom=2.5)),
        props_back=[('scooter', SCOOT[0], SCOOT[1], 1.25)],
        props_front=[('scooter', SCOOT[0], SCOOT[1], 1.25, dict(part='front')), ('rainfall', 0, 0, 1.0, dict(a=0.8))],
        actors=[Actor('kaalu', 'curl', at=(545, 1648), scale=0.55, eye=0.8, head_lift=0.4, look=(0.8, 0)),
                Actor('tiger', 'sit', at=(800, 1730), look=(-0.8, -0.1), brows=0.2, smile=0.3, tail=-0.5)])

EP.shot('nod', lines=['n9'], pre=0.4, post=0.9, tod='night', rain=True, **NOPUD,
        cam=move((560, 1560, 2.3), (560, 1560, 2.6)),
        props_back=[('scooter', SCOOT[0], SCOOT[1], 1.25)],
        props_front=[('scooter', SCOOT[0], SCOOT[1], 1.25, dict(part='front')), ('rainfall', 0, 0, 1.0, dict(a=0.8))],
        actors=[Actor('kaalu', 'curl', at=(545, 1648), scale=0.55, eye=1.0, look=(0.8, 0),
                      head_lift=lambda tl, d: 0.55 - 0.4 * math.sin(smooth((tl - 2.6) / 1.6) * math.pi))])

EP.shot('restored', lines=['n10'], pre=0.6, post=0.9, fade=True, music='reveal', card='The next morning', **NOPUD,
        rays=0.45, cam=move((715, 1420, 1.5), (780, 1450, 1.85)), sfx=[(1.2, 'lap'), (3.4, 'lap'), (5.6, 'lap')],
        props_back=[SAU2(milk=ease(1.0, 0.0, 0.8, 7.5))],
        actors=[Actor('kaalu', 'sit', at=DOOR, look=(-0.7, 0.5), eye=0.8, smile=0.4, brows=-0.2),
                Actor('mithu', 'eat', at=(720, 1568), face=1)])

EP.shot('report', lines=['t6'], pre=0.4, post=0.5, fade=True, music='finale', tod='sunset', **NOPUD,
        cam=move((500, 1640, 1.7), (490, 1640, 1.9)),
        actors=[W_SIT(look=(0.7, 0.1), eye=0.5, smile=0.5),
                Actor('tiger', 'sit', at=T_BY_W, look=(-0.8, -0.2), smile=0.8, eye=1.0, tilt=0.15, tail=-0.4)])

EP.shot('belong', lines=['w5'], pre=0.4, post=0.9, tod='sunset', **NOPUD,
        cam=move(frame_on(W_AT, 'whisker', zoom=2.6), frame_on(W_AT, 'whisker', zoom=2.25)),
        actors=[W_SIT(look=(0.6, 0.1), eye=0.45, smile=0.6), Actor('tiger', 'sit', at=T_BY_W, look=(-0.8, 0), smile=0.6)])

EP.shot('end', lines=['w6'], pre=0.6, post=3.5, tod='sunset', **NOPUD, cam=move((640, 1470, 1.3), (640, 1480, 1.4)),
        props_back=[DRUM_B], props_front=[DRUM_F],
        actors=[Actor('kaalu', 'sit', at=IN(-62), scale=0.52, look=(0.5, 0.2), eye=0.8, smile=0.5),
                Actor('mithu', 'sit', at=IN(22), scale=0.56, look=(0, 0.1), eye=0.9, smile=0.8),
                Actor('tiger', 'sit', at=IN(96), scale=0.52, look=(-0.6, 0.1), eye=0.9, smile=0.7)])

# Keep the reel comfortably under Instagram's three minutes: trim this episode's own padding a little
# (the framework's standard pauses between lines stay as they are).
for _s in EP.shots:
    if _s.name not in ('end', 'net', 'roll', 'title', 'chaos'):
        _s.post = max(0.15, _s.post - 0.3)
        _s.pre = max(0.25, _s.pre - 0.1)
