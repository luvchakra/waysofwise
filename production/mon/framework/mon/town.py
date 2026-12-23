"""More of Kamal Vihar for Intermediate and Advanced (mon11 on): the colony road, the toy shop, the park under the neem
tree and a small shop front; and more things to hold. Importing this registers them all."""
import math
import random
from .art import setc, mix, ellipse, fill_stroke, lin_grad, poly
from .sets import sky, PROPS
from . import scisets, people, kamal, kamal_s1 as K, figs as G
from .people import LINE
from .kirana import _text, _rr

W, H = 1080, 1920


def _ground(ctx, y, a, b, bottom=2600):
    ctx.rectangle(-400, y, W + 800, bottom - y)
    ctx.set_source(lin_grad(0, y, 0, 2300, [(0, a), (1, b)]))
    ctx.fill()


def road(ctx, t, sky_tod='morning', hole=0.0, lamp_on=None, chalk=False, **kw):
    """The colony road: the school and the clinic behind, a footpath, a street light, the road in front.
    hole (0..1): a pothole full of water. chalk: hopscotch squares on the footpath."""
    sky(ctx, t, sky_tod)
    _ground(ctx, 1190, '#9fc07a', '#9fc07a', 1400)   # grass behind the school, or a wide shot shows black there
    kamal._flats(ctx, t, sky_tod)
    G.building(ctx, 250, 1330, 1.45, 'SCHOOL', flag=True)
    G.building(ctx, 790, 1330, 1.35, 'CLINIC', '#eef3f6', '#3aa08a', cross=True)
    _ground(ctx, 1330, '#cfc3ac', '#b5a88e')
    for i in range(-3, 10):
        ctx.move_to(i * 150, 1330)
        ctx.line_to(i * 150 - 40, 1480)
    setc(ctx, (0.3, 0.25, 0.2, 0.25))
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(-400, 1480, W + 800, 22)
    fill_stroke(ctx, '#f4f0e4', 3, LINE)
    _ground(ctx, 1502, '#646b78', '#4b515d')
    for i in range(-2, 7):
        _rr(ctx, i * 230 - 40, 1680, 130, 16, 6)
        setc(ctx, '#f6e7a8')
        ctx.fill()
    G.lamp(ctx, 545, 1480, 1.9, (sky_tod in ('night', 'sunset', 'dusk')) if lamp_on is None else lamp_on)
    if hole > 0.02:
        ellipse(ctx, 760, 1790, 190 * hole, 52 * hole)
        fill_stroke(ctx, '#2f333c', 5, LINE)
        ellipse(ctx, 760, 1796, 150 * hole, 34 * hole)
        setc(ctx, '#8a7a5c')
        ctx.fill()
        ellipse(ctx, 730 + 6 * math.sin(t * 2), 1788, 50 * hole, 7 * hole)
        setc(ctx, (1, 1, 1, 0.35))
        ctx.fill()
    if chalk:
        for i in range(4):
            ctx.rectangle(620 + i * 74, 1390, 70, 62)
            setc(ctx, '#ffffff', 0.9)
            ctx.set_line_width(5)
            ctx.stroke()
            _text(ctx, str(i + 1), 655 + i * 74, 1421, 40, '#ffffff', font='Kalam', bold=True)


def toyshop(ctx, t, sign='BIG SALE!', sub='', tag=None, plain=False, **kw):
    """Inside a toy shop: shelves of toys and a banner. plain: the quiet shop next door (no banner, brown shelves)."""
    ctx.rectangle(-400, -700, W + 800, H + 1400)
    ctx.set_source(lin_grad(0, 0, 0, 1600, [(0, '#e4d3b4' if plain else '#ffe3c4'), (1, '#cdb48c' if plain else '#ffc7a6')]))
    ctx.fill()
    _ground(ctx, 1560, '#b88a5c', '#8a6238')
    rnd = random.Random(8)
    for r, y in enumerate((1060, 1300, 1540)):   # the wall above stays bare: captions go there
        ctx.rectangle(20, y, 1040, 24)
        fill_stroke(ctx, '#8a5e36' if plain else '#e0637a', 4, LINE)
        for i in range(7):
            x = 90 + i * 150
            k = ('ball', 'car', 'watergun', 'balloon', 'game', 'big', 'bicycle')[(i * 3 + r * 2) % 7]
            if k == 'big':
                _rr(ctx, x - 44, y - 100, 88, 98, 8)
                fill_stroke(ctx, rnd.choice(['#5ec4c9', '#f2c12e', '#a58bd8']), 4, LINE)
                _text(ctx, '?', x, y - 52, 56, '#ffffff', font='Kalam', bold=True)
            else:
                G.pic(ctx, k, x, y - 58, 112, 108, t)
    if not plain:
        _rr(ctx, 110, 725, 800, 170, 24)
        fill_stroke(ctx, '#d62f3f', 7, LINE)
        _text(ctx, sign, 510, 795 if sub else 810, G.fit(ctx, sign, 92, 740, 'Yatra One', False), '#ffe45a', font='Yatra One', outline='#5a0a14', ow=9)
        if sub:
            _text(ctx, sub, 510, 859, 42, '#ffffff', font='Kalam', bold=True)
    else:
        _rr(ctx, 270, 780, 480, 100, 14)
        fill_stroke(ctx, '#6d4a2c', 5, LINE)
        _text(ctx, 'Toys' if sign == 'BIG SALE!' else sign, 510, 830, G.fit(ctx, sign, 58, 440) if sign != 'BIG SALE!' else 58, '#f6e7c8', font='Kalam', bold=True)


