"""People for The Ways of Science (copied from The Ways of Superstitions framework, 2026-12-14), drawn with pycairo in a polished feature-animation style:
big expressive eyes with two highlights, soft gradient shading with a warm rim light, blush, squash and
stretch, breathing, talking head-bob, and arm poses built from two-bone limbs.

person(ctx, spec, x, y, s, t, ...)   (x, y) = point between the feet on the ground, s = scale.
"""
import math
import cairo
from .art import setc, mix, ellipse, fill_stroke, rad_grad, lin_grad, hexc

LINE = (0.16, 0.09, 0.07)

TARA = dict(name='tara', height=700, head=118, shoulder=74, hip=60, leg=250, kid=True,
            skin='#c98a5c', skin_shade='#a5683f', skin_light='#e7ad7c', blush='#e3735e',
            hair='#2a1a14', hair_light='#5a3a2c', style='braids', ribbon='#e0393e',
            top='#f2b630', top_shade='#d38f17', top_print='#e0532b', top_len=0.62, sleeve='half',
            bottom='#1f8f8a', bottom_shade='#156b67', shoe='#f4efe6', shoe2='#e0393e',
            iris='#5a3218', lashes=True, eye_size=1.18, brow='#2a1a14')
PAPPU = dict(name='pappu', height=820, head=116, shoulder=122, hip=112, leg=235, belly=1.0,
             skin='#b97a4c', skin_shade='#935a33', skin_light='#d89a68', blush='#d0684f',
             hair='#1d1612', hair_light='#4a3a30', style='bald', mustache=True,
             top='#7fb3d9', top_shade='#5d8fb8', top_print='#4a77a3', check=True, top_len=0.0, sleeve='half',
             bottom='#6b4a32', bottom_shade='#4f3523', shoe='#3a2418', shoe2='#3a2418', pen=True,
             iris='#3e2412', lashes=False, eye_size=1.15, brow='#1d1612', nose_big=True)
DADI = dict(name='dadi', height=780, head=104, shoulder=86, hip=96, leg=0, saree=True,
            skin='#b8835a', skin_shade='#94643f', skin_light='#d5a27a', blush='#c9715c',
            hair='#cfcac4', hair_light='#f2efea', style='bun', glasses=True, bindi=True,
            top='#8c2230', top_shade='#6a1622', top_print='#8c2230', sleeve='elbow',
            saree_col='#f3ead8', saree_shade='#d9cbb0', border='#9c2433', border2='#e0a53a',
            iris='#3a2414', lashes=True, eye_size=0.95, brow='#9d958c', wrinkles=True, hunch=0.06)
# Episode 2: Pappu in his shiny wedding sherwani, Tara and Dadi dressed up too
PAPPU_WED = dict(PAPPU, top='#e9b949', top_shade='#c9922a', top_print='#f7dc8a', check=False, pen=False)
TARA_WED = dict(TARA, top='#d9467a', top_shade='#b02f5f', top_print='#f6c445')
DADI_WED = dict(DADI, saree_col='#f6d9a8', saree_shade='#e0bd85', border='#b0263a', border2='#f0c040')
PEOPLE = dict(tara=TARA, pappu=PAPPU, dadi=DADI, pappu_wed=PAPPU_WED, tara_wed=TARA_WED, dadi_wed=DADI_WED)

# arm poses: (upper-arm angle out from straight down, elbow bend) for (left, right) arm in radians.
# Left is the character's right side on screen (screen-left).
HOLDS = {}   # name -> fn(ctx, hands, s, lw, t); filled by joshi.py

ARMS = {
    'down': ((0.12, 0.08), (0.12, 0.08)),
    'relax': ((0.18, -0.25), (0.18, -0.25)),
    'hips': ((0.95, -1.75), (0.95, -1.75)),
    'point_r': ((0.12, 0.08), (1.55, 0.05)),
    'point_l': ((1.55, 0.05), (0.12, 0.08)),
    'point_up': ((0.12, 0.08), (2.7, 0.05)),
    'up': ((2.5, 0.35), (2.5, 0.35)),
    'shrug': ((0.85, -1.9), (0.85, -1.9)),
    'book': ((0.3, -1.75), (0.3, -1.75)),
    'book_point': ((0.3, -1.75), (1.2, -0.6)),
    'chin': ((0.12, 0.08), (0.25, -2.75)),
    'fan': ((0.15, 0.08), (0.45, -2.85)),
    'fist': ((0.5, -2.6), (0.5, -2.6)),
    'cheer': ((0.12, 0.08), (2.85, -0.3)),
    'wave': ((0.12, 0.08), (2.2, 0.9)),
    'give': ((0.12, 0.08), (0.9, -0.9)),
    'pray': ((0.3, -2.25), (0.3, -2.25)),
    'shell': ((0.22, -1.45), (0.22, -1.6)),
    'cover_eyes': ((0.35, -2.95), (0.35, -2.95)),
    'grip': ((0.55, -1.25), (0.55, -1.25)),
}

EXPR = {   # brow_raise, brow_angle(+worried / -angry), smile, eye_open, pupil
    'neutral': (0, 0, 0.15, 1.0, 1.0),
    'happy': (0.3, 0.1, 0.8, 0.9, 1.0),
    'joy': (0.6, 0.2, 1.0, 0.75, 1.0),
    'shock': (1.0, 0.4, -0.3, 1.25, 0.6),
    'angry': (-0.5, -1.0, -0.6, 0.85, 1.0),
    'worried': (0.4, 1.0, -0.4, 1.0, 1.0),
    'smug': (-0.1, -0.2, 0.6, 0.6, 1.0),
    'curious': (0.6, 0.3, 0.3, 1.1, 1.1),
    'thinking': (0.2, 0.5, 0.0, 0.85, 1.0),
    'tense': (-0.3, -0.5, -0.5, 0.7, 0.9),
    'proud': (0.2, 0.0, 0.9, 0.7, 1.0),
    'kind': (0.15, 0.25, 0.6, 0.8, 1.0),
}


def _stroke_limb(ctx, pts, width, col, lw, line=LINE):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for c, w in ((line, width + 2 * lw), (col, width)):
        ctx.move_to(*pts[0])
        if len(pts) == 3:
            ctx.curve_to(pts[1][0], pts[1][1], pts[1][0], pts[1][1], *pts[2])
        else:
            for p in pts[1:]:
                ctx.line_to(*p)
        setc(ctx, c)
        ctx.set_line_width(w)
        ctx.stroke()


