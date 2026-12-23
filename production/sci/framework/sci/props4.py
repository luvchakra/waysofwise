"""Props for the full-length parts of the Intermediate episodes (sci11-20)."""
import math
from .art import setc, mix, ellipse, fill_stroke, rad_grad, lin_grad, poly
from .sets import smooth, PROPS
from .people import LINE
from .props2 import _line, _arrow, _tag, _stext


def _glass(ctx, cx, y, w, h, col, s, level=0.82):
    poly(ctx, [(cx - w * 0.96, y - h * level), (cx + w * 0.96, y - h * level), (cx + w * 0.8, y - 5 * s), (cx - w * 0.8, y - 5 * s)]); setc(ctx, col); ctx.fill()
    ctx.new_path(); ctx.move_to(cx - w, y - h); ctx.line_to(cx - w * 0.82, y); ctx.line_to(cx + w * 0.82, y); ctx.line_to(cx + w, y - h)
    setc(ctx, (0.35, 0.45, 0.55)); ctx.set_line_width(7 * s); ctx.set_line_join(1); ctx.stroke()


def color_glasses(ctx, x, y, s=1.0, t=0.0, items=(), k=9.0):
    """A row of glasses, (x, y) the middle of their feet. items: (label, colour before, colour after); k turns them one by one.
    A fourth word keeps the water clear and adds the second colour as a layer: 'sinks' lies at the bottom, 'floats' on top."""
    n = len(items); step = 250 * s
    for i, (name, a, b, *layer) in enumerate(items):
        cx = x + (i - (n - 1) / 2) * step; u = smooth(k - i)
        w, h = 88 * s, 230 * s
        _glass(ctx, cx, y, w, h, a if layer else mix(a, b, u), s)
        if layer and u > 0.02:
            at = lambda f: w * (0.8 + 0.16 * f / 0.82)   # half width of the water at height f of the glass
            lo, hi = (0.03, 0.03 + 0.2 * u) if layer[0] == 'sinks' else (0.82 - 0.17 * u, 0.82)
            poly(ctx, [(cx - at(hi), y - h * hi), (cx + at(hi), y - h * hi), (cx + at(lo), y - h * lo), (cx - at(lo), y - h * lo)]); setc(ctx, b); ctx.fill()
        _tag(ctx, name, cx, y - 285 * s, 38 * s)


def candle(ctx, x, y, s=1.0, t=0.0, k=0.0, lit=1.0, cover=0.0):
    """A candle on a plate; k burns it down, cover 0..1 lowers a glass jar over it, lit is the flame."""
    ellipse(ctx, x, y - 14 * s, 190 * s, 34 * s); fill_stroke(ctx, '#d9dee4', 5 * s, LINE)
    h = (300 - 110 * k) * s
    ctx.rectangle(x - 48 * s, y - 20 * s - h, 96 * s, h); fill_stroke(ctx, '#fff3dc', 5 * s, LINE)
    for dx, l in ((-34, 80), (12, 120), (38, 60)):
        _line(ctx, [(x + dx * s, y - 20 * s - h), (x + dx * s, y - 20 * s - h + l * s * (0.4 + 0.6 * k))], '#ffe9bf', 18 * s)
    top = y - 20 * s - h
    _line(ctx, [(x, top), (x, top - 34 * s)], '#3a2a1c', 7 * s)
    if lit > 0.02:
        f = lit * (1 + 0.06 * math.sin(t * 11)); fy = top - 30 * s
        ctx.set_source(rad_grad(x, fy - 50 * s, 5, 230 * s, [(0, (1, 0.8, 0.35, 0.5 * lit)), (1, (1, 0.7, 0.2, 0))])); ctx.paint()
        for w, hh, c in ((34, 120, '#ff9a2a'), (19, 76, '#ffe27a')):
            ctx.new_path(); ctx.move_to(x, fy - hh * s * f); ctx.curve_to(x + w * 1.5 * s * f, fy - hh * 0.35 * s, x + w * s * f, fy, x, fy); ctx.curve_to(x - w * s * f, fy, x - w * 1.5 * s * f, fy - hh * 0.35 * s, x, fy - hh * s * f); setc(ctx, c); ctx.fill()
    elif lit <= 0.02:
        for i in range(3):
            p = (t * 0.5 + i / 3) % 1
            ellipse(ctx, x + 14 * s * math.sin(t * 3 + i), top - (50 + 130 * p) * s, (9 + 14 * p) * s, (9 + 14 * p) * s); setc(ctx, (0.55, 0.55, 0.58, 0.5 * (1 - p))); ctx.fill()
    if cover > 0.01:
        gy = y - 22 * s - (1 - cover) * 330 * s
        ctx.new_path(); ctx.move_to(x - 140 * s, gy); ctx.line_to(x - 140 * s, gy - 430 * s); ctx.curve_to(x - 140 * s, gy - 500 * s, x + 140 * s, gy - 500 * s, x + 140 * s, gy - 430 * s); ctx.line_to(x + 140 * s, gy); ctx.close_path()
        setc(ctx, (0.8, 0.92, 1, 0.22)); ctx.fill_preserve(); setc(ctx, (0.4, 0.52, 0.62)); ctx.set_line_width(7 * s); ctx.stroke()