def park(ctx, t, sky_tod='morning', mat=True, board='', **kw):
    """The colony park: a big neem tree with a round seat, a mat on the grass. board: a line on the notice board."""
    sky(ctx, t, sky_tod)
    kamal._flats(ctx, t, sky_tod)
    _ground(ctx, 1240, '#8fc46a', '#5f9a48')
    ctx.move_to(440, 1420)
    ctx.curve_to(480, 1200, 470, 1050, 430, 900)
    ctx.line_to(620, 900)
    ctx.curve_to(590, 1050, 590, 1200, 640, 1420)
    ctx.close_path()
    fill_stroke(ctx, '#7a5636', 5, LINE)
    rnd = random.Random(12)
    for k in range(26):
        a = k * 2.4
        r = 60 + k * 13
        ellipse(ctx, 530 + math.cos(a) * r * 1.25 + math.sin(t * 0.8 + k) * 5, 760 + math.sin(a) * r * 0.62, 130, 92)
        setc(ctx, mix('#3f7a3a', '#7cb955', rnd.random()))
        ctx.fill()
    _rr(ctx, 330, 1385, 420, 74, 26)
    fill_stroke(ctx, '#d8c6a6', 5, LINE)
    if mat:
        poly(ctx, [(130, 1560), (930, 1560), (1060, 1900), (0, 1900)])
        fill_stroke(ctx, '#c94f5a', 5, LINE)
        for i in range(5):
            y = 1590 + i * 66
            ctx.move_to(118 - i * 24, y)
            ctx.line_to(942 + i * 24, y)
        setc(ctx, '#f6d98a', 0.8)
        ctx.set_line_width(8)
        ctx.stroke()
    if board:
        ctx.rectangle(790, 1120, 14, 330)
        fill_stroke(ctx, '#7a5636', 3, LINE)
        _rr(ctx, 650, 1080, 290, 130, 10)
        fill_stroke(ctx, '#fffaf0', 5, LINE)
        ls = board.split('|')
        for i, ln in enumerate(ls):
            _text(ctx, ln, 795, 1145 + (i - (len(ls) - 1) / 2) * 46, G.fit(ctx, ln, 38, 270), '#1f4fa8', font='Kalam', bold=True)


def shopfront(ctx, t, sign='KIRANA', sky_tod='morning', goods=('rice', 'water', 'toffee', 'medicine', 'milk'), col='#2f8f6a', **kw):
    """A small shop on the colony lane: a painted name board, an awning, a counter with goods behind it."""
    sky(ctx, t, sky_tod)
    _ground(ctx, 1500, '#d9c39a', '#b8996a')
    ctx.rectangle(-400, 560, W + 800, 950)
    fill_stroke(ctx, '#f0dcb4', 5, LINE)
    ctx.rectangle(60, 920, 960, 360)
    setc(ctx, '#5a4028')
    ctx.fill()
    for r, y in enumerate((1050, 1255)):
        ctx.rectangle(60, y, 960, 16)
        fill_stroke(ctx, '#9a6a3c', 3, LINE)
        for i in range(7):
            G.pic(ctx, goods[(i + r * 2) % len(goods)], 130 + i * 138, y - 72, 104, 132, t)
    kamal._awning(ctx, 30, 1050, 905, col, '#fff4e0', t)
    _rr(ctx, 90, 765, 900, 116, 16)   # under the captions
    fill_stroke(ctx, col, 6, LINE)
    _text(ctx, sign, 520, 820, G.fit(ctx, sign, 72, 780, 'Yatra One', False), '#fff3c0', font='Yatra One', outline='#12281e', ow=8)
    ctx.rectangle(20, 1280, 1040, 240)
    fill_stroke(ctx, '#a8784a', 5, LINE)
    ctx.rectangle(0, 1262, 1080, 26)
    fill_stroke(ctx, '#c9975e', 4, LINE)


