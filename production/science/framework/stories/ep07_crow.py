"""The Ways of Superstitions, Season 1, Episode 7: The Crow Who Ordered Samosas (a cawing crow means guests).

Everything new for this episode (yard set with a parapet, crow, samosa plate, phone, swing, village flashback,
three lab boards, Bua) is registered from this file at import time, so the shared framework code is untouched.
"""
import math
import cairo
from wos.engine import *
from wos.engine import CAST
from wos import scisets, hindi
from wos.scisets import ctext, chalk_line, CHALK, _text, _rng, courtyard
from wos.art import setc, mix, ellipse, fill_stroke, rad_grad, lin_grad, poly, LINE
from wos.sets import PROPS, sky, smooth, lerp
from wos.people import PEOPLE, DADI, PAPPU, person

# ------------------------------------------------------------------ new Hindi words (Pappu, Kaalu, Dadi say them)
hindi.WORDS.update({'samosa': 'समोसा', 'samosas': 'समोसे', 'bua': 'बुआ', 'mithai': 'मिठाई', 'kauwa': 'कौवा'})
hindi.EDGE.update({'bua': 'Boo-aa', 'samosas': 'suh-mo-suhs'})

# ------------------------------------------------------------------ Bua (Pappu's aunt) and the village guest
PEOPLE['bua'] = dict(DADI, name='bua', height=760, hair='#4a3c36', hair_light='#7a6a60', glasses=False, wrinkles=False,
                     hunch=0.02, top='#2f6d4a', top_shade='#22513a', top_print='#2f6d4a',
                     saree_col='#9b3d8f', saree_shade='#7a2c70', border='#f0c040', border2='#2f6d4a', brow='#3a2e28')
CAST['bua'] = dict(CAST['dadi'])
GUEST = dict(PAPPU, name='guest', top='#efe7d4', top_shade='#d4c8ae', top_print='#efe7d4', check=False, pen=False,
             belly=0.3, bottom='#efe7d4', bottom_shade='#d4c8ae', hair='#2a2018', style='short')


# ------------------------------------------------------------------ art
def bird(ctx, x, y, s, t, face=1, fly=0.0, caw=0.0, puff=0.0, hop=0.0, tilt=0.0):
    """A glossy crow standing on (x, y). face=1 looks right. fly flaps the wings; caw opens the beak."""
    ctx.save()
    ctx.translate(x, y - hop * 40 * s)
    ctx.scale(s * face, s)
    ctx.rotate(tilt)
    fl = fly * math.sin(t * 22)
    body, dark, sheen = '#202028', '#121218', (0.45, 0.5, 0.75, 0.35)
    # tail
    poly(ctx, [(-40, -40), (-96, -18), (-92, -6), (-36, -22)])
    fill_stroke(ctx, dark, 3, LINE)
    # legs
    setc(ctx, '#2a2a2a'); ctx.set_line_width(5)
    for lx in (-6, 12):
        ctx.move_to(lx, -16); ctx.line_to(lx - 2, 0); ctx.stroke()
        ctx.move_to(lx - 12, 0); ctx.line_to(lx + 10, 0); ctx.stroke()
    # body
    ctx.save(); ctx.scale(1 + 0.12 * puff, 1 + 0.12 * puff)
    ellipse(ctx, 0, -42, 48, 30)
    fill_stroke(ctx, body, 4, LINE)
    ellipse(ctx, 6, -54, 26, 9); setc(ctx, sheen); ctx.fill()
    ctx.restore()
    # head
    ellipse(ctx, 40, -76, 24, 22)
    fill_stroke(ctx, body, 4, LINE)
    # beak (upper + lower, lower opens with caw)
    poly(ctx, [(56, -84), (98, -76 - 4 * caw), (58, -70)])
    fill_stroke(ctx, '#3a3a40', 3, LINE)
    if caw > 0.05:
        poly(ctx, [(58, -72), (92, -64 + 18 * caw), (56, -66)])
        fill_stroke(ctx, '#3a3a40', 3, LINE)
    # eye
    ellipse(ctx, 46, -80, 7, 7); setc(ctx, '#f4f0e6'); ctx.fill()
    ellipse(ctx, 48, -80, 4, 4.5); setc(ctx, '#111'); ctx.fill()
    ellipse(ctx, 46.5, -82, 1.6, 1.6); setc(ctx, '#fff'); ctx.fill()
    # wing
    ctx.save(); ctx.translate(-6, -54); ctx.rotate(-0.15 - 1.1 * max(fl, 0) - 0.6 * fly)
    poly(ctx, [(0, 0), (-64, -6 - 40 * abs(fl)), (-58, 14), (-10, 18)])
    fill_stroke(ctx, '#2c2c38', 3, LINE)
    ctx.restore()
    ctx.restore()