def coast(ctx, x, y, s=1.0, t=0.0, day=1.0):
    """Land and sea with the air going round between them; day 1: sea breeze, day 0: land breeze. (x, y) the middle."""
    W, H = 440 * s, 330 * s
    ctx.save(); ctx.rectangle(x - W, y - H, 2 * W, 2 * H); ctx.clip()
    ctx.set_source(lin_grad(0, y - H, 0, y + H, [(0, mix('#101a44', '#7cc4ee', day)), (1, mix('#33406e', '#d8f0fb', day))])); ctx.paint()
    if day > 0.5:
        ellipse(ctx, x - 280 * s, y - 230 * s, 60 * s, 60 * s); setc(ctx, '#ffd23f'); ctx.fill()
    else:
        ellipse(ctx, x - 280 * s, y - 230 * s, 50 * s, 50 * s); setc(ctx, '#eef0ff'); ctx.fill()
    ctx.rectangle(x, y + 120 * s, W, H); setc(ctx, mix('#1c4a86', '#2f8fd0', day)); ctx.fill()
    for i in range(4):
        yy = y + (145 + 45 * i) * s
        _line(ctx, [(x + (20 + j * 40) * s, yy + 8 * s * math.sin(t * 2 + j + i)) for j in range(11)], (1, 1, 1, 0.45), 5 * s)
    poly(ctx, [(x - W, y + 90 * s), (x - 60 * s, y + 100 * s), (x + 60 * s, y + 150 * s), (x - 20 * s, y + H), (x - W, y + H)]); setc(ctx, mix('#6a5a48', '#e8c27a', day)); ctx.fill()
    ctx.restore(); ctx.rectangle(x - W, y - H, 2 * W, 2 * H); setc(ctx, (1, 1, 1, 0.85)); ctx.set_line_width(6 * s); ctx.stroke()
    warm, cool = '#ff6a3a', '#3f7dff' if day > 0.5 else '#9cc4ff'
    b = 8 * math.sin(t * 4) * s
    if day > 0.5:
        _arrow(ctx, x - 230 * s, y + 60 * s, x - 230 * s, y - 120 * s + b, warm, 16 * s); _arrow(ctx, x + 290 * s, y + 50 * s, x - 90 * s + b, y + 50 * s, cool, 16 * s)
        _arrow(ctx, x - 170 * s, y - 160 * s, x + 200 * s + b, y - 160 * s, (1, 1, 1), 12 * s); _arrow(ctx, x + 290 * s, y - 120 * s, x + 290 * s, y + 10 * s + b, cool, 12 * s)
    else:
        _arrow(ctx, x + 250 * s, y + 80 * s, x + 250 * s, y - 120 * s + b, warm, 16 * s); _arrow(ctx, x - 290 * s, y + 50 * s, x + 90 * s + b, y + 50 * s, cool, 16 * s)
        _arrow(ctx, x + 190 * s, y - 160 * s, x - 180 * s + b, y - 160 * s, (1, 1, 1), 12 * s); _arrow(ctx, x - 290 * s, y - 100 * s, x - 290 * s, y + 10 * s + b, cool, 12 * s)
    _tag(ctx, 'LAND', x - 270 * s, y + 230 * s, 44 * s); _tag(ctx, 'SEA', x + 260 * s, y + 250 * s, 44 * s)


