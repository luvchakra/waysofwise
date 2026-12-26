"""The Ways of Money, Season 1, episodes 2 to 10 (2026-12-20): what the new stories need on top of kamal.py.

- Papa (Vikram), the Bharosa Bank cashier, as a person.
- Sets: 'bharosa' (the Bharosa Bank branch at the colony gate, with its glass ATM room), 'kitchen' (Shalini's
  Tiffin Service: the stove, the order slate and the stacked steel tiffins) and 'cards' (Chavanni's glow as a
  picture board: things pop in one by one while she talks, can slide into baskets, get crossed out or circled).
- Icons for the cards (notes, coins, tiffins, the ATM, a phone with a QR code, baskets, jars, a goal chart, a
  passbook...) and the same things as props and things in hands.

Everything is drawn with cairo, like the rest of the kit. Card words stay inside the text area of
production/safe-zones.json (y 0.14..0.78, x 0.06..0.87): boards sit between y 560 and 1480 and the shots that show
them put their captions in the 'top' slot.
"""
import math
import random
from .art import setc, mix, ellipse, fill_stroke, rad_grad, lin_grad, poly
from .sets import smooth, lerp, sky, PROPS
from . import people, scisets
from .people import LINE
from .kirana import _text, _rr, _sack, _star
from . import kamal
from .kamal import note, small_coin, gullak, toy_car, shoes, kulfi_stick, cowrie, _diary

W, H = 1080, 1920

# ---------------------------------------------------------------- Papa
PAPA = dict(name='papa', height=820, head=110, shoulder=100, hip=86, leg=250,
            skin='#a8714a', skin_shade='#84552f', skin_light='#c88f64', blush='#c9634e',
            hair='#1c1410', hair_light='#463428', style='short', mustache=True, glasses=True,
            top='#9cc6e8', top_shade='#7aa6cc', top_print='#9cc6e8', top_len=0.55, sleeve='full',
            bottom='#4a4f5a', bottom_shade='#363a42', shoe='#2a1e16', shoe2='#2a1e16',
            iris='#3a2210', lashes=False, eye_size=1.0, brow='#1c1410')
PAPA['top_len'] = 0.0   # a shirt, not a kurta
people.PEOPLE.update(papa=PAPA)


# ---------------------------------------------------------------- small things (icons, props, things in hands)
NOTE_COL = {'10': '#c98a54', '20': '#c8d36a', '50': '#7fcfd6', '100': '#b8a3d9', '200': '#f0b545', '500': '#b9b6a8'}


