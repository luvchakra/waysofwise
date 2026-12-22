"""The Ways of Superstitions, Season 1, Episode 6: Don't Sleep Facing North (head to the north, magnets and blood).

Self-contained: the bedroom set, the lying-in-bed drawing, the phone close-up, six Lab boards, two new SFX and the
new Hindi words are registered from this file, so the shared framework stays untouched.
"""
import math
import numpy as np
from wos.engine import *
from wos import scisets, hindi, score
from wos.scisets import chalk_line, ctext, CHALK, _rng, _text
from wos.people import PEOPLE, PAPPU, person, body_metrics

# ---------------------------------------------------------------- new Hindi words (everyday pronunciation)
hindi.WORDS.update({'suno': 'सुनो', 'meri': 'मेरी', 'kamar': 'कमर', 'vastu': 'वास्तु', 'pakka': 'पक्का'})

# ---------------------------------------------------------------- Pappu in his night vest (white baniyan, striped pyjama)
PEOPLE['pappu_vest'] = dict(PAPPU, top='#f3f0e6', top_shade='#d8d2c2', top_print='#d8d2c2', check=False, pen=False,
                            bottom='#5b6f9a', bottom_shade='#44557a')
CAST['pappu_vest'] = dict(CAST['pappu'])

# ---------------------------------------------------------------- new SFX: a heavy wooden bed scraping, phone buzz
_sfx_orig = score.Mix.sfx_at


def _sfx(self, t, name):
    r = self.rng
    SR = score.SR
    if name == 'scrape':      # wooden bed legs dragged on a tiled floor, about 1.4 s of juddering scrapes
        for k in range(4):
            m = int(0.32 * SR); tm = np.arange(m) / SR
            judder = 0.55 + 0.45 * np.sign(np.sin(2 * np.pi * (38 + 8 * k) * tm))
            s = score.lp(r.standard_normal(m), 700 + 150 * k) * judder * np.sin(np.pi * tm / 0.32) ** 0.6
            s += np.sin(2 * np.pi * np.cumsum(180 + 60 * np.sin(tm * 40)) / SR) * 0.25 * np.sin(np.pi * tm / 0.32)
            self.add(self.sfx, t + k * 0.36, s, 0.22)
    elif name == 'buzz':      # phone vibrating twice
        for k in range(2):
            m = int(0.35 * SR); tm = np.arange(m) / SR
            s = np.sign(np.sin(2 * np.pi * 150 * tm)) * score.adsr(m, 0.01, 0.1, 0.9, 0.05)
            self.add(self.sfx, t + k * 0.5, score.lp(s, 900), 0.05)
    else:
        _sfx_orig(self, t, name)


score.Mix.sfx_at = _sfx