def pillar(ctx, x, y, s=1.0, t=0.0):
    """The Iron Pillar of Delhi, (x, y) its foot."""
    ctx.rectangle(x - 220 * s, y - 40 * s, 440 * s, 40 * s); fill_stroke(ctx, '#c9a77c', 5 * s, LINE)
    ctx.rectangle(x - 150 * s, y - 76 * s, 300 * s, 38 * s); fill_stroke(ctx, '#d8b88e', 5 * s, LINE)
    poly(ctx, [(x - 52 * s, y - 76 * s), (x - 38 * s, y - 610 * s), (x + 38 * s, y - 610 * s), (x + 52 * s, y - 76 * s)]); ctx.set_source(lin_grad(x - 52 * s, 0, x + 52 * s, 0, [(0, '#3d4048'), (0.4, '#8b8f99'), (1, '#34363d')])); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5 * s); ctx.stroke()
    for dy, w, h in ((-650, 58, 40), (-684, 44, 30), (-724, 62, 38)):
        ctx.rectangle(x - w * s, y + dy * s, 2 * w * s, h * s); fill_stroke(ctx, '#6d717b', 5 * s, LINE)


def symbols(ctx, x, y, s=1.0, t=0.0, k=9.0):
    """The signs engineers draw: a cell, a lamp and an open switch, one after another."""
    for i, name in enumerate(('CELL', 'LAMP', 'SWITCH')):
        if k <= i: continue
        yy = y + (i - 1) * 215 * s; c = '#bfe8ff'; w = 9 * s
        if i == 0:
            _line(ctx, [(x - 330 * s, yy), (x - 170 * s, yy)], c, w); _line(ctx, [(x - 170 * s, yy - 70 * s), (x - 170 * s, yy + 70 * s)], c, w)
            _line(ctx, [(x - 130 * s, yy - 36 * s), (x - 130 * s, yy + 36 * s)], c, w * 1.6); _line(ctx, [(x - 130 * s, yy), (x + 30 * s, yy)], c, w)
            _stext(ctx, '+', x - 215 * s, yy - 45 * s, 56 * s, (1, 0.85, 0.35)); _stext(ctx, '-', x - 90 * s, yy - 45 * s, 56 * s, (1, 0.85, 0.35))
        elif i == 1:
            _line(ctx, [(x - 330 * s, yy), (x - 210 * s, yy)], c, w); _line(ctx, [(x - 90 * s, yy), (x + 30 * s, yy)], c, w)
            ctx.new_path(); ellipse(ctx, x - 150 * s, yy, 60 * s, 60 * s); setc(ctx, c); ctx.set_line_width(w); ctx.stroke()
            for d in (-1, 1): _line(ctx, [(x - 192 * s, yy - 42 * d * s), (x - 108 * s, yy + 42 * d * s)], c, w)
        else:
            _line(ctx, [(x - 330 * s, yy), (x - 210 * s, yy)], c, w); _line(ctx, [(x - 90 * s, yy), (x + 30 * s, yy)], c, w); _line(ctx, [(x - 210 * s, yy), (x - 104 * s, yy - 62 * s)], c, w)
            for dx in (-210, -90):
                ctx.new_path(); ellipse(ctx, x + dx * s, yy, 12 * s, 12 * s); setc(ctx, c); ctx.fill()
        _tag(ctx, name, x + 220 * s, yy, 54 * s)


