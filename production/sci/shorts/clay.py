"""Soft clay look for The Ways of Science shorts ("Oops! Let's Build a ...").

Shapes are drawn flat with cairo, then each layer is lit from its own outline (the blurred alpha is used as a height map),
so every part looks like a puffy piece of clay. No image files and no 3D renderer: about 0.2 s a frame."""
import math
import cairo
import cv2
import numpy as np

cv2.setNumThreads(1)
W, H = 1080, 1920
Q = 4                       # lighting is worked out at quarter size
LIGHT = (0.55, -0.83)       # the wall lamp is up and to the right


def rgb(h, a=1.0):
    if isinstance(h, str):
        h = h.lstrip('#')
        h = tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return (*h[:3], a)


def mix(a, b, u):
    a, b = rgb(a), rgb(b)
    u = max(0.0, min(1.0, u))
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


def lerp(a, b, u):
    return a + (b - a) * u


def clamp(u):
    return 0.0 if u < 0 else 1.0 if u > 1 else u


def ease(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def pop(u):
    """0 -> 1 with a small bounce past 1."""
    u = clamp(u)
    return 1 + 2.4 * (u - 1) ** 3 + 1.4 * (u - 1) ** 2 if u > 0 else 0.0


def blob(c, x, y, rx, ry, ang=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(max(rx, 1e-3), max(ry, 1e-3))
    c.new_sub_path()
    c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore()


def fill(c, col, a=1.0):
    c.set_source_rgba(*rgb(col, a))
    c.fill()


def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    for cx, cy, a in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)):
        c.arc(cx, cy, r, math.radians(a), math.radians(a + 90))
    c.close_path()


def stroke(c, pts, w, col, a=1.0, curve=False):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(*pts[0])
    if curve and len(pts) == 4:
        c.curve_to(*pts[1], *pts[2], *pts[3])
    elif curve and len(pts) == 3:
        (x0, y0), (x1, y1), (x2, y2) = pts
        c.curve_to(x0 + (x1 - x0) * 2 / 3, y0 + (y1 - y0) * 2 / 3, x2 + (x1 - x2) * 2 / 3, y2 + (y1 - y2) * 2 / 3, x2, y2)
    else:
        for p in pts[1:]:
            c.line_to(*p)
    c.set_source_rgba(*rgb(col, a))
    c.set_line_width(w)
    c.stroke()