def money_note(ctx, x, y, s=1.0, val='100', sym='₹', col=None, ang=0.0, a=1.0, face=False, t=0.0):
    """A note of any value and currency sign. face=True gives it eyes, a smile and little legs (Sau)."""
    col = col or NOTE_COL.get(val, '#c8d36a')
    lw = 3.0 * s
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.push_group()
    if face:   # little legs under the note
        for k, side in enumerate((-1, 1)):
            st = math.sin(t * 8 + k * math.pi) * 10 * s
            ctx.move_to(side * 30 * s, 38 * s)
            ctx.line_to(side * 30 * s + st, 78 * s)
            setc(ctx, LINE)
            ctx.set_line_width(5 * s)
            ctx.stroke()
            ellipse(ctx, side * 30 * s + st + side * 6 * s, 80 * s, 12 * s, 6 * s)
            setc(ctx, LINE)
            ctx.fill()
    _rr(ctx, -80 * s, -40 * s, 160 * s, 80 * s, 6 * s)
    ctx.set_source(lin_grad(-80 * s, 0, 80 * s, 0, [(0, mix(col, '#ffffff', 0.25)), (1, mix(col, '#000000', 0.1))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    _rr(ctx, -70 * s, -31 * s, 140 * s, 62 * s, 4 * s)
    setc(ctx, mix(col, '#000000', 0.35), 0.6)
    ctx.set_line_width(1.6 * s)
    ctx.stroke()
    if face:
        for ex in (22, 50):
            ellipse(ctx, ex * s, -6 * s, 7 * s, 9 * s)
            setc(ctx, '#ffffff')
            ctx.fill()
            ellipse(ctx, ex * s + 1 * s, -4 * s, 4 * s, 5 * s)
            setc(ctx, LINE)
            ctx.fill()
        ctx.arc(36 * s, 8 * s, 12 * s, 0.2, math.pi - 0.2)
        setc(ctx, LINE)
        ctx.set_line_width(3 * s)
        ctx.stroke()
    else:
        ellipse(ctx, 38 * s, 0, 20 * s, 24 * s)   # watermark window
        setc(ctx, (1, 1, 1, 0.45))
        ctx.fill()
    _text(ctx, sym + val, -28 * s, -2 * s, (30 if len(val) < 3 else 26) * s, mix(col, '#000000', 0.6), font='Inter', bold=True)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


def rupee_coin(ctx, x, y, s=1.0, val='10', a=1.0):
    """A rupee coin: the ten is two-coloured (gold middle, silver ring), the others steel."""
    r = 30 * s
    if val == '10':
        ellipse(ctx, x, y, r, r)
        ctx.set_source(rad_grad(x - 8 * s, y - 8 * s, 2, r, [(0, '#f2f4f6'), (1, '#9aa5b1')]))
        ctx.fill_preserve()
        setc(ctx, LINE, a)
        ctx.set_line_width(2.6 * s)
        ctx.stroke()
        ellipse(ctx, x, y, r * 0.66, r * 0.66)
        ctx.set_source(rad_grad(x - 6 * s, y - 6 * s, 2, r * 0.7, [(0, '#fbe7a0'), (1, '#c99a2e')]))
        ctx.fill()
    else:
        ellipse(ctx, x, y, r * (0.8 if val == '1' else 0.9), r * (0.8 if val == '1' else 0.9))
        ctx.set_source(rad_grad(x - 8 * s, y - 8 * s, 2, r, [(0, '#f6f8fa'), (1, '#a2adb8')]))
        ctx.fill_preserve()
        setc(ctx, LINE, a)
        ctx.set_line_width(2.6 * s)
        ctx.stroke()
    _text(ctx, val, x, y, 24 * s, '#3a3020', a, font='Inter', bold=True)


def tiffin(ctx, x, y, s=1.0):
    """A three-tier steel tiffin carrier. (x, y) = its base."""
    lw = 3.2 * s
    for k in range(3):
        yy = y - k * 46 * s
        _rr(ctx, x - 48 * s, yy - 44 * s, 96 * s, 44 * s, 10 * s)
        ctx.set_source(lin_grad(x - 48 * s, 0, x + 48 * s, 0, [(0, '#f6f8fa'), (0.5, '#cdd5dd'), (1, '#8e99a5')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw)
        ctx.stroke()
    ctx.move_to(x - 54 * s, y - 20 * s)
    ctx.line_to(x - 54 * s, y - 170 * s)
    ctx.curve_to(x - 54 * s, y - 200 * s, x + 54 * s, y - 200 * s, x + 54 * s, y - 170 * s)
    ctx.line_to(x + 54 * s, y - 20 * s)
    setc(ctx, '#7d8792')
    ctx.set_line_width(6 * s)
    ctx.stroke()


def account_book(ctx, x, y, s=1.0, title='ACCOUNT', rows=(), a=1.0):
    """A big open ledger. rows: up to 4 short strings written on its right page."""
    lw = 3.4 * s
    _rr(ctx, x - 170 * s, y - 110 * s, 340 * s, 220 * s, 12 * s)
    fill_stroke(ctx, '#a0522d', lw, LINE)
    for side in (-1, 1):
        _rr(ctx, x + (0 if side > 0 else -158) * s, y - 100 * s, 158 * s, 200 * s, 6 * s)
        fill_stroke(ctx, '#fffaf0', lw * 0.7, LINE)
        for k in range(6):
            ctx.move_to(x + (12 if side > 0 else -148) * s, y - 60 * s + k * 28 * s)
            ctx.line_to(x + (148 if side > 0 else -12) * s, y - 60 * s + k * 28 * s)
        setc(ctx, '#9fc3e8', 0.7)
        ctx.set_line_width(1.6 * s)
        ctx.stroke()
    _text(ctx, title, x - 80 * s, y - 76 * s, 24 * s, '#1f4fa8', a, font='Kalam', bold=True)
    for k, r in enumerate(rows[:5]):
        _text(ctx, r, x + 80 * s, y - 50 * s + k * 30 * s, 22 * s, '#1f4fa8', a, font='Kalam', bold=True)


def atm(ctx, x, y, s=1.0, t=0.0, notes=0.0):
    """An ATM. (x, y) = its base. notes (0..1): three notes slide out of the slot."""
    lw = 3.6 * s
    _rr(ctx, x - 110 * s, y - 380 * s, 220 * s, 380 * s, 16 * s)
    ctx.set_source(lin_grad(x - 110 * s, 0, x + 110 * s, 0, [(0, '#6a7a8a'), (0.5, '#4a5866'), (1, '#323c46')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    _rr(ctx, x - 80 * s, y - 350 * s, 160 * s, 110 * s, 8 * s)   # screen
    ctx.set_source(lin_grad(0, y - 350 * s, 0, y - 240 * s, [(0, '#8fd0f0'), (1, '#3f8fc0')]))
    ctx.fill()
    _text(ctx, '₹', x, y - 296 * s, 54 * s, '#ffffff', font='Inter', bold=True)
    for r in range(3):   # keypad
        for c in range(3):
            _rr(ctx, x - 60 * s + c * 42 * s, y - 220 * s + r * 34 * s, 34 * s, 26 * s, 5 * s)
            setc(ctx, '#c9d1d9')
            ctx.fill()
    _rr(ctx, x - 70 * s, y - 100 * s, 140 * s, 16 * s, 6 * s)   # the slot
    setc(ctx, '#1a1f24')
    ctx.fill()
    if notes > 0.01:
        k = smooth(min(1.0, notes))
        for j in range(3):
            money_note(ctx, x + (j - 1) * 6 * s, y - 92 * s + k * (60 + j * 10) * s, 0.7 * s, '100', ang=0.05 * (j - 1))


def phone(ctx, x, y, s=1.0, screen='qr', msg=None, a=1.0, t=0.0):
    """A phone, upright. (x, y) = its middle. screen: 'qr' (scan box), 'paid' (a green tick and ₹ amount in msg),
    'msg' (a message bubble with the words in msg), 'off'."""
    lw = 3.4 * s
    _rr(ctx, x - 70 * s, y - 130 * s, 140 * s, 260 * s, 20 * s)
    fill_stroke(ctx, '#2b2f36', lw, LINE)
    _rr(ctx, x - 60 * s, y - 112 * s, 120 * s, 214 * s, 10 * s)
    setc(ctx, '#f4f8fc' if screen != 'off' else '#10151a')
    ctx.fill()
    if screen == 'qr':
        qr(ctx, x, y - 10 * s, 0.7 * s)
        ctx.rectangle(x - 46 * s, y - 56 * s + (math.sin(t * 4) * 0.5 + 0.5) * 90 * s, 92 * s, 3 * s)
        setc(ctx, '#e0393e', 0.8)
        ctx.fill()
    elif screen == 'paid':
        ellipse(ctx, x, y - 30 * s, 34 * s, 34 * s)
        setc(ctx, '#2aa65a')
        ctx.fill()
        ctx.move_to(x - 16 * s, y - 30 * s)
        ctx.line_to(x - 4 * s, y - 16 * s)
        ctx.line_to(x + 18 * s, y - 44 * s)
        setc(ctx, '#ffffff')
        ctx.set_line_width(7 * s)
        ctx.stroke()
        _text(ctx, msg or 'PAID', x, y + 34 * s, 26 * s, '#1f6a3a', font='Inter', bold=True)
    elif screen == 'msg':
        _rr(ctx, x - 52 * s, y - 80 * s, 104 * s, 120 * s, 12 * s)
        setc(ctx, '#ffe9a8')
        ctx.fill()
        for k, ln in enumerate((msg or '').split('|')[:4]):
            _text(ctx, ln, x, y - 58 * s + k * 26 * s, 17 * s, '#a01818', font='Inter', bold=True)


def qr(ctx, x, y, s=1.0):
    """A QR-code-looking square (random blocks, three corner eyes). (x, y) = its middle."""
    n, c = 13, 9 * s
    x0, y0 = x - n * c / 2, y - n * c / 2
    ctx.rectangle(x0 - 8 * s, y0 - 8 * s, n * c + 16 * s, n * c + 16 * s)
    setc(ctx, '#ffffff')
    ctx.fill()
    rnd = random.Random(11)
    for i in range(n):
        for j in range(n):
            eye = (i < 4 and j < 4) or (i > n - 5 and j < 4) or (i < 4 and j > n - 5)
            if eye or rnd.random() < 0.45:
                if eye and not ((i in (0, 3) or j in (0, 3) or i in (n - 1, n - 4) or j in (n - 1, n - 4)) or
                                (1 <= i % (n - 4 if i > 4 else 99) <= 2 and False)):
                    inner = (1 <= i <= 2 or n - 3 <= i <= n - 2) and (1 <= j <= 2 or n - 3 <= j <= n - 2)
                    if not inner:
                        continue
                ctx.rectangle(x0 + i * c, y0 + j * c, c + 0.5, c + 0.5)
    setc(ctx, '#141414')
    ctx.fill()


def basket(ctx, x, y, s=1.0, label='', col='#c98a3e'):
    """A woven basket. (x, y) = its base middle; the label is painted on a tag in front."""
    lw = 3.6 * s
    poly(ctx, [(x - 150 * s, y - 150 * s), (x + 150 * s, y - 150 * s), (x + 120 * s, y), (x - 120 * s, y)])
    ctx.set_source(lin_grad(0, y - 150 * s, 0, y, [(0, mix(col, '#ffffff', 0.15)), (1, mix(col, '#000000', 0.2))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    for k in range(1, 5):
        yy = y - 150 * s + k * 30 * s
        ctx.move_to(x - (150 - k * 6) * s, yy)
        ctx.line_to(x + (150 - k * 6) * s, yy)
    setc(ctx, mix(col, '#000000', 0.35), 0.6)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    ellipse(ctx, x, y - 150 * s, 152 * s, 22 * s)
    fill_stroke(ctx, mix(col, '#000000', 0.15), lw, LINE)
    if label:
        _rr(ctx, x - 110 * s, y - 104 * s, 220 * s, 62 * s, 12 * s)
        fill_stroke(ctx, '#fffaf0', lw * 0.7, LINE)
        _text(ctx, label, x, y - 73 * s, 40 * s, '#c0392b', font='Kalam', bold=True)


def jar(ctx, x, y, s=1.0, label='', fill=0.0, col='#8fd0f0'):
    """A glass jar with a label. fill (0..1): how full of coins it is. (x, y) = its base."""
    lw = 3.4 * s
    _rr(ctx, x - 70 * s, y - 190 * s, 140 * s, 190 * s, 26 * s)
    setc(ctx, (0.85, 0.95, 1.0, 0.45))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    if fill > 0.01:
        h = 170 * s * min(1.0, fill)
        ctx.save()
        _rr(ctx, x - 64 * s, y - 184 * s, 128 * s, 178 * s, 22 * s)
        ctx.clip()
        rnd = random.Random(3)
        for k in range(int(26 * min(1.0, fill))):
            small_coin(ctx, x - 44 * s + (k % 4) * 30 * s + rnd.uniform(-4, 4) * s, y - 20 * s - (k // 4) * 26 * s,
                       0.9 * s, '', '#d9b44a' if k % 3 else '#c9d1d9')
        ctx.restore()
    _rr(ctx, x - 60 * s, y - 214 * s, 120 * s, 30 * s, 8 * s)
    fill_stroke(ctx, col, lw * 0.8, LINE)
    if label:
        _rr(ctx, x - 64 * s, y - 120 * s, 128 * s, 50 * s, 8 * s)
        fill_stroke(ctx, '#fffaf0', lw * 0.6, LINE)
        _text(ctx, label, x, y - 95 * s, 30 * s, '#1f4fa8', font='Kalam', bold=True)


def goal_chart(ctx, x, y, s=1.0, done=0.0, boxes=7, title='WATER GUN ₹150', a=1.0):
    """Ira's goal chart: the goal at the top, a row of boxes, done (0..boxes) coloured in. (x, y) = its middle."""
    lw = 3.4 * s
    w, h = 460 * s, 300 * s
    _rr(ctx, x - w / 2, y - h / 2, w, h, 14 * s)
    fill_stroke(ctx, '#fffdf6', lw, LINE)
    _text(ctx, title, x, y - h / 2 + 46 * s, 34 * s, '#c0392b', a, font='Kalam', bold=True)
    watergun(ctx, x, y - 20 * s, 0.55 * s)
    bw = (w - 40 * s) / boxes
    for k in range(boxes):
        bx = x - w / 2 + 20 * s + k * bw
        ctx.rectangle(bx + 4 * s, y + 60 * s, bw - 8 * s, 64 * s)
        f = max(0.0, min(1.0, done - k))
        if f > 0:
            setc(ctx, '#3aa26b', 0.25 + 0.75 * f)
            ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw * 0.7)
        ctx.stroke()
        _text(ctx, str(k + 1), bx + bw / 2, y + 92 * s, 22 * s, '#2a3a4a', a, font='Inter', bold=True)


def watergun(ctx, x, y, s=1.0):
    """A big blue toy water gun. (x, y) = its middle."""
    lw = 3.6 * s
    _rr(ctx, x - 120 * s, y - 40 * s, 200 * s, 56 * s, 20 * s)
    fill_stroke(ctx, '#2f8fdc', lw, LINE)
    _rr(ctx, x + 70 * s, y - 26 * s, 70 * s, 22 * s, 8 * s)
    fill_stroke(ctx, '#f2c12e', lw, LINE)
    poly(ctx, [(x - 70 * s, y + 10 * s), (x - 30 * s, y + 10 * s), (x - 50 * s, y + 80 * s), (x - 90 * s, y + 80 * s)])
    fill_stroke(ctx, '#2f8fdc', lw, LINE)
    ellipse(ctx, x - 40 * s, y - 62 * s, 44 * s, 30 * s)   # water tank
    fill_stroke(ctx, '#8fd0f0', lw, LINE)


def balloon(ctx, x, y, s=1.0, col='#e0393e'):
    ellipse(ctx, x, y - 60 * s, 46 * s, 58 * s)
    ctx.set_source(rad_grad(x - 14 * s, y - 80 * s, 4, 60 * s, [(0, mix(col, '#ffffff', 0.5)), (1, col)]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    ctx.move_to(x, y)
    ctx.curve_to(x + 14 * s, y + 30 * s, x - 14 * s, y + 50 * s, x, y + 80 * s)
    ctx.stroke()


def candyfloss(ctx, x, y, s=1.0):
    ctx.rectangle(x - 4 * s, y - 40 * s, 8 * s, 60 * s)
    fill_stroke(ctx, '#f6f1e6', 2.4 * s, LINE)
    for k in range(7):
        a = k / 7 * 2 * math.pi
        ellipse(ctx, x + math.cos(a) * 26 * s, y - 80 * s + math.sin(a) * 24 * s, 30 * s, 28 * s)
        setc(ctx, '#ffa8d0')
        ctx.fill()
    ellipse(ctx, x, y - 80 * s, 40 * s, 36 * s)
    setc(ctx, '#ffc2de')
    ctx.fill()


def ball(ctx, x, y, s=1.0):
    ellipse(ctx, x, y, 40 * s, 40 * s)
    ctx.set_source(rad_grad(x - 12 * s, y - 12 * s, 3, 44 * s, [(0, '#ff6a5a'), (1, '#a8201a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    ctx.arc(x - 64 * s, y, 66 * s, -0.55, 0.55)
    ctx.stroke()
    ctx.arc(x + 64 * s, y, 66 * s, math.pi - 0.55, math.pi + 0.55)
    ctx.stroke()


def bottle(ctx, x, y, s=1.0):
    _rr(ctx, x - 28 * s, y - 130 * s, 56 * s, 130 * s, 14 * s)
    setc(ctx, (0.7, 0.9, 1.0, 0.85))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    _rr(ctx, x - 14 * s, y - 154 * s, 28 * s, 26 * s, 5 * s)
    fill_stroke(ctx, '#2f8fdc', 3 * s, LINE)
    ctx.rectangle(x - 28 * s, y - 80 * s, 56 * s, 30 * s)
    setc(ctx, '#2f8fdc', 0.6)
    ctx.fill()


def toffees(ctx, x, y, s=1.0):
    _rr(ctx, x - 70 * s, y - 70 * s, 140 * s, 70 * s, 10 * s)
    fill_stroke(ctx, '#e0393e', 3 * s, LINE)
    for k, col in enumerate(('#f2c12e', '#3aa26b', '#2f8fdc')):
        cx = x - 40 * s + k * 40 * s
        ellipse(ctx, cx, y - 36 * s, 16 * s, 11 * s)
        fill_stroke(ctx, col, 2 * s, LINE)
        for side in (-1, 1):
            poly(ctx, [(cx + side * 14 * s, y - 36 * s), (cx + side * 26 * s, y - 46 * s), (cx + side * 26 * s, y - 26 * s)])
            fill_stroke(ctx, col, 2 * s, LINE)


def medicine(ctx, x, y, s=1.0):
    _rr(ctx, x - 40 * s, y - 110 * s, 80 * s, 110 * s, 10 * s)
    fill_stroke(ctx, '#f6f1e6', 3 * s, LINE)
    _rr(ctx, x - 32 * s, y - 134 * s, 64 * s, 28 * s, 6 * s)
    fill_stroke(ctx, '#e0393e', 3 * s, LINE)
    ctx.rectangle(x - 8 * s, y - 80 * s, 16 * s, 46 * s)
    ctx.rectangle(x - 23 * s, y - 65 * s, 46 * s, 16 * s)
    setc(ctx, '#e0393e')
    ctx.fill()


def gamepad(ctx, x, y, s=1.0):
    _rr(ctx, x - 90 * s, y - 70 * s, 180 * s, 80 * s, 36 * s)
    fill_stroke(ctx, '#3a3d48', 3.4 * s, LINE)
    ctx.rectangle(x - 62 * s, y - 36 * s, 36 * s, 12 * s)
    ctx.rectangle(x - 50 * s, y - 48 * s, 12 * s, 36 * s)
    setc(ctx, '#c9d1d9')
    ctx.fill()
    for k, col in enumerate(('#e0393e', '#3aa26b')):
        ellipse(ctx, x + 36 * s + k * 26 * s, y - 34 * s - (k * 10 - 5) * s, 10 * s, 10 * s)
        setc(ctx, col)
        ctx.fill()


def raincoat(ctx, x, y, s=1.0, torn=False, heroes=False):
    """A child's raincoat on a hanger. (x, y) = the hanger hook."""
    lw = 3.4 * s
    ctx.arc(x, y + 6 * s, 10 * s, math.pi, 2 * math.pi)
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    col = '#f2c12e' if not heroes else '#2f8fdc'
    poly(ctx, [(x - 40 * s, y + 20 * s), (x + 40 * s, y + 20 * s), (x + 80 * s, y + 200 * s), (x - 80 * s, y + 200 * s)])
    fill_stroke(ctx, col, lw, LINE)
    if not torn:
        poly(ctx, [(x - 40 * s, y + 24 * s), (x - 90 * s, y + 130 * s), (x - 70 * s, y + 140 * s), (x - 36 * s, y + 70 * s)])
        fill_stroke(ctx, col, lw, LINE)
    poly(ctx, [(x + 40 * s, y + 24 * s), (x + 90 * s, y + 130 * s), (x + 70 * s, y + 140 * s), (x + 36 * s, y + 70 * s)])
    fill_stroke(ctx, col, lw, LINE)
    if heroes:
        _star(ctx, x, y + 110 * s, 30 * s, 1)
        setc(ctx, '#f2c12e')
        ctx.fill()


def passbook(ctx, x, y, s=1.0, rows=(), a=1.0):
    """Monty's Bharosa Bank passbook, open. rows: up to 4 strings."""
    account_book(ctx, x, y, s, 'BHAROSA BANK', rows, a)


def lock(ctx, x, y, s=1.0, label='PIN'):
    lw = 3.6 * s
    ctx.arc(x, y - 60 * s, 40 * s, math.pi, 2 * math.pi)
    setc(ctx, '#7d8792')
    ctx.set_line_width(14 * s)
    ctx.stroke()
    _rr(ctx, x - 64 * s, y - 64 * s, 128 * s, 100 * s, 14 * s)
    ctx.set_source(lin_grad(x - 64 * s, 0, x + 64 * s, 0, [(0, '#f8d36a'), (1, '#c4901f')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    _text(ctx, label, x, y - 14 * s, 32 * s, '#5a3a08', font='Inter', bold=True)


def tin(ctx, x, y, s=1.0, coins=0.0, rusty=False):
    """A little round tin (Monty's sharing tin, Dheeru's fortune). coins (0..1) shows coins piled on top."""
    lw = 3.2 * s
    col = '#b5653a' if rusty else '#e0393e'
    _rr(ctx, x - 60 * s, y - 70 * s, 120 * s, 70 * s, 10 * s)
    fill_stroke(ctx, col, lw, LINE)
    ellipse(ctx, x, y - 70 * s, 60 * s, 14 * s)
    fill_stroke(ctx, mix(col, '#ffffff', 0.25), lw, LINE)
    if coins > 0.01:
        for k in range(int(9 * min(1, coins))):
            rupee_coin(ctx, x - 36 * s + (k % 4) * 24 * s, y - 80 * s - (k // 4) * 16 * s, 0.6 * s, '10')


def leaf(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.5)
    ellipse(ctx, 0, 0, 50 * s, 26 * s)
    fill_stroke(ctx, '#5aa83c', 3 * s, LINE)
    ctx.move_to(-46 * s, 0)
    ctx.line_to(46 * s, 0)
    ctx.stroke()
    ctx.restore()


def cardboard_atm(ctx, x, y, s=1.0, sign=True):
    """Monty's MAGIC ATM: a cardboard box with a slot. (x, y) = its base."""
    lw = 3.6 * s
    ctx.rectangle(x - 120 * s, y - 220 * s, 240 * s, 220 * s)
    fill_stroke(ctx, '#c99a62', lw, LINE)
    poly(ctx, [(x - 120 * s, y - 220 * s), (x - 90 * s, y - 250 * s), (x + 150 * s, y - 250 * s), (x + 120 * s, y - 220 * s)])
    fill_stroke(ctx, '#ddb47e', lw, LINE)
    _rr(ctx, x - 50 * s, y - 120 * s, 100 * s, 12 * s, 4 * s)
    setc(ctx, '#3a2412')
    ctx.fill()
    if sign:
        _rr(ctx, x - 100 * s, y - 206 * s, 200 * s, 64 * s, 6 * s)
        fill_stroke(ctx, '#fffaf0', lw * 0.6, LINE)
        _text(ctx, "MONTY'S", x, y - 190 * s, 22 * s, '#e0393e', font='Kalam', bold=True)
        _text(ctx, 'MAGIC ATM', x, y - 162 * s, 26 * s, '#1f4fa8', font='Kalam', bold=True)


def slate(ctx, x, y, s=1.0, lines=('TODAY: 20 TIFFINS',)):
    _rr(ctx, x - 150 * s, y - 100 * s, 300 * s, 200 * s, 10 * s)
    fill_stroke(ctx, '#8a5e36', 6 * s, LINE)
    ctx.rectangle(x - 136 * s, y - 86 * s, 272 * s, 172 * s)
    setc(ctx, '#2d3a32')
    ctx.fill()
    for k, ln in enumerate(lines[:4]):
        _text(ctx, ln, x, y - 54 * s + k * 40 * s, 26 * s, '#f6f1e6', font='Kalam', bold=True)


def big_text(ctx, x, y, s=1.0, txt='', col='#ffe9a0'):
    _text(ctx, txt, x, y, 76 * s, col, font='Inter', bold=True, outline='#1a2a44', ow=6 * s)


def label_card(ctx, x, y, s=1.0, txt='', col='#fffaf0', fg='#1f4fa8'):
    ctx.select_font_face('Kalam')
    _rr(ctx, x - 150 * s, y - 40 * s, 300 * s, 80 * s, 16 * s)
    fill_stroke(ctx, col, 3 * s, LINE)
    _text(ctx, txt, x, y, 40 * s, fg, font='Kalam', bold=True)


def bank_icon(ctx, x, y, s=1.0):
    """A little bank building with columns. (x, y) = its base."""
    lw = 3.4 * s
    poly(ctx, [(x - 150 * s, y - 200 * s), (x, y - 290 * s), (x + 150 * s, y - 200 * s)])
    fill_stroke(ctx, '#e9e1cf', lw, LINE)
    ctx.rectangle(x - 140 * s, y - 30 * s, 280 * s, 30 * s)
    fill_stroke(ctx, '#d6cdb6', lw, LINE)
    for k in range(4):
        ctx.rectangle(x - 116 * s + k * 70 * s, y - 196 * s, 32 * s, 166 * s)
        fill_stroke(ctx, '#f6f1e6', lw * 0.8, LINE)
    _text(ctx, '₹', x, y - 232 * s, 40 * s, '#1f7a5a', font='Inter', bold=True)


def scam_msg(ctx, x, y, s=1.0):
    """A big message bubble: 'YOU WON ₹10,000! SEND YOUR PIN'."""
    _rr(ctx, x - 200 * s, y - 110 * s, 400 * s, 200 * s, 30 * s)
    fill_stroke(ctx, '#ffe9a8', 4 * s, LINE)
    poly(ctx, [(x - 120 * s, y + 88 * s), (x - 160 * s, y + 150 * s), (x - 70 * s, y + 88 * s)])
    fill_stroke(ctx, '#ffe9a8', 4 * s, LINE)
    _text(ctx, 'YOU WON ₹10,000!', x, y - 46 * s, 38 * s, '#c0392b', font='Inter', bold=True)
    _text(ctx, 'SEND YOUR PIN', x, y + 22 * s, 38 * s, '#1f2a44', font='Inter', bold=True)


ICONS = {
    'note': lambda c, x, y, s, t, a, it: money_note(c, x, y, s, it.get('val', '100'), it.get('sym', '₹'), it.get('col'),
                                                    it.get('ang', 0.0), face=it.get('face', False), t=t),
    'coin': lambda c, x, y, s, t, a, it: rupee_coin(c, x, y, s, it.get('val', '10')),
    'gullak': lambda c, x, y, s, t, a, it: gullak(c, x, y, s, t, 0.0, it.get('col')),
    'tiffin': lambda c, x, y, s, t, a, it: tiffin(c, x, y, s),
    'book': lambda c, x, y, s, t, a, it: account_book(c, x, y, s, it.get('title', 'ACCOUNT'), it.get('rows', ())),
    'passbook': lambda c, x, y, s, t, a, it: passbook(c, x, y, s, it.get('rows', ())),
    'atm': lambda c, x, y, s, t, a, it: atm(c, x, y, s, t, it.get('notes', 0.0)),
    'phone': lambda c, x, y, s, t, a, it: phone(c, x, y, s, it.get('screen', 'qr'), it.get('msg'), t=t),
    'qr': lambda c, x, y, s, t, a, it: qr(c, x, y, s),
    'basket': lambda c, x, y, s, t, a, it: basket(c, x, y, s, it.get('label', ''), it.get('col', '#c98a3e')),
    'jar': lambda c, x, y, s, t, a, it: jar(c, x, y, s, it.get('label', ''), it.get('fill', 0.0), it.get('col', '#8fd0f0')),
    'chart': lambda c, x, y, s, t, a, it: goal_chart(c, x, y, s, it.get('done', 0.0), it.get('boxes', 7), it.get('title', 'WATER GUN ₹150')),
    'watergun': lambda c, x, y, s, t, a, it: watergun(c, x, y, s),
    'balloon': lambda c, x, y, s, t, a, it: balloon(c, x, y, s),
    'candy': lambda c, x, y, s, t, a, it: candyfloss(c, x, y, s),
    'ball': lambda c, x, y, s, t, a, it: ball(c, x, y, s),
    'water': lambda c, x, y, s, t, a, it: bottle(c, x, y, s),
    'rice': lambda c, x, y, s, t, a, it: _sack(c, x, y, 120 * s, 130 * s, it.get('label', 'चावल')),
    'toffee': lambda c, x, y, s, t, a, it: toffees(c, x, y, s),
    'medicine': lambda c, x, y, s, t, a, it: medicine(c, x, y, s),
    'game': lambda c, x, y, s, t, a, it: gamepad(c, x, y, s),
    'shoe': lambda c, x, y, s, t, a, it: shoes(c, x, y, s),
    'raincoat': lambda c, x, y, s, t, a, it: raincoat(c, x, y, s, it.get('torn', False), it.get('heroes', False)),
    'lock': lambda c, x, y, s, t, a, it: lock(c, x, y, s, it.get('label', 'PIN')),
    'tin': lambda c, x, y, s, t, a, it: tin(c, x, y, s, it.get('coins', 0.0), it.get('rusty', False)),
    'leaf': lambda c, x, y, s, t, a, it: leaf(c, x, y, s),
    'bank': lambda c, x, y, s, t, a, it: bank_icon(c, x, y, s),
    'msg': lambda c, x, y, s, t, a, it: scam_msg(c, x, y, s),
    'car': lambda c, x, y, s, t, a, it: toy_car(c, x, y, s, t=t),
    'kulfi': lambda c, x, y, s, t, a, it: kulfi_stick(c, x, y, s),
    'cowrie': lambda c, x, y, s, t, a, it: cowrie(c, x, y, s),
    'diary': lambda c, x, y, s, t, a, it: _diary(c, x, y, s, 3.4 * s),
    'text': lambda c, x, y, s, t, a, it: big_text(c, x, y, s, it.get('txt', ''), it.get('col', '#ffe9a0')),
    'label': lambda c, x, y, s, t, a, it: label_card(c, x, y, s, it.get('txt', ''), it.get('col', '#fffaf0'), it.get('fg', '#1f4fa8')),
    'sparkle': lambda c, x, y, s, t, a, it: _sparkles(c, x, y, s, t),
}


def _sparkles(ctx, x, y, s, t):
    for k in range(5):
        a = k / 5 * 2 * math.pi + t
        _star(ctx, x + math.cos(a) * 60 * s, y + math.sin(a) * 40 * s, (10 + 6 * abs(math.sin(t * 3 + k))) * s, 1)
        setc(ctx, '#fff4a0')
        ctx.fill()


def icon(ctx, kind, x, y, s=1.0, t=0.0, a=1.0, **it):
    ICONS[kind](ctx, x, y, s, t, a, it)


# ---------------------------------------------------------------- the 'cards' set: Chavanni's glow as a picture board
def _glow_back(ctx, t):
    ctx.rectangle(-400, -700, W + 800, H + 1400)
    ctx.set_source(rad_grad(540, 900, 80, 1300, [(0, '#2e4a6a'), (0.6, '#1a2a44'), (1, '#0c1424')]))
    ctx.fill()
    r = random.Random(14)
    for _ in range(28):
        x, y, rr = r.uniform(-100, W + 100), r.uniform(-200, H + 200), r.uniform(20, 70)
        ellipse(ctx, x + math.sin(t * 0.3 + x) * 10, y, rr, rr)
        setc(ctx, (0.8, 0.9, 1.0, 0.05 + 0.035 * math.sin(t + y)))
        ctx.fill()


def _pop(u):
    """0..1 appear -> scale with a little overshoot."""
    if u <= 0:
        return 0.0
    if u >= 1:
        return 1.0
    return smooth(u) * (1 + 0.18 * math.sin(u * math.pi))


def cards(ctx, t, items=(), k=0.0, title='', title_k=None, hl=None, cross=(), circle=(), arrows=(), words=None,
          wk=0.0, **kw):
    """Chavanni's glow as a picture board.
    items: dicts with kind (an ICONS key), x, y, s and the icon's own fields (a field may be a function of k); optional 'cap' (a word under it) and
           'to' = (x, y, at): from k >= at the item slides to (x, y) (sorting into baskets), 'at' = the k at which it
           appears (default: its place in the list), 'out' = the k at which it fades away.
    k: how many have appeared (a float; item i pops in as k passes its 'at').
    title: a heading at the top of the board. hl: index of an item to glow. cross / circle: (index, k_at) pairs.
    arrows: (i, j, k_at) curved arrows from item i to item j. words: Money Words [(word, meaning)], shown one
    at a time as wk goes 0..3."""
    _glow_back(ctx, t)
    if words:
        for i, (wd, sub) in enumerate(words):
            a = smooth(min(1, max(0, wk - i - (0.22 if i else 0))) * 2.0)   # after the word before it has gone
            if i < len(words) - 1:
                a *= 1 - smooth(min(1, max(0, wk - i - 1)) * 4.5)
            if a <= 0.01:
                continue
            y = 1150
            _rr(ctx, 110, y - 70, 860, 240, 26)
            setc(ctx, (0.8, 0.9, 1.0, 0.13 * a))
            ctx.fill_preserve()
            setc(ctx, (0.85, 0.92, 1.0, 0.7 * a))
            ctx.set_line_width(4)
            ctx.stroke()
            _text(ctx, wd, 540, y, 72 if len(wd) < 12 else 58, '#ffe9a0', a, font='Inter', bold=True, outline='#2a3a5a', ow=6)
            _text(ctx, sub, 540, y + 96, 40 if len(sub) < 40 else 34, '#f2f6ff', a, font='Kalam', bold=True)
        return
    if title:
        ta = 1.0 if title_k is None else smooth(min(1, max(0, title_k)))
        _text(ctx, title, 540, 600, 62 if len(title) < 18 else 50, '#ffe9a0', ta, font='Kalam', bold=True,
              outline='#1a2a44', ow=6)
    pos = []
    for i, it in enumerate(items):
        at = it.get('at', i)
        u = _pop((k - at) / 0.6)
        x, y = it['x'], it['y']
        if 'to' in it:
            tx, ty, tk = it['to']
            m = smooth(min(1, max(0, (k - tk) / 0.7)))
            x, y = lerp(x, tx, m), lerp(y, ty, m) - math.sin(m * math.pi) * 120
        if 'out' in it:
            u *= 1 - smooth(min(1, max(0, (k - it['out']) / 0.5)))
        pos.append((x, y, u))
        if u <= 0.01:
            continue
        s = it.get('s', 1.0)
        if hl == i:
            ctx.set_source(rad_grad(x, y - 60 * s, 10, 220 * s, [(0, (1, 0.95, 0.6, 0.45)), (1, (1, 0.9, 0.5, 0.0))]))
            ctx.arc(x, y - 60 * s, 220 * s, 0, 6.29)
            ctx.fill()
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(u, u)
        ctx.translate(-x, -y)
        ctx.push_group()
        extra = {kk: (v(k) if callable(v) else v) for kk, v in it.items()
                 if kk not in ('kind', 'x', 'y', 's', 'cap', 'to', 'at', 'out', 'cap_dy', 'cap_size')}
        icon(ctx, it['kind'], x, y, s, t, **extra)
        if it.get('cap'):
            _text(ctx, it['cap'], x, y + it.get('cap_dy', 50) * s, it.get('cap_size', 40), '#fff4d6', font='Kalam',
                  bold=True, outline='#1a2a44', ow=5)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(min(1.0, u))
        ctx.restore()
    for i, ka in cross:
        if i < len(pos) and k >= ka:
            x, y, u = pos[i]
            m = smooth(min(1, (k - ka) / 0.4))
            s = items[i].get('s', 1.0)
            for sgn in (-1, 1):
                ctx.move_to(x - 90 * s, y - 120 * s if sgn > 0 else y + 20 * s)
                ctx.line_to(x - 90 * s + 180 * s * m, (y - 120 * s if sgn > 0 else y + 20 * s) + sgn * 140 * s * m)
            setc(ctx, '#ff4a3a', 0.9)
            ctx.set_line_width(14)
            ctx.stroke()
    for i, ka in circle:
        if i < len(pos) and k >= ka:
            x, y, u = pos[i]
            m = smooth(min(1, (k - ka) / 0.5))
            s = items[i].get('s', 1.0)
            ctx.save()
            ctx.translate(x, y - 50 * s)
            ctx.scale(1.25, 1)
            ctx.arc(0, 0, 120 * s, -math.pi / 2, -math.pi / 2 + 2 * math.pi * m)
            ctx.restore()
            setc(ctx, '#3aff8a', 0.9)
            ctx.set_line_width(10)
            ctx.stroke()
    for i, j, ka in arrows:
        if i < len(pos) and j < len(pos) and k >= ka:
            (x0, y0, _), (x1, y1, _) = pos[i], pos[j]
            m = smooth(min(1, (k - ka) / 0.5))
            kamal._arrow(ctx, x0 + 70, lerp(x0 + 70, x1 - 70, m), y0 - 150, 0.9 * m, True)


# ---------------------------------------------------------------- sets: Bharosa Bank at the colony gate, Mumma's kitchen
def bharosa(ctx, t, sky_tod='dusk', atm_notes=0.0, atm_light=1.0, inside=False, sign_up=0, **kw):
    """The Bharosa Bank branch at the colony gate: green signboard, the branch door on the left, the glass ATM room
    on the right (its machine at x 760, base y 1600). inside=True: the cashier's counter inside the branch. sign_up: the
    signboard this much higher, so captions don't cover it in a wide shot."""
    if inside:
        ctx.rectangle(-400, -700, W + 800, H + 1400)
        ctx.set_source(lin_grad(0, 0, 0, 1500, [(0, '#e9e4d6'), (1, '#d8d0bc')]))
        ctx.fill()
        ctx.rectangle(-400, 1500, W + 800, 1600)
        setc(ctx, '#b9a88a')
        ctx.fill()
        _rr(ctx, 120, 360 - sign_up, 840, 150, 14)
        fill_stroke(ctx, '#1f7a5a', 6, LINE)
        _text(ctx, 'BHAROSA BANK', 540, 425 - sign_up, 64, '#fff4d0', font='Inter', bold=True, outline='#0c3a2a', ow=5)
        _text(ctx, 'CASH · DEPOSIT · WITHDRAWAL', 540, 482 - sign_up, 30, '#f4d35e', font='Inter', bold=True)
        ctx.rectangle(-100, 1180, W + 200, 330)   # counter
        ctx.set_source(lin_grad(0, 1180, 0, 1510, [(0, '#a8784a'), (1, '#7a5230')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(5)
        ctx.stroke()
        for x in (180, 540, 900):   # glass with windows
            _rr(ctx, x - 150, 620, 300, 560, 10)
            setc(ctx, (0.75, 0.88, 0.95, 0.45))
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(4)
            ctx.stroke()
        _rr(ctx, 440, 1060, 200, 120, 10)   # cash drawer
        fill_stroke(ctx, '#5a6470', 4, LINE)
        for k in range(3):
            money_note(ctx, 490 + k * 50, 1110, 0.45, ('100', '50', '200')[k], ang=0.1 * (k - 1))
        return
    sky(ctx, t, sky_tod)
    ctx.rectangle(-600, 1500, W + 1200, 1500)   # pavement
    ctx.set_source(lin_grad(0, 1500, 0, 2400, [(0, '#b8b2a6'), (1, '#8a8478')]))
    ctx.fill()
    for k in range(-3, 12):
        ctx.move_to(k * 140, 1500)
        ctx.line_to(k * 220 - 300, 2400)
    setc(ctx, (0.3, 0.3, 0.3, 0.2))
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.rectangle(-600, 300 - sign_up, W + 1200, 1200 + sign_up)   # the wall goes on past both edges (a wide shot showed black there)
    setc(ctx, '#efe6d2')
    ctx.fill()
    scisets._plaster(ctx, -400, 300 - sign_up, W + 800, 1200 + sign_up, '#efe6d2', seed=9, blot=0.04)
    _rr(ctx, 60, 330 - sign_up, 960, 170, 16)   # signboard
    ctx.set_source(lin_grad(0, 330 - sign_up, 0, 500 - sign_up, [(0, '#1f7a5a'), (1, '#145a42')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(6)
    ctx.stroke()
    _text(ctx, 'BHAROSA BANK', 540, 400 - sign_up, 72, '#fff4d0', font='Inter', bold=True, outline='#0c3a2a', ow=5)
    _text(ctx, 'Kamal Vihar Branch', 540, 465 - sign_up, 36, '#f4d35e', font='Kalam', bold=True)
    # the branch door (left)
    ctx.rectangle(80, 640, 380, 860)
    setc(ctx, '#5a3a22')
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.rectangle(110, 670, 320, 830)
    ctx.set_source(lin_grad(110, 670, 430, 1500, [(0, '#d9c4a0'), (1, '#b89c70')]))
    ctx.fill()
    _text(ctx, 'BRANCH', 270, 760, 40, '#5a3a22', font='Inter', bold=True)
    # the ATM room (right): glass box, lit
    gx0, gx1, gy0 = 560, 960, 620
    ctx.rectangle(gx0, gy0, gx1 - gx0, 1500 - gy0)
    ctx.set_source(lin_grad(0, gy0, 0, 1500, [(0, (0.95, 0.98, 1.0, 0.95)), (1, (0.85, 0.92, 0.98, 0.95))]))
    ctx.fill()
    ctx.set_source(rad_grad(760, 1000, 40, 520, [(0, (1, 1, 0.9, 0.35 * atm_light)), (1, (1, 1, 0.9, 0))]))
    ctx.paint()
    atm(ctx, 760, 1500, 1.15, t, atm_notes)
    ctx.rectangle(gx0, gy0, gx1 - gx0, 1500 - gy0)
    setc(ctx, (0.55, 0.75, 0.9, 0.25))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(6)
    ctx.stroke()
    _rr(ctx, gx0 + 90, gy0 - 70, 220, 60, 10)
    fill_stroke(ctx, '#e0393e', 4, LINE)
    _text(ctx, 'ATM', 760, gy0 - 40, 44, '#ffffff', font='Inter', bold=True)
    poly(ctx, [(gx0 + 40, gy0 + 60), (gx0 + 120, gy0 + 60), (gx0 + 20, gy0 + 420)])
    setc(ctx, (1, 1, 1, 0.3))
    ctx.fill()


def kitchen(ctx, t, tiffins=8, napkins=0.0, steam=1.0, slate_lines=('TODAY: 20 TIFFINS', 'DAL · RICE', 'SABZI · 2 ROTI'), slate_y=None, **kw):
    """Shalini's Tiffin Service: tiled wall, the stove with a pot (steam), the order slate, a counter with stacked
    steel tiffins (tiffins = how many) and a pile of napkins (napkins 0..1, how big the pile still is)."""
    ctx.rectangle(-400, -700, W + 800, H + 1400)
    setc(ctx, '#f6e9cf')
    ctx.fill()
    for i in range(-6, 22):
        for j in range(-6, 30):
            ctx.rectangle(i * 90, j * 90, 90, 90)
    setc(ctx, (0.75, 0.62, 0.45, 0.22))
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.rectangle(-400, 1560, W + 800, 1600)   # floor
    setc(ctx, '#c9a77a')
    ctx.fill()
    ctx.rectangle(-400, 1260, W + 800, 300)   # counter
    ctx.set_source(lin_grad(0, 1260, 0, 1560, [(0, '#8a6a4a'), (1, '#6a4e34')]))
    ctx.fill()
    ctx.rectangle(-400, 1240, W + 800, 30)
    setc(ctx, '#3a3d42')
    ctx.fill()
    slate(ctx, 250, slate_y or 640, 1.0, slate_lines)
    # stove and pot, right
    _rr(ctx, 700, 1170, 300, 70, 10)
    fill_stroke(ctx, '#3a3d42', 4, LINE)
    poly(ctx, [(740, 1170), (960, 1170), (940, 1020), (760, 1020)])
    ctx.set_source(lin_grad(740, 0, 960, 0, [(0, '#e9eef3'), (1, '#8e99a5')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    for k in range(3):
        ph = t * 0.8 + k * 0.6
        yy = 980 - (ph % 1.0) * 220
        ellipse(ctx, 820 + k * 40 + math.sin(ph * 3) * 20, yy, 30, 22)
        setc(ctx, (1, 1, 1, 0.35 * steam * (1 - (ph % 1.0))))
        ctx.fill()
    # stacked tiffins on the counter
    for k in range(int(tiffins)):
        tiffin(ctx, 120 + (k % 4) * 115, 1240 - (k // 4) * 10, 0.62)
    if napkins > 0.01:
        n = max(1, int(14 * napkins))
        for k in range(n):
            _rr(ctx, 560, 1230 - k * 9, 110, 10, 3)
            fill_stroke(ctx, ('#e0393e', '#fff4e0', '#f2c12e')[k % 3], 2, LINE)


scisets.SETS.update(cards=(cards, None), bharosa=(bharosa, None), kitchen=(kitchen, None))


# ---------------------------------------------------------------- props and things in hands
def _prop(fn):
    return lambda ctx, x, y, sc, t=0.0: fn(ctx, x, y, sc)


PROPS.update(
    box_atm=_prop(cardboard_atm), watergun=_prop(watergun), raincoat=_prop(raincoat),
    raincoat_torn=lambda ctx, x, y, sc, t=0.0: raincoat(ctx, x, y, sc, torn=True),
    jar_save=lambda ctx, x, y, sc, t=0.0: jar(ctx, x, y, sc, 'SAVE', 0.5),
    jar_spend=lambda ctx, x, y, sc, t=0.0: jar(ctx, x, y, sc, 'SPEND', 0.2, '#f6c625'),
    jar_share=lambda ctx, x, y, sc, t=0.0: jar(ctx, x, y, sc, 'SHARE', 0.3, '#ffa8d0'),
    goalchart=lambda ctx, x, y, sc, t=0.0: goal_chart(ctx, x, y, sc, 0),
    tin_rusty=lambda ctx, x, y, sc, t=0.0: tin(ctx, x, y, sc, 1.0, True),
    tin_share=lambda ctx, x, y, sc, t=0.0: tin(ctx, x, y, sc, 0.6),
    tiffins=lambda ctx, x, y, sc, t=0.0: [tiffin(ctx, x + k * 70 * sc, y, sc * 0.6) for k in range(3)],
    qr_stand=lambda ctx, x, y, sc, t=0.0: (_rr(ctx, x - 70 * sc, y - 200 * sc, 140 * sc, 180 * sc, 10 * sc),
                                            fill_stroke(ctx, '#fffaf0', 3 * sc, LINE), qr(ctx, x, y - 110 * sc, 0.85 * sc)),
)


def _hold(fn, dx=0, dy=0, sc=1.0, hand=1):
    def h(ctx, hands, s, lw, t):
        x, y = hands[hand]
        fn(ctx, x + dx * s, y + dy * s, s * sc)
    return h


def cricket_bat(ctx, x, y, s=1.0, ang=-0.35):
    """A small wooden cricket bat, handle at (x, y), blade pointing up and a little left."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    _rr(ctx, -9 * s, -70 * s, 18 * s, 80 * s, 8 * s)
    fill_stroke(ctx, '#3b6fb6', 3 * s, LINE)
    _rr(ctx, -26 * s, -250 * s, 52 * s, 185 * s, 14 * s)
    fill_stroke(ctx, '#e8c27a', 3.4 * s, LINE)
    ctx.move_to(0, -235 * s)
    ctx.line_to(0, -80 * s)
    setc(ctx, '#c99a52')
    ctx.set_line_width(3 * s)
    ctx.stroke()
    ctx.restore()


people.HOLDS.update(
    phone=_hold(lambda c, x, y, s: phone(c, x, y, s, 'qr'), 0, -60, 0.55),
    phone_msg=_hold(lambda c, x, y, s: phone(c, x, y, s, 'msg', 'YOU WON!|SEND|YOUR|PIN'), 0, -60, 0.55),
    phone_paid=_hold(lambda c, x, y, s: phone(c, x, y, s, 'paid', '₹80'), 0, -60, 0.55),
    watergun=_hold(watergun, 30, -20, 0.6),
    napkin=_hold(lambda c, x, y, s: (_rr(c, x - 40 * s, y - 30 * s, 80 * s, 40 * s, 4 * s), fill_stroke(c, '#e0393e', 3 * s, LINE)), 0, -10),
    coin10=_hold(lambda c, x, y, s: rupee_coin(c, x, y, s, '10'), 0, -24, 0.8),
    note100=_hold(lambda c, x, y, s: money_note(c, x, y, s, '100', ang=-0.2), 10, -20, 0.6),
    dollar=_hold(lambda c, x, y, s: money_note(c, x, y, s, '10', '$', '#9fcf8a', ang=-0.2), 10, -20, 0.6),
    notes=_hold(lambda c, x, y, s: [money_note(c, x + k * 8 * s, y - k * 10 * s, s, ('100', '200', '500')[k], ang=-0.2) for k in range(3)], 10, -20, 0.5),
    passbook=_hold(lambda c, x, y, s: account_book(c, x, y, s, 'PASSBOOK'), 0, -40, 0.35),
    tiffin=_hold(tiffin, 0, 40, 0.5),
    cricket_bat=_hold(cricket_bat, 0, 10, 1.0),
    pin=_hold(lambda c, x, y, s: (_rr(c, x - 12 * s, y - 150 * s, 24 * s, 220 * s, 12 * s), fill_stroke(c, '#c99a62', 3 * s, LINE)), 0, 0),
    tin=_hold(lambda c, x, y, s: tin(c, x, y, s, 0.6), 0, 30, 0.5),
    letter=_hold(lambda c, x, y, s: (_rr(c, x - 60 * s, y - 40 * s, 120 * s, 80 * s, 6 * s), fill_stroke(c, '#fffaf0', 3 * s, LINE),
                                     money_note(c, x, y - 40 * s, s * 0.6, '10', '$', '#9fcf8a', ang=0.1)), 0, -30, 0.8),
)
