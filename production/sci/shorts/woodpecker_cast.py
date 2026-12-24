"""The woodpecker, her chicks and the grub, in clay. She is seen from the side, facing right; (x, y) is where her feet hold the trunk."""
import math
from clay import blob, fill, stroke, bez, taper, mix, lerp, rrect
from cast_kit import CLAY, INK, placer, eye, brow

COAT, CREAM, RED, HORN, FOOT, PINK = '#34405f', '#fff4dc', '#ff4a4a', '#f2b632', '#ff9a3c', '#ff7fa3'
BASE = dict(x=680, y=1060, s=1.3, ang=0.0, hop=0.0, squash=0.0, gait=0.0, dist=0.0, stride=90.0, t=0.0, look=(0.6, 0), blink=0.0, worry=0.0, open=0.0, smile=0.6,
            nod=-0.2, back=0.0, beak=0.0, bend=0.0, toes=0.0, tail=0.0, crest=0.0, hammer=0.0, brain=0.0, xray=0.0, wrap=0.0, tongue=0.0, wig=0.0, wing=0.0, glow=0.0,
            c_head=0.0, c_body=0.0)
NECK, BY = (-120, -140), -50             # where the head turns, and how high the beak is above that


def beak_tip(g):
    """The tip of her beak in the world."""
    g = {**BASE, **g}
    a = g['ang']
    n = g['nod']
    x, y = 118 * math.cos(n) - BY * math.sin(n), 118 * math.sin(n) + BY * math.cos(n)
    x, y = NECK[0] - g['back'] + x, NECK[1] + y
    return g['x'] + g['s'] * (x * math.cos(a) - y * math.sin(a)), g['y'] + g['hop'] + g['s'] * (x * math.sin(a) + y * math.cos(a))


