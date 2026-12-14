"""The Ways of Superstitions, Season 3, Episode 9 (episode 29): The Haunted Haveli (old houses are haunted; a ghost sits on
your chest at night). Science: sleep paralysis, pareidolia, creaking wood, and the one real danger: carbon monoxide.

Everything new for this episode (the haveli sets, the angithi and CO alarm, five Lab boards, the creak/beep SFX, the
blanket, the "weight", Tara's LAB BOOK page and the new Hindi words) is registered from this file into the framework's
tables at import time, so the shared framework code is untouched.
"""
import math
import numpy as np
from wos.engine import *
from wos import scisets, voices, hindi, people, score
from wos.scisets import ctext, chalk_line, _rng, CHALK
from wos.people import body_metrics

# ------------------------------------------------------------------ new Hindi words (said the everyday way)
hindi.WORDS.update({'bhoot': 'भूत', 'pret': 'प्रेत', 'haveli': 'हवेली', 'angithi': 'अंगीठी', 'angithis': 'अंगीठियाँ'})
hindi.EDGE.update({'bhoot': 'Bhoot', 'haveli': 'Huh-vay-lee', 'angithi': 'Un-gee-thee'})

# ------------------------------------------------------------------ SFX: wood creak, CO alarm beep, crickets
_sfx0 = score.Mix.sfx_at


def _sfx(self, t, name):
    SR = score.SR
    if name == 'creak':
        m = int(1.3 * SR)
        tm = np.arange(m) / SR
        f = 95 + 40 * np.sin(np.pi * tm / 1.3) + 10 * np.sin(2 * np.pi * 3 * tm)
        saw = ((np.cumsum(f) / SR) % 1.0) * 2 - 1
        pulses = (np.sin(2 * np.pi * np.cumsum(14 + 8 * tm) / SR) > 0.6).astype(float)
        sig = score.lp(saw * (0.4 + 0.6 * pulses), 1800) * np.sin(np.pi * np.clip(tm / 1.3, 0, 1)) ** 0.8
        self.add(self.sfx, t, sig, 0.16)
    elif name == 'beep':
        for k in range(3):
            m = int(0.12 * SR)
            tm = np.arange(m) / SR
            self.add(self.sfx, t + k * 0.32, np.sin(2 * np.pi * 3100 * tm) * np.minimum(1, (0.12 - tm) * 60), 0.08)
    elif name == 'crickets':
        m = int(4.0 * SR)
        tm = np.arange(m) / SR
        chirp = np.sin(2 * np.pi * 4300 * tm) * (np.sin(2 * np.pi * 28 * tm) > 0.2) * (np.sin(2 * np.pi * 1.6 * tm) > 0.0)
        self.add(self.sfx, t, chirp * np.minimum(1, tm * 2) * np.minimum(1, (4.0 - tm) * 2), 0.025)
    else:
        _sfx0(self, t, name)


score.Mix.sfx_at = _sfx

STONE, STONE_D = '#3e3f5e', '#2a2b45'


# ------------------------------------------------------------------ sets
def _arch(ctx, x, y, w, h):
    """Mughal-style pointed arch path; (x, y) = bottom-left."""
    ctx.move_to(x, y)
    ctx.line_to(x, y - h * 0.62)
    ctx.curve_to(x, y - h * 0.86, x + w * 0.3, y - h * 0.92, x + w / 2, y - h)
    ctx.curve_to(x + w * 0.7, y - h * 0.92, x + w, y - h * 0.86, x + w, y - h * 0.62)
    ctx.line_to(x + w, y)
    ctx.close_path()