def bez(p, n=26):
    out = []
    for i in range(n + 1):
        u = i / n
        k = ((1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3)
        out.append((sum(k[j] * p[j][0] for j in range(4)), sum(k[j] * p[j][1] for j in range(4))))
    return out


def taper(c, pts, w0, w1, col):
    n = len(pts)
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        a, b = pts[min(i + 1, n - 1)], pts[max(i - 1, 0)]
        dx, dy = a[0] - b[0], a[1] - b[1]
        d = math.hypot(dx, dy) or 1
        w = lerp(w0, w1, i / (n - 1)) / 2
        left.append((x - dy / d * w, y + dx / d * w))
        right.append((x + dy / d * w, y - dx / d * w))
    c.move_to(*left[0])
    for p in left[1:] + right[::-1]:
        c.line_to(*p)
    c.close_path()
    fill(c, col)
    blob(c, *pts[0], w0 / 2, w0 / 2)
    fill(c, col)
    blob(c, *pts[-1], w1 / 2, w1 / 2)
    fill(c, col)


def over(dst, src, x0, y0, x1, y1):
    """src (premultiplied BGRA) over dst (BGR or BGRA), inside the box."""
    s, d = src[y0:y1, x0:x1], dst[y0:y1, x0:x1]
    n = d.shape[2]
    ia = cv2.merge([255 - s[:, :, 3]] * n)
    dst[y0:y1, x0:x1] = cv2.add(cv2.multiply(d, ia, scale=1 / 255), s if n == 4 else s[:, :, :3])


class Cam:
    def __init__(self, x=540, y=960, z=1.0, sx=540, sy=960):
        self.x, self.y, self.z, self.sx, self.sy = x, y, z, sx, sy

    def m(self):
        return cairo.Matrix(self.z, 0, 0, self.z, self.sx - self.x * self.z, self.sy - self.y * self.z)

    def pt(self, x, y):
        return (x - self.x) * self.z + self.sx, (y - self.y) * self.z + self.sy


class Clay:
    """One character: layers are lit one by one, then laid on the picture with a shadow on the wall."""

    def __init__(self, cam):
        self.cam = cam
        self.acc = np.zeros((H, W, 4), np.uint8)
        self.box = None

    def add(self, draw, puff=0.0, k=1.0):
        buf = np.zeros((H, W, 4), np.uint8)
        s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(s)
        c.set_matrix(self.cam.m())
        draw(c)
        s.flush()
        a = cv2.resize(buf[:, :, 3], (W // Q, H // Q), interpolation=cv2.INTER_AREA)
        ys, xs = np.where(a.max(1) > 0)[0], np.where(a.max(0) > 0)[0]
        if not len(ys):
            return
        x0, x1 = max(0, xs[0] * Q - 8), min(W, (xs[-1] + 1) * Q + 8)
        y0, y1 = max(0, ys[0] * Q - 8), min(H, (ys[-1] + 1) * Q + 8)
        if puff:
            sg = max(0.8, puff * self.cam.z / Q)
            p = int(sg * 3) + 2
            f = cv2.copyMakeBorder(a, p, p, p, p, cv2.BORDER_REPLICATE).astype(np.float32) / 255
            f = cv2.GaussianBlur(f, (0, 0), sg)
            gx = cv2.Sobel(f, cv2.CV_32F, 1, 0, scale=1 / 8)[p:-p, p:-p]
            gy = cv2.Sobel(f, cv2.CV_32F, 0, 1, scale=1 / 8)[p:-p, p:-p]
            lit = -(gx * LIGHT[0] + gy * LIGHT[1]) * sg * 2.5
            edge = 1 - f[p:-p, p:-p]
            mul = 1.04 + k * (0.62 * lit - 0.30 * edge)
            hi = np.clip(lit - 0.42, 0, 1) * 150 * k
            bx = (slice(y0, y1), slice(x0, x1))
            up = lambda m: cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)[bx]
            m3 = cv2.merge([up(mul)] * 3)
            col = cv2.multiply(buf[bx][:, :, :3], m3, dtype=cv2.CV_8U)
            al = buf[bx][:, :, 3]
            h8 = cv2.multiply(up(hi).astype(np.uint8), al, scale=1 / 255)
            col = cv2.min(cv2.add(col, cv2.merge([h8] * 3)), cv2.merge([al] * 3))
            buf[bx] = cv2.merge([col, al])
        over(self.acc, buf, x0, y0, x1, y1)
        b = self.box
        self.box = (x0, y0, x1, y1) if b is None else (min(b[0], x0), min(b[1], y0), max(b[2], x1), max(b[3], y1))

    def onto(self, img, shadow=0.42, off=(-14, 22), soft=13):
        if self.box is None:
            return
        if shadow:
            z = self.cam.z
            a = cv2.resize(self.acc[:, :, 3], (W // Q, H // Q), interpolation=cv2.INTER_AREA)
            a = cv2.warpAffine(a, np.float32([[1, 0, off[0] * z / Q], [0, 1, off[1] * z / Q]]), (W // Q, H // Q))
            a = cv2.GaussianBlur(a, (0, 0), soft * z / Q)
            m = 255 - cv2.resize((a * shadow).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR)
            img[:] = cv2.multiply(img, cv2.merge([m, m, m]), scale=1 / 255)
        over(img, self.acc, *self.box)


class Flat:
    """Plain cairo drawing straight onto the picture (labels, sparkles). cam=None: screen coordinates."""

    def __init__(self, img, cam=None):
        self.img, self.buf = img, np.zeros((H, W, 4), np.uint8)
        self.s = cairo.ImageSurface.create_for_data(self.buf, cairo.FORMAT_ARGB32, W, H)
        self.c = cairo.Context(self.s)
        if cam:
            self.c.set_matrix(cam.m())

    def __enter__(self):
        return self.c

    def __exit__(self, *a):
        self.s.flush()
        ys = np.where(self.buf[:, :, 3].max(1) > 0)[0]
        if len(ys):
            over(self.img, self.buf, 0, ys[0], W, ys[-1] + 1)