def woodpecker(cl, **kw):
    g = {**BASE, **kw}
    t, up = g['t'], placer(g, 0)
    head, body = mix(CLAY, COAT, g['c_head']), mix(CLAY, COAT, g['c_body'])
    foot = mix(CLAY, FOOT, g['toes'])
    bk = g['back']
    br = 1 + 0.015 * math.sin(t * 2.6)

    def tail(c):
        q = g['tail']                                      # a soft stub, then long stiff feathers that lean on the trunk
        for i, dx in enumerate((-22, 0, 20)):
            x, y = lerp(-98 + dx * 0.5, -14 + dx * 0.5, q), lerp(128, 216 - abs(dx) * 0.8, q)
            stroke(c, [(-86 - bk * 0.6 + dx * 0.5, 84), (x, y)], lerp(30, 27, q), mix(CLAY, COAT if i != 1 else '#4c5b84', q))
    cl.add(up(tail), 8)

    def leg(k):
        def d(c):
            y = 8 + 52 * k
            q = g['toes']
            stroke(c, [(-66 - bk * 0.7, y - 4), (-34 - bk * 0.3, y + 14), (-4, y)], 17, foot)
            if q < 0.05:
                blob(c, 0, y, 15, 13)
                fill(c, foot)
            else:                                          # two toes in front, two at the back
                for dx, dy in ((44, -34), (54, -12), (44, 34), (54, 12)):
                    stroke(c, [(-2, y), (dx * 0.6 * q, y + dy * 0.75 * q), (dx * q, y + dy * q)], 14, foot, curve=True)
                    blob(c, dx * q, y + dy * q, 6, 6)
                    fill(c, INK)
        return d
    cl.add(up(leg(1)), 6)

    def torso(c):
        c.translate(-bk * 0.7, 0)
        c.move_to(-128, -168)
        c.curve_to(-60, -170, -34 * br, -60, -38 * br, 20)
        c.curve_to(-42, 84, -66, 124, -98, 124)
        c.curve_to(-158, 110, -196 * br, 10, -186 * br, -70)
        c.curve_to(-180, -130, -160, -166, -128, -168)
        c.close_path()
        fill(c, body)
    cl.add(up(torso), 30)
    cl.add(up(lambda c: (blob(c, -76 - bk * 0.7, -10, 36, 92, -0.08), fill(c, mix('#f3e9d8', CREAM, g['c_body'])))), 14, 0.7)
    cl.add(up(leg(0)), 6)

    def wing(c):
        c.translate(-140 - bk * 0.7, -76)
        c.rotate(0.12 + 1.5 * g['wing'])
        c.move_to(-30, -30)
        c.curve_to(34, -50, 52, 40, 18, 158)
        c.curve_to(-26, 130, -58, 40, -30, -30)
        c.close_path()
        fill(c, mix(body, INK, 0.12))
    cl.add(up(wing), 14)
    if g['c_body'] > 0.05:                                 # white bars on the wing
        def bars(c):
            c.translate(-140 - bk * 0.7, -76)
            c.rotate(0.12 + 1.5 * g['wing'])
            for y, w in ((24, 24), (58, 22), (92, 15)):
                stroke(c, [(-w + 2, y + 4), (0, y + 11), (w + 4, y)], 11, CREAM, g['c_body'], curve=True)
        cl.add(up(bars), 3)

    # ---- the head
    def hd(f):
        return up(lambda c: (c.translate(NECK[0] - bk, NECK[1]), c.rotate(g['nod']), f(c)))
    cl.add(hd(lambda c: (blob(c, -4, 0, 56, 48), fill(c, head))), 18)
    if g['crest'] > 0.02:
        def crest(c):
            q = g['crest']
            c.move_to(34, -104)
            c.curve_to(0, -112 - 58 * q, -60, -112 - 50 * q, -72 - 62 * q, -66 - 26 * q)
            c.curve_to(-80, -60, -80, -40, -62, -26)
            c.close_path()
            fill(c, RED)
        cl.add(hd(crest), 16)
    if g['tongue'] > 0.02:
        L = 260 * g['tongue']

        def tongue(c):
            pts = [(70 + L * i / 24, BY + 6 + g['wig'] * 24 * (i / 24) * math.sin(i * 0.45 - t * 9)) for i in range(25)]
            taper(c, pts, 15, 9, PINK)
            blob(c, *pts[-1], 9, 8)
            fill(c, PINK)
        cl.add(hd(tongue), 5)

    def beak(c):
        q, o = g['beak'], g['open']
        if q < 0.5:                                        # soft as a noodle
            b = g['bend']
            pts = bez([(44, BY), (80, BY - 4 - 26 * b), (104, BY + 6 + 50 * b), (96 - 30 * b, BY + 16 + 74 * abs(b))])
            taper(c, pts, 36, 17, '#efcf97')
            blob(c, *pts[-1], 9, 9)
            fill(c, '#efcf97')
            return
        k = lerp(0.6, 1, (q - 0.5) * 2)
        c.save()
        c.translate(44, BY + 8)
        c.rotate(0.3 * o)
        c.move_to(0, -10)
        c.line_to(68 * k, -7)
        c.curve_to(50, 8, 20, 17, 0, 17)
        c.close_path()
        fill(c, mix(HORN, INK, 0.22))
        c.restore()
        c.move_to(42, BY - 25)
        c.curve_to(70, BY - 24, 100 * k, BY - 8, 118 * k, BY)
        c.curve_to(96 * k, BY + 6, 60, BY + 6, 42, BY + 6)
        c.close_path()
        fill(c, HORN)
    cl.add(hd(beak), 7)
    cl.add(hd(lambda c: (blob(c, 0, -52, 68, 62), fill(c, head))), 28)
    if g['c_head'] > 0.03:
        def cheek(c):
            c.move_to(54, -46)
            c.curve_to(30, -14, -30, -14, -60, -40)
            c.curve_to(-50, 0, 20, 14, 54, -28)
            c.close_path()
            fill(c, mix(head, CREAM, g['c_head']))
        cl.add(hd(cheek), 5)
    see = max(g['brain'], g['xray'])
    if see > 0.02:                                         # looking inside her head
        cl.add(hd(lambda c: (blob(c, 0, -52, 60, 54), fill(c, '#dff3ff', 0.9 * see))))
        if g['brain'] > 0.02:
            def brain(c):
                q = g['brain']
                for dx, dy, r in ((-9, 0, 13), (6, -6, 12), (8, 7, 11), (-4, 10, 11)):
                    blob(c, -26 + dx * q, -62 + dy * q, r * q, r * q)
                    fill(c, '#ff9fb8')
            cl.add(hd(brain), 6)
        if g['wrap'] > 0.02:                               # the tongue: under the jaw, round the back, over the top
            path = bez([(50, BY + 8), (10, 20), (-74, 14), (-62, -58)]) + bez([(-62, -58), (-58, -116), (10, -122), (40, -76)])[1:]
            n = max(2, int(len(path) * min(1, g['wrap'])))
            cl.add(hd(lambda c: stroke(c, path[:n], 13, PINK)), 5)

    def eyes(c):
        eye(c, 18, -66, 25, g['look'], 0.66, g['blink'], mix(head, CREAM, 0.75 * g['c_head']) if g['c_head'] > 0.3 else mix(head, INK, 0.1))
        brow(c, 18, -101, 15, -0.7, mix(head, INK, 0.6) if g['c_head'] < 0.5 else '#e9eef7', g['worry'])
    cl.add(hd(eyes), 5, 0.4)
    cl.add(hd(lambda c: (blob(c, 26, -26, 14, 9), fill(c, '#ff8f7a', 0.55 * (1 - see)))))

    if g['hammer'] > 0.02:
        def ham(c):
            q = min(1.05, g['hammer'])
            c.translate(70, BY)
            c.scale(q, q)
            rrect(c, -20, -13, 150, 26, 12)
            fill(c, '#c98b4e')
        cl.add(hd(ham), 7)

        def iron(c):
            q = min(1.05, g['hammer'])
            c.translate(70, BY)
            c.scale(q, q)
            rrect(c, 104, -84, 74, 168, 18)
            fill(c, '#8d99ad')
        cl.add(hd(iron), 14)


