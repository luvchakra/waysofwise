"""Whisker copy of The Ways of Science auto-framing (sci/autoframe.py), used by episodes with Episode(rules=True).

Auto-framing: keep every character inside the Instagram/web-player safe zones (the founder, 2026-12-19: "ensure [the
Instagram safe zones] rule is followed for every new video"). Rules: production/safe-zones.json key_content, the same
ones production/tools/scene_check.py checks: each character inside x0..x1, its top below y0, its face (top face_frac
of its height) above face_y1.

After timing, each shot whose set draws characters gets a constant correction on top of its own camera move: a small
pan and, if needed, a zoom-out (never below MIN_ZOOM of the shot's zoom). Characters that are mostly outside the
picture (walking in or out, or an over-the-shoulder edge) are left alone, as the check does. Off with WHISKER_AUTOFRAME=0.
"""
import json, math, os
import numpy as np
import cairo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_SZ = json.load(open(os.path.join(ROOT, '..', '..', 'safe-zones.json')))
R = dict(x0=0.06, x1=0.87, y0=0.14, face_y1=0.78, face_frac=0.35)
R.update({k: v for k, v in _SZ.get('key_content', {}).items() if not k.startswith('_')})
MARGIN = 14            # px inside the lines, so rounding never trips the check
MARGIN_X = 26
MIN_ZOOM = 0.72        # never zoom out further than this share of the shot's own zoom
BOARD_MIN_ZOOM = 0.6   # the same while a big on-screen list is up
NO_ACTOR_SETS = ('screen', 'diary')
DS = 8
FLOOR = 2200           # the alley's ground is painted down to here
OX, OY, WW, WH = -1500, -1500, 4080, 4920   # world area drawn for a character's box


class Framed:
    def __init__(self, base, ox, oy, k):
        self.base, self.ox, self.oy, self.k = base, ox, oy, k

    def __getattr__(self, name):   # shake and anything else the renderer reads come from the shot's own camera
        return getattr(self.base, name)

    def at(self, tl, d):
        cx, cy, z = self.base.at(tl, d)
        return self._keep_in((cx + self.ox, cy + self.oy, z * self.k))

    alley = False          # the drawn alley ends at the picture's own edges: never show past them

    def _keep_in(self, cam):
        if not self.alley:
            return cam
        cx, cy, z = cam
        z = max(z, 1.0)
        hw, hh = W / 2 / z, H / 2 / z
        cx = min(max(cx, hw), W - hw)
        return cx, min(cy, FLOOR - hh), z


class Framed2(Framed):
    """For a camera that travels (say from the kids up to Chipku): one framing for the first half, one for the second,
    eased across the middle of the shot."""
    def __init__(self, base, f0, f1, d):
        self.base, self.f0, self.f1, self.d = base, f0, f1, d

    def at(self, tl, d):
        cx, cy, z = self.base.at(tl, d)
        u = min(1.0, max(0.0, (tl / max(d, 1e-3) - 0.4) / 0.2))
        u = u * u * (3 - 2 * u)
        ox, oy, k = (a + (b - a) * u for a, b in zip(self.f0, self.f1))
        return self._keep_in((cx + ox, cy + oy, z * k))


def _moving(a, tl, d):
    if not getattr(a, 'to', None):
        return False
    mv = tuple((m() if callable(m) else m) for m in a.move) if a.move else (0, d)
    return mv[0] - 0.1 <= tl <= mv[1] + 0.1