K.ICONS.update(milk=lambda c, x, y, s, t, a, it: (_rr(c, x - 44 * s, y - 60 * s, 88 * s, 120 * s, 10 * s),
                                                  fill_stroke(c, '#f4f8ff', 4 * s, LINE), _text(c, 'DOODH', x, y, 19 * s, '#2f6fdc', font='Inter', bold=True)))
scisets.SETS.update(road=(road, None), toyshop=(toyshop, None), park=(park, None), shopfront=(shopfront, None))


def _prop(kind, w=200, h=200, **it):
    """Any icon as a prop standing on (x, y), w x h at scale 1."""
    return lambda ctx, x, y, sc, t=0.0: G.pic(ctx, (kind, it), x, y - h * sc / 2, w * sc, h * sc, t)


PROPS.update(
    laddoos=_prop('laddoos', 260, 150), samosas=_prop('samosa', 120, 110), bike=_prop('bicycle', 420, 330),
    sewing_machine=_prop('sewing', 300, 200), bigtin=_prop('tin', 200, 200, coins=1.0), toytorch=_prop('torch', 200, 110, broken=True),
    cartons=_prop('tiffin', 150, 230), gullak_floor=lambda ctx, x, y, sc, t=0.0: kamal.gullak(ctx, x, y, sc, t, 0.0),
    coins_pile=lambda ctx, x, y, sc, t=0.0: [K.rupee_coin(ctx, x + ((i * 47) % 260 - 130) * sc, y - ((i * 29) % 70) * sc, 0.8 * sc, ('1', '5', '10')[i % 3])
                                             for i in range(26)] and None,
    shards=lambda ctx, x, y, sc, t=0.0: [(poly(ctx, [(x + dx * sc, y), (x + (dx + 50) * sc, y - 40 * sc), (x + (dx + 84) * sc, y + 6 * sc)]),
                                          fill_stroke(ctx, '#c0653a', 4 * sc, LINE)) for dx in (-230, -160, 90, 170)] and None,
)


def _hold(kind, size=150, dx=0, dy=-40, hand=1, **it):
    def h(ctx, hands, s, lw, t):
        x, y = hands[hand]
        G.pic(ctx, (kind, it), x + dx * s, y + dy * s, size * s, size * s, t)
    return h


people.HOLDS.update(
    samosa=_hold('samosa', 96, 0, -34), shell=_hold('cowrie', 80, 0, -30), laddoo=_hold('laddoos', 110, 0, -30, n=1),
    debit=_hold('card', 130, 0, -36), credit=_hold('card', 130, 0, -36, text='CREDIT', col='#8a4fc0'),
    bill=_hold('bill', 170, 0, -60), torch=_hold('torch', 150, 0, -20), torch_dead=_hold('torch', 150, 0, -20, broken=True),
    phone_otp=_hold('phone', 170, 0, -60, screen='msg', msg='OTP|4 8 2 1|TELL|NO ONE'), ball=_hold('ball', 90, 0, -30),
    phone_call=_hold('phone', 170, 0, -60, screen='msg', msg='CALLING|UNKNOWN|NUMBER'),
    note500=_hold('note', 110, 6, -24, val='500'), gullak=_hold('gullak', 190, -30, -60), newgullak=_hold('gullak', 190, -30, -60, col='#f2c12e'), milk=_hold('milk', 90, 0, -30),
    water=_hold('water', 130, 0, -50), bicyclebell=_hold('coin', 60, 0, -30), old25=_hold('old25', 70, 0, -30),
)


def poster(ctx, x, y, s=1.0, t=0.0):
    """The "double your money" poster on two sticks. (x, y) = the ground under it."""
    for dx in (-110, 110):
        ctx.rectangle(x + dx * s - 7 * s, y - 380 * s, 14 * s, 380 * s)
        fill_stroke(ctx, '#8a6a4a', 3 * s, LINE)
    _rr(ctx, x - 150 * s, y - 470 * s, 300 * s, 270 * s, 12 * s)
    fill_stroke(ctx, '#ffe45a', 6 * s, LINE)
    for i, (w, sz, c) in enumerate((('DOUBLE', 62, '#d62f3f'), ('your money', 44, '#25324a'), ('in 7 DAYS!', 54, '#d62f3f'))):
        _text(ctx, w, x, y + (-410 + i * 76) * s, sz * s, c, font='Kalam', bold=True)


PROPS['poster'] = poster
people.HOLDS.update(monty_money=_hold('note', 120, 6, -24, val='10', sym='M', col='#ffb3d1'), laddoos5=_hold('laddoos', 170, 0, -40, n=5))
# neighbours for the older levels: they never speak, the narrator or Mumma speaks for them
people.PEOPLE.update(weaver=kamal.WEAVER, cobbler=kamal.COBBLER, potter=kamal.POTTER, farmer=kamal.FARMER, cowman=kamal.COWMAN)