def sundial(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """The great sundial of Jantar Mantar, Jaipur: a tall stone ramp, its shadow creeping along a curved scale (k 0..1)."""
    cx, cy = x, y - 60 * s
    ctx.new_path(); ctx.arc(cx, cy, 330 * s, math.radians(8), math.radians(172)); ctx.set_line_cap(0); setc(ctx, LINE); ctx.set_line_width(92 * s); ctx.stroke()
    ctx.new_path(); ctx.arc(cx, cy, 330 * s, math.radians(9), math.radians(171)); setc(ctx, '#f0d3a0'); ctx.set_line_width(78 * s); ctx.stroke()
    for i in range(13):
        a = math.radians(12 + 13 * i); _line(ctx, [(cx + math.cos(a) * 300 * s, cy + math.sin(a) * 300 * s), (cx + math.cos(a) * 340 * s, cy + math.sin(a) * 340 * s)], '#8a5a2c', 6 * s)
    a = math.radians(160 - 60 * k)
    ctx.save(); ctx.new_path(); ctx.move_to(cx - 40 * s, cy); ctx.line_to(cx + 40 * s, cy); ctx.line_to(cx + math.cos(a - 0.09) * 368 * s, cy + math.sin(a - 0.09) * 368 * s); ctx.line_to(cx + math.cos(a + 0.09) * 368 * s, cy + math.sin(a + 0.09) * 368 * s); ctx.close_path(); setc(ctx, (0.2, 0.13, 0.12, 0.45)); ctx.fill(); ctx.restore()
    poly(ctx, [(cx - 60 * s, cy + 40 * s), (cx - 60 * s, cy - 60 * s), (cx + 60 * s, cy - 470 * s), (cx + 60 * s, cy + 40 * s)]); fill_stroke(ctx, '#e0a868', 6 * s, LINE)
    for i in range(7):
        yy = cy - (40 + 58 * i) * s; _line(ctx, [(cx - 50 * s + i * 14 * s, yy), (cx + 52 * s, yy)], '#a86c38', 5 * s)


def potato(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """A cut potato on a plate; k: the iodine drop turns it blue-black."""
    ellipse(ctx, x, y - 20 * s, 270 * s, 42 * s); fill_stroke(ctx, '#dfe5ea', 5 * s, LINE)
    ellipse(ctx, x, y - 130 * s, 190 * s, 118 * s); fill_stroke(ctx, '#a5743f', 6 * s, LINE)
    ellipse(ctx, x, y - 134 * s, 168 * s, 98 * s); setc(ctx, '#fbeeb8'); ctx.fill()
    if k > 0.01:
        ctx.save(); ellipse(ctx, x, y - 134 * s, 168 * s, 98 * s); ctx.clip()
        ctx.set_source(rad_grad(x, y - 134 * s, 5, (30 + 190 * k) * s, [(0, (0.09, 0.08, 0.25, 0.95)), (0.7, (0.12, 0.1, 0.32, 0.9 * k)), (1, (0.4, 0.25, 0.3, 0))])); ctx.paint(); ctx.restore()
    dy = min(1, max(0, 1 - k * 6))
    if k < 0.17:
        ellipse(ctx, x, y - (150 + 260 * dy) * s, 16 * s, 22 * s); setc(ctx, '#8a4a1a'); ctx.fill()


PROPS.update(color_glasses=color_glasses, candle=candle, coast=coast, pillar=pillar, symbols=symbols, sundial=sundial, potato=potato)


def moonless(ctx, x, y, s=1.0, t=0.0):
    """Hides the painted Moon of the terrace's night sky (a new Moon night, or a story that places its own Moon)."""
    from .sets import TOD
    a, b = TOD['night']['sky'][:2]
    c = mix(a, b, 0.85)
    ctx.set_source(rad_grad(700, 260, 5, 150, [(0, tuple(c[:3]) + (1,)), (0.72, tuple(c[:3]) + (1,)), (1, tuple(c[:3]) + (0,))])); ctx.paint()


def pinhole(ctx, x, y, s=1.0, t=0.0, k=1.0):
    """A box with a tiny hole: rays from a candle cross in the hole, so the picture on the screen is upside down."""
    ctx.rectangle(x - 10 * s, y - 210 * s, 400 * s, 420 * s); setc(ctx, (0.05, 0.08, 0.16, 0.8)); ctx.fill_preserve(); setc(ctx, '#bfe8ff'); ctx.set_line_width(8 * s); ctx.stroke()
    _line(ctx, [(x - 10 * s, y - 14 * s), (x - 10 * s, y + 14 * s)], '#ffe27a', 12 * s)
    def flame(cx, by, d, a):
        _line(ctx, [(cx, by), (cx, by - d * 130 * s)], (1, 0.95, 0.85, a), 40 * s)
        ctx.save(); ctx.translate(cx, by - d * 200 * s); ellipse(ctx, 0, 0, 24 * s, 44 * s); ctx.restore(); setc(ctx, (1, 0.62, 0.2, a)); ctx.fill()
    flame(x - 300 * s, y + 130 * s, 1, 1.0)
    for y0, y1 in ((-110, 100), (120, -110)):
        u = min(1, k * 2); v = max(0, k * 2 - 1)
        if u > 0: _line(ctx, [(x - 280 * s, y + y0 * s), (x - 280 * s + 270 * s * u, y + y0 * s * (1 - u))], '#ffe27a', 7 * s)
        if v > 0: _line(ctx, [(x - 10 * s, y), (x - 10 * s + 350 * s * v, y + y1 * s * v)], '#ffb04a', 7 * s)
    if k > 0.95: flame(x + 345 * s, y - 120 * s, -1, (k - 0.95) * 20)


PROPS.update(moonless=moonless, pinhole=pinhole)


def card_glass(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """A glass of water with a card on it; k turns it upside down, and the card stays."""
    ctx.save(); ctx.translate(x, y - (190 + 150 * math.sin(min(1, k) * math.pi) + 110 * k) * s); ctx.rotate(math.pi * smooth(k))
    _glass(ctx, 0, 150 * s, 110 * s, 300 * s, (0.45, 0.75, 0.95, 0.85), s, level=0.97)
    ctx.rectangle(-150 * s, -166 * s, 300 * s, 18 * s); fill_stroke(ctx, '#ff8a5c', 5 * s, LINE); ctx.restore()
    if k > 0.95:
        for dx in (-80, 0, 80):
            _arrow(ctx, x + dx * s, y - 20 * s, x + dx * s, y - (110 + 8 * math.sin(t * 5)) * s, '#3f7dff', 14 * s)


def squeeze(ctx, x, y, s=1.0, t=0.0, k=0.0, kind='air'):
    """A syringe without a needle, its end closed, lying flat. k pushes the plunger in; the dots inside are the particles."""
    L, H = 330 * s, 78 * s; px = x - L + 2 * L * 0.72 * k
    ctx.rectangle(x - L, y - H, 2 * L, 2 * H); setc(ctx, (0.93, 0.97, 1, 0.9)); ctx.fill()
    if kind == 'water':
        ctx.rectangle(px, y - H, x + L - px, 2 * H); setc(ctx, (0.45, 0.75, 0.95, 0.7)); ctx.fill()
    nx, ny = (5, 3) if kind == 'air' else (13, 4)
    for i in range(nx):
        for j in range(ny):
            w = (9 if kind == 'air' else 2) * s
            cx = px + 24 * s + (x + L - px - 48 * s) * (i + 0.5) / nx + w * math.sin(t * 5 + i * 2 + j * 3); cy = y - H + 2 * H * (j + 0.5) / ny + w * math.cos(t * 4 + i + j * 5)
            ellipse(ctx, cx, cy, 14 * s, 14 * s); fill_stroke(ctx, '#ffc93a' if kind == 'air' else '#2f7fd0', 3 * s, LINE)
    ctx.rectangle(px - 24 * s, y - H, 24 * s, 2 * H); fill_stroke(ctx, '#4a5260', 4 * s, LINE)
    ctx.rectangle(px - 24 * s - 190 * s, y - 14 * s, 190 * s, 28 * s); fill_stroke(ctx, '#aeb7c2', 4 * s, LINE)
    ctx.rectangle(px - 230 * s, y - 60 * s, 18 * s, 120 * s); fill_stroke(ctx, '#aeb7c2', 4 * s, LINE)
    ctx.rectangle(x - L, y - H, 2 * L, 2 * H); setc(ctx, LINE); ctx.set_line_width(6 * s); ctx.stroke()
    ctx.rectangle(x + L, y - 24 * s, 44 * s, 48 * s); fill_stroke(ctx, '#e4574a', 5 * s, LINE)
    _tag(ctx, 'AIR' if kind == 'air' else 'WATER', x + 40 * s, y - H - 52 * s, 44 * s)


PROPS.update(card_glass=card_glass, squeeze=squeeze)