def world_box(a, ep, s, tl):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, WW // DS, WH // DS)
    ctx = cairo.Context(surf)
    ctx.scale(1 / DS, 1 / DS)
    ctx.translate(-OX, -OY)
    a.draw(ctx, tl, s.start + tl, s.dur, ep)
    surf.flush()
    al = np.ndarray((WH // DS, WW // DS, 4), np.uint8, surf.get_data())[..., 3]
    ys, xs = np.where(al > 40)      # low enough to see the thin whisker hairs, as the check does
    if not len(xs):
        return None
    return xs.min() * DS + OX, ys.min() * DS + OY, (xs.max() + 1) * DS + OX, (ys.max() + 1) * DS + OY


def _screen(b, cam):
    cx, cy, z = cam
    return [(b[0] - cx) * z + W / 2, (b[1] - cy) * z + H / 2, (b[2] - cx) * z + W / 2, (b[3] - cy) * z + H / 2]


def _on(sb):
    # the check measures what is visible, so any character showing at all must fit (cut only by the bottom)
    w, h = sb[2] - sb[0], sb[3] - sb[1]
    on = max(0, min(sb[2], W) - max(sb[0], 0)) * max(0, min(sb[3], H) - max(sb[1], 0))
    return on >= 0.05 * w * h


def fit_shot(ep, s):
    if not s.actors or s.dur < 0.3 or s.set in NO_ACTOR_SETS:
        return None
    t, times = 0.2, []
    while t < s.dur - 0.1:
        times.append(t); t += 0.5
    samples = []   # (time, cam, [world boxes of characters standing still])
    for tl in times:
        cam = s.cam.at(tl, s.dur)
        boxes = [b for a in s.actors if not _moving(a, tl, s.dur) for b in [world_box(a, ep, s, tl)] if b]
        samples.append((tl, cam, boxes))
    (ax, ay, az), (bx, by, bz) = s.cam.at(0.0, s.dur), s.cam.at(s.dur, s.dur)
    travels = math.hypot(bx - ax, by - ay) > 80 or max(az, bz) / min(az, bz) > 1.12
    if travels and len(samples) >= 4 and type(s.cam).__name__ == 'Cam':   # a smooth move, not a cut (FnCam)
        d = s.dur
        f0 = _solve(ep, s, [x[1:] for x in samples if x[0] <= 0.6 * d])
        f1 = _solve(ep, s, [x[1:] for x in samples if x[0] >= 0.4 * d])
        f0, f1 = f0 or (0.0, 0.0, 1.0), f1 or (0.0, 0.0, 1.0)
        if f0 == f1 == (0.0, 0.0, 1.0):
            return None
        return ('two', f0, f1)
    return _solve(ep, s, [x[1:] for x in samples])


def _solve(ep, s, samples):
    """While a big on-screen list is up, characters stand below it if the shot allows that; otherwise the usual safe zone."""
    from . import rules as E
    if E.boards_of(ep, s):
        f, ok = _solve1(samples, E.BOARD_Y1 * H + MARGIN, BOARD_MIN_ZOOM)
        if ok:
            return f
    return _solve1(samples, R['y0'] * H + MARGIN, MIN_ZOOM)[0]


def _solve1(samples, Y0, min_zoom):
    X0, X1 = R['x0'] * W + MARGIN_X, R['x1'] * W - MARGIN_X   # arms and heads swing between samples
    FY = R['face_y1'] * H - MARGIN
    ff = R['face_frac']
    ox = oy = 0.0
    k = 1.0
    for _ in range(14):   # characters that come into the picture when we zoom out are checked again
        cur = [((cx + ox, cy + oy, z * k), [b for b in bs if _on(_screen(b, (cx + ox, cy + oy, z * k)))])
               for (cx, cy, z), bs in samples]
        lo_x, hi_x, lo_y, hi_y, kk = -1e9, 1e9, -1e9, 1e9, k
        for (cx, cy, z), bs in cur:
            if not bs:
                continue
            mnx, mxx = min(b[0] for b in bs), max(b[2] for b in bs)
            bot = cy + (H / 2) / z
            mny, fce = min(b[1] for b in bs), max(b[1] + ff * (min(b[3], bot) - b[1]) for b in bs)
            kk = min(kk, (X1 - X0) / max(1, (mxx - mnx) * z / k), (FY - Y0) / max(1, (fce - mny) * z / k))
        kk = max(kk, min_zoom)
        for (cx, cy, z), bs in cur:
            if not bs:
                continue
            zz = z / k * kk
            bx, by = cx - ox, cy - oy
            mnx, mxx = min(b[0] for b in bs), max(b[2] for b in bs)
            bot = cy + (H / 2) / z
            mny, fce = min(b[1] for b in bs), max(b[1] + ff * (min(b[3], bot) - b[1]) for b in bs)
            hi_x = min(hi_x, mnx - bx - (X0 - W / 2) / zz)
            lo_x = max(lo_x, mxx - bx - (X1 - W / 2) / zz)
            hi_y = min(hi_y, mny - by - (Y0 - H / 2) / zz)
            lo_y = max(lo_y, fce - by - (FY - H / 2) / zz)
        nox = 0.0 if lo_x <= 0 <= hi_x else (lo_x if lo_x > 0 else hi_x) if lo_x <= hi_x else (lo_x + hi_x) / 2
        noy = 0.0 if lo_y <= 0 <= hi_y else (lo_y if lo_y > 0 else hi_y) if lo_y <= hi_y else (lo_y + hi_y) / 2
        ok = lo_x <= hi_x + 1 and lo_y <= hi_y + 1
        if not ok and kk > min_zoom + 1e-3:   # a camera that travels needs a little more room: step back and try again
            kk = max(min_zoom, kk * 0.94)
        if abs(nox - ox) < 1 and abs(noy - oy) < 1 and abs(kk - k) < 1e-3:
            break
        ox, oy, k = nox, noy, kk
    if abs(ox) < 1 and abs(oy) < 1 and abs(k - 1) < 1e-3:
        return None, ok
    return (ox, oy, k), ok


def autoframe(ep):
    if os.environ.get('WHISKER_AUTOFRAME') == '0':
        return
    for s in ep.shots:
        if isinstance(s.cam, Framed) or getattr(s.cam, 'by_hand', False):
            continue
        f = fit_shot(ep, s)
        base = s.cam
        if f and f[0] == 'two':
            s.cam = Framed2(s.cam, f[1], f[2], s.dur)
            print(f'  autoframe {s.name}: pan {f[1][0]:+.0f},{f[1][1]:+.0f} x{f[1][2]:.2f} -> {f[2][0]:+.0f},{f[2][1]:+.0f} x{f[2][2]:.2f}')
        elif f:
            s.cam = Framed(s.cam, *f)
            print(f'  autoframe {s.name}: pan {f[0]:+.0f},{f[1]:+.0f} zoom x{f[2]:.2f}')
        elif s.set == 'alley':
            s.cam = Framed(s.cam, 0.0, 0.0, 1.0)      # nothing to correct, but still kept inside the drawn alley
        if s.cam is not base:
            s.cam.alley = s.set == 'alley'


W, H = 1080, 1920
