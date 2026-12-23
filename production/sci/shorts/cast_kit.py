"""Pieces the four-legged and two-legged characters share: legs that walk, eyes, brows and mouths, in clay."""
import math
import cairo
from clay import blob, fill, stroke, mix, lerp, rrect

CLAY = '#e9dcc6'                      # plain clay, before a part is built
INK = '#20162e'


def placer(g, sway=0.03):
    """A drawing at the character's place, size and lean. (x, y) is the point on the ground below the middle."""
    def place(f):
        def d(c):
            c.translate(g['x'], g['y'] + g.get('hop', 0))
            c.rotate(g.get('ang', 0) + sway * g['gait'] * math.sin(2 * math.pi * g['dist'] / g['stride']))
            s = g['s']
            c.scale(s * (1 + 0.1 * g['squash']) * g.get('face', 1), s * (1 - 0.1 * g['squash']))
            f(c)
        return d
    return place


def step(g, k, order=(0, 0.5, 0.5, 0)):
    """Where foot k is in the walk: (forward, up) in local units, and how much of its weight it carries (0..1)."""
    if not g['gait']:
        return 0.0, 0.0, 1.0
    p = (g['dist'] / g['stride'] + order[k]) % 1
    half = g['stride'] * 0.3 / g['s'] * g['gait']
    if p < 0.6:
        return lerp(half, -half, p / 0.6), 0.0, 1.0
    u = (p - 0.6) / 0.4
    return lerp(-half, half, u * u * (3 - 2 * u)), math.sin(math.pi * u) * g['gait'], 0.0


def eye(c, x, y, r, look=(0, 0), pupil=0.62, blink=0.0, lid=CLAY, iris='#6b4128', lash=0.0, lash_col=INK):
    """One round eye with a lid that closes from the top; lash 0..1 grows long eyelashes (they come down with the lid)."""
    c.save()
    blob(c, x, y, r, r)
    c.clip()
    c.set_source_rgb(1, 1, 1)
    c.paint()
    px, py = x + look[0] * r * 0.34, y + look[1] * r * 0.34
    blob(c, px, py, r * 0.72, r * 0.76)
    fill(c, iris)
    blob(c, px, py, r * pupil, r * pupil * 1.06)
    fill(c, '#120b1c')
    blob(c, px + r * 0.24, py - r * 0.28, r * 0.2, r * 0.2)
    fill(c, '#ffffff')
    blob(c, px - r * 0.2, py + r * 0.3, r * 0.1, r * 0.1)
    fill(c, '#ffffff', 0.8)
    if blink > 0.02:
        c.rectangle(x - r * 1.1, y - r * 1.1, r * 2.2, r * 2.2 * blink)
        fill(c, lid)
    c.restore()
    if blink > 0.9:
        stroke(c, [(x - r * 0.9, y + r * 0.45), (x, y + r * 0.95), (x + r * 0.9, y + r * 0.45)], max(3.5, r * 0.16), INK, 0.85, curve=True)
    if lash > 0.02:
        for i in range(5):
            u = (i - 2) / 2
            yy = y - r * math.sqrt(max(0.05, 1 - (u * 0.8) ** 2)) * (1 - 1.75 * blink)
            xx = x + u * r * 0.8
            n = r * 0.75 * lash
            stroke(c, [(xx, yy), (xx + u * n * 0.6 + n * 0.12, yy - n * 0.5 * (1 - 1.5 * blink)), (xx + u * n * 0.8 + n * 0.45, yy - n * 0.85 * (1 - 1.9 * blink))],
                   max(3, r * 0.16), lash_col, curve=True)


def brow(c, x, y, w, tilt, col, a):
    if a > 0.05:
        stroke(c, [(x - w, y + tilt * w * 0.5), (x + w, y - tilt * w * 0.5)], 8, col, a)


def boot(c, x, y, s, col='#ffd23f', a=1.0, sand=0.0):
    """A rain boot with its sole at y; sand 0..1 fills it to a heap."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if sand > 0.02:
        blob(c, 0, -104, 36, 34 * sand)
        fill(c, '#f1c27a')
    rrect(c, -32, -108, 64, 104, 14)
    fill(c, col, a)
    rrect(c, -34, -44, 92, 42, 20)
    fill(c, col, a)
    rrect(c, -38, -114, 76, 20, 10)
    fill(c, '#ff8a3c', a)
    rrect(c, -36, -12, 98, 14, 7)
    fill(c, '#ff8a3c', a)
    c.restore()


def tuft(c, x, y, r, col, col2, n=9, seed=0, flat=0.8):
    """A round bunch of leaves."""
    for i in range(n):
        a = i * 2 * math.pi / n + seed
        blob(c, x + math.cos(a) * r * 0.6, y + math.sin(a) * r * 0.6 * flat, r * 0.5, r * 0.42)
        fill(c, col)
    blob(c, x, y, r * 0.7, r * 0.6)
    fill(c, col2)


def vgrad(c, y0, y1, *stops):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for a, col in stops:
        g.add_color_stop_rgb(a, *mix(col, col, 0))
    c.set_source(g)