# ---------------------------------------------------------------- episode
EP = Episode(
    id='wos06', title="Don't Sleep Facing North", subtitle='The Ways of Superstitions · Episode 6',
    nugget="Your bed is not a compass. Snore any way you like!",
    nugget_sub="Kaalu's Rule #6. Ask for the measurement.",
    source='', tod='morning', rain=False, seed=16,
    quotes=[("Earth's magnetic field is about 25 to 65 microtesla. A hospital MRI scanner is 1.5 to 3 tesla, "
             "tens of thousands of times stronger.", "World Magnetic Model (NOAA / BGS); MRI scanner field strengths"),
            ("The iron in blood is held inside haemoglobin. Blood is not pulled by a magnet like an iron nail.",
             "L. Pauling & C. Coryell, PNAS 1936, the magnetic properties of haemoglobin")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu_vest', "[scared]Hey Bhagwan... [shock]Arre baap re! North! My head was facing north!"),
    ('k1', 'kaalu', "[sarcastic]Two a.m. [neutral]The sound of science... [sarcastic]being ignored."),
    ('p2', 'pappu_vest', "[excited]Suno, suno! Earth's magnetic field pulls the iron in your blood... to your brain! "
                         "[shock]Headache! Stroke! [sure]Even NASA says!"),
    ('t1', 'tara', "[curious]Chacha... [question]how do we know?"),
    ('p3', 'pappu_vest', "[upset]Arre, it's tested over generations! [sure]And it came on WhatsApp. Pakka!"),
    ('k2', 'kaalu', "[sarcastic]Ah yes. The world's most famous science journal."),
    ('k3', 'kaalu', "Earth's magnetic field is real. [sure]It moves a compass needle."),
    ('k4', 'kaalu', "[sarcastic]But it's weak. Really, really weak."),
    ('k5', 'kaalu', "A fridge magnet is about a hundred times stronger."),
    ('k6', 'kaalu', "[surprised]And a hospital MRI machine? [excited]Tens of thousands of times stronger!"),
    ('k7', 'kaalu', "Millions of people lie inside one every year... in every direction. "
                    "[sure]Their blood doesn't rush anywhere."),
    ('k8', 'kaalu', "The iron in your blood sits locked inside a molecule called haemoglobin. "
                    "[sarcastic]It doesn't behave like an iron nail."),
    ('k9', 'kaalu', "[surprised]And the field passes through you whichever way you lie. "
                    "[sarcastic]Turning the bed doesn't switch it off."),
    ('d1', 'dadi', "[kind]Arre beta, different families give different reasons."),
    ('d2', 'dadi', "Vastu... old customs about the dead... [sarcastic]or simply which wall had the window."),
    ('k10', 'kaalu', "The magnet part came much later. Someone glued science-sounding words onto an old custom... "
                     "to make it sound modern. [sure]Watch out for that trick."),
    ('k11', 'kaalu', "[sarcastic]Next morning. He turned the whole bed around... and then slept upside down anyway. "
                     "[sure]Head to the north."),
    ('p4', 'pappu_vest', "[joy]Arre wah! My head is fine! [shock]But meri kamar... [upset]Uff! My back!"),
    ('k12', 'kaalu', "[sarcastic]The only injury: from moving a wooden bed at two a.m."),
    ('p5', 'pappu_vest', "[upset]Kaalu!"),
    ('k13', 'kaalu', "[sarcastic]Nope. Not me this time."),
    ('k14', 'kaalu', "Kaalu's Rule number six. Science-y words don't make a claim science. [sure]Ask for the measurement."),
    ('k15', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])
EP.L['k8']['say'] = EP.L['k8']['say'].replace('haemoglobin', 'heemoglobin')   # caption keeps the Indian/British spelling


# ================================================================ the bedroom (night or morning)
def _fan(ctx, x, y, t, spin):
    ctx.rectangle(x - 6, y - 140, 12, 120)
    fill_stroke(ctx, '#8a8a8a', 3, LINE)
    ang = t * spin
    for k in range(3):
        a = ang + k * 2 * math.pi / 3
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(1, 0.22)
        ctx.rotate(a)
        ctx.move_to(20, -18); ctx.line_to(230, -30); ctx.line_to(240, 0); ctx.line_to(230, 30); ctx.line_to(20, 18)
        ctx.close_path()
        ctx.restore()
        fill_stroke(ctx, '#c9c2b4', 3, LINE)
    ellipse(ctx, x, y, 40, 18)
    fill_stroke(ctx, '#9a9184', 3, LINE)


def bedroom(ctx, t, night=1.0, lamp=1.0, fan=1.0, **kw):
    n = night
    # wall with a plaster gradient
    ctx.rectangle(-400, -600, W + 800, 2100)
    ctx.set_source(lin_grad(0, 0, 0, 1500, [(0, mix('#efe3c8', '#262c4e', n)), (1, mix('#e2cfa8', '#353a60', n))]))
    ctx.fill()
    r = _rng(66)
    for _ in range(40):
        x, y = r.uniform(-200, W + 200), r.uniform(-100, 1450)
        ctx.set_source(rad_grad(x, y, 1, r.uniform(40, 140), [(0, (0, 0, 0, 0.035)), (1, (0, 0, 0, 0))]))
        ctx.paint()
    # skirting + tiled floor
    ctx.rectangle(-400, 1480, W + 800, 30)
    setc(ctx, mix('#b08660', '#3d3550', n)); ctx.fill()
    ctx.rectangle(-400, 1510, W + 800, 1000)
    ctx.set_source(lin_grad(0, 1510, 0, 2000, [(0, mix('#d9c3a0', '#3e3a58', n)), (1, mix('#c8ad86', '#2e2b45', n))]))
    ctx.fill()
    setc(ctx, (0, 0, 0, 0.12)); ctx.set_line_width(3)
    for k in range(-6, 14):
        ctx.move_to(540 + k * 120 - 300, 1510); ctx.line_to(540 + (k - 4.5) * 300, 2100)
    for y in (1570, 1660, 1780, 1940):
        ctx.move_to(-400, y); ctx.line_to(W + 400, y)
    ctx.stroke()
    # the window with an iron grille (left wall)
    wx0, wy0, wx1, wy1 = 110, 520, 430, 900
    ctx.rectangle(wx0, wy0, wx1 - wx0, wy1 - wy0)
    if n > 0.5:
        ctx.set_source(lin_grad(0, wy0, 0, wy1, [(0, '#0b1230'), (1, '#2a3266')]))
    else:
        ctx.set_source(lin_grad(0, wy0, 0, wy1, [(0, '#8cc3ec'), (1, '#fff1cf')]))
    ctx.fill()
    if n > 0.5:
        for k in range(14):
            sx, sy = wx0 + 20 + (k * 53) % 290, wy0 + 20 + (k * 89) % 340
            ellipse(ctx, sx, sy, 2.5, 2.5)
            setc(ctx, (1, 1, 0.9, 0.5 + 0.4 * math.sin(t * 3 + k))); ctx.fill()
        ellipse(ctx, 340, 610, 40, 40); setc(ctx, '#fff4d0'); ctx.fill()
        ellipse(ctx, 356, 600, 36, 36); setc(ctx, '#0f1736'); ctx.fill()   # crescent
    else:
        ellipse(ctx, 330, 640, 50, 50); setc(ctx, (1, 0.95, 0.7, 0.9)); ctx.fill()
    setc(ctx, LINE); ctx.set_line_width(5)
    for k in range(1, 5):
        ctx.move_to(wx0 + k * (wx1 - wx0) / 5, wy0); ctx.line_to(wx0 + k * (wx1 - wx0) / 5, wy1)
    ctx.move_to(wx0, (wy0 + wy1) / 2); ctx.line_to(wx1, (wy0 + wy1) / 2)
    ctx.stroke()
    ctx.rectangle(wx0, wy0, wx1 - wx0, wy1 - wy0)
    setc(ctx, mix('#8a5a2e', '#3a2a3a', n * 0.6)); ctx.set_line_width(18); ctx.stroke()
    ctx.rectangle(wx0 - 30, wy1, wx1 - wx0 + 60, 26)   # sill
    fill_stroke(ctx, mix('#a26a36', '#4a3448', n * 0.6), 4, LINE)
    if n < 0.5:   # morning sunbeam
        poly(ctx, [(wx0, wy0), (wx1, wy0), (wx1 + 500, 1900), (wx0 + 200, 1900)])
        setc(ctx, (1, 0.95, 0.75, 0.12)); ctx.fill()
    # the paper sign Pappu taped up: NORTH, with an arrow pointing left
    ctx.save(); ctx.translate(640, 640); ctx.rotate(-0.06)
    ctx.rectangle(-120, -60, 240, 120)
    fill_stroke(ctx, mix('#fbf6e8', '#8a8aa8', n * 0.55), 3, LINE)
    _text(ctx, '<- NORTH', 0, 18, 46, (0.75, 0.12, 0.12), font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
    for dx in (-110, 110):
        ctx.rectangle(dx - 18, -70, 36, 16); setc(ctx, (0.9, 0.85, 0.6, 0.8)); ctx.fill()
    ctx.restore()
    # wall calendar
    ctx.rectangle(820, 520, 150, 190)
    fill_stroke(ctx, mix('#fbf6e8', '#8a8aa8', n * 0.55), 3, LINE)
    ctx.rectangle(820, 520, 150, 60); setc(ctx, mix('#d8553a', '#6a3a4a', n * 0.5)); ctx.fill()
    setc(ctx, (0, 0, 0, 0.3))
    for i in range(4):
        for j in range(5):
            ctx.rectangle(835 + j * 27, 600 + i * 26, 16, 12)
    ctx.fill()
    # ceiling fan
    _fan(ctx, 540, 260, t, 9 * fan)
    # bedside table + lamp (right)
    ctx.rectangle(900, 1500, 160, 300)
    fill_stroke(ctx, mix('#9a6436', '#4a3040', n * 0.6), 4, LINE)
    ctx.rectangle(900, 1500, 160, 30); fill_stroke(ctx, mix('#b07a44', '#5a3a48', n * 0.6), 4, LINE)
    ctx.rectangle(972, 1380, 16, 120); fill_stroke(ctx, '#6a5a4a', 3, LINE)
    poly(ctx, [(920, 1390), (1040, 1390), (1010, 1290), (950, 1290)])
    fill_stroke(ctx, '#f3d58a' if lamp > 0.5 else '#e8d7b0', 4, LINE)
    if lamp > 0.01 and n > 0.3:
        ctx.set_source(rad_grad(980, 1360, 10, 700, [(0, (1, 0.85, 0.5, 0.45 * lamp * n)), (1, (1, 0.8, 0.4, 0))]))
        ctx.paint()


def bed(ctx, x, y, sc=1.0, t=0.0, pillow=1, sheet=True):
    """A wooden bed seen from the side. (x, y) = centre of the floor line under it. pillow: -1 left end, +1 right."""
    L, legh = 820 * sc, 150 * sc
    top = y - legh - 110 * sc
    # headboard at the pillow end, footboard at the other
    for end, h in ((pillow, 330), (-pillow, 190)):
        ex = x + end * (L / 2 - 20 * sc)
        ctx.rectangle(ex - 22 * sc, y - legh - 110 * sc - h * sc, 44 * sc, h * sc + 110 * sc + legh)
        ctx.set_source(lin_grad(ex - 22 * sc, 0, ex + 22 * sc, 0, [(0, '#8c5a2e'), (1, '#5e3a1e')]))
        ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5 * sc); ctx.stroke()
        ellipse(ctx, ex, y - legh - 110 * sc - h * sc, 30 * sc, 14 * sc)
        fill_stroke(ctx, '#a26a36', 4 * sc, LINE)
    # mattress
    ctx.rectangle(x - L / 2 + 20 * sc, top, L - 40 * sc, 70 * sc)
    fill_stroke(ctx, '#f1ead8', 4 * sc, LINE)
    if sheet:
        ctx.rectangle(x - L / 2 + 20 * sc, top + 10 * sc, L - 40 * sc, 60 * sc)
        setc(ctx, (0.55, 0.72, 0.9, 0.55)); ctx.fill()
    # pillow
    px = x + pillow * (L / 2 - 120 * sc)
    ellipse(ctx, px, top - 20 * sc, 90 * sc, 34 * sc)
    fill_stroke(ctx, '#fbf8f0', 4 * sc, LINE)
    return top


def bed_front(ctx, x, y, sc=1.0):
    L, legh = 820 * sc, 150 * sc
    ctx.rectangle(x - L / 2 + 10 * sc, y - legh - 40 * sc, L - 20 * sc, 50 * sc)
    ctx.set_source(lin_grad(0, y - legh - 40 * sc, 0, y - legh + 10 * sc, [(0, '#a26a36'), (1, '#6e4524')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5 * sc); ctx.stroke()
    for end in (-1, 1):
        ctx.rectangle(x + end * (L / 2 - 40 * sc) - 18 * sc, y - legh, 36 * sc, legh)
        fill_stroke(ctx, '#6e4524', 4 * sc, LINE)


def bed_prop(ctx, x, y, sc, t=0.0, pillow=1, **kw):
    bed(ctx, x, y, sc, t, pillow)
    bed_front(ctx, x, y, sc)


def phone_glow(ctx, x, y, sc, t=0.0, **kw):
    """Pappu's phone, face up on the mattress, glowing."""
    ctx.set_source(rad_grad(x, y, 4, 160 * sc, [(0, (0.7, 0.9, 1, 0.5)), (1, (0.6, 0.8, 1, 0))]))
    ctx.arc(x, y, 160 * sc, 0, 2 * math.pi); ctx.fill()
    ctx.rectangle(x - 40 * sc, y - 10 * sc, 80 * sc, 16 * sc)
    fill_stroke(ctx, '#bfe6ff', 3, LINE)


scisets.SETS['bedroom'] = (bedroom, None)
from wos.sets import PROPS
PROPS['bed'] = bed_prop
PROPS['phone'] = phone_glow


def lying(ctx, key, hx, y, s, t, mouth=0.0, eye=1.0, expr='neutral', arms='down', look=(0, 0)):
    """Draw a person lying on their back, head at x=hx (left), body along +x, centred on height y."""
    P = PEOPLE[key]
    m = body_metrics(P, 0, 0, s, t)
    d = -m['head_y']          # distance from feet to the head centre
    fx = hx + d               # feet x so the head lands on hx
    ctx.save()
    ctx.translate(fx, y)
    ctx.rotate(-math.pi / 2)  # head to the left
    person(ctx, P, 0, 0, s, t, eye_open=eye, mouth=mouth, expr=expr, arms=arms, look=look, talk_bob=0.2)
    ctx.restore()


def blanket(ctx, x0, x1, y, sc=1.0, t=0.0, breathe=1.0):
    b = 6 * math.sin(t * 2.2) * breathe
    ctx.move_to(x0, y + 60 * sc)
    ctx.curve_to(x0 + 20, y - 110 * sc - b, x0 + 260 * sc, y - 130 * sc - b, x0 + 380 * sc, y - 95 * sc - b * 0.5)
    ctx.curve_to(x1 - 200 * sc, y - 70 * sc, x1 - 40 * sc, y - 90 * sc, x1, y - 50 * sc)
    ctx.line_to(x1 + 10, y + 90 * sc)
    ctx.line_to(x0 - 10, y + 90 * sc)
    ctx.close_path()
    ctx.set_source(lin_grad(0, y - 130 * sc, 0, y + 90 * sc, [(0, '#e0694f'), (1, '#a83c30')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5 * sc); ctx.stroke()
    setc(ctx, (1, 0.85, 0.4, 0.6)); ctx.set_line_width(4 * sc)   # block-print border
    ctx.move_to(x0 + 10, y + 70 * sc); ctx.line_to(x1, y + 70 * sc); ctx.stroke()
    for k in range(int((x1 - x0) / 60)):
        ellipse(ctx, x0 + 40 + k * 60, y + 20 * sc, 9 * sc, 9 * sc)
        setc(ctx, (1, 0.85, 0.4, 0.55)); ctx.fill()


def sleeping_scene(eye, expr, mouth_on=True, zs=True):
    """fx: the bed with Pappu lying in it, upside down (head at the foot end, on the left = north)."""
    def fx(ctx, tl, tg, d):
        x, y, sc = 560, 1800, 1.0
        top = bed(ctx, x, y, sc, tg, pillow=1)   # the pillow is on the right: he did turn the bed
        mouth = EP.mouth('pappu_vest', tg) if mouth_on else 0.0
        lying(ctx, 'pappu_vest', 260, top - 40, 0.95, tg, mouth=mouth, eye=V(eye, tl, d), expr=V(expr, tl, d),
              arms='down', look=(0, -0.3))
        blanket(ctx, 360, 930, top - 10, 1.0, tg)
        bed_front(ctx, x, y, sc)
        if zs and V(eye, tl, d) < 0.3:
            for k in range(3):
                ph = (tg * 0.6 + k / 3) % 1
                ctext(ctx, 'z' if k % 2 else 'Z', 300 + ph * 90 + k * 10, top - 260 - ph * 260, 50 + 30 * ph, 1 - ph,
                      col=(0.95, 0.95, 1.0))
    return fx


# ================================================================ the phone close-up (the forward)
def phone_set(ctx, t, **kw):
    ctx.rectangle(-600, -800, W + 1200, H + 1600)
    ctx.set_source(rad_grad(540, 1300, 50, 1600, [(0, '#2e3460'), (1, '#0d1024')]))
    ctx.fill()
    for (bx, by, br) in ((180, 500, 120), (930, 820, 90), (820, 1750, 140)):
        ctx.set_source(rad_grad(bx, by, 1, br, [(0, (1, 0.8, 0.5, 0.18)), (1, (1, 0.8, 0.5, 0))]))
        ctx.paint()


def phone_fx(ctx, tl, tg, d):
    bob = 6 * math.sin(tg * 1.3)
    ctx.save()
    ctx.translate(540, 1200 + bob)
    ctx.rotate(-0.04)
    # glow
    ctx.set_source(rad_grad(0, 0, 100, 700, [(0, (0.6, 0.85, 1, 0.25)), (1, (0.6, 0.85, 1, 0))]))
    ctx.arc(0, 0, 700, 0, 2 * math.pi); ctx.fill()
    pw, ph = 300, 520
    _rrect(ctx, -pw, -ph, 2 * pw, 2 * ph, 60)
    fill_stroke(ctx, '#1b1b22', 8, LINE)
    _rrect(ctx, -pw + 22, -ph + 60, 2 * pw - 44, 2 * ph - 110, 20)
    setc(ctx, '#e9e2d6'); ctx.fill()
    # chat header
    ctx.rectangle(-pw + 22, -ph + 60, 2 * pw - 44, 110)
    setc(ctx, '#2f7d6d'); ctx.fill()
    ellipse(ctx, -pw + 90, -ph + 115, 34, 34); setc(ctx, '#f0c36a'); ctx.fill()
    _text(ctx, 'Family Gyaan Group', -pw + 140, -ph + 128, 40, (1, 1, 1), font='Kalam', anchor='l', weight=cairo.FONT_WEIGHT_BOLD)
    # the message bubble
    bx0, by0 = -pw + 50, -ph + 210
    _rrect(ctx, bx0, by0, 2 * pw - 100, 720, 24)
    fill_stroke(ctx, '#fffdf7', 3, (0.6, 0.6, 0.6))
    _text(ctx, '>> Forwarded many times', bx0 + 24, by0 + 46, 28, (0.5, 0.5, 0.5), font='Kalam', anchor='l')
    rows = [('URGENT!!! SHARE NOW', (0.85, 0.1, 0.1), 46, 0.3),
            ('Never sleep with head', (0.1, 0.1, 0.1), 40, 0.9),
            ('to NORTH!!', (0.1, 0.1, 0.1), 40, 1.2),
            ("Earth's MAGNET pulls", (0.1, 0.1, 0.1), 40, 2.2),
            ('IRON in blood to BRAIN', (0.1, 0.1, 0.1), 40, 2.6),
            ('Headache! Stroke!!', (0.75, 0.2, 0.1), 42, 4.4),
            ('NASA CONFIRMED', (0.85, 0.1, 0.1), 50, 5.6),
            ('Forward to 10 people', (0.3, 0.3, 0.3), 34, 6.2)]
    y = by0 + 110
    for txt, col, sz, ts in rows:
        a = smooth((tl - ts) / 0.3)
        if a > 0.01:
            _text(ctx, txt, 0, y, sz, col, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=a)
        y += sz * 1.55 if sz > 36 else 60
    # warning triangles beside NASA CONFIRMED
    a = smooth((tl - 5.6) / 0.3)
    for dx in (-245, 245):
        poly(ctx, [(dx, by0 + 560 - 40), (dx - 30, by0 + 560 + 14), (dx + 30, by0 + 560 + 14)])
        setc(ctx, (0.98, 0.78, 0.1, a)); ctx.fill_preserve(); setc(ctx, (0.2, 0.1, 0.05, a)); ctx.set_line_width(3); ctx.stroke()
        _text(ctx, '!', dx, by0 + 560 + 8, 34, (0.2, 0.1, 0.05), font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=a)
    ctx.restore()
    # Pappu's thumb on the side of the phone
    ellipse(ctx, 840, 1420 + bob, 70, 110)
    fill_stroke(ctx, PAPPU['skin'], 5, LINE)
    # the red stamp: (it did not)
    k = smooth((tl - 7.0) / 0.25)
    if k > 0.01:
        ctx.save()
        ctx.translate(540, 1080)
        ctx.rotate(-0.18)
        sc = 1.6 - 0.6 * k
        ctx.scale(sc, sc)
        _rrect(ctx, -250, -70, 500, 140, 18)
        setc(ctx, (0.85, 0.12, 0.12, 0.9 * k)); ctx.set_line_width(10); ctx.stroke()
        _text(ctx, '(it did not)', 0, 22, 70, (0.85, 0.12, 0.12), font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=k)
        ctx.restore()


def _rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


scisets.SETS['phone'] = (phone_set, None)

# ================================================================ Kaalu's Lab boards
YEL, BLU, RED, GRN = (0.98, 0.86, 0.45), (0.6, 0.85, 0.95), (1, 0.6, 0.5), (0.6, 0.95, 0.6)


def _circle(ctx, x, y, r, a, col=CHALK, w=6):
    if a <= 0.01:
        return
    ctx.new_sub_path()
    ctx.arc(x, y, r, 0, 2 * math.pi * min(a, 1))
    setc(ctx, col[:3] + (0.9 * min(a, 1),)); ctx.set_line_width(w); ctx.stroke()


def board_compass(ctx, t, k):
    ctext(ctx, 'EARTH IS A MAGNET', 540, 420, 64, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    cx, cy = 540, 820
    _circle(ctx, cx, cy, 170, a, BLU, 7)
    # continents scribble
    chalk_line(ctx, [(470, 730), (520, 700), (560, 760), (520, 820), (480, 800)], a, 5, GRN)
    chalk_line(ctx, [(580, 860), (640, 840), (650, 920), (600, 940)], a, 5, GRN)
    ctext(ctx, 'N', cx, cy - 190, 44, a, col=RED)
    ctext(ctx, 'S', cx, cy + 230, 44, a)
    # field loops on both sides
    b = smooth(k * 5 - 1.2)
    for i, w in enumerate((260, 340, 420)):
        for side in (-1, 1):
            pts = [(cx + side * math.sin(u) * w * (0.4 + 0.6 * math.sin(u)), cy - math.cos(u) * (170 + 60 * i))
                   for u in [j / 30 * math.pi for j in range(31)]]
            chalk_line(ctx, pts, b, 4, BLU, 0.7)
    # the compass
    c = smooth(k * 5 - 2.4)
    qx, qy = 540, 1300
    _circle(ctx, qx, qy, 130, c, CHALK, 7)
    for i, lab in enumerate('NESW'):
        ang = i * math.pi / 2
        ctext(ctx, lab, qx + math.sin(ang) * 95, qy - math.cos(ang) * 95 + 14, 34, c)
    wob = 0.25 * math.sin(t * 5) * math.exp(-max(0, (k * 5 - 2.4)) * 0.6) + 0.04 * math.sin(t * 2.3)
    chalk_line(ctx, [(qx - math.sin(wob) * -80, qy - math.cos(wob) * 80), (qx, qy)], c, 10, RED)
    chalk_line(ctx, [(qx, qy), (qx - math.sin(wob) * 80, qy + math.cos(wob) * 80)], c, 10)
    ctext(ctx, 'moves a compass needle', 540, 1490, 48, c, col=YEL)
    ctext(ctx, '...but it is WEAK', 540, 1600, 62, smooth(k * 5 - 3.8), col=RED)


def board_bars(ctx, t, k):
    ctext(ctx, 'HOW STRONG IS THE PULL?', 540, 420, 58, smooth(k * 6))
    base = 1330
    chalk_line(ctx, [(140, base), (940, base)], smooth(k * 6 - 0.3), 6)
    bars = [('Earth', 'tiny', 250, 6, 0.4, BLU), ('Fridge magnet', 'about 100x', 540, 70, 1.6, YEL),
            ('Hospital MRI', 'about 50,000x!', 830, 760, 3.2, RED)]
    for name, sub, x, h, t0, col in bars:
        g = smooth(k * 6 - t0)
        if g <= 0.01:
            continue
        top = base - max(h * smooth(k * 6 - t0 - 0.3), 3)
        if h > 500:   # the MRI bar shoots off the top of the board
            top = base - h * smooth((k * 6 - t0 - 0.3) / 1.3)
        chalk_line(ctx, [(x - 70, base), (x - 70, top), (x + 70, top), (x + 70, base)], g, 7, col)
        for j in range(int((base - top) / 26)):   # chalk hatching
            yy = base - 14 - j * 26
            chalk_line(ctx, [(x - 66, yy), (x + 66, yy - 16)], g, 3, col, 0.5)
        ctext(ctx, name, x, base + 60, 40, g)
        ctext(ctx, sub, x, base + 110, 40, g, col=col)
        if h > 500 and top < 640:
            ctext(ctx, 'off the board!', 830, 560, 40, smooth(k * 6 - t0 - 1.4), col=RED)
            chalk_line(ctx, [(830, 640), (830, 520), (800, 550)], smooth(k * 6 - t0 - 1.4), 6, RED)
    if bars[0]:
        e = smooth(k * 6 - 0.9)
        chalk_line(ctx, [(250, base - 30), (250, base - 160)], e, 4, BLU)
        ctext(ctx, 'see it? ->', 250, base - 190, 36, e, col=BLU)
    ctext(ctx, 'Earth: 0.00005 tesla', 540, 1610, 44, smooth(k * 6 - 4.6), col=BLU)
    ctext(ctx, 'MRI: 1.5 to 3 tesla', 540, 1675, 44, smooth(k * 6 - 4.8), col=RED)


def board_mri(ctx, t, k):
    ctext(ctx, 'INSIDE AN MRI SCANNER', 540, 420, 60, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    cx, cy = 540, 860
    _circle(ctx, cx, cy, 300, a, CHALK, 9)
    _circle(ctx, cx, cy, 150, a, BLU, 7)
    # the patient lying on the sliding table, through the hole
    b = smooth(k * 6 - 1.4)
    chalk_line(ctx, [(140, 920), (940, 920)], b, 7, YEL)
    chalk_line(ctx, [(220, 880), (820, 880)], b, 26, CHALK, 0.85)
    _circle(ctx, 860, 860, 40, b, CHALK, 7)
    # thumbs up
    c = smooth(k * 6 - 2.4)
    chalk_line(ctx, [(760, 840), (760, 760), (782, 740), (790, 790)], c, 9, GRN)
    ctext(ctx, 'all good!', 760, 700, 44, c, col=GRN)
    # any direction
    d = smooth(k * 6 - 3.0)
    ox, oy = 540, 1350
    for i, lab in enumerate(('N', 'E', 'S', 'W')):
        ang = i * math.pi / 2
        chalk_line(ctx, [(ox, oy), (ox + math.sin(ang) * 120, oy - math.cos(ang) * 120)], d, 6, YEL)
        ctext(ctx, lab, ox + math.sin(ang) * 160, oy - math.cos(ang) * 160 + 16, 44, d, col=YEL)
    ctext(ctx, 'millions of scans a year', 540, 1580, 48, smooth(k * 6 - 3.6))
    ctext(ctx, 'blood stays put', 540, 1660, 56, smooth(k * 6 - 4.4), col=GRN)


def board_haem(ctx, t, k):
    ctext(ctx, 'THE IRON IN YOUR BLOOD', 540, 420, 58, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    # haemoglobin: a tangled protein ball with four iron atoms locked inside
    cx, cy = 300, 820
    r = _rng(9)
    pts = []
    for j in range(60):
        u = j / 60 * 6 * math.pi
        rr = 170 + 30 * math.sin(u * 3.1) + r.uniform(-15, 15)
        pts.append((cx + math.cos(u) * rr * (0.6 + 0.4 * math.sin(u * 0.7)), cy + math.sin(u) * rr * 0.9))
    chalk_line(ctx, pts, a, 5, RED, 0.8)
    b = smooth(k * 6 - 1.5)
    for (dx, dy) in ((-60, -50), (60, -50), (-60, 60), (60, 60)):
        _circle(ctx, cx + dx, cy + dy, 26, b, YEL, 6)
        ctext(ctx, 'Fe', cx + dx, cy + dy + 12, 30, b, col=YEL)
    ctext(ctx, 'haemoglobin', cx, cy + 260, 50, a, col=RED)
    ctext(ctx, 'iron LOCKED inside', cx, cy + 320, 40, b, col=YEL)
    # vs an iron nail jumping to a horseshoe magnet
    c = smooth(k * 6 - 3.0)
    mx, my = 800, 720
    chalk_line(ctx, [(mx - 70, my + 120), (mx - 70, my), ] + [(mx + math.cos(math.pi + u / 20 * math.pi) * 70,
                                                               my + math.sin(math.pi + u / 20 * math.pi) * 70) for u in range(21)]
               + [(mx + 70, my + 120)], c, 22, RED)
    ny = my + 190 - 30 * c
    chalk_line(ctx, [(mx - 90, ny), (mx + 90, ny)], c, 9, CHALK)
    chalk_line(ctx, [(mx - 90, ny - 14), (mx - 90, ny + 14)], c, 9, CHALK)
    ctext(ctx, 'iron nail', mx, my + 310, 44, c)
    ctext(ctx, 'pulled!', mx, my + 370, 44, c, col=YEL)
    d = smooth(k * 6 - 4.3)
    ctext(ctx, 'Blood is NOT a bag of nails', 540, 1500, 56, d, col=GRN)


def board_field(ctx, t, k):
    ctext(ctx, 'ANY WAY YOU LIE...', 540, 420, 62, smooth(k * 6))
    a = smooth(k * 5 - 0.5)
    # invisible spaghetti: field lines sweeping straight across the board
    for j in range(9):
        y0 = 560 + j * 120
        pts = [(80 + i * 46, y0 + 18 * math.sin(i * 0.5 + t * 1.6 + j)) for i in range(21)]
        chalk_line(ctx, pts, a, 4, BLU, 0.55)
    # three sleepers in different directions, the lines run through all of them
    b = smooth(k * 5 - 1.6)

    def sleeper(x, y, ang, kk):
        ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
        ctx.new_sub_path(); ctx.arc(-120, 0, 38, 0, 2 * math.pi)
        ctx.move_to(-80, -34); ctx.line_to(130, -34); ctx.arc(130, 0, 34, -math.pi / 2, math.pi / 2); ctx.line_to(-80, 34)
        ctx.restore()
        setc(ctx, CHALK + (0.9 * kk,)); ctx.set_line_width(6); ctx.stroke()
        ctext(ctx, 'z', x + 40, y - 70, 40, kk, col=YEL)
    sleeper(300, 760, 0.0, b)
    sleeper(780, 900, math.pi / 2, smooth(k * 5 - 2.0))
    sleeper(380, 1180, -0.7, smooth(k * 5 - 2.4))
    ctext(ctx, 'the field passes straight through', 540, 1480, 46, smooth(k * 5 - 3.0), col=YEL)
    ctext(ctx, 'turning the bed', 540, 1580, 52, smooth(k * 5 - 3.8), col=RED)
    ctext(ctx, "doesn't switch it off", 540, 1650, 52, smooth(k * 5 - 3.9), col=RED)


def board_redflag(ctx, t, k):
    ctext(ctx, 'SPOT THE TRICK', 540, 420, 64, smooth(k * 6))
    a = smooth(k * 6 - 0.5)
    # an old house with a window on one wall
    hx, hy = 250, 860
    chalk_line(ctx, [(hx - 130, hy + 130), (hx - 130, hy - 40), (hx, hy - 150), (hx + 130, hy - 40), (hx + 130, hy + 130),
                     (hx - 130, hy + 130)], a, 7, CHALK)
    chalk_line(ctx, [(hx + 30, hy - 10), (hx + 100, hy - 10), (hx + 100, hy + 60), (hx + 30, hy + 60), (hx + 30, hy - 10)], a, 5, YEL)
    chalk_line(ctx, [(hx - 90, hy + 130), (hx - 90, hy + 40), (hx - 40, hy + 40), (hx - 40, hy + 130)], a, 5)
    ctext(ctx, 'old custom', hx, hy + 200, 46, a)
    ctext(ctx, '+', 540, 880, 90, smooth(k * 6 - 1.6))
    # science-y stickers slapped on
    words = [('MAGNETIC!', -0.15, 640), ('NASA!', 0.1, 760), ('IRON!', -0.08, 880), ('QUANTUM!', 0.12, 1000)]
    for i, (w, rot, y) in enumerate(words):
        b = smooth(k * 6 - 2.0 - i * 0.35)
        if b <= 0.01:
            continue
        ctx.save(); ctx.translate(820, y); ctx.rotate(rot); ctx.scale(0.6 + 0.4 * b, 0.6 + 0.4 * b)
        _text(ctx, w, 0, 16, 52, BLU, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=b)
        ctx.restore()
    # = a red flag
    c = smooth(k * 6 - 3.8)
    fx, fy = 300, 1260
    chalk_line(ctx, [(fx, fy + 200), (fx, fy - 120)], c, 8)
    chalk_line(ctx, [(fx, fy - 120), (fx + 190, fy - 80 + 12 * math.sin(t * 4)), (fx, fy - 30)], c, 8, RED)
    ctext(ctx, '= RED FLAG', 650, 1250, 70, c, col=RED)
    ctext(ctx, 'old belief + new science words', 540, 1560, 46, smooth(k * 6 - 4.4), col=YEL)


scisets.BOARDS.update(compass=board_compass, bars=board_bars, mri=board_mri, haem=board_haem, field=board_field,
                      redflag=board_redflag)

# ================================================================ shots
FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
NIGHT = (0.8, 0.82, 0.98)
SILL = (270, 912)   # Kaalu on the window sill

# ---- title: the bedroom at night, Pappu asleep, Kaalu on the sill
EP.shot('title', dur=6.6, set='bedroom', tint=NIGHT, cam=move((540, 1150, 1.0), (520, 1220, 1.1)), music='intro',
        fx=sleeping_scene(0.0, 'neutral', mouth_on=False),
        actors=[Actor('kaalu', 'sit', at=SILL, scale=0.5, eye=0.5, smile=0.2, look=(0.6, 0.3))])

# ---- cold open: 2:07 a.m., Pappu drags the heavy bed across the room; Kaalu opens one eye
DRAG = lambda tl, d: lerp(420, 620, smooth(min(tl / (d * 0.55), 1)))
EP.shot('drag', lines=['p1', 'k1'], pre=1.4, post=0.6, set='bedroom', tint=NIGHT, card='2:07 AM', music='tension',
        cam=move((560, 1200, 1.0), (600, 1260, 1.08), shake=lambda tl, d: 0.35 if tl < d * 0.55 else 0),
        sfx=[(0.1, 'scrape'), (1.6, 'scrape'), (3.2, 'scrape'), (4.6, 'thud')],
        props_back=[('bed', DRAG, 1800, 0.85, {'pillow': -1}), ('phone', lambda tl, d: DRAG(tl, d) - 40, 1560, 1.0)],
        actors=[Actor('pappu_vest', 'stand', at=(870, 1880), scale=1.0, arms='grip', expr=lambda tl, d: 'tense' if tl < 2.5 else 'shock',
                      lean=-0.15, sweat=1.0, look=(-0.7, 0.1), turn=-0.35,
                      jump=lambda tl, d: 0.12 * abs(math.sin(tl * 4)) if tl < d * 0.55 else 0),
                Actor('kaalu', 'sit', at=SILL, scale=0.5, eye=lambda tl, d: 0.08 if tl < d * 0.6 else 0.45, smile=0.1,
                      look=(0.7, 0.3))])

# ---- the forward on the phone
EP.shot('phone', lines=['p2'], pre=0.4, post=1.6, set='phone', tint=(0.9, 0.92, 1.0), music='tension',
        cam=move((540, 1150, 1.0), (540, 1160, 1.06)), sfx=[(0.1, 'buzz'), (7.0, 'stamp')], fx=phone_fx, actors=[])

# ---- Tara at the door, sleepy
EP.shot('door', lines=['t1', 'p3', 'k2'], pre=0.4, post=0.8, set='bedroom', tint=NIGHT, music='playful',
        cam=move((560, 1230, 1.05), (560, 1250, 1.14)),
        props_back=[('bed', 620, 1800, 0.85, {'pillow': 1})],
        actors=[Actor('pappu_vest', 'stand', at=(560, 1890), scale=1.0, front=True,
                      arms=lambda tl, d: 'shrug' if tl < 3.5 else ('point_up' if tl < 6.5 else 'hips'),
                      expr=lambda tl, d: 'worried' if tl < 3.5 else 'proud', look=(0.6, -0.1), turn=0.2),
                Actor('tara', 'stand', at=(880, 1930), scale=0.95, front=True, arms='chin', expr='curious',
                      eye=0.55, look=(-0.8, -0.2), turn=-0.3, tilt=0.08),
                Actor('kaalu', 'sit', at=SILL, scale=0.5, smile=0.4, look=(0.7, 0.3))])

# ---- Kaalu's Lab
EP.shot('lab_compass', lines=['k3', 'k4'], pre=1.0, post=1.2, board='compass', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_bars', lines=['k5', 'k6'], pre=0.4, post=1.4, board='bars', k=FILL, sfx=[(0.5, 'chalk'), (4.5, 'boing')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_mri', lines=['k7'], pre=0.4, post=1.2, board='mri', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_haem', lines=['k8'], pre=0.4, post=1.2, board='haem', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_field', lines=['k9'], pre=0.4, post=1.2, board='field', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi oiling her hair in the morning courtyard
EP.shot('dadi', lines=['d1', 'd2'], pre=0.6, post=0.6, set='courtyard', music='calm', fade=True,
        cam=move((440, 1250, 1.1), (400, 1230, 1.3)), sfx=[(0.2, 'birds')],
        props_front=[('charpai', 400, 1500, 1.0)],
        actors=[Actor('dadi', 'sit', at=(400, 1816), scale=1.0, arms='fan', wave=0.5, expr='kind', look=(0.5, -0.1), turn=0.25),
                Actor('tara', 'stand', at=(800, 1880), scale=0.95, arms='book', book=True, expr='curious', look=(-0.8, -0.3), turn=-0.3)])
EP.shot('lab_flag', lines=['k10'], pre=0.5, post=1.2, board='redflag', k=FILL, flash=0.3, music='playful',
        sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- punchline: next morning, he slept upside down anyway (head to the north) ... and his back
EP.shot('wake', lines=['k11'], pre=0.6, post=0.4, set='bedroom', night=0.0, lamp=0.0, fan=0.3, music='playful',
        cam=move((540, 1300, 1.05), (480, 1380, 1.2)), sfx=[(0.3, 'birds')],
        fx=sleeping_scene(lambda tl, d: 0.0 if tl < d - 1.4 else 1.0, lambda tl, d: 'neutral' if tl < d - 1.4 else 'happy',
                          mouth_on=False),
        actors=[Actor('kaalu', 'sit', at=SILL, scale=0.5, smile=0.4, look=(0.7, 0.4))])
EP.shot('back', lines=['p4', 'k12', 'p5', 'k13'], pre=0.3, post=0.8, set='bedroom', night=0.0, lamp=0.0, fan=0.3, music='finale',
        cam=move((560, 1260, 1.05), (560, 1280, 1.12)), sfx=[(2.6, 'boing')],
        props_back=[('bed', 620, 1800, 0.85, {'pillow': 1})],
        actors=[Actor('pappu_vest', 'stand', at=(600, 1890), scale=1.0, front=True,
                      arms=lambda tl, d: 'cheer' if tl < 2.3 else ('hips' if tl < d - 3.6 else 'point_l'),
                      expr=lambda tl, d: 'joy' if tl < 2.3 else ('tense' if tl < d - 3.6 else 'angry'),
                      lean=lambda tl, d: 0.0 if tl < 2.3 else 0.18, sweat=lambda tl, d: 0.0 if tl < 2.3 else 1.0,
                      jump=lambda tl, d: 0.2 if 2.3 < tl < 2.6 else 0,
                      look=lambda tl, d: (0.3, -0.2) if tl < d - 3.6 else (-1.0, -0.3),
                      turn=lambda tl, d: 0.0 if tl < d - 3.6 else -0.35),
                Actor('kaalu', 'sit', at=SILL, scale=0.5, smile=0.5, look=(0.7, 0.3))])

# ---- Kaalu's Rule
EP.shot('end', lines=['k14', 'k15'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