def _hand(ctx, P, x, y, r, lw, point=None, fist=False):
    if point is not None:   # index finger pointing along angle
        fx, fy = x + math.cos(point) * r * 1.9, y + math.sin(point) * r * 1.9
        _stroke_limb(ctx, [(x, y), (fx, fy)], r * 0.62, P['skin'], lw)
    ellipse(ctx, x, y, r, r * 0.92)
    ctx.set_source(rad_grad(x - r * 0.3, y - r * 0.4, r * 0.1, r * 1.3, [(0, P['skin_light']), (1, P['skin'])]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    if fist:
        for k in (-1, 0, 1):
            ctx.move_to(x + k * r * 0.35, y - r * 0.55)
            ctx.line_to(x + k * r * 0.35, y - r * 0.1)
        ctx.set_line_width(lw * 0.6)
        ctx.stroke()


def _arm(ctx, P, sx, sy, side, a1, a2, s, lw, t, wave=0.0, point=False, fist=False):
    L1, L2 = 128 * s * P['height'] / 820, 118 * s * P['height'] / 820
    w = (44 if not P.get('kid') else 34) * s
    a1 += wave * 0.25 * math.sin(t * 9)
    a2 += wave * 0.45 * math.sin(t * 9 + 0.8)
    ex, ey = sx + side * math.sin(a1) * L1, sy + math.cos(a1) * L1
    b = a1 + a2
    hx, hy = ex + side * math.sin(b) * L2, ey + math.cos(b) * L2
    _stroke_limb(ctx, [(sx, sy), (ex, ey), (hx, hy)], w, P['skin'], lw)
    # sleeve
    sl = {'half': 0.62, 'elbow': 0.95, 'full': 1.9}.get(P.get('sleeve', 'half'), 0.6)
    if sl <= 1:
        mx, my = sx + (ex - sx) * sl, sy + (ey - sy) * sl
        _stroke_limb(ctx, [(sx, sy), (mx, my)], w * 1.35, P['top'], lw)
        if P.get('check'):
            setc(ctx, P['top_print'], 0.5)
            ctx.set_line_width(3 * s)
            ctx.move_to(sx, sy); ctx.line_to(mx, my); ctx.stroke()
    ang = math.atan2(hy - ey, hx - ex)
    _hand(ctx, P, hx, hy, w * 0.62, lw, point=ang if point else None, fist=fist)
    return hx, hy


def _arm_pose(arms):
    if isinstance(arms, str):
        return ARMS[arms]
    return arms


def body_metrics(P, x, y, s, t, jump=0.0, breathe=1.0):
    Hh = P['height'] * s
    hr = P['head'] * s
    leg = P['leg'] * s
    b = 1 + 0.012 * math.sin(t * 2.1) * breathe
    hip_y = y - (leg if not P.get('saree') else Hh * 0.38)
    head_y = y - Hh + hr
    sh_y = head_y + hr * 1.05 + 10 * s
    return dict(H=Hh, hr=hr, hip_y=hip_y, head_y=head_y, sh_y=sh_y, b=b)


def person(ctx, P, x, y, s, t=0.0, eye_open=1.0, mouth=0.0, look=(0, 0), expr='neutral', arms='down',
           turn=0.0, tilt=0.0, jump=0.0, lean=0.0, wave=0.0, walk=0.0, legs=True, brows=None, smile=None,
           book=False, prop=None, blink_k=1.0, talk_bob=1.0, glasses_k=1.0, squash=0.0, sweat=0.0, cheeks=None,
           flip_arms=False, shake=0.0, hold=None):
    """Draw a person. expr picks a face preset; brows/smile override it. arms: name from ARMS or ((a1,a2),(a1,a2)).
    jump lifts with stretch; squash (0..1) flattens on landing; lean tips the upper body; walk animates legs."""
    br, ba, sm, eo, pup = EXPR.get(expr, EXPR['neutral'])
    if smile is not None:
        sm = smile
    if brows is not None:
        br, ba = brows if isinstance(brows, tuple) else (brows, ba)
    lw = 4.2 * s
    ctx.save()
    # squash and stretch around the feet
    st = 1 + 0.08 * jump - 0.12 * squash
    ctx.translate(x + shake * math.sin(t * 60) * 6 * s, y - jump * 120 * s)
    ctx.scale(1 / math.sqrt(max(st, 0.5)), st)
    ctx.translate(-x, -y)
    m = body_metrics(P, x, y, s, t)
    hr, hip_y, head_y, sh_y = m['hr'], m['hip_y'], m['head_y'], m['sh_y']
    swp = P['shoulder'] * s
    hpw = P['hip'] * s
    # shadow under feet
    ctx.save()
    ctx.translate(x, y + 4 * s)
    ctx.scale(1, 0.18)
    ctx.arc(0, 0, max(hpw * 1.6, 60 * s) / max(1 + jump * 0.6, 1), 0, 2 * math.pi)
    ctx.restore()
    setc(ctx, (0, 0, 0, 0.22 / (1 + jump)))
    ctx.fill()
    # ---- legs
    if legs and not P.get('saree'):
        for side in (-1, 1):
            ph = math.sin(t * 7.5 + (0 if side < 0 else math.pi)) * walk
            lift = max(ph, 0) * 40 * s
            fx = x + side * hpw * 0.45
            top = (x + side * hpw * 0.42, hip_y)
            foot = (fx + ph * 10 * s, y - 14 * s - lift)
            w = (64 if not P.get('kid') else 40) * s
            _stroke_limb(ctx, [top, ((top[0] + foot[0]) / 2, (top[1] + foot[1]) / 2), foot], w, P['bottom'], lw)
            ellipse(ctx, foot[0] + side * 10 * s, foot[1] + 6 * s, w * 0.85, w * 0.42)
            fill_stroke(ctx, P['shoe'], lw, LINE)
            if P.get('shoe2') != P['shoe']:
                ellipse(ctx, foot[0] + side * 10 * s, foot[1] + 12 * s, w * 0.8, w * 0.16)
                setc(ctx, P['shoe2'])
                ctx.fill()
    # ---- upper body transform: lean + breathe
    ctx.save()
    ctx.translate(x, hip_y)
    ctx.rotate(lean)
    ctx.scale(1, m['b'])
    ctx.translate(-x, -hip_y)
    hunch = P.get('hunch', 0) * hr
    # ---- torso
    if P.get('cape'):   # Monty's bath-towel cape, behind him
        _cape(ctx, P, x, sh_y, hip_y, swp, s, lw, t)
    if P.get('saree'):
        _saree(ctx, P, x, y, sh_y, hip_y, swp, hpw, s, lw, t)
    else:
        _torso(ctx, P, x, sh_y, hip_y, swp, hpw, s, lw)
    if P.get('cape'):   # the knot at his neck
        ellipse(ctx, x, sh_y - 6 * s, 16 * s, 11 * s)
        fill_stroke(ctx, P['cape'], lw * 0.8, LINE)
    # ---- arms
    (l1, l2), (r1, r2) = _arm_pose(arms)
    sxL, sxR = x - swp * 0.86, x + swp * 0.86
    hands = []
    order = ((-1, sxL, l1, l2), (1, sxR, r1, r2))
    for side, sx, a1, a2 in order:
        pt = (isinstance(arms, str) and ((arms == 'point_r' and side == 1) or (arms == 'point_l' and side == -1)
                                         or (arms == 'point_up' and side == 1) or (arms == 'book_point' and side == 1)))
        fs = isinstance(arms, str) and arms in ('fist',)
        hands.append(_arm(ctx, P, sx, sh_y + 18 * s, side, a1, a2, s, lw, t, wave=wave if side == 1 else 0,
                          point=pt, fist=fs))
    if book:
        _book(ctx, (hands[0][0] + hands[1][0]) / 2, (hands[0][1] + hands[1][1]) / 2 - 10 * s, s, lw,
              label=P.get('book_label', 'LAB BOOK'), col=P.get('book_col', '#3b6fb6'))
    if prop:
        prop(ctx, hands, s, lw, t)
    if hold == 'fish':
        fish(ctx, hands[1][0] + 20 * s, hands[1][1] + 10 * s, s * 0.9, lw, ang=0.3)
    elif hold in ('paper', 'files'):
        paper(ctx, hands[1][0] + 10 * s, hands[1][1] - 60 * s, s * 0.9, lw, stamp=hold == 'paper')
    elif hold and hold in HOLDS:   # The Ways of Science props (laddoo, tiffin, chalk, ...), see joshi.py
        HOLDS[hold](ctx, hands, s, lw, t)
    # ---- head
    bob = -mouth * hr * 0.05 * talk_bob
    htilt = tilt + 0.035 * mouth * math.sin(t * 5.5) * talk_bob
    head(ctx, P, x + turn * hr * 0.08 + hunch * 0.3, head_y + bob + hunch, hr, s, t, eye_open * eo * blink_k, mouth, look,
         br, ba, sm, pup, turn, htilt, lw, glasses_k, sweat, cheeks)
    ctx.restore()
    ctx.restore()


def _cape(ctx, P, x, sh_y, hip_y, swp, s, lw, t):
    fl = math.sin(t * 3.1) * 14 * s
    bot = hip_y + 90 * s

    def path():
        ctx.move_to(x - swp * 0.7, sh_y - 4 * s)
        ctx.line_to(x + swp * 0.7, sh_y - 4 * s)
        ctx.curve_to(x + swp * 1.3, sh_y + 80 * s, x + swp * 1.5 + fl, bot - 60 * s, x + swp * 1.55 + fl, bot)
        ctx.curve_to(x + swp * 0.5, bot + 18 * s + fl * 0.5, x - swp * 0.5, bot + 18 * s - fl * 0.5, x - swp * 1.55 - fl, bot)
        ctx.curve_to(x - swp * 1.5 - fl, bot - 60 * s, x - swp * 1.3, sh_y + 80 * s, x - swp * 0.7, sh_y - 4 * s)
        ctx.close_path()
    ctx.save()
    path()
    ctx.clip()
    path()
    setc(ctx, P['cape'])
    ctx.fill()
    setc(ctx, P.get('cape2', '#ffffff'))   # towel stripes
    for k in (0.62, 0.74):
        yy = sh_y + (bot - sh_y) * k
        ctx.rectangle(x - swp * 2, yy, swp * 4, 9 * s)
    ctx.fill()
    ctx.restore()
    path()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()


def _torso(ctx, P, x, sh_y, hip_y, swp, hpw, s, lw):
    belly = P.get('belly', 0)
    top_len = P.get('top_len', 0)
    bot = hip_y + (P['leg'] * s * top_len if top_len else 30 * s)
    # pants/hips block under shirt
    if not top_len:
        ctx.move_to(x - hpw * 0.95, hip_y - 20 * s)
        ctx.line_to(x + hpw * 0.95, hip_y - 20 * s)
        ctx.line_to(x + hpw * 0.95, hip_y + 40 * s)
        ctx.line_to(x - hpw * 0.95, hip_y + 40 * s)
        ctx.close_path()
        fill_stroke(ctx, P['bottom'], lw, LINE)
    # body silhouette
    bw = hpw * (1.0 + 0.32 * belly)
    ctx.move_to(x - swp, sh_y + 20 * s)
    ctx.curve_to(x - swp - 8 * s, sh_y - 6 * s, x - swp * 0.5, sh_y - 14 * s, x, sh_y - 14 * s)
    ctx.curve_to(x + swp * 0.5, sh_y - 14 * s, x + swp + 8 * s, sh_y - 6 * s, x + swp, sh_y + 20 * s)
    ctx.curve_to(x + bw * 1.15, (sh_y + bot) / 2, x + bw * (1.1 if top_len else 1.05), bot - 30 * s, x + bw * (1.05 if top_len else 0.98), bot)
    ctx.curve_to(x + bw * 0.4, bot + 12 * s, x - bw * 0.4, bot + 12 * s, x - bw * (1.05 if top_len else 0.98), bot)
    ctx.curve_to(x - bw * (1.1 if top_len else 1.05), bot - 30 * s, x - bw * 1.15, (sh_y + bot) / 2, x - swp, sh_y + 20 * s)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.set_source(lin_grad(x - swp, 0, x + swp, 0, [(0, mix(P['top'], '#ffffff', 0.12)), (0.55, P['top']), (1, P['top_shade'])]))
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    if P.get('check'):
        setc(ctx, P['top_print'], 0.35)
        for k in range(-8, 9):
            ctx.rectangle(x + k * 34 * s - 6 * s, sh_y - 30 * s, 12 * s, bot - sh_y + 60 * s)
        ctx.fill()
        for k in range(0, 20):
            ctx.rectangle(x - swp * 2, sh_y + k * 34 * s - 6 * s, swp * 4, 12 * s)
        ctx.fill()
    elif P.get('stripes'):
        setc(ctx, P['top_print'], 0.9)
        for k in range(0, 16):
            ctx.rectangle(x - swp * 2, sh_y + 6 * s + k * 30 * s, swp * 4, 13 * s)
        ctx.fill()
    elif P.get('top_print') and P.get('top_print') != P['top']:
        setc(ctx, P['top_print'], 0.85)
        for k in range(-6, 7):
            for j in range(0, 14):
                cx_, cy_ = x + k * 30 * s + (15 * s if j % 2 else 0), sh_y + j * 30 * s
                ellipse(ctx, cx_, cy_, 4.5 * s, 4.5 * s)
                ctx.fill()
    if P.get('jersey'):   # The Ways of Numbers: Babloo's cricket jersey number
        import cairo as _c
        ctx.select_font_face('Inter', _c.FONT_SLANT_NORMAL, _c.FONT_WEIGHT_BOLD)
        ctx.set_font_size(66 * s)
        e = ctx.text_extents(P['jersey'])
        tx, ty = x - e.width / 2 - e.x_bearing, (sh_y + bot) / 2 + 26 * s
        ctx.move_to(tx, ty)
        ctx.text_path(P['jersey'])
        setc(ctx, P.get('jersey_col', '#ffd23a'))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(2.2 * s)
        ctx.stroke()
    if P.get('stain'):   # Gappu's food stain
        ellipse(ctx, x + bw * 0.25, (sh_y + bot) / 2 + 10 * s, 16 * s, 12 * s)
        setc(ctx, '#c9822e', 0.85)
        ctx.fill()
        ellipse(ctx, x + bw * 0.25 + 15 * s, (sh_y + bot) / 2 + 24 * s, 6 * s, 5 * s)
        ctx.fill()
    # belly shading + rim light
    setc(ctx, P['top_shade'], 0.55)
    ellipse(ctx, x + bw * 0.9, (sh_y + bot) / 2 + 30 * s, bw * 0.45, (bot - sh_y) * 0.7)
    ctx.fill()
    setc(ctx, (1, 0.95, 0.85, 0.18))
    ellipse(ctx, x - bw * 0.55, sh_y + 60 * s, bw * 0.35, 60 * s)
    ctx.fill()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    # collar / neckline
    if P.get('check'):
        for side in (-1, 1):
            ctx.move_to(x, sh_y + 30 * s)
            ctx.line_to(x + side * 46 * s, sh_y - 12 * s)
            ctx.line_to(x + side * 20 * s, sh_y - 16 * s)
            ctx.close_path()
            fill_stroke(ctx, mix(P['top'], '#ffffff', 0.25), lw * 0.8, LINE)
        setc(ctx, LINE)
        for k in range(4):
            ellipse(ctx, x, sh_y + 50 * s + k * 60 * s, 5 * s, 5 * s)
            ctx.fill()
        if P.get('pen'):
            ctx.rectangle(x - swp * 0.6, sh_y + 40 * s, 40 * s, 44 * s)
            setc(ctx, P['top_shade'])
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(lw * 0.7)
            ctx.stroke()
            ctx.rectangle(x - swp * 0.6 + 12 * s, sh_y + 22 * s, 8 * s, 40 * s)
            fill_stroke(ctx, '#2a4fb0', lw * 0.6, LINE)
    else:
        ctx.move_to(x - 30 * s, sh_y - 10 * s)
        ctx.curve_to(x - 20 * s, sh_y + 30 * s, x + 20 * s, sh_y + 30 * s, x + 30 * s, sh_y - 10 * s)
        setc(ctx, mix(P['top_shade'], '#000000', 0.15))
        ctx.set_line_width(lw)
        ctx.stroke()
        if P.get('stripes'):
            return
        # kurta placket
        ctx.move_to(x, sh_y + 14 * s)
        ctx.line_to(x, sh_y + 90 * s)
        setc(ctx, P['top_print'])
        ctx.set_line_width(6 * s)
        ctx.stroke()


def _saree(ctx, P, x, y, sh_y, hip_y, swp, hpw, s, lw, t):
    # blouse (shoulders) then the saree bell from waist to floor, pallu over the left shoulder
    ctx.move_to(x - swp, sh_y + 20 * s)
    ctx.curve_to(x - swp, sh_y - 10 * s, x + swp, sh_y - 10 * s, x + swp, sh_y + 20 * s)
    ctx.line_to(x + swp * 0.9, sh_y + 130 * s)
    ctx.line_to(x - swp * 0.9, sh_y + 130 * s)
    ctx.close_path()
    fill_stroke(ctx, P['top'], lw, LINE)
    ctx.move_to(x - hpw * 0.95, sh_y + 110 * s)
    ctx.curve_to(x - hpw * 1.3, hip_y, x - hpw * 1.5, y - 60 * s, x - hpw * 1.45, y)
    ctx.line_to(x + hpw * 1.45, y)
    ctx.curve_to(x + hpw * 1.5, y - 60 * s, x + hpw * 1.3, hip_y, x + hpw * 0.95, sh_y + 110 * s)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.set_source(lin_grad(x - hpw * 1.5, 0, x + hpw * 1.5, 0, [(0, '#fffaf0'), (0.5, P['saree_col']), (1, P['saree_shade'])]))
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    setc(ctx, P['saree_shade'], 0.8)   # pleats
    ctx.set_line_width(3 * s)
    for k in range(-3, 4):
        ctx.move_to(x + k * 18 * s, hip_y + 20 * s)
        ctx.line_to(x + k * 24 * s, y)
        ctx.stroke()
    ctx.rectangle(x - hpw * 2, y - 46 * s, hpw * 4, 30 * s)
    setc(ctx, P['border'])
    ctx.fill()
    ctx.rectangle(x - hpw * 2, y - 52 * s, hpw * 4, 6 * s)
    setc(ctx, P['border2'])
    ctx.fill()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    # pallu: diagonal band from right hip over left shoulder (screen-left)
    sway = math.sin(t * 1.3) * 3 * s
    ctx.move_to(x + hpw * 1.0, hip_y + 40 * s)
    ctx.curve_to(x + hpw * 0.4, sh_y + 150 * s, x - swp * 0.4, sh_y + 30 * s, x - swp * 0.95, sh_y - 4 * s)
    ctx.line_to(x - swp * 1.15 + sway, sh_y + 60 * s)
    ctx.curve_to(x - swp * 0.5, sh_y + 120 * s, x + hpw * 0.1, sh_y + 210 * s, x + hpw * 0.85, hip_y + 110 * s)
    ctx.close_path()
    pp = ctx.copy_path()
    setc(ctx, P['saree_col'])
    ctx.fill()
    ctx.save()
    ctx.append_path(pp)
    ctx.clip()
    ctx.move_to(x + hpw * 1.0, hip_y + 52 * s)
    ctx.curve_to(x + hpw * 0.4, sh_y + 162 * s, x - swp * 0.4, sh_y + 42 * s, x - swp * 0.95, sh_y + 8 * s)
    setc(ctx, P['border'])
    ctx.set_line_width(16 * s)
    ctx.stroke()
    ctx.restore()
    ctx.append_path(pp)
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()


def _book(ctx, x, y, s, lw, label='LAB BOOK', col='#3b6fb6'):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.06)
    ctx.rectangle(-70 * s, -50 * s, 140 * s, 100 * s)
    fill_stroke(ctx, col, lw, LINE)
    ctx.rectangle(-70 * s, -50 * s, 14 * s, 100 * s)
    setc(ctx, mix(col, '#000000', 0.35))
    ctx.fill()
    ctx.rectangle(-44 * s, -26 * s, 100 * s, 30 * s)
    fill_stroke(ctx, '#fff6dc', lw * 0.6, LINE)
    ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size((15 if len(label) < 10 else 12.5) * s)
    e = ctx.text_extents(label)
    ctx.move_to(6 * s - e.x_advance / 2, -6 * s)
    setc(ctx, '#2a1a14')
    ctx.show_text(label)
    ctx.restore()


# ---------------------------------------------------------------- the head
def head(ctx, P, hx, hy, hr, s, t, eye_open, mouth, look, br, ba, sm, pup, turn, tilt, lw, glasses_k=1.0,
         sweat=0.0, cheeks=None):
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(tilt)
    ctx.translate(-hx, -hy)
    fx = turn * hr * 0.22   # features shift for a head turn
    # neck
    ctx.rectangle(hx - hr * 0.26, hy + hr * 0.6, hr * 0.52, hr * 0.6)
    fill_stroke(ctx, P['skin_shade'], lw, LINE)
    _hair_back(ctx, P, hx, hy, hr, s, lw, t)
    # ears
    for side in (-1, 1):
        ex = hx + side * hr * (0.93 - 0.08 * side * turn)
        ellipse(ctx, ex, hy + hr * 0.08, hr * 0.16, hr * 0.22)
        fill_stroke(ctx, P['skin'], lw, LINE)
        if P.get('style') != 'bald' and P.get('style') != 'bun':
            pass
    # face shape: wide cheeks, soft chin
    wide = 1.0 + (0.08 if P.get('mustache') else 0)
    ctx.move_to(hx, hy - hr)
    ctx.curve_to(hx + hr * 0.62 * wide, hy - hr, hx + hr * 0.98 * wide, hy - hr * 0.55, hx + hr * 0.98 * wide, hy + hr * 0.02)
    ctx.curve_to(hx + hr * 0.98 * wide, hy + hr * 0.55, hx + hr * 0.6, hy + hr * 0.95, hx + fx * 0.3, hy + hr * 0.98)
    ctx.curve_to(hx - hr * 0.6, hy + hr * 0.95, hx - hr * 0.98 * wide, hy + hr * 0.55, hx - hr * 0.98 * wide, hy + hr * 0.02)
    ctx.curve_to(hx - hr * 0.98 * wide, hy - hr * 0.55, hx - hr * 0.62 * wide, hy - hr, hx, hy - hr)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.set_source(rad_grad(hx - hr * 0.3, hy - hr * 0.4, hr * 0.1, hr * 1.5,
                            [(0, P['skin_light']), (0.6, P['skin']), (1, mix(P['skin'], P['skin_shade'], 0.55))]))
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    # warm rim light on the right, cool occlusion under the hair
    ctx.set_source(rad_grad(hx + hr * 1.35, hy - hr * 0.1, hr * 0.5, hr * 0.75, [(0, (1, 0.85, 0.6, 0.0)), (0.8, (1, 0.85, 0.6, 0.0)), (1, (1, 0.9, 0.7, 0.35))]))
    ctx.paint()
    # blush
    bl = 0.45 if cheeks is None else cheeks
    for side in (-1, 1):
        ctx.set_source(rad_grad(hx + fx + side * hr * 0.55, hy + hr * 0.35, 1, hr * 0.26,
                                [(0, hexc(P['blush'], bl)), (1, hexc(P['blush'], 0))]))
        ctx.paint()
    if P.get('wrinkles'):
        setc(ctx, P['skin_shade'], 0.6)
        ctx.set_line_width(2.4 * s)
        for k in range(2):
            ctx.move_to(hx - hr * 0.3, hy - hr * (0.58 - k * 0.1))
            ctx.curve_to(hx - hr * 0.1, hy - hr * (0.62 - k * 0.1), hx + hr * 0.1, hy - hr * (0.62 - k * 0.1), hx + hr * 0.3, hy - hr * (0.58 - k * 0.1))
            ctx.stroke()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    _hair_front(ctx, P, hx, hy, hr, s, lw, t)
    # eyes
    es = P['eye_size']
    ey = hy + hr * 0.05
    for side in (-1, 1):
        sq = 1 - 0.18 * max(0, side * turn)   # far eye narrows on a turn
        _eye(ctx, P, hx + fx + side * hr * 0.36, ey, hr * 0.2 * es * sq, hr * 0.25 * es, eye_open, look, side, ba, pup, lw)
    # brows
    setc(ctx, P['brow'])
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_width(hr * (0.075 if not P.get('mustache') else 0.1))
    for side in (-1, 1):
        bx = hx + fx + side * hr * 0.36
        by = ey - hr * 0.36 * es - br * hr * 0.12
        inner = by + (-ba) * hr * 0.1 * -1 if ba < 0 else by - ba * hr * 0.09
        inner = by - ba * hr * 0.1
        outer = by + ba * hr * 0.04 + (0.03 * hr if ba < 0 else 0)
        ctx.move_to(bx - side * hr * 0.17, inner)
        ctx.curve_to(bx - side * hr * 0.02, by - hr * 0.06, bx + side * hr * 0.1, by - hr * 0.05, bx + side * hr * 0.2, outer)
        ctx.stroke()
    # nose
    nx, ny = hx + fx * 1.15, hy + hr * 0.36
    if P.get('nose_big'):
        ellipse(ctx, nx, ny, hr * 0.15, hr * 0.12)
        ctx.set_source(rad_grad(nx - hr * 0.05, ny - hr * 0.05, 1, hr * 0.16, [(0, P['skin_light']), (1, P['skin_shade'])]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw * 0.8)
        ctx.stroke()
    else:
        ctx.move_to(nx - hr * 0.06, ny - hr * 0.02)
        ctx.curve_to(nx - hr * 0.08, ny + hr * 0.06, nx + hr * 0.06, ny + hr * 0.08, nx + hr * 0.07, ny + hr * 0.01)
        setc(ctx, P['skin_shade'])
        ctx.set_line_width(lw * 0.9)
        ctx.stroke()
    # mouth
    _mouth(ctx, P, hx + fx, hy + hr * 0.62, hr, mouth, sm, lw, s)
    if P.get('mustache'):
        mb = mouth * hr * 0.05
        mx, my = hx + fx, hy + hr * 0.5 - mb
        ctx.move_to(mx, my - hr * 0.06)
        ctx.curve_to(mx + hr * 0.2, my - hr * 0.14, mx + hr * 0.42, my - hr * 0.06, mx + hr * 0.46, my + hr * 0.1)
        ctx.curve_to(mx + hr * 0.3, my + hr * 0.04, mx + hr * 0.15, my + hr * 0.08, mx, my + hr * 0.04)
        ctx.curve_to(mx - hr * 0.15, my + hr * 0.08, mx - hr * 0.3, my + hr * 0.04, mx - hr * 0.46, my + hr * 0.1)
        ctx.curve_to(mx - hr * 0.42, my - hr * 0.06, mx - hr * 0.2, my - hr * 0.14, mx, my - hr * 0.06)
        ctx.close_path()
        setc(ctx, P['hair'])
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw * 0.6)
        ctx.stroke()
        setc(ctx, P['hair_light'], 0.7)
        ctx.set_line_width(2 * s)
        for k in (-0.3, -0.15, 0.15, 0.3):
            ctx.move_to(mx + k * hr, my - hr * 0.06)
            ctx.line_to(mx + k * hr * 1.15, my + hr * 0.03)
            ctx.stroke()
    if P.get('bindi'):
        ellipse(ctx, hx + fx, hy - hr * 0.42, hr * 0.05, hr * 0.05)
        setc(ctx, '#c8102e')
        ctx.fill()
    if P.get('glasses') and glasses_k > 0.01:
        _glasses(ctx, hx + fx, ey, hr * 0.27 * es, hr * 0.36, lw, glasses_k)
    if sweat > 0.01:
        sx_, sy_ = hx + hr * 0.8, hy - hr * 0.55 + (t * 60 % 40) * s
        ctx.move_to(sx_, sy_ - hr * 0.12)
        ctx.curve_to(sx_ + hr * 0.08, sy_, sx_ + hr * 0.06, sy_ + hr * 0.08, sx_, sy_ + hr * 0.08)
        ctx.curve_to(sx_ - hr * 0.06, sy_ + hr * 0.08, sx_ - hr * 0.08, sy_, sx_, sy_ - hr * 0.12)
        setc(ctx, (0.7, 0.9, 1.0, 0.9 * sweat))
        ctx.fill_preserve()
        setc(ctx, LINE, 0.7 * sweat)
        ctx.set_line_width(lw * 0.5)
        ctx.stroke()
    ctx.restore()


def _eye(ctx, P, ex, ey, rx, ry, openness, look, side, worried, pup, lw):
    if openness < 0.1:
        ctx.move_to(ex - rx, ey)
        ctx.curve_to(ex - rx * 0.4, ey + ry * 0.45, ex + rx * 0.4, ey + ry * 0.45, ex + rx, ey)
        setc(ctx, LINE)
        ctx.set_line_width(lw * 1.1)
        ctx.stroke()
        return
    op = min(openness, 1.3)
    ry2 = ry * min(op, 1.0) * (1 + 0.15 * max(op - 1, 0))
    rx2 = rx * (1 + 0.1 * max(op - 1, 0))
    cy = ey + ry * (1 - min(op, 1)) * 0.4
    ctx.save()
    ellipse(ctx, ex, cy, rx2, ry2)
    ctx.clip_preserve()
    setc(ctx, '#fffdf8')
    ctx.fill()
    # sclera shade from the upper lid
    ctx.set_source(lin_grad(0, cy - ry2, 0, cy, [(0, (0.75, 0.68, 0.7, 0.55)), (1, (1, 1, 1, 0))]))
    ctx.paint()
    ir = rx * 0.72 * (0.8 if pup < 0.8 else 1.0)
    ix, iy = ex + look[0] * rx * 0.32, cy + look[1] * ry2 * 0.28 + ry * 0.05
    ctx.set_source(rad_grad(ix, iy + ir * 0.4, ir * 0.1, ir * 1.1,
                            [(0, mix(P['iris'], '#ffd9a0', 0.45)), (0.55, P['iris']), (1, mix(P['iris'], '#000000', 0.55))]))
    ellipse(ctx, ix, iy, ir, ir * 1.08)
    ctx.fill()
    setc(ctx, '#120a08')
    ellipse(ctx, ix, iy, ir * 0.52 * pup, ir * 0.58 * pup)
    ctx.fill()
    setc(ctx, (1, 1, 1, 0.95))
    ellipse(ctx, ix - ir * 0.35, iy - ir * 0.4, ir * 0.3, ir * 0.27)
    ctx.fill()
    ellipse(ctx, ix + ir * 0.35, iy + ir * 0.35, ir * 0.13, ir * 0.12)
    ctx.fill()
    ctx.restore()
    # eyelid line, thicker on top; worried tilts the inner end up
    ctx.save()
    ctx.translate(ex, cy)
    ctx.rotate(-side * worried * 0.12)
    ctx.scale(rx2, max(ry2, 0.5))
    ctx.arc(0, 0, 1, math.pi * 1.0, math.pi * 2.0)
    ctx.restore()
    setc(ctx, LINE)
    ctx.set_line_width(lw * 1.5)
    ctx.stroke()
    ctx.save()
    ctx.translate(ex, cy)
    ctx.scale(rx2, max(ry2, 0.5))
    ctx.arc(0, 0, 1, math.pi * 0.15, math.pi * 0.85)
    ctx.restore()
    ctx.set_line_width(lw * 0.6)
    ctx.stroke()
    if P.get('lashes'):
        ctx.set_line_width(lw * 0.9)
        for k in range(2):
            a = math.pi * (1.0 + (0.08 + 0.1 * k) if side < 0 else 2.0 - (0.08 + 0.1 * k))
            px, py = ex + math.cos(a) * rx2, cy + math.sin(a) * ry2
            ctx.move_to(px, py)
            ctx.line_to(px + side * rx * 0.28, py - ry * 0.18 - k * ry * 0.05)
            ctx.stroke()


def _mouth(ctx, P, mx, my, hr, mouth, sm, lw, s):
    w = hr * (0.26 + 0.05 * sm)
    if mouth > 0.06:
        o = hr * (0.06 + 0.3 * min(mouth, 1.0))
        up = sm * hr * 0.06
        ctx.move_to(mx - w, my - up)
        ctx.curve_to(mx - w * 0.5, my - hr * 0.04, mx + w * 0.5, my - hr * 0.04, mx + w, my - up)
        ctx.curve_to(mx + w * 0.8, my + o, mx - w * 0.8, my + o, mx - w, my - up)
        ctx.close_path()
        path = ctx.copy_path()
        setc(ctx, '#5c1a1c')
        ctx.fill()
        ctx.save()
        ctx.append_path(path)
        ctx.clip()
        ctx.rectangle(mx - w, my - hr * 0.1, 2 * w, hr * 0.09 + o * 0.12)
        setc(ctx, '#fbf6ee')
        ctx.fill()
        ellipse(ctx, mx, my + o * 0.85, w * 0.6, o * 0.45)
        setc(ctx, '#e0726d')
        ctx.fill()
        ctx.restore()
        ctx.append_path(path)
        setc(ctx, LINE)
        ctx.set_line_width(lw)
        ctx.stroke()
    else:
        up = sm * hr * 0.13
        ctx.move_to(mx - w, my - up)
        ctx.curve_to(mx - w * 0.4, my + up * 0.8 + hr * 0.02, mx + w * 0.4, my + up * 0.8 + hr * 0.02, mx + w, my - up)
        setc(ctx, LINE)
        ctx.set_line_width(lw * 1.1)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
        if sm > 0.5:   # dimples
            for side in (-1, 1):
                ctx.move_to(mx + side * w * 1.05, my - up - hr * 0.03)
                ctx.line_to(mx + side * w * 1.12, my - up + hr * 0.02)
                ctx.set_line_width(lw * 0.7)
                ctx.stroke()


def _glasses(ctx, cx, cy, r, sep, lw, k):
    ctx.save()
    for side in (-1, 1):
        ellipse(ctx, cx + side * sep, cy, r, r * 0.92)
        setc(ctx, (0.85, 0.92, 1.0, 0.18 * k))
        ctx.fill_preserve()
        setc(ctx, '#3a2a20', k)
        ctx.set_line_width(lw * 1.0)
        ctx.stroke()
        setc(ctx, (1, 1, 1, 0.5 * k))
        ctx.move_to(cx + side * sep - r * 0.5, cy - r * 0.45)
        ctx.line_to(cx + side * sep - r * 0.15, cy - r * 0.7)
        ctx.set_line_width(lw * 0.8)
        ctx.stroke()
    ctx.move_to(cx - sep + r, cy - r * 0.1)
    ctx.curve_to(cx - r * 0.3, cy - r * 0.35, cx + r * 0.3, cy - r * 0.35, cx + sep - r, cy - r * 0.1)
    setc(ctx, '#3a2a20', k)
    ctx.set_line_width(lw)
    ctx.stroke()
    ctx.restore()


# ---------------------------------------------------------------- hair
def _hair_back(ctx, P, hx, hy, hr, s, lw, t):
    st = P.get('style')
    if st == 'puffs':   # Mili: two big curly puffs high on the sides of her head
        for side in (-1, 1):
            px, py = hx + side * hr * 0.92, hy - hr * 0.78
            bob = math.sin(t * 2.4 + side) * 2 * s
            for a, rr in ((0.5, 0.24), (1.6, 0.25), (2.7, 0.24), (3.8, 0.25), (4.9, 0.24), (6.0, 0.25), (0, 0.3)):
                cx_ = px + (math.cos(a) * hr * 0.2 if a else 0)
                cy_ = py + bob + (math.sin(a) * hr * 0.2 if a else 0)
                ellipse(ctx, cx_, cy_, hr * rr, hr * rr)
                ctx.set_source(rad_grad(cx_ - hr * 0.08, cy_ - hr * 0.1, 1, hr * rr * 1.2, [(0, P['hair_light']), (1, P['hair'])]))
                ctx.fill_preserve()
                setc(ctx, LINE)
                ctx.set_line_width(lw * 0.8)
                ctx.stroke()
            ellipse(ctx, px - side * hr * 0.18, py + hr * 0.2, hr * 0.09, hr * 0.07)   # hair tie
            fill_stroke(ctx, P.get('ribbon', '#e0393e'), lw * 0.6, LINE)

    if st == 'braids':
        sw = math.sin(t * 2.0) * 4 * s
        for side in (-1, 1):
            bx = hx + side * hr * 0.88
            for k in range(5):
                yy = hy + hr * (0.2 + k * 0.28)
                ellipse(ctx, bx + side * k * 3 * s + sw * k * 0.3, yy, hr * 0.16, hr * 0.17)
                ctx.set_source(rad_grad(bx - hr * 0.05, yy - hr * 0.06, 1, hr * 0.2, [(0, P['hair_light']), (1, P['hair'])]))
                ctx.fill_preserve()
                setc(ctx, LINE)
                ctx.set_line_width(lw * 0.8)
                ctx.stroke()
            ry_ = hy + hr * 1.5
            rx_ = bx + side * 15 * s + sw * 1.3
            for dd in (-1, 1):   # ribbon bow
                ctx.move_to(rx_, ry_)
                ctx.line_to(rx_ + dd * hr * 0.2, ry_ - hr * 0.1)
                ctx.line_to(rx_ + dd * hr * 0.2, ry_ + hr * 0.1)
                ctx.close_path()
                fill_stroke(ctx, P['ribbon'], lw * 0.7, LINE)
            ellipse(ctx, rx_, ry_, hr * 0.06, hr * 0.06)
            fill_stroke(ctx, P['ribbon'], lw * 0.7, LINE)
    if st == 'ponytail':   # Ira (The Ways of Money): a high ponytail with a scrunchie, swinging behind her head
        sw = math.sin(t * 2.2) * 0.14
        pts = []
        for k in range(10):
            u = k / 9
            pts.append((hx + hr * (0.55 + 0.6 * u + sw * u * u), hy - hr * (0.95 - 1.6 * u), hr * (0.27 - 0.14 * u)))
        for px, py, r in pts:
            ellipse(ctx, px, py, r + lw * 0.9, r + lw * 0.9)
            setc(ctx, LINE)
            ctx.fill()
        for px, py, r in pts:
            ellipse(ctx, px, py, r, r)
            ctx.set_source(rad_grad(px - r * 0.3, py - r * 0.4, 1, r * 1.2, [(0, P['hair_light']), (1, P['hair'])]))
            ctx.fill()
        ellipse(ctx, pts[0][0] - hr * 0.04, pts[0][1] + hr * 0.02, hr * 0.2, hr * 0.13)
        fill_stroke(ctx, P.get('ribbon', '#f2c230'), lw * 0.7, LINE)
    if st in ('braids', 'puffs', 'short', 'ponytail', 'curly'):
        ellipse(ctx, hx, hy - hr * (0.08 if st not in ('short', 'curly') else 0.14), hr * (1.06 if st not in ('short', 'curly') else 1.03),
                hr * (1.04 if st not in ('short', 'curly') else 0.98))
        fill_stroke(ctx, P['hair'], lw, LINE)
    if st == 'bun':
        ellipse(ctx, hx, hy - hr * 1.02, hr * 0.42, hr * 0.32)
        ctx.set_source(rad_grad(hx - hr * 0.1, hy - hr * 1.1, 1, hr * 0.45, [(0, P['hair_light']), (1, P['hair'])]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw)
        ctx.stroke()
        ellipse(ctx, hx, hy - hr * 0.08, hr * 1.04, hr * 1.02)
        fill_stroke(ctx, P['hair'], lw, LINE)


def _hair_front(ctx, P, hx, hy, hr, s, lw, t):
    st = P.get('style')
    if st == 'short':   # Gappu: short boy's hair with a soft spiky fringe
        ctx.move_to(hx - hr * 0.98, hy - hr * 0.05)
        ctx.curve_to(hx - hr * 1.0, hy - hr * 0.75, hx - hr * 0.55, hy - hr * 1.12, hx, hy - hr * 1.12)
        ctx.curve_to(hx + hr * 0.55, hy - hr * 1.12, hx + hr * 1.0, hy - hr * 0.75, hx + hr * 0.98, hy - hr * 0.05)
        ctx.curve_to(hx + hr * 0.9, hy - hr * 0.4, hx + hr * 0.7, hy - hr * 0.5, hx + hr * 0.5, hy - hr * 0.5)
        for k, dx in enumerate((0.3, 0.05, -0.2, -0.45)):   # fringe spikes, right to left
            ctx.line_to(hx + (dx + 0.12) * hr, hy - hr * (0.38 if k % 2 == 0 else 0.44))
            ctx.line_to(hx + dx * hr, hy - hr * 0.58)
        ctx.curve_to(hx - hr * 0.7, hy - hr * 0.5, hx - hr * 0.9, hy - hr * 0.4, hx - hr * 0.98, hy - hr * 0.05)
        ctx.close_path()
        ctx.set_source(rad_grad(hx - hr * 0.3, hy - hr * 0.95, 1, hr * 1.1, [(0, P['hair_light']), (1, P['hair'])]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw)
        ctx.stroke()
        ctx.move_to(hx + hr * 0.1, hy - hr * 1.1)   # a little tuft at the crown
        ctx.curve_to(hx + hr * 0.2, hy - hr * 1.35, hx + hr * 0.4, hy - hr * 1.3, hx + hr * 0.45, hy - hr * 1.2)
        setc(ctx, P['hair'])
        ctx.set_line_width(hr * 0.09)
        ctx.stroke()
        return
    if st == 'puffs':
        for side in (-1, 1):   # centre part, hair pulled up to the puffs
            ctx.move_to(hx, hy - hr * 1.04)
            ctx.curve_to(hx + side * hr * 0.55, hy - hr * 1.06, hx + side * hr * 1.0, hy - hr * 0.7, hx + side * hr * 0.98, hy - hr * 0.05)
            ctx.curve_to(hx + side * hr * 0.9, hy - hr * 0.45, hx + side * hr * 0.55, hy - hr * 0.66, hx + side * hr * 0.04, hy - hr * 0.64)
            ctx.close_path()
            ctx.set_source(rad_grad(hx - hr * 0.3, hy - hr * 0.95, 1, hr * 1.1, [(0, P['hair_light']), (0.6, P['hair']), (1, P['hair'])]))
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(lw)
            ctx.stroke()
        setc(ctx, P['hair'])   # a few loose curls at the temples
        ctx.set_line_width(lw * 0.9)
        for side in (-1, 1):
            cx_, cy_ = hx + side * hr * 0.86, hy - hr * 0.12
            ctx.arc(cx_, cy_, hr * 0.07, 0, math.pi * 1.6)
            ctx.stroke()
        if P.get('chalk'):   # a stick of chalk tucked behind her right ear (screen-right)
            ctx.save()
            ctx.translate(hx + hr * 0.98, hy - hr * 0.22)
            ctx.rotate(-0.9)
            ctx.rectangle(-hr * 0.04, -hr * 0.2, hr * 0.08, hr * 0.4)
            fill_stroke(ctx, '#fbf8ef', lw * 0.5, LINE)
            ctx.restore()
        setc(ctx, (1, 1, 1, 0.25))
        ctx.set_line_width(hr * 0.06)
        ctx.arc(hx - hr * 0.1, hy - hr * 0.2, hr * 0.7, math.pi * 1.25, math.pi * 1.45)
        ctx.stroke()
        return
    if st == 'curly':   # Monty (The Ways of Money): a mop of small curls
        for k in range(12):
            a = math.pi * (1.0 + k / 11)
            cx_, cy_ = hx + math.cos(a) * hr * 0.97, hy - hr * 0.1 + math.sin(a) * hr * 1.0
            r = hr * (0.2 if 0 < k < 11 else 0.16)
            ellipse(ctx, cx_, cy_, r, r)
            ctx.set_source(rad_grad(cx_ - r * 0.3, cy_ - r * 0.4, 1, r * 1.2, [(0, P['hair_light']), (1, P['hair'])]))
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(lw * 0.7)
            ctx.stroke()
        for dx, dy in ((-0.5, 0.62), (-0.18, 0.7), (0.15, 0.68), (0.47, 0.6), (-0.3, 0.92), (0.05, 0.95), (0.35, 0.88)):
            cx_, cy_, r = hx + dx * hr, hy - dy * hr, hr * 0.19
            ellipse(ctx, cx_, cy_, r, r)
            ctx.set_source(rad_grad(cx_ - r * 0.3, cy_ - r * 0.4, 1, r * 1.2, [(0, P['hair_light']), (1, P['hair'])]))
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(lw * 0.7)
            ctx.stroke()
        return
    if st in ('braids', 'ponytail'):
        # centre part, soft bangs sweeping to the sides
        for side in (-1, 1):
            ctx.move_to(hx, hy - hr * 1.02)
            ctx.curve_to(hx + side * hr * 0.55, hy - hr * 1.04, hx + side * hr * 1.0, hy - hr * 0.7, hx + side * hr * 0.98, hy - hr * 0.05)
            ctx.curve_to(hx + side * hr * 0.85, hy - hr * 0.42, hx + side * hr * 0.5, hy - hr * 0.62, hx + side * hr * 0.05, hy - hr * 0.6)
            ctx.close_path()
            ctx.set_source(rad_grad(hx - hr * 0.3, hy - hr * 0.95, 1, hr * 1.1, [(0, P['hair_light']), (0.6, P['hair']), (1, P['hair'])]))
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(lw)
            ctx.stroke()
        setc(ctx, (1, 1, 1, 0.25))   # hair shine
        ctx.set_line_width(hr * 0.06)
        ctx.arc(hx - hr * 0.1, hy - hr * 0.2, hr * 0.7, math.pi * 1.25, math.pi * 1.45)
        ctx.stroke()
    elif st == 'bun':
        for side in (-1, 1):
            ctx.move_to(hx, hy - hr * 1.0)
            ctx.curve_to(hx + side * hr * 0.6, hy - hr * 1.02, hx + side * hr * 1.0, hy - hr * 0.6, hx + side * hr * 0.97, hy - hr * 0.1)
            ctx.curve_to(hx + side * hr * 0.8, hy - hr * 0.5, hx + side * hr * 0.4, hy - hr * 0.72, hx + side * hr * 0.03, hy - hr * 0.72)
            ctx.close_path()
            ctx.set_source(rad_grad(hx - hr * 0.3, hy - hr * 0.95, 1, hr * 1.1, [(0, P['hair_light']), (1, P['hair'])]))
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(lw)
            ctx.stroke()
        setc(ctx, '#9c958c' if P.get('wrinkles') else P['hair_light'])
        ctx.set_line_width(2 * s)
        for k in range(3):
            ctx.move_to(hx + (k - 1) * hr * 0.25, hy - hr * 0.98)
            ctx.curve_to(hx + (k - 1) * hr * 0.45, hy - hr * 0.9, hx + (k - 1) * hr * 0.7, hy - hr * 0.7, hx + (k - 1) * hr * 0.8, hy - hr * 0.5)
            ctx.stroke()
    elif st == 'bald':
        # shiny dome highlight + side tufts above the ears
        setc(ctx, (1, 1, 1, 0.38))
        ellipse(ctx, hx - hr * 0.3, hy - hr * 0.7, hr * 0.25, hr * 0.11)
        ctx.fill()
        for side in (-1, 1):
            ctx.move_to(hx + side * hr * 0.7, hy - hr * 0.62)
            ctx.curve_to(hx + side * hr * 1.08, hy - hr * 0.55, hx + side * hr * 1.12, hy - hr * 0.1, hx + side * hr * 1.0, hy + hr * 0.1)
            ctx.curve_to(hx + side * hr * 0.98, hy - hr * 0.15, hx + side * hr * 0.9, hy - hr * 0.42, hx + side * hr * 0.7, hy - hr * 0.62)
            ctx.close_path()
            setc(ctx, P['hair'])
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(lw * 0.8)
            ctx.stroke()
        # three brave strands on top
        setc(ctx, P['hair'])
        ctx.set_line_width(2.4 * s)
        for k in (-1, 0, 1):
            ctx.move_to(hx + k * hr * 0.12, hy - hr * 0.98)
            ctx.curve_to(hx + k * hr * 0.12 + hr * 0.1, hy - hr * 1.2, hx + k * hr * 0.12 + hr * 0.25, hy - hr * 1.15, hx + k * hr * 0.12 + hr * 0.3, hy - hr * 1.05)
            ctx.stroke()


# ---------------------------------------------------------------- vehicles and props
def scooter_front(ctx, x, y, s, t, lw=None, col='#d6312f', moving=0.0, light=1.0):
    """Front view of a classic Indian scooter. (x, y) = ground under the front wheel."""
    lw = lw or 4.2 * s
    vib = math.sin(t * 70) * 1.5 * s * moving
    y = y + vib
    # wheel
    ctx.rectangle(x - 26 * s, y - 120 * s, 52 * s, 120 * s)
    ctx.set_source(lin_grad(x - 26 * s, 0, x + 26 * s, 0, [(0, '#1a1a1a'), (0.5, '#3a3a3a'), (1, '#1a1a1a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    # leg shield (front panel)
    ctx.move_to(x - 70 * s, y - 120 * s)
    ctx.curve_to(x - 120 * s, y - 220 * s, x - 112 * s, y - 360 * s, x - 82 * s, y - 440 * s)
    ctx.line_to(x + 82 * s, y - 440 * s)
    ctx.curve_to(x + 112 * s, y - 360 * s, x + 120 * s, y - 220 * s, x + 70 * s, y - 120 * s)
    ctx.close_path()
    ctx.set_source(lin_grad(x - 120 * s, 0, x + 120 * s, 0, [(0, mix(col, '#ffffff', 0.25)), (0.45, col), (1, mix(col, '#000000', 0.35))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    # mudguard
    ctx.move_to(x - 48 * s, y - 112 * s)
    ctx.curve_to(x - 50 * s, y - 175 * s, x + 50 * s, y - 175 * s, x + 48 * s, y - 112 * s)
    ctx.close_path()
    fill_stroke(ctx, col, lw, LINE)
    # chrome horn grille
    ctx.rectangle(x - 26 * s, y - 330 * s, 52 * s, 60 * s)
    fill_stroke(ctx, '#c9ced6', lw * 0.8, LINE)
    setc(ctx, '#7d8590')
    for k in range(4):
        ctx.rectangle(x - 20 * s, y - 322 * s + k * 14 * s, 40 * s, 5 * s)
    ctx.fill()
    # handlebar + headlight
    ctx.rectangle(x - 170 * s, y - 492 * s, 340 * s, 22 * s)
    fill_stroke(ctx, '#2b2b2b', lw, LINE)
    for side in (-1, 1):
        ellipse(ctx, x + side * 165 * s, y - 481 * s, 22 * s, 16 * s)
        fill_stroke(ctx, '#1a1a1a', lw * 0.8, LINE)
        ellipse(ctx, x + side * 120 * s, y - 520 * s, 18 * s, 22 * s)   # mirrors
        fill_stroke(ctx, '#c9ced6', lw * 0.7, LINE)
    ctx.move_to(x - 70 * s, y - 470 * s)
    ctx.curve_to(x - 72 * s, y - 540 * s, x + 72 * s, y - 540 * s, x + 70 * s, y - 470 * s)
    ctx.close_path()
    fill_stroke(ctx, col, lw, LINE)
    ellipse(ctx, x, y - 492 * s, 34 * s, 30 * s)
    ctx.set_source(rad_grad(x - 8 * s, y - 500 * s, 2, 36 * s, [(0, '#ffffff'), (0.5, '#fff4c8'), (1, '#e0c070')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    if light > 0:
        ctx.set_source(rad_grad(x, y - 492 * s, 10 * s, 220 * s, [(0, (1, 0.97, 0.8, 0.35 * light)), (1, (1, 0.97, 0.8, 0))]))
        ctx.arc(x, y - 492 * s, 220 * s, 0, 2 * math.pi)
        ctx.fill()


def fish(ctx, x, y, s, lw=None, ang=0.0):
    lw = lw or 3.5 * s
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.move_to(-60 * s, 0)
    ctx.curve_to(-30 * s, -30 * s, 30 * s, -26 * s, 50 * s, 0)
    ctx.curve_to(30 * s, 26 * s, -30 * s, 30 * s, -60 * s, 0)
    ctx.close_path()
    ctx.set_source(lin_grad(0, -30 * s, 0, 30 * s, [(0, '#c7d3dc'), (0.5, '#9fb4c2'), (1, '#6f8798')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    ctx.move_to(50 * s, 0)
    ctx.line_to(80 * s, -22 * s)
    ctx.line_to(80 * s, 22 * s)
    ctx.close_path()
    fill_stroke(ctx, '#8aa1b0', lw, LINE)
    ellipse(ctx, -38 * s, -6 * s, 6 * s, 6 * s)
    setc(ctx, '#1a1a1a')
    ctx.fill()
    ctx.restore()


def paper(ctx, x, y, s, lw=None, stamp=True, text='LOAN APPROVED'):
    lw = lw or 3.5 * s
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.08)
    ctx.rectangle(-75 * s, -100 * s, 150 * s, 200 * s)
    fill_stroke(ctx, '#fffaf0', lw, LINE)
    setc(ctx, '#b9b0a0')
    for k in range(6):
        ctx.rectangle(-55 * s, -75 * s + k * 22 * s, 110 * s * (0.6 if k % 3 == 2 else 1), 5 * s)
    ctx.fill()
    if stamp:
        ctx.rotate(-0.2)
        ctx.rectangle(-64 * s, 40 * s, 128 * s, 40 * s)
        setc(ctx, '#2a9a4a')
        ctx.set_line_width(4 * s)
        ctx.stroke()
        ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(15 * s)
        e = ctx.text_extents(text)
        ctx.move_to(-e.x_advance / 2, 66 * s)
        ctx.show_text(text)
    ctx.restore()