def chick(cl, x, y, s, t, ph=0.0, u=1.0, clip=None):
    """A little one that peeps out of the round door."""
    o = 0.5 + 0.5 * math.sin(t * 7 + ph)

    def pl(f):
        def d(c):
            if clip:
                blob(c, *clip)
                c.clip()
            c.translate(x, y + (1 - u) * 130 * s + 4 * math.sin(t * 5 + ph))
            c.scale(s, s)
            f(c)
        return d
    cl.add(pl(lambda c: (blob(c, 0, 60, 56, 70), fill(c, '#5d6b92'))), 14)
    cl.add(pl(lambda c: (blob(c, 0, -34, 26, 34), fill(c, RED))), 8)
    cl.add(pl(lambda c: (blob(c, 0, 0, 52, 47), fill(c, '#5d6b92'))), 18)

    def f(c):
        for k in (-1, 1):
            eye(c, k * 21, -6, 15, (-0.7, -0.2), 0.68, 1.0 if (t + ph) % 3.1 < 0.14 else 0.0, '#e9eef7')
        c.move_to(-14, 12)
        c.line_to(14, 12)
        c.line_to(0, 26 + 9 * o)
        c.close_path()
        fill(c, HORN)
    cl.add(pl(f), 4, 0.5)


def grub(cl, x, y, s, t, u=1.0):
    """A plain fat grub."""
    def d(c):
        c.translate(x, y)
        c.scale(s * u, s * u)
        for i in range(6):
            blob(c, -50 + i * 20, 7 * math.sin(t * 7 + i * 0.9), 19 - 1.5 * abs(i - 2.5), 20 - 1.6 * abs(i - 2.5))
            fill(c, '#fff0c4' if i % 2 else '#f6dd9f')
        blob(c, 62, 7 * math.sin(t * 7 + 5.4), 13, 13)
        fill(c, '#c98b4e')
    cl.add(d, 9)