def haveli_out(ctx, t, light='night', **kw):
    sky(ctx, t, 'night' if light == 'night' else 'dusk')
    dawn = light != 'night'
    # bare tree on the left
    setc(ctx, '#0d0f1c')
    ctx.rectangle(40, 700, 50, 900)
    ctx.fill()
    for (a, L, w) in ((-0.9, 260, 22), (-0.4, 330, 18), (0.3, 300, 16), (0.8, 220, 14), (-1.3, 200, 12)):
        ctx.move_to(65, 820)
        ctx.line_to(65 + math.sin(a) * L, 820 - math.cos(a) * L)
        ctx.set_line_width(w)
        ctx.stroke()
    # the haveli: two storeys, jharokhas (one broken), a big gate
    base, top = 1560, 640
    ctx.rectangle(160, top, 860, base - top)
    ctx.set_source(lin_grad(0, top, 0, base, [(0, '#8a6a5a' if dawn else '#4a4668'), (1, '#6a4e44' if dawn else '#2c2a48')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(6)
    ctx.stroke()
    # crumbling top edge + chhatris
    r = _rng(29)
    for k in range(17):
        ctx.rectangle(160 + k * 52, top - 30 - r.uniform(0, 18) * (k % 3 != 1), 40, 40)
        setc(ctx, '#7a5a4e' if dawn else '#3a3858')
        ctx.fill()
    for cx in (260, 920):
        ctx.rectangle(cx - 60, top - 160, 120, 130)
        setc(ctx, '#7a5a4e' if dawn else '#38365a')
        ctx.fill()
        ctx.arc(cx, top - 160, 66, math.pi, 2 * math.pi)
        ctx.fill()
        _arch(ctx, cx - 34, top - 40, 68, 100)
        setc(ctx, '#140f1c')
        ctx.fill()
    # cracks
    for (x0, y0) in ((300, 760), (840, 1100), (520, 1300)):
        ctx.move_to(x0, y0)
        for j in range(5):
            x0 += r.uniform(-30, 30)
            y0 += r.uniform(20, 50)
            ctx.line_to(x0, y0)
        setc(ctx, (0, 0, 0, 0.45))
        ctx.set_line_width(3)
        ctx.stroke()
    # jharokhas (balcony windows) on the upper floor
    for i, cx in enumerate((300, 590, 880)):
        ctx.rectangle(cx - 110, 1000, 220, 40)
        fill_stroke(ctx, '#6a4a3e' if dawn else '#3a3656', 4, LINE)
        _arch(ctx, cx - 90, 1000, 180, 260)
        glow = i == 1
        setc(ctx, '#2a1a10' if not glow else '#1a1428')
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(5)
        ctx.stroke()
        if i == 2:   # broken lattice hanging off
            ctx.save()
            ctx.translate(cx + 40, 860)
            ctx.rotate(0.5)
            ctx.rectangle(-40, 0, 80, 140)
            setc(ctx, '#5a3e30')
            ctx.fill()
            ctx.restore()
        else:
            for j in range(4):
                ctx.move_to(cx - 80 + j * 50, 1000)
                ctx.line_to(cx - 80 + j * 50, 800)
            setc(ctx, (0.45, 0.32, 0.24, 0.8))
            ctx.set_line_width(4)
            ctx.stroke()
        for side in (-1, 1):   # little brackets
            poly(ctx, [(cx + side * 110, 1040), (cx + side * 80, 1040), (cx + side * 100, 1100)])
            fill_stroke(ctx, '#5a3e30', 3, LINE)
    # the gate
    _arch(ctx, 440, base, 300, 420)
    setc(ctx, '#160f14')
    ctx.fill()
    for j in range(5):
        ctx.rectangle(455 + j * 56, base - 360 + (j % 2) * 20, 46, 360)
        setc(ctx, '#4a2e20')
        ctx.fill()
    for j in range(5):
        for k in range(5):
            ellipse(ctx, 478 + j * 56, base - 320 + k * 70, 6, 6)
            setc(ctx, '#a07a40')
            ctx.fill()
    # ground
    ctx.rectangle(-300, base, W + 600, H)
    ctx.set_source(lin_grad(0, base, 0, H, [(0, '#3a3440' if not dawn else '#8a7058'), (1, '#1a1820' if not dawn else '#5a4838')]))
    ctx.fill()
    for (x, y, s) in ((120, 1620, 1.0), (980, 1650, 1.2), (300, 1700, 0.7)):
        for k in range(4):
            ellipse(ctx, x + (k - 1.5) * 50 * s, y - (k % 2) * 26 * s, 70 * s, 50 * s)
            setc(ctx, '#151a18' if not dawn else '#4a5a38')
            ctx.fill()
    # bats
    for k in range(3):
        bx = (200 + k * 330 + t * (60 + k * 20)) % 1300 - 100
        by = 420 + 60 * math.sin(t * 1.3 + k * 2)
        fl = math.sin(t * 14 + k) * 16
        ctx.move_to(bx - 30, by - fl)
        ctx.curve_to(bx - 15, by - 10, bx - 6, by - 4, bx, by)
        ctx.curve_to(bx + 6, by - 4, bx + 15, by - 10, bx + 30, by - fl)
        setc(ctx, '#05060c')
        ctx.set_line_width(7)
        ctx.stroke()


def haveli_in(ctx, t, light='night', shadow=1.0, coat=1.0, beam=1.0, window=0.0, haze=0.0, **kw):
    """Inside the old haveli: arched jharokha with moonlight (left), Pappu's coat on a hook, the 'figure' shadow on the
    wall, a dark doorway (right). light: night | dawn | warm. window 0 shut .. 1 open shutters (CO scene)."""
    dawn = light == 'dawn'
    warm = light == 'warm'
    wall = ('#2e3354', '#1e2240') if light == 'night' else (('#c9a27e', '#9a7656') if dawn else ('#5a4a50', '#3a3040'))
    ctx.rectangle(-400, -600, W + 800, H + 1200)
    ctx.set_source(lin_grad(0, 0, 0, 1500, [(0, wall[1]), (0.5, wall[0]), (1, wall[1])]))
    ctx.fill()
    r = _rng(7)
    for _ in range(26):   # peeling plaster
        x, y = r.uniform(-100, W + 100), r.uniform(100, 1400)
        ellipse(ctx, x, y, r.uniform(20, 70), r.uniform(10, 40))
        setc(ctx, (0, 0, 0, 0.08))
        ctx.fill()
    # ceiling beam with brackets
    ctx.rectangle(-300, 120, W + 600, 90)
    ctx.set_source(lin_grad(0, 120, 0, 210, [(0, '#5a3a24'), (1, '#3a2416')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    for bx in (80, 540, 1000):
        poly(ctx, [(bx - 40, 210), (bx + 40, 210), (bx, 300)])
        fill_stroke(ctx, '#4a2e1c', 4, LINE)
    # the jharokha window (left), moon outside
    wx, wy, ww, wh = 70, 980, 330, 560
    _arch(ctx, wx, wy, ww, wh)
    ctx.save()
    ctx.clip_preserve()
    if dawn:
        ctx.set_source(lin_grad(0, wy - wh, 0, wy, [(0, '#f6b98a'), (1, '#ffe8c0')]))
    else:
        ctx.set_source(lin_grad(0, wy - wh, 0, wy, [(0, '#0b1230'), (1, '#2b3266')]))
    ctx.fill()
    if not dawn:
        ellipse(ctx, wx + 210, wy - 400, 46, 46)
        setc(ctx, '#fff6d8')
        ctx.fill()
    setc(ctx, '#0a0c16' if not dawn else '#5a4030')   # branch outside the window
    ctx.move_to(wx - 20, wy - 140)
    ctx.curve_to(wx + 100, wy - 200, wx + 180, wy - 260, wx + 340, wy - 300)
    ctx.set_line_width(14)
    ctx.stroke()
    ctx.move_to(wx + 140, wy - 225)
    ctx.line_to(wx + 200, wy - 330)
    ctx.set_line_width(8)
    ctx.stroke()
    ctx.restore()
    for j in range(1, 4):   # lattice bars
        ctx.move_to(wx + j * ww / 4, wy)
        ctx.line_to(wx + j * ww / 4, wy - wh * 0.86)
    setc(ctx, '#3a2416')
    ctx.set_line_width(7)
    ctx.stroke()
    _arch(ctx, wx, wy, ww, wh)
    setc(ctx, LINE)
    ctx.set_line_width(10)
    ctx.stroke()
    ctx.rectangle(wx - 30, wy, ww + 60, 40)
    fill_stroke(ctx, '#5a3a24', 4, LINE)
    # shutters (closed in the CO scene, swing open with window=1)
    if haze > 0 or window > 0:
        for side in (0, 1):
            sw = ww / 2 * (1 - 0.85 * window)
            x0 = wx if side == 0 else wx + ww - sw
            ctx.rectangle(x0, wy - wh * 0.8, sw, wh * 0.8)
            ctx.set_source(lin_grad(x0, 0, x0 + sw, 0, [(0, '#6a4a30'), (1, '#4a3020')]))
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(4)
            ctx.stroke()
    # moonlight / dawn light falling across the room
    if beam > 0 and (haze == 0 or window > 0.3):
        a = beam * (0.16 if not dawn else 0.22) * (1 if haze == 0 else window)
        col = (0.75, 0.82, 1.0) if not dawn else (1.0, 0.85, 0.6)
        poly(ctx, [(wx + 40, wy - wh * 0.7), (wx + ww, wy - wh * 0.6), (1080, 1760), (380, 1840)])
        ctx.set_source(lin_grad(wx, wy - wh, 900, 1800, [(0, col + (a,)), (1, col + (0,))]))
        ctx.fill()
    # Pappu's coat on a hook (right of the window) and its shadow: the 'figure'
    hx, hy = 640, 560
    if shadow > 0.01:
        ctx.save()
        setc(ctx, (0.02, 0.02, 0.06, 0.55 * shadow))
        sx, sy = hx + 90, hy + 40
        ellipse(ctx, sx, sy - 40, 58, 66)   # 'head' = hat on the hook
        ctx.fill()
        poly(ctx, [(sx - 95, sy + 20), (sx + 95, sy + 20), (sx + 130, sy + 520), (sx - 125, sy + 520)])   # 'body' = coat
        ctx.fill()
        for side in (-1, 1):   # 'arms' = branch shadow
            ctx.move_to(sx + side * 90, sy + 60)
            ctx.curve_to(sx + side * 170, sy + 120, sx + side * 200, sy + 260, sx + side * 240, sy + 300)
            ctx.line_to(sx + side * 280, sy + 290)
            ctx.move_to(sx + side * 240, sy + 300)
            ctx.line_to(sx + side * 260, sy + 350)
            ctx.set_line_width(26)
            ctx.stroke()
        ctx.restore()
    if coat > 0.01:
        ellipse(ctx, hx, hy - 20, 10, 10)
        fill_stroke(ctx, '#8a8a8a', 3, LINE)
        ellipse(ctx, hx, hy - 50, 52, 30)   # Pappu's topi on the hook
        fill_stroke(ctx, '#e8e2d0', 4, LINE)
        poly(ctx, [(hx - 70, hy), (hx + 70, hy), (hx + 95, hy + 420), (hx - 95, hy + 420)])
        ctx.set_source(lin_grad(hx - 90, 0, hx + 90, 0, [(0, '#6a4a7a'), (1, '#4a3058')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(5)
        ctx.stroke()
        ctx.move_to(hx, hy + 10)
        ctx.line_to(hx, hy + 420)
        setc(ctx, (0, 0, 0, 0.3))
        ctx.set_line_width(3)
        ctx.stroke()
    # dark arched doorway on the right
    _arch(ctx, 860, 1600, 300, 700)
    setc(ctx, '#0b0a12' if not dawn else '#3a2a22')
    ctx.fill_preserve()
    setc(ctx, '#5a3a24')
    ctx.set_line_width(18)
    ctx.stroke()
    # stone floor
    ctx.rectangle(-300, 1600, W + 600, H)
    ctx.set_source(lin_grad(0, 1600, 0, H, [(0, mix(wall[0], '#000000', 0.25)), (1, mix(wall[1], '#000000', 0.5))]))
    ctx.fill()
    for k in range(5):
        ctx.move_to(-300, 1660 + k * 70 + k * k * 8)
        ctx.line_to(W + 300, 1660 + k * 70 + k * k * 8)
        setc(ctx, (0, 0, 0, 0.18))
        ctx.set_line_width(3)
        ctx.stroke()
    # CO haze: an invisible danger shown as a faint grey veil
    if haze > 0.01:
        rr = _rng(3)
        for j in range(9):
            x = rr.uniform(0, W) + 40 * math.sin(t * 0.7 + j)
            y = rr.uniform(500, 1600) - (t * 30 + j * 80) % 300
            ctx.set_source(rad_grad(x, y, 10, 320, [(0, (0.55, 0.55, 0.6, 0.22 * haze)), (1, (0.55, 0.55, 0.6, 0))]))
            ctx.paint()
    if warm:   # torchlight pool in the middle
        ctx.set_source(rad_grad(540, 1500, 40, 700, [(0, (1, 0.85, 0.5, 0.28)), (1, (1, 0.8, 0.4, 0))]))
        ctx.paint()


scisets.SETS['haveli'] = (haveli_out, None)
scisets.SETS['inside'] = (haveli_in, None)


# ------------------------------------------------------------------ props
def angithi(ctx, x, y, sc, t=0.0):
    """Coal angithi (iron bucket brazier) with glowing coals."""
    ctx.set_source(rad_grad(x, y - 140 * sc, 10, 420 * sc, [(0, (1, 0.5, 0.15, 0.35)), (1, (1, 0.4, 0.1, 0))]))
    ctx.arc(x, y - 140 * sc, 420 * sc, 0, 2 * math.pi)
    ctx.fill()
    poly(ctx, [(x - 120 * sc, y - 170 * sc), (x + 120 * sc, y - 170 * sc), (x + 95 * sc, y), (x - 95 * sc, y)])
    ctx.set_source(lin_grad(x - 120 * sc, 0, x + 120 * sc, 0, [(0, '#4a4a50'), (0.5, '#6a6a72'), (1, '#3a3a40')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5 * sc)
    ctx.stroke()
    ellipse(ctx, x, y - 170 * sc, 120 * sc, 26 * sc)
    fill_stroke(ctx, '#2a1a14', 4 * sc, LINE)
    r = _rng(5)
    for k in range(12):
        cx, cy = x + r.uniform(-95, 95) * sc, y - 172 * sc + r.uniform(-14, 10) * sc
        g = 0.6 + 0.4 * math.sin(t * 3 + k)
        ellipse(ctx, cx, cy, 20 * sc, 12 * sc)
        setc(ctx, (1, 0.35 + 0.3 * g, 0.1, 1))
        ctx.fill()
    for side in (-1, 1):   # handles
        ctx.arc(x + side * 125 * sc, y - 120 * sc, 22 * sc, -math.pi / 2, math.pi / 2) if side > 0 else \
            ctx.arc_negative(x + side * 125 * sc, y - 120 * sc, 22 * sc, -math.pi / 2, math.pi / 2)
        setc(ctx, LINE)
        ctx.set_line_width(6 * sc)
        ctx.stroke()


def co_alarm(ctx, x, y, sc, t=0.0, on=1.0):
    """A carbon monoxide alarm on the wall; red light blinks while on."""
    ctx.rectangle(x - 90 * sc, y - 120 * sc, 180 * sc, 240 * sc)
    fill_stroke(ctx, '#f2f2ee', 5 * sc, LINE)
    for k in range(4):
        ctx.rectangle(x - 60 * sc, y - 60 * sc + k * 26 * sc, 120 * sc, 10 * sc)
        setc(ctx, '#c8c8c4')
        ctx.fill()
    blink = on > 0.5 and (t * 3) % 1 < 0.5
    ellipse(ctx, x, y + 80 * sc, 16 * sc, 16 * sc)
    setc(ctx, '#ff2a2a' if blink else '#6a2020')
    ctx.fill()
    if blink:
        ctx.set_source(rad_grad(x, y + 80 * sc, 4, 90 * sc, [(0, (1, 0.2, 0.2, 0.6)), (1, (1, 0.2, 0.2, 0))]))
        ctx.arc(x, y + 80 * sc, 90 * sc, 0, 2 * math.pi)
        ctx.fill()
    scisets._text(ctx, 'CO', x, y - 82 * sc, 40 * sc, '#c0302a', font='Inter', weight=1)


def torch(ctx, x, y, sc, t=0.0):
    """A torch lying on the floor, its beam pointing up into the room."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.5)
    poly(ctx, [(30, -16), (1000, -260), (1000, 260), (30, 16)])
    ctx.set_source(lin_grad(30, 0, 1000, 0, [(0, (1, 0.95, 0.7, 0.35)), (1, (1, 0.95, 0.7, 0))]))
    ctx.fill()
    ctx.rectangle(-70, -16, 100, 32)
    fill_stroke(ctx, '#2a5aa0', 3, LINE)
    ctx.rectangle(30, -22, 20, 44)
    fill_stroke(ctx, '#c0c0c0', 3, LINE)
    ctx.restore()


PROPS.update(angithi=angithi, coalarm=co_alarm, torch=torch)

# ------------------------------------------------------------------ Kaalu's Lab boards
YEL, BLU, PNK, GRN = (0.98, 0.86, 0.45), (0.6, 0.85, 0.95), (1, 0.6, 0.6), (0.6, 0.95, 0.6)


def _chalk_brain(ctx, cx, cy, r, a, eyes_open=False):
    pts = []
    for i in range(61):
        u = i / 60 * 2 * math.pi
        rr = r * (1 + 0.06 * math.sin(u * 9))
        pts.append((cx + rr * 1.2 * math.cos(u), cy + rr * 0.85 * math.sin(u)))
    chalk_line(ctx, pts, a, 6, PNK)
    chalk_line(ctx, [(cx, cy - r * 0.8), (cx - r * 0.1, cy), (cx + r * 0.05, cy + r * 0.7)], a, 4, PNK)
    for side in (-1, 1):
        ex, ey = cx + side * r * 0.45, cy - r * 0.05
        if eyes_open:
            ellipse(ctx, ex, ey, r * 0.16, r * 0.2)
            setc(ctx, CHALK + (0.9 * a,))
            ctx.set_line_width(5)
            ctx.stroke()
            ellipse(ctx, ex, ey, r * 0.06, r * 0.06)
            ctx.fill()
        else:
            chalk_line(ctx, [(ex - r * 0.15, ey), (ex, ey + r * 0.08), (ex + r * 0.15, ey)], a, 5)


def _cloud(ctx, cx, cy, r, a, col=BLU):
    pts = []
    for i in range(81):
        u = i / 80 * 2 * math.pi
        rr = r * (1 + 0.16 * abs(math.sin(u * 4)))
        pts.append((cx + rr * 1.4 * math.cos(u), cy + rr * 0.7 * math.sin(u)))
    chalk_line(ctx, pts, a, 5, col)


def _lying(ctx, x, y, L, a, col=CHALK):
    """Stick figure lying down; (x, y) = head centre."""
    ellipse(ctx, x, y, L * 0.12, L * 0.12)
    setc(ctx, col + (0.9 * a,))
    ctx.set_line_width(5)
    ctx.stroke()
    chalk_line(ctx, [(x + L * 0.12, y), (x + L * 0.6, y)], a, 6, col)
    chalk_line(ctx, [(x + L * 0.6, y), (x + L, y - L * 0.03)], a, 6, col)
    chalk_line(ctx, [(x + L * 0.6, y), (x + L, y + L * 0.05)], a, 6, col)
    chalk_line(ctx, [(x + L * 0.25, y), (x + L * 0.5, y + L * 0.08)], a, 5, col)


def _pause(ctx, x, y, s, a, col=PNK):
    ellipse(ctx, x, y, 50 * s, 50 * s)
    setc(ctx, col + (0.9 * a,))
    ctx.set_line_width(6)
    ctx.stroke()
    for dx in (-15, 15):
        ctx.rectangle(x + dx * s - 7 * s, y - 24 * s, 14 * s, 48 * s)
        ctx.fill()


def board_switch(ctx, t, k):
    ctext(ctx, 'WHEN YOU DREAM...', 540, 420, 60, smooth(k * 5))
    a = smooth(k * 5 - 0.5)
    _chalk_brain(ctx, 330, 720, 120, a)
    ctext(ctx, 'brain: dreaming', 330, 900, 42, a, col=PNK)
    _cloud(ctx, 760, 620, 110, smooth(k * 5 - 1.0))
    ctext(ctx, 'running!', 760, 615, 40, smooth(k * 5 - 1.2), col=BLU)
    ctext(ctx, 'falling!', 790, 665, 34, smooth(k * 5 - 1.4), col=BLU)
    b = smooth(k * 5 - 2.0)
    _lying(ctx, 220, 1200, 520, b)
    _pause(ctx, 900, 1190, 1.0, b)
    ctext(ctx, 'muscles: switched OFF', 540, 1330, 46, b, col=YEL)
    c = smooth(k * 5 - 3.2)
    ctext(ctx, "so you don't act out the dream", 540, 1450, 42, c, col=GRN)


def board_paralysis(ctx, t, k):
    ctext(ctx, 'WOKE UP TOO EARLY', 540, 410, 58, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    _chalk_brain(ctx, 260, 640, 95, a, eyes_open=True)
    ctext(ctx, 'AWAKE', 260, 790, 46, a, col=GRN)
    ctext(ctx, '+', 430, 650, 70, a)
    b = smooth(k * 6 - 1.2)
    _pause(ctx, 560, 640, 1.2, b)
    ctext(ctx, "can't move", 560, 790, 44, b, col=PNK)
    ctext(ctx, '+', 690, 650, 70, b)
    c = smooth(k * 6 - 2.0)
    _cloud(ctx, 850, 640, 80, c)
    ctext(ctx, 'still dreaming', 850, 790, 40, c, col=BLU)
    d = smooth(k * 6 - 2.8)
    ctext(ctx, '= SLEEP PARALYSIS', 540, 960, 72, d, col=YEL)
    e = smooth(k * 6 - 3.6)
    for i in range(12):   # 1 in 12 people
        x = 150 + i * 71
        col = YEL if i == 7 else CHALK
        ellipse(ctx, x, 1130, 16, 16)
        setc(ctx, col + (0.9 * e,))
        ctx.set_line_width(4)
        ctx.stroke()
        chalk_line(ctx, [(x, 1146), (x, 1210)], e, 4, col)
        chalk_line(ctx, [(x - 20, 1170), (x + 20, 1170)], e, 4, col)
        chalk_line(ctx, [(x, 1210), (x - 16, 1250)], e, 4, col)
        chalk_line(ctx, [(x, 1210), (x + 16, 1250)], e, 4, col)
    ctext(ctx, 'about 1 in 12 people, at least once', 540, 1330, 46, e, col=YEL)
    ctext(ctx, 'scary, but harmless', 540, 1440, 48, smooth(k * 6 - 4.4), col=GRN)


def board_figure(ctx, t, k):
    ctext(ctx, 'THE "FIGURE" ON THE WALL', 540, 410, 56, smooth(k * 6))
    a = smooth(k * 6 - 0.5)
    # coat on a hook + topi
    cx, cy = 250, 640
    ellipse(ctx, cx, cy - 40, 45, 26)
    setc(ctx, CHALK + (0.9 * a,))
    ctx.set_line_width(5)
    ctx.stroke()
    chalk_line(ctx, [(cx - 60, cy), (cx + 60, cy), (cx + 80, cy + 330), (cx - 80, cy + 330), (cx - 60, cy)], a, 5)
    ctext(ctx, 'coat + topi', cx, cy + 400, 40, a, col=YEL)
    b = smooth(k * 6 - 1.3)
    ctext(ctx, '+', 410, 820, 70, b)
    bx, by = 560, 640   # branch
    chalk_line(ctx, [(bx - 60, by + 330), (bx, by + 160), (bx + 20, by)], b, 6, GRN)
    chalk_line(ctx, [(bx, by + 160), (bx - 70, by + 80)], b, 5, GRN)
    chalk_line(ctx, [(bx + 5, by + 120), (bx + 80, by + 60)], b, 5, GRN)
    ctext(ctx, 'branch', bx, by + 400, 40, b, col=GRN)
    c = smooth(k * 6 - 2.1)
    ctext(ctx, '=', 680, 820, 70, c)
    sx, sy = 860, 640   # the 'figure'
    ellipse(ctx, sx, sy - 30, 46, 52)
    setc(ctx, PNK + (0.9 * c,))
    ctx.fill()
    poly(ctx, [(sx - 70, sy + 20), (sx + 70, sy + 20), (sx + 90, sy + 330), (sx - 90, sy + 330)])
    ctx.fill()
    for side in (-1, 1):
        chalk_line(ctx, [(sx + side * 70, sy + 50), (sx + side * 140, sy + 180), (sx + side * 170, sy + 200)], c, 14, PNK)
    ctext(ctx, 'a "ghost"!', sx, sy + 400, 44, c, col=PNK)
    d = smooth(k * 6 - 3.2)
    # pareidolia: a face in a plug socket and in a bucket
    for (fx, fy) in ((330, 1300), (750, 1300)):
        ellipse(ctx, fx, fy, 110, 110)
        setc(ctx, CHALK + (0.9 * d,))
        ctx.set_line_width(5)
        ctx.stroke()
    for dx in (-35, 35):
        ellipse(ctx, 330 + dx, 1270, 12, 26)
        ctx.fill()
    ellipse(ctx, 330, 1350, 22, 14)
    ctx.fill()
    for dx in (-38, 38):
        ellipse(ctx, 750 + dx, 1270, 16, 16)
        ctx.fill()
    chalk_line(ctx, [(700, 1340), (750, 1370), (800, 1340)], d, 5)
    ctext(ctx, 'Brains love finding faces and bodies in shapes', 540, 1480, 40, smooth(k * 6 - 4.0), col=YEL)


def board_creak(ctx, t, k):
    ctext(ctx, 'WHY OLD HOUSES CREAK', 540, 410, 58, smooth(k * 6))
    a = smooth(k * 6 - 0.5)
    ctext(ctx, 'DAY: warm', 300, 560, 50, a, col=YEL)
    ctx.rectangle(120, 620, 760, 70)
    setc(ctx, YEL + (0.8 * a,))
    ctx.set_line_width(6)
    ctx.stroke()
    ctext(ctx, 'wood swells', 540, 760, 42, a, col=YEL)
    b = smooth(k * 6 - 1.6)
    ctext(ctx, 'NIGHT: cool', 300, 900, 50, b, col=BLU)
    ctx.rectangle(160, 960, 680, 70)
    setc(ctx, BLU + (0.8 * b,))
    ctx.set_line_width(6)
    ctx.stroke()
    ctext(ctx, 'wood shrinks, joints slip', 540, 1100, 42, b, col=BLU)
    c = smooth(k * 6 - 2.6)
    wob = 1 + 0.08 * math.sin(t * 12)
    ctext(ctx, 'CREAK!', 540, 1260, int(96 * wob), c, col=PNK)
    for side in (-1, 1):
        for j in range(3):
            chalk_line(ctx, [(540 + side * (220 + j * 40), 1200 + j * 20), (540 + side * (260 + j * 40), 1180 + j * 20)], c, 4, PNK)
    ctext(ctx, 'Wood shrinking. Not ghosts walking.', 540, 1440, 46, smooth(k * 6 - 3.8), col=GRN)


def board_ghosts(ctx, t, k):
    ctext(ctx, 'SAME FEELING, DIFFERENT GHOST', 540, 410, 52, smooth(k * 6))
    rows = (('India', 'a bhoot on the chest'), ('Japan', 'kanashibari'), ('Newfoundland', 'the Old Hag'),
            ('Turkey', 'karabasan'), ('Brazil', 'Pisadeira'), ('Old Norse', 'the mara (night-MARE)'))
    for i, (place, name) in enumerate(rows):
        a = smooth(k * 7 - 0.4 - i * 0.55)
        y = 560 + i * 125
        ctext(ctx, place, 330, y, 46, a, col=BLU, anchor='r') if False else ctext(ctx, place, 290, y, 46, a, col=BLU)
        chalk_line(ctx, [(450, y - 14), (520, y - 14)], a, 4)
        ctext(ctx, name, 760, y, 46, a, col=YEL)
    b = smooth(k * 7 - 4.2)
    ctext(ctx, 'Same experience, different story', 540, 1340, 48, b, col=GRN)
    ctext(ctx, '-> look for a cause inside us', 540, 1440, 48, smooth(k * 7 - 4.9), col=PNK)


scisets.BOARDS.update(switch=board_switch, paralysis=board_paralysis, figure=board_figure, creak=board_creak,
                      ghosts=board_ghosts)


# ------------------------------------------------------------------ fx helpers
def both(*fs):
    def f(ctx, tl, tg, d):
        for g in fs:
            g(ctx, tl, tg, d)
    return f


def weight_on(name, x, y, scale, amount):
    """The 'weight on the chest': a dark, smoky shape sitting on the sleeper (his dreaming brain's painting)."""
    def f(ctx, tl, tg, d):
        a = V(amount, tl, d)
        if a < 0.01:
            return
        P = PEOPLE[name]
        s = scale * CAST[name]['size']
        m = body_metrics(P, x, y, s, tg)
        cy = m['sh_y'] + 110 * s
        for j in range(7):
            ox = 60 * s * math.sin(tg * 1.3 + j * 0.9)
            oy = 30 * s * math.cos(tg * 1.1 + j)
            ctx.set_source(rad_grad(x + ox, cy + oy - j * 14 * s, 5, 170 * s, [(0, (0.03, 0.02, 0.08, 0.55 * a)), (1, (0.03, 0.02, 0.08, 0))]))
            ctx.paint()
        for side in (-1, 1):   # two faint glints
            ellipse(ctx, x + side * 30 * s, cy - 60 * s, 9 * s, 5 * s)
            setc(ctx, (1, 0.3, 0.25, 0.7 * a * (0.6 + 0.4 * math.sin(tg * 2))))
            ctx.fill()
    return f


def blanket(name, x, y, scale):
    """A checked blanket wrapped round someone's shoulders (fx runs after actors)."""
    def f(ctx, tl, tg, d):
        P = PEOPLE[name]
        s = scale * CAST[name]['size']
        m = body_metrics(P, x, y, s, tg + (sum(map(ord, name)) % 10) * 0.7)
        hr, sh = m['hr'], m['sh_y']
        sw = P['shoulder'] * s
        shiver = 3 * s * math.sin(tg * 40)
        ctx.save()
        ctx.translate(shiver, 0)
        ctx.move_to(x - sw * 0.5, sh - hr * 0.35)
        ctx.curve_to(x - sw * 1.4, sh, x - sw * 1.5, sh + 260 * s, x - sw * 1.3, sh + 420 * s)
        ctx.line_to(x + sw * 1.3, sh + 420 * s)
        ctx.curve_to(x + sw * 1.5, sh + 260 * s, x + sw * 1.4, sh, x + sw * 0.5, sh - hr * 0.35)
        ctx.curve_to(x + sw * 0.2, sh + 40 * s, x - sw * 0.2, sh + 40 * s, x - sw * 0.5, sh - hr * 0.35)
        ctx.close_path()
        ctx.save()
        ctx.clip_preserve()
        setc(ctx, '#8a2a2a')
        ctx.fill()
        for j in range(-8, 9):
            ctx.rectangle(x + j * 40 * s, sh - 200 * s, 12 * s, 900 * s)
            ctx.rectangle(x - 600 * s, sh + j * 40 * s, 1200 * s, 12 * s)
        setc(ctx, (0.95, 0.8, 0.4, 0.5))
        ctx.fill()
        ctx.restore()
        ctx.new_path()
        ctx.restore()
    return f


def lab_book(t0):
    """Tara's LAB BOOK page, night one tally."""
    rows = (('Ghosts seen', '0', (0.85, 0.2, 0.2)), ('Bats', '3', (0.2, 0.2, 0.25)), ('Creaks', '41', (0.2, 0.2, 0.25)),
            ('Chacha snores', '112', (0.2, 0.35, 0.7)))

    def f(ctx, tl, tg, d):
        a = smooth((tl - t0) / 0.6)
        if a < 0.01:
            return
        ctx.save()
        ctx.identity_matrix()
        x, y, w, h = 150, 660 + (1 - a) * 200, 780, 820
        ctx.rectangle(x, y, w, h)
        setc(ctx, (0.99, 0.97, 0.9, a))
        ctx.fill_preserve()
        setc(ctx, (0.2, 0.15, 0.1, a))
        ctx.set_line_width(6)
        ctx.stroke()
        for j in range(12):
            ctx.move_to(x + 20, y + 170 + j * 52)
            ctx.line_to(x + w - 20, y + 170 + j * 52)
        setc(ctx, (0.6, 0.75, 0.9, 0.6 * a))
        ctx.set_line_width(2)
        ctx.stroke()
        ctx.move_to(x + 110, y)
        ctx.line_to(x + 110, y + h)
        setc(ctx, (0.9, 0.4, 0.4, 0.6 * a))
        ctx.stroke()
        scisets._text(ctx, 'LAB BOOK · Haveli, night 1', x + w / 2 + 40, y + 100, 52, (0.15, 0.25, 0.5), font='Kalam', alpha=a)
        for i, (lab, n, col) in enumerate(rows):
            b = a * smooth((tl - t0 - 0.6 - i * 0.9) / 0.4)
            yy = y + 260 + i * 140
            scisets._text(ctx, lab + ':', x + 140, yy, 58, (0.15, 0.15, 0.2), font='Kalam', anchor='l', alpha=b)
            scisets._text(ctx, n, x + w - 120, yy, 76, col, font='Kalam', alpha=b)
        ctx.restore()
    return f


# ------------------------------------------------------------------ the episode
EP = Episode(
    id='wos29', title='The Haunted Haveli', subtitle='The Ways of Superstitions · Episode 29',
    nugget='Strange experiences are real. Strange explanations need proof.',
    nugget_sub="Kaalu's Rule #29. Never sleep with a coal angithi in a closed room.",
    source='', tod='night', rain=False, seed=29,
    quotes=[("About 1 in 12 people have sleep paralysis at least once; it is harmless, though frightening.",
             'Sharpless & Barber, Sleep Medicine Reviews (2011)'),
            ("Carbon monoxide has no colour or smell. It causes headaches, confusion and can kill.",
             'WHO; CDC carbon monoxide poisoning guidance')])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu', "[scared]Bhoot... bhoot... [small]I can't move..."),
    ('p2', 'pappu', "[upset]Arre baap re! It sat on my chest! I couldn't move, couldn't even shout! [sure]Pure bhoot!"),
    ('d1', 'dadi', "[kind]Arre, drink your chai first, Pappu."),
    ('t1', 'tara', "[kind]I believe it happened, Chacha. [curious]I want to know what it was. [question]How do we know?"),
    ('k1', 'kaalu', "When you dream, your brain switches off your muscles. [sure]So you don't act out the dream."),
    ('k2', 'kaalu', "Sometimes you wake up a few seconds before the switch turns back on. [surprised]You're awake... but you can't move."),
    ('k3', 'kaalu', "And your dreaming brain is still painting pictures. A figure. A weight on your chest. [sure]It's called sleep paralysis."),
    ('k4', 'kaalu', "Scary, but harmless. [sure]About one in twelve people have it at least once."),
    ('k5', 'kaalu', "The figure on the wall? [sarcastic]Chacha's own coat, and a tree branch. [sure]Our brains love finding faces and bodies in shapes."),
    ('k6', 'kaalu', "And old wooden houses creak as they cool down at night. [sarcastic]Wood shrinking. Not ghosts walking."),
    ('k7', 'kaalu', "[disappointed]But one spooky-house thing is truly dangerous."),
    ('k8', 'kaalu', "Old heaters and coal angithis in closed rooms can fill the air with carbon monoxide. You can't smell it. [sad]It causes headaches, confusion, even seeing things... and it can kill."),
    ('k9', 'kaalu', "[sure]Never sleep in a closed room with a burning angithi. Always let air in."),
    ('d2', 'dadi', "[kind]Every village has a word for that weight on the chest. [joy]People everywhere felt the same thing... so they all made up a visitor!"),
    ('k10', 'kaalu', "[sure]That's the clue. The same experience all over the world, with a different ghost in every story."),
    ('k11', 'kaalu', "When the experience is the same and only the story changes, [sure]look for a cause inside us."),
    ('t2', 'tara', "[excited]Lab book, night one! Ghosts: zero. Bats: three. Creaks: forty-one. [joy]And Chacha snored... one hundred and twelve times!"),
    ('p3', 'pappu', "[scared]Hey Bhagwan... something heavy... on my chest... again!"),
    ('k12', 'kaalu', "[sarcastic]That one's real."),
    ('k13', 'kaalu', "Kaalu's Rule number twenty-nine. Strange experiences are real. Strange explanations need proof."),
    ('k14', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0), tod='dusk')
NIGHT = (0.82, 0.86, 1.1)
COT_Y = 1560      # top edge of the charpai inside the haveli
PAPPU_SIT = (430, 1950)

# ---- title: the haveli at night, bats
EP.shot('title', dur=7.4, set='haveli', tod='night', tint=NIGHT, cam=move((540, 980, 0.95), (540, 1000, 1.06)), music='intro',
        sfx=[(0.5, 'crickets'), (4.0, 'creak')])

# ---- cold open: Pappu awake on the charpai, the figure on the wall, creak, eyes shut... can't move
EP.shot('open', lines=['p1'], pre=4.6, post=1.4, set='inside', light='night', tint=NIGHT, music='tension',
        shadow=ease(0, 1, 0.3, 2.0), card='3:17 am',
        cam=move((560, 1080, 1.0), (520, 1160, 1.12)),
        sfx=[(0.4, 'crickets'), (1.6, 'creak'), (3.4, 'thud')],
        props_front=[('charpai', 430, COT_Y, 1.0)],
        fx=weight_on('pappu', PAPPU_SIT[0], PAPPU_SIT[1], 1.0, ease(0, 1, 3.4, 4.4)),
        actors=[Actor('kaalu', 'sit', at=(950, 1660), scale=0.6, eye=0.9, smile=0.0, look=(-0.8, 0.0)),
                Actor('pappu', 'sit', at=PAPPU_SIT, scale=1.0, arms='relax', front=True,
                      expr=lambda tl, d: 'worried' if tl < 2.6 else 'shock', sweat=ease(0, 1, 1.6, 3.0),
                      eye=lambda tl, d: 0.05 if 2.6 < tl < 3.4 else 1.0, blink=False,
                      look=lambda tl, d: (0.6, -0.5) if tl < 1.6 else ((-0.7, -0.3) if tl < 2.6 else (0.0, 0.3)))])

# ---- the belief: morning at the store, Pappu shaking under a blanket
EP.shot('belief', lines=['p2', 'd1', 't1'], pre=0.5, post=0.6, set='store', tod='morning', music='playful', fade=True,
        cam=move((540, 1180, 1.0), (540, 1220, 1.06)),
        fx=blanket('pappu', 540, 1900, 1.0),
        actors=[Actor('pappu', 'stand', at=(540, 1900), scale=1.0, arms='grip', expr=lambda tl, d: 'shock' if tl < 5 else 'worried',
                      shake=0.3, look=(0.0, -0.1)),
                Actor('dadi', 'stand', at=(230, 1930), scale=0.97, arms='give', expr='kind', look=(0.6, -0.2), turn=0.25),
                Actor('tara', 'stand', at=(850, 1960), scale=0.95, arms=lambda tl, d: 'give' if tl < d - 3 else 'book', book=True,
                      expr=lambda tl, d: 'kind' if tl < d - 3 else 'curious', look=(-0.6, -0.3), turn=-0.25)])

# ---- Kaalu's Lab
EP.shot('lab_switch', lines=['k1'], pre=1.0, post=1.0, board='switch', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_paralysis', lines=['k2', 'k3', 'k4'], pre=0.4, post=1.2, board='paralysis', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_figure', lines=['k5'], pre=0.4, post=1.2, board='figure', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_creak', lines=['k6'], pre=0.4, post=1.0, board='creak', k=FILL, sfx=[(0.5, 'chalk'), (2.0, 'creak')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- the one real danger: a coal angithi in a closed room
EP.shot('danger', lines=['k7', 'k8'], pre=0.6, post=0.6, set='inside', light='warm', haze=ease(0.3, 1, 0, 6), shadow=0.0,
        tint=(0.95, 0.9, 0.9), music='sad', fade=True, cam=move((540, 1250, 1.05), (520, 1300, 1.15)),
        card='Carbon monoxide: no colour, no smell', sfx=[(2.0, 'beep'), (6.0, 'beep')],
        props_front=[('angithi', 560, 1780, 1.1), ('coalarm', 880, 1120, 1.0)],
        actors=[Actor('kaalu', 'sit', at=(240, 1800), scale=0.8, eye=0.8, smile=0.0, look=(0.6, 0.0))])
EP.shot('air', lines=['k9'], pre=0.4, post=1.6, set='inside', light='warm', window=ease(0, 1, 0.3, 1.8),
        haze=ease(1, 0, 0.6, 3.0), shadow=0.0, tint=(0.95, 0.95, 1.0), music='reveal',
        cam=fixed(520, 1300, 1.15), card='Never sleep with a coal angithi in a closed room',
        props_front=[('angithi', 560, 1780, 1.1), ('coalarm', 880, 1120, 1.0, {'on': lambda tl, d: 1.0 if tl < 2.5 else 0.0})],
        actors=[Actor('kaalu', 'sit', at=(240, 1800), scale=0.8, eye=1.0, smile=0.5, look=(-0.6, -0.6))])

# ---- why did people believe it? Night two: Dadi tells stories by torchlight
EP.shot('stories', lines=['d2'], pre=0.6, post=0.6, set='inside', light='warm', shadow=0.6, tint=NIGHT, music='calm', fade=True,
        cam=move((540, 1300, 1.0), (540, 1320, 1.08)), sfx=[(0.3, 'crickets')],
        props_front=[('torch', 560, 1880, 0.7)],
        actors=[Actor('pappu', 'stand', at=(190, 1920), scale=1.0, arms='grip', expr='worried', look=(0.6, -0.2), turn=0.2, sweat=0.5),
                Actor('dadi', 'stand', at=(470, 1940), scale=0.97, arms=lambda tl, d: 'shrug' if tl > d * 0.5 else 'give',
                      expr=lambda tl, d: 'smug' if tl > d * 0.5 else 'kind', look=(0.3, -0.2)),
                Actor('tara', 'stand', at=(780, 1980), scale=0.95, arms='book', book=True, expr='curious', look=(-0.6, -0.3), turn=-0.2),
                Actor('kaalu', 'sit', at=(960, 1840), scale=0.7, eye=0.8, smile=0.4, look=(-0.6, -0.2))])
EP.shot('lab_ghosts', lines=['k10', 'k11'], pre=0.4, post=1.2, board='ghosts', k=FILL, flash=0.25, sfx=[(0.05, 'ting'), (0.5, 'chalk')],
        card='Same feeling everywhere · Different ghost in every culture', music='playful',
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- punchline: dawn, Tara's LAB BOOK, Pappu wakes with Kaalu asleep on his chest
EP.shot('dawn', lines=['t2'], pre=0.8, post=0.8, set='inside', light='dawn', shadow=0.0, music='finale', fade=True,
        cam=fixed(540, 1280, 1.0), sfx=[(0.3, 'birds')], fx=lab_book(0.3),
        props_front=[('charpai', 430, COT_Y, 1.0)],
        actors=[Actor('pappu', 'sit', at=PAPPU_SIT, scale=1.0, arms='relax', front=True, expr='neutral', eye=0.05, blink=False,
                      tilt=0.12, talk=False)])
EP.shot('chest', lines=['p3', 'k12'], pre=0.6, post=1.0, set='inside', light='dawn', shadow=0.0, music='finale',
        cam=move((480, 1420, 1.1), (460, 1460, 1.2)), sfx=[(0.2, 'birds')], sub='bottom',
        props_front=[('charpai', 430, COT_Y, 1.0)],
        actors=[Actor('pappu', 'sit', at=PAPPU_SIT, scale=1.0, arms='relax', front=True,
                      expr=lambda tl, d: 'worried' if tl < d - 1.6 else 'happy',
                      eye=lambda tl, d: 0.4 if tl < d - 1.6 else 1.0, look=(0.2, 0.6), sweat=0.4),
                Actor('kaalu', 'curl', at=(PAPPU_SIT[0], 1500), scale=0.8,
                      eye=lambda tl, d: 0.0 if tl < d - 1.9 else 0.55, front=True)])

# ---- Kaalu's Rule
EP.shot('end', lines=['k13', 'k14'], pre=0.8, post=3.0, set='haveli', light='dawn', tod='dusk', tint=(1.0, 0.95, 0.92), music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(820, 1800), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