def caw_text(ctx, x, y, t0, tl, word='KAA!', size=70):
    """Comic 'KAA!' popping from the beak."""
    for j, dt in enumerate((0.0, 0.55)):
        u = tl - t0 - dt
        if 0 < u < 0.9:
            a = smooth(u / 0.12) * (1 - smooth((u - 0.6) / 0.3))
            sc = 0.7 + 0.5 * smooth(u / 0.2)
            _text(ctx, word, x + 40 + j * 110, y - 40 - u * 60 - j * 50, size * sc, '#fff2a8', font='Yatra One',
                  outline=LINE, alpha=a)


def samosa(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    poly(ctx, [(-34, 18), (34, 18), (0, -34)])
    ctx.set_source(lin_grad(0, -34, 0, 18, [(0, '#f3c264'), (1, '#c98a2e')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(3.5); ctx.stroke()
    for k in range(3):
        ellipse(ctx, -12 + k * 12, 4 - (k % 2) * 8, 3, 2); setc(ctx, (0.6, 0.35, 0.1, 0.6)); ctx.fill()
    ctx.restore()


def samosa_plate(ctx, x, y, sc=1.0, t=0.0, n=20, steam=1.0):
    """A steel plate with a pyramid of n samosas (n can fall as the crow helps itself)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ellipse(ctx, 0, 0, 170, 40)
    ctx.set_source(lin_grad(-170, 0, 170, 0, [(0, '#f4f6f8'), (0.5, '#aeb6be'), (1, '#e6eaee')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    ellipse(ctx, 0, -2, 140, 30); setc(ctx, (0, 0, 0, 0.08)); ctx.fill()
    n = int(round(n))
    rows, i = [6, 5, 4, 3, 2], 0
    for r, cnt in enumerate(rows):
        for c in range(cnt):
            if i >= n:
                break
            samosa(ctx, (c - (cnt - 1) / 2) * 46, -14 - r * 34, 0.82, 0.08 * math.sin(i * 1.7))
            i += 1
    if steam > 0.02:
        for j in range(4):
            u = (t * 0.45 + j * 0.25) % 1.0
            ctx.set_source(rad_grad(-60 + j * 40 + 20 * math.sin(t + j), -150 - 260 * u, 4, 40 + 50 * u,
                                    [(0, (1, 1, 1, 0.38 * steam * (1 - u))), (1, (1, 1, 1, 0))]))
            ctx.paint()
    ctx.restore()


def table(ctx, x, y, sc=1.0, t=0.0):
    """A small wooden table; (x, y) is the middle of the floor line, the top sits 230 up."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    for lx in (-180, 160):
        ctx.rectangle(lx, -230, 22, 230); fill_stroke(ctx, '#7a4a28', 4, LINE)
    ctx.rectangle(-210, -250, 420, 34)
    ctx.set_source(lin_grad(0, -250, 0, -216, [(0, '#b5794a'), (1, '#8a5630')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def phone(ctx, x, y, s, rot=0.0, lw=4):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.rectangle(-22, -44, 44, 88); fill_stroke(ctx, '#2b2f36', 4, LINE)
    ctx.rectangle(-17, -36, 34, 68); setc(ctx, '#7fc4e8'); ctx.fill()
    ctx.restore()


def phone_at_ear(ctx, hands, s, lw, t):
    hx, hy = hands[1]
    phone(ctx, hx - 6 * s, hy - 30 * s, s * 1.1, -0.35)


def swing(ctx, x, y, sc=1.0, t=0.0):
    """Jhula plank with ropes going up out of frame (draw in front of a seated person)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    setc(ctx, '#8a6a40'); ctx.set_line_width(9)
    for rx in (-230, 230):
        ctx.move_to(rx, 0); ctx.line_to(rx * 0.92, -1500); ctx.stroke()
    ctx.rectangle(-270, -10, 540, 44)
    ctx.set_source(lin_grad(0, -10, 0, 34, [(0, '#c48a52'), (1, '#8c5a30')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    for rx in (-230, 230):
        ellipse(ctx, rx, 0, 14, 22); fill_stroke(ctx, '#b89a66', 3, LINE)
    ctx.restore()


PROPS['samosas'] = lambda ctx, x, y, sc, t=0.0, n=20, steam=1.0: samosa_plate(ctx, x, y, sc, t, n, steam)
PROPS['table'] = lambda ctx, x, y, sc, t=0.0: table(ctx, x, y, sc, t)
PROPS['swing'] = lambda ctx, x, y, sc, t=0.0: swing(ctx, x, y, sc, t)
PROPS['crow'] = lambda ctx, x, y, sc, t=0.0, face=1, fly=0.0, caw=0.0, puff=0.0, hop=0.0, tilt=0.0: \
    bird(ctx, x, y, sc, t, face, fly, caw, puff, hop, tilt)


# ------------------------------------------------------------------ sets
PARAPET = 560   # top of the courtyard wall where the crow perches


def yard(ctx, t, night=0.0, **kw):
    """Dadi's courtyard with the sky and the roof parapet showing above the wall."""
    courtyard(ctx, t)
    ctx.save()
    ctx.rectangle(-400, -700, W + 800, PARAPET + 700); ctx.clip()
    sky(ctx, t, 'night' if night > 0.5 else 'morning')
    ctx.restore()
    # coping and a row of potted plants on the parapet
    ctx.rectangle(-400, PARAPET, W + 800, 46)
    ctx.set_source(lin_grad(0, PARAPET, 0, PARAPET + 46, [(0, '#e8e2d6'), (1, '#b9b2a4')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(-400, PARAPET + 46, W + 800, 18); setc(ctx, (0, 0, 0, 0.15)); ctx.fill()
    for px in (90, 980):
        poly(ctx, [(px - 40, PARAPET - 70), (px + 40, PARAPET - 70), (px + 30, PARAPET), (px - 30, PARAPET)])
        fill_stroke(ctx, '#c0603a', 4, LINE)
        for k in range(5):
            ellipse(ctx, px - 40 + k * 20, PARAPET - 90 - (k % 2) * 20, 22, 16); fill_stroke(ctx, '#4f9a3a', 2.5, LINE)


def village(ctx, t, **kw):
    """Old village, daytime (shown sepia through the shot tint): mud house, thatched roof, dirt road."""
    ctx.rectangle(-400, -700, W + 800, 1900)
    ctx.set_source(lin_grad(0, -300, 0, 1000, [(0, '#9cc6e6'), (1, '#f3e2b8')])); ctx.fill()
    ctx.set_source(rad_grad(860, 260, 30, 300, [(0, (1, 0.97, 0.8, 0.95)), (0.3, (1, 0.95, 0.75, 0.3)), (1, (1, 0.95, 0.7, 0))]))
    ctx.paint()
    # fields and far trees
    ctx.move_to(-400, 1000)
    for i in range(16):
        ctx.line_to(-400 + i * 120, 960 - 30 * math.sin(i * 1.3))
    ctx.line_to(W + 400, H + 400); ctx.line_to(-400, H + 400); ctx.close_path()
    setc(ctx, '#9fb35a'); ctx.fill()
    for (x, s) in ((60, 0.7), (980, 0.9), (760, 0.5)):
        ctx.rectangle(x - 10 * s, 900 - 200 * s, 20 * s, 220 * s); setc(ctx, '#5a3e28'); ctx.fill()
        for k in range(5):
            ellipse(ctx, x + (k - 2) * 50 * s, 900 - 260 * s - (k % 2) * 50 * s, 90 * s, 70 * s); setc(ctx, '#4d7a34'); ctx.fill()
    # dirt road
    poly(ctx, [(-400, 1500), (W + 400, 1380), (W + 400, 1700), (-400, 1820)])
    ctx.set_source(lin_grad(0, 1380, 0, 1820, [(0, '#c9a77a'), (1, '#b08a5c')])); ctx.fill()
    ctx.rectangle(-400, 1820, W + 800, 600); setc(ctx, '#8fa64e'); ctx.fill()
    # mud house
    x0, x1, top, bot = 80, 640, 900, 1440
    ctx.rectangle(x0, top, x1 - x0, bot - top)
    ctx.set_source(lin_grad(x0, 0, x1, 0, [(0, '#d9b48a'), (1, '#c49a6c')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(300, 1130, 150, 310); fill_stroke(ctx, '#7a4a28', 5, LINE)
    ctx.rectangle(130, 1040, 110, 100); fill_stroke(ctx, '#3a2a20', 4, LINE)
    for k in range(5):   # rangoli dots by the door
        ellipse(ctx, 330 + k * 22, 1462, 6, 3); setc(ctx, '#f4f0e6'); ctx.fill()
    # thatched roof
    poly(ctx, [(x0 - 60, top + 20), (360, top - 230), (x1 + 60, top + 20)])
    ctx.set_source(lin_grad(0, top - 230, 0, top + 20, [(0, '#e0c070'), (1, '#b89040')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    setc(ctx, (0.45, 0.32, 0.12, 0.5)); ctx.set_line_width(3)
    for k in range(18):
        u = k / 17
        ctx.move_to(360, top - 230); ctx.line_to(lerp(x0 - 60, x1 + 60, u), top + 20); ctx.stroke()


def bicycle_guest(ctx, x, y, s, t, ride=1.0):
    """A guest on a bicycle with a tin trunk on the carrier."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * 1.9, s * 1.9)
    rot = t * 6 * ride
    for wx in (-120, 120):
        ctx.arc(wx, -70, 70, 0, 2 * math.pi); setc(ctx, LINE); ctx.set_line_width(8); ctx.stroke()
        for k in range(6):
            a = rot + k * math.pi / 3
            ctx.move_to(wx, -70); ctx.line_to(wx + 66 * math.cos(a), -70 + 66 * math.sin(a))
        setc(ctx, (0.25, 0.25, 0.25, 0.8)); ctx.set_line_width(2); ctx.stroke()
    setc(ctx, '#2c2c2c'); ctx.set_line_width(9)
    for (a, b) in (((-120, -70), (-10, -70)), ((-10, -70), (-40, -190)), ((-40, -190), (80, -190)),
                   ((80, -190), (120, -70)), ((-10, -70), (80, -190)), ((80, -190), (90, -230))):
        ctx.move_to(*a); ctx.line_to(*b); ctx.stroke()
    ctx.move_to(70, -232); ctx.line_to(120, -236); ctx.stroke()
    ctx.rectangle(-180, -250, 120, 70); fill_stroke(ctx, '#3b6ea5', 4, LINE)   # tin trunk
    ctx.restore()
    person(ctx, GUEST, x - 40 * s, y + 100 * s, s * 0.85, t, legs=False, arms='grip', expr='happy', look=(1, 0), turn=0.4)


scisets.SETS['yard'] = (yard, None)
scisets.SETS['village'] = (village, None)


# ------------------------------------------------------------------ chalk boards
def chalk_crow(ctx, x, y, s, a=1.0, col=CHALK, face=1, caw=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    ellipse(ctx, 0, -42, 48, 30)
    ctx.new_sub_path(); ctx.arc(40, -76, 22, 0, 2 * math.pi)
    ctx.move_to(-40, -40); ctx.line_to(-96, -18); ctx.line_to(-36, -22)
    ctx.move_to(58, -84); ctx.line_to(98, -78); ctx.line_to(58, -70)
    if caw:
        ctx.move_to(58, -72); ctx.line_to(92, -56); ctx.line_to(56, -66)
    for lx in (-6, 12):
        ctx.move_to(lx, -14); ctx.line_to(lx - 2, 0)
    ctx.restore()
    setc(ctx, col[:3] + (0.92 * a,)); ctx.set_line_width(6)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    ellipse(ctx, 46, -80, 5, 5); ctx.restore()
    setc(ctx, col[:3] + (a,)); ctx.fill()


def board_caws(ctx, t, k):
    """Why crows caw: territory, food call, danger (that's Kaalu)."""
    ctext(ctx, 'WHY DO CROWS CAW?', 540, 420, 62, smooth(k * 6))
    rows = [('"This is MY roof!"', 'guarding territory', (0.98, 0.86, 0.45)),
            ('"Food here, family!"', 'calling the family', (0.6, 0.95, 0.6)),
            ('"DANGER: CAT!"', 'warning the flock', (1.0, 0.6, 0.5))]
    for i, (say, sub, col) in enumerate(rows):
        a = smooth(k * 6 - 0.8 - i * 1.3)
        y = 640 + i * 300
        chalk_crow(ctx, 230, y + 60, 1.1, a, caw=1)
        if a > 0.3:   # little caw marks
            for j in range(3):
                chalk_line(ctx, [(345, y - 20 + j * 26), (380, y - 30 + j * 30)], a, 5, col)
        ctext(ctx, say, 640, y - 10, 58, a, col=col)
        ctext(ctx, sub, 640, y + 60, 42, a)
    d = smooth(k * 6 - 4.6)
    chalk_line(ctx, [(640, 1300), (760, 1440), (860, 1560)], d, 7, (1.0, 0.6, 0.5))
    chalk_line(ctx, [(820, 1530), (860, 1560), (850, 1510)], d, 7, (1.0, 0.6, 0.5))
    ctext(ctx, '(usually me)', 520, 1480, 46, d, col=(1.0, 0.6, 0.5))


def board_mask(ctx, t, k):
    """Marzluff's mask experiment: crows remember a face for years. They can't read travel plans."""
    ctext(ctx, 'CROWS REMEMBER FACES', 540, 420, 62, smooth(k * 6))
    ctext(ctx, 'for years!', 540, 495, 46, smooth(k * 6 - 0.4), col=(0.98, 0.86, 0.45))
    a = smooth(k * 6 - 0.9)
    # scientist with a scary mask
    if a > 0:
        x, y = 300, 900
        ctx.save(); ctx.translate(x, y)
        ellipse(ctx, 0, -150, 70, 80)                       # mask
        ctx.move_to(-30, -175); ctx.line_to(-10, -160)       # angry brows
        ctx.move_to(30, -175); ctx.line_to(10, -160)
        ctx.move_to(-40, -110); ctx.line_to(40, -110)        # big teeth
        for j in range(5):
            ctx.move_to(-40 + j * 20, -110); ctx.line_to(-30 + j * 20, -95)
        ctx.move_to(0, -70); ctx.line_to(0, 130)             # body
        ctx.move_to(-80, -10); ctx.line_to(0, -40); ctx.line_to(80, -10)
        ctx.move_to(0, 130); ctx.line_to(-50, 260); ctx.move_to(0, 130); ctx.line_to(50, 260)
        ctx.restore()
        setc(ctx, CHALK + (0.92 * a,)); ctx.set_line_width(6); ctx.stroke()
        for dx in (-28, 28):
            ellipse(ctx, x + dx, y - 150, 9, 9); setc(ctx, (1, 0.6, 0.5, a)); ctx.fill()
        ctext(ctx, 'scientist in a scary mask', 300, 1210, 38, a)
    # angry crows above
    for i, (cx, cy) in enumerate(((640, 760), (840, 680), (760, 940))):
        b = smooth(k * 6 - 1.8 - i * 0.4)
        chalk_crow(ctx, cx, cy, 0.8, b, face=-1, caw=1)
        ctext(ctx, 'KAW!', cx - 70, cy - 120, 40, b * (0.6 + 0.4 * abs(math.sin(t * 6 + i))), col=(1.0, 0.6, 0.5))
    c = smooth(k * 6 - 3.2)
    chalk_line(ctx, [(560, 1100), (940, 1100)], c, 6, (0.6, 0.85, 0.95))
    chalk_line(ctx, [(910, 1080), (940, 1100), (910, 1120)], c, 6, (0.6, 0.85, 0.95))
    ctext(ctx, 'years later...', 750, 1070, 40, c, col=(0.6, 0.85, 0.95))
    ctext(ctx, 'still scolding!', 750, 1170, 50, c, col=(1.0, 0.6, 0.5))
    # but no travel plans
    e = smooth(k * 6 - 4.5)
    ctx.rectangle(380, 1300, 320, 230); setc(ctx, CHALK + (0.9 * e,)); ctx.set_line_width(6); ctx.stroke()
    ctext(ctx, "BUA'S TRAVEL PLANS", 540, 1360, 34, e)
    ctext(ctx, '???', 540, 1460, 70, e)
    f = smooth(k * 6 - 5.1)
    chalk_line(ctx, [(360, 1280), (720, 1550)], f, 10, (1.0, 0.45, 0.4))
    chalk_line(ctx, [(720, 1280), (360, 1550)], f, 10, (1.0, 0.45, 0.4))


def board_odds(ctx, t, k):
    """One year: the crow caws every day, a guest comes on ~30 days. 30 'hits' by pure chance."""
    ctext(ctx, 'ONE YEAR AT DADI\'S HOUSE', 540, 420, 56, smooth(k * 6))
    cols, rows, gx, gy, cell = 24, 15, 132, 520, 34.5
    r = _rng(77)
    guests = set(r.sample(range(cols * rows), 30))
    a = smooth(k * 6 - 0.6)
    for i in range(cols * rows):
        x, y = gx + (i % cols) * cell, gy + (i // cols) * cell
        ai = smooth(k * 6 * 1.4 - 0.8 - i / (cols * rows) * 2.2)
        if ai <= 0:
            continue
        ellipse(ctx, x, y, 10, 10); setc(ctx, CHALK + (0.35 * ai,)); ctx.fill()
        if i in guests:
            g = smooth(k * 6 - 3.0)
            ellipse(ctx, x, y, 14, 14); setc(ctx, (0.98, 0.86, 0.45, 0.95 * g)); ctx.fill()
    ctext(ctx, 'crow cawed: EVERY day', 540, 1100, 48, smooth(k * 6 - 2.0))
    ctext(ctx, 'guest came: 30 days', 540, 1180, 48, smooth(k * 6 - 3.0), col=(0.98, 0.86, 0.45))
    ctext(ctx, '= 30 "it worked!" days', 540, 1290, 58, smooth(k * 6 - 3.8), col=(0.6, 0.95, 0.6))
    ctext(ctx, 'just by chance', 540, 1360, 44, smooth(k * 6 - 4.1))
    ctext(ctx, 'remembered: the hits', 540, 1470, 46, smooth(k * 6 - 4.7), col=(0.98, 0.86, 0.45))
    ctext(ctx, 'forgotten: 335 misses', 540, 1540, 46, smooth(k * 6 - 5.1) * 0.55)


scisets.BOARDS.update(caws=board_caws, mask=board_mask, odds=board_odds)


# ------------------------------------------------------------------ the phone screen (twist)
def phone_screen(ctx, cx, cy, a, unread=1.0):
    if a <= 0.01:
        return
    ctx.save()
    ctx.translate(cx, cy + (1 - a) * 200)
    ctx.push_group()
    w, h = 470, 820
    ctx.rectangle(-w / 2, -h / 2, w, h); fill_stroke(ctx, '#1d2026', 10, LINE)
    ctx.rectangle(-w / 2 + 22, -h / 2 + 60, w - 44, h - 120); setc(ctx, '#efe8dc'); ctx.fill()
    ctx.rectangle(-w / 2 + 22, -h / 2 + 60, w - 44, 96); setc(ctx, '#2e7d5b'); ctx.fill()
    ellipse(ctx, -w / 2 + 80, -h / 2 + 108, 30, 30); setc(ctx, '#f0c040'); ctx.fill()
    _text(ctx, 'Bua ji', -w / 2 + 125, -h / 2 + 122, 40, '#ffffff', font='Inter', anchor='l')
    # her message bubble
    bx, by = -w / 2 + 44, -h / 2 + 200
    ctx.rectangle(bx, by, 360, 210); setc(ctx, '#ffffff'); ctx.fill()
    for j, ln in enumerate(('Pappu, coming', 'TONIGHT! Make', 'samosas :)')):
        _text(ctx, ln, bx + 20, by + 52 + j * 52, 38, '#222222', font='Inter', anchor='l')
    _text(ctx, '1 hour ago', bx + 340, by + 196, 26, '#888888', font='Inter', anchor='r')
    # Pappu's forwards, piling up below
    for j, ln in enumerate(('Fwd: Good morning', 'Fwd: Amazing fact!!', 'Fwd: Must share!')):
        y = by + 250 + j * 92
        ctx.rectangle(w / 2 - 44 - 330, y, 330, 70); setc(ctx, '#d8f5c8'); ctx.fill()
        _text(ctx, ln, w / 2 - 44 - 312, y + 46, 30, '#335533', font='Inter', anchor='l')
    if unread > 0.01:
        ellipse(ctx, w / 2 - 20, -h / 2 + 20, 46, 46); setc(ctx, (0.9, 0.2, 0.2, unread)); ctx.fill()
        _text(ctx, '1', w / 2 - 20, -h / 2 + 38, 50, '#ffffff', font='Inter')
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()


# ------------------------------------------------------------------ the episode
EP = Episode(
    id='wos07', title='The Crow Who Ordered Samosas', subtitle='The Ways of Superstitions · Episode 7',
    nugget="With enough chances, coincidences are guaranteed.",
    nugget_sub="Kaalu's Rule #7. And always check your messages.",
    source='', tod='morning', rain=False, seed=17,
    quotes=[("Crows caught by people wearing a scary mask kept scolding that mask for years. Even crows that were never caught joined in.",
             "J. Marzluff and colleagues, University of Washington, crow face-recognition studies"),
            ("With a large enough sample, any outrageous thing is likely to happen.",
             "The law of truly large numbers, P. Diaconis and F. Mosteller, 1989")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu', "[shock]Arre! Crow on the wall! [excited]Guest is coming! [sure]Hello? Twenty samosas, jaldi!"),
    ('k1', 'kaalu', "[sarcastic]The guest did arrive. [neutral]It had wings. [sarcastic]It ate four samosas."),
    ('t1', 'tara', "[curious]Hmm... Chacha? [question]How do we know the crow knows?"),
    ('k2', 'kaalu', "Crows caw for good reasons. To guard their roof. To call the family to food."),
    ('k3', 'kaalu', "[scared]And to warn about danger. [sarcastic]Usually, that danger is me."),
    ('k4', 'kaalu', "[excited]Crows are geniuses! Scientists in America wore a scary mask, and caught a few crows."),
    ('k5', 'kaalu', "[surprised]Years later, the crows still remembered that face, and screamed at it! [sarcastic]But they don't read your relatives' travel plans."),
    ('d1', 'dadi', "[kind]Arre beta, there were no phones in those days. Guests just turned up."),
    ('d2', 'dadi', "And crows were always near our homes. [sure]So sometimes a crow cawed, and a guest came the same day."),
    ('k6', 'kaalu', "Lots of crows. Lots of guests. [sure]Coincidences become guaranteed."),
    ('k7', 'kaalu', "[sarcastic]And people only remember the times it worked."),
    ('p2', 'pappu', "[surprised]Hello? Haan... [shock]Bua is coming! Tonight!"),
    ('t2', 'tara', "[surprised]Did the crow know?!"),
    ('k8', 'kaalu', "[sarcastic]No. Bua sent a WhatsApp an hour ago. [neutral]Chacha didn't see it. [sarcastic]He was busy forwarding things."),
    ('p3', 'pappu', "[disappointed]Hey Bhagwan... Bua ji, the samosas... were here."),
    ('k9', 'kaalu', "Kaalu's Rule number seven. With enough chances, coincidences are guaranteed."),
    ('k10', 'kaalu', "[sure]And always check your messages. [neutral]This was The Ways of Superstitions."),
])

FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
SHOTS = {}


def LT(shot, lid):
    """Local start time of a line inside its shot (valid at render time, after build)."""
    return dict(SHOTS[shot].line_at)[lid]


def shot(name, **kw):
    SHOTS[name] = EP.shot(name, **kw)
    return SHOTS[name]


# ---- title: the courtyard, a crow lands on the parapet
def fx_title(ctx, tl, tg, d):
    land = smooth((tl - 1.0) / 1.3)
    x, y = lerp(1250, 880, land), lerp(250, PARAPET, land) - math.sin(land * math.pi) * 80
    bird(ctx, x, y, 1.6, tg, face=-1, fly=1 - (land >= 1), caw=0.8 if 3.4 < tl < 3.7 or 3.95 < tl < 4.25 else 0)


shot('title', dur=6.6, set='yard', cam=move((540, 1100, 1.0), (560, 1160, 1.1)), music='intro',
     sfx=[(0.3, 'birds'), (3.4, 'crow')], fx=fx_title,
     actors=[Actor('kaalu', 'sit', at=(300, 1700), scale=0.8, eye=0.6, smile=0.3, look=(0.6, -0.6))])


# ---- cold open: KAA! KAA! Pappu leaps up and phones the sweet shop
def fx_crow(ctx, tl, tg, d):
    caw = 0.9 if (0.4 < tl < 0.7 or 0.95 < tl < 1.25) else 0
    bird(ctx, 640, PARAPET, 1.7, tg, face=-1, caw=caw, puff=caw)
    caw_text(ctx, 640, PARAPET - 100, 0.4, tl)


shot('crow', lines=['p1'], pre=1.4, post=0.7, set='yard', music='playful', fx=fx_crow,
     cam=move((540, 1060, 1.0), (560, 1200, 1.12), shake=lambda tl, d: 0.4 if 1.3 < tl < 1.7 else 0),
     sfx=[(0.4, 'crow'), (1.3, 'boing')],
     sub='bottom',
     actors=[Actor('pappu', 'stand', at=(470, 1900), scale=1.0,
                   arms=lambda tl, d: 'down' if tl < 1.3 else ('point_up' if tl < LT('crow', 'p1') + 2.6 else 'chin'),
                   prop=lambda tl, d: phone_at_ear if tl >= LT('crow', 'p1') + 2.6 else None,
                   expr=lambda tl, d: 'neutral' if tl < 1.3 else ('shock' if tl < 2.6 else 'joy'),
                   eye=lambda tl, d: 0.1 if tl < 1.25 else 1.0, look=(0.5, -0.8),
                   jump=lambda tl, d: 0.45 * math.sin(min(max((tl - 1.3) / 0.5, 0), 1) * math.pi), turn=0.2)])


# ---- the wait: samosas cool, Pappu dozes off, the crow helps itself
def fx_wait(ctx, tl, tg, d):
    hopin = smooth((tl - d * 0.45) / 0.8)
    x = lerp(1300, 920, hopin)
    y = lerp(900, 1372, hopin) - math.sin(hopin * math.pi) * 120
    peck = abs(math.sin(tl * 5)) if hopin >= 1 else 0
    bird(ctx, x, y, 1.3, tg, face=-1, fly=1 - (hopin >= 1), tilt=0.25 * peck)
    if hopin >= 1 and tl > d * 0.55:   # a samosa in the beak
        samosa(ctx, x - 110 * 1.3 * 0.75, y - 75 * 1.3, 0.5, 0.4)


shot('wait', lines=['k1', 't1'], pre=1.6, post=0.6, set='yard', music='tension', fx=fx_wait,
     card='Guests arrived: 1 crow', cam=fixed(560, 1200, 1.1), sfx=[(0.3, 'tap'), (2.0, 'tap')],
     props_front=[('charpai', 440, 1580, 1.0), ('table', 760, 1600, 0.9),
                  ('samosas', 760, 1385, 0.9, {'n': lambda tl, d: 20 - min(4, max(0, int((tl - d * 0.55) / (d * 0.1)))),
                                               'steam': lambda tl, d: max(0, 1 - tl / (d * 0.5))})],
     actors=[Actor('pappu', 'sit', at=(440, 1840), scale=1.0, arms=lambda tl, d: 'fan' if tl < d * 0.35 else 'relax',
                   expr=lambda tl, d: 'worried' if tl < d * 0.35 else 'neutral',
                   eye=lambda tl, d: 1.0 if tl < d * 0.35 else 0.05, blink=False,
                   tilt=lambda tl, d: 0 if tl < d * 0.35 else 0.18, look=(0.6, -0.2), turn=0.2, talk=False),
             Actor('tara', 'stand', at=(150, 1960), scale=0.95, front=True, arms='book', book=True, expr='curious',
                   look=(0.8, -0.3), turn=0.35, tilt=-0.06)])

# ---- Kaalu's Lab
shot('lab_caws', lines=['k2', 'k3'], pre=1.0, post=1.2, board='caws', k=FILL, flash=0.35, music='playful',
     sfx=[(0.05, 'ting'), (1.2, 'chalk'), (1.6, 'crow')], **LAB,
     actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6), look=(-0.6, -0.4))])
shot('lab_mask', lines=['k4', 'k5'], pre=0.4, post=1.2, board='mask', k=FILL, sfx=[(0.5, 'chalk'), (3.0, 'crow')],
     **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi on the swing, then the village flashback
shot('dadi', lines=['d1'], pre=0.6, post=0.5, set='yard', music='calm', fade=True,
     cam=move((460, 1250, 1.1), (430, 1230, 1.25)),
     props_front=[('swing', 400, 1640, 0.9)],
     actors=[Actor('dadi', 'sit', at=(400, 1650), scale=1.0, arms='pray', expr='kind', look=(0.5, -0.1), turn=0.25),
             Actor('tara', 'stand', at=(820, 1880), scale=0.95, arms='book', book=True, expr='curious', look=(-0.8, -0.3), turn=-0.3)])


def fx_village(ctx, tl, tg, d):
    caw = 0.9 if (0.6 < tl < 0.9 or 1.15 < tl < 1.45) else 0
    bird(ctx, 560, 815, 1.2, tg, face=1, caw=caw)
    k = smooth((tl - 1.2) / max(d - 2.4, 1))
    bicycle_guest(ctx, lerp(1300, 760, k), 1640, 1.0, tg, ride=1 if k < 1 else 0)


shot('village', lines=['d2'], pre=0.6, post=0.6, set='village', fade=True, tint=(1.08, 0.92, 0.72), fx=fx_village,
     cam=move((560, 1150, 1.0), (560, 1180, 1.06)), sfx=[(0.6, 'crow'), (2.4, 'bell')])

shot('lab_odds', lines=['k6', 'k7'], pre=0.5, post=1.2, board='odds', k=FILL, flash=0.3, music='playful',
     sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])


# ---- the twist: the phone rings
def fx_twist(ctx, tl, tg, d):
    a = smooth((tl - LT('twist', 'k8') + 0.2) / 0.5)
    phone_screen(ctx, 560, 1080, a, unread=0.5 + 0.5 * abs(math.sin(tl * 4)))


shot('twist', lines=['p2', 't2', 'k8'], pre=1.2, post=1.0, set='yard', music='reveal', fx=fx_twist,
     cam=move((560, 1220, 1.08), (560, 1240, 1.14)), sfx=[(0.1, 'bell'), (0.7, 'bell')],
     props_front=[('table', 700, 1600, 0.9), ('samosas', 700, 1385, 0.9, {'n': 3, 'steam': 0})],
     actors=[Actor('pappu', 'stand', at=(380, 1900), scale=1.0, arms='chin', prop=lambda tl, d: phone_at_ear,
                   expr=lambda tl, d: 'neutral' if tl < LT('twist', 'p2') + 1.0 else 'shock',
                   jump=lambda tl, d: 0.3 if LT('twist', 'p2') + 1.0 < tl < LT('twist', 'p2') + 1.4 else 0,
                   look=(0.4, -0.2), turn=0.2),
             Actor('tara', 'stand', at=(940, 1960), scale=0.95, front=True,
                   arms=lambda tl, d: 'cheer' if tl < LT('twist', 'k8') else 'book', book=lambda tl, d: tl >= LT('twist', 'k8'),
                   expr=lambda tl, d: 'joy' if tl < LT('twist', 'k8') else 'curious', look=(-0.8, -0.3), turn=-0.35),
             Actor('kaalu', 'sit', at=(120, 1720), scale=0.7, eye=0.6, smile=0.3, look=(0.4, -0.3))])


BURP = 2.4


# ---- punchline: Bua arrives at night to an empty plate; the crow burps
def fx_night(ctx, tl, tg, d):
    burp = d - BURP
    u = tl - burp
    puff = math.sin(min(max(u / 0.5, 0), 1) * math.pi)
    bird(ctx, 640, PARAPET, 1.7, tg, face=-1, puff=puff, caw=0.5 * puff)
    if 0 < u < 1.6:
        _text(ctx, 'BURP!', 470, PARAPET - 170 - u * 30, 74, '#fff2a8', font='Yatra One', outline=LINE,
              alpha=smooth(u / 0.15) * (1 - smooth((u - 1.1) / 0.5)))


shot('bua', lines=['p3'], sub='bottom', pre=1.4, post=3.0, set='yard', night=1.0, tint=(0.62, 0.68, 0.95), music='finale', fx=fx_night,
     cam=move((540, 1100, 1.02), (540, 1140, 1.1)), sfx=[(0.2, 'footsteps'), (6.4, 'gulp')],
     props_front=[('table', 700, 1600, 0.9), ('samosas', 700, 1385, 0.9, {'n': 0, 'steam': 0})],
     actors=[Actor('bua', 'stand', at=(880, 1900), scale=1.0, arms='hips', expr='angry', look=(-0.6, 0.3), turn=-0.3, talk=False),
             Actor('pappu', 'stand', at=(330, 1900), scale=1.0, arms='shrug', expr='worried', sweat=1.0, look=(0.6, 0.0), turn=0.3)])

# ---- Kaalu's Rule
shot('end', lines=['k9', 'k10'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
     cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
     actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
