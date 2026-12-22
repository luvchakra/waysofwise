"""The Ways of Superstitions, Season 3, Episode 30 (Season 3 finale): Your Stars Today (daily horoscopes, the Barnum effect).

Everything new for this episode (the newspaper close-up, the personal-reading letter, the telescope and Saturn view,
the returning guests Lallan, Bunty, Meher and Ustad, the Lab boards, the 30-rule cat constellation, new SFX and Hindi
words) is registered from this file at import time, so the shared framework stays untouched.
"""
import math
import numpy as np
from wos.engine import *
from wos import scisets, hindi, score, voices, people
from wos.scisets import chalk_line, ctext, CHALK, _rng, _text
from wos.people import PEOPLE, PAPPU

hindi.WORDS.update({'shabash': 'शाबाश', 'meher': 'मेहर', 'bunty': 'बंटी', 'rashifal': 'राशिफल'})
hindi.EDGE.update({'meher': 'May-her', 'bunty': 'Bun-tee'})

# ------------------------------------------------------------------ returning guests (no lines; looks copied from ep09/26/28)
people.PEOPLE['lallan'] = dict(people.PAPPU, name='lallan', height=860, head=108, shoulder=96, hip=84, belly=0.0,
                               skin='#a36a40', skin_shade='#7f4e2c', skin_light='#c58a5c', blush='#b9644a',
                               hair='#1a1410', hair_light='#3a3028', style=None, mustache=True,
                               top='#5d6b45', top_shade='#46532f', top_print='#46532f', check=False, top_len=0.55,
                               bottom='#3b3a44', bottom_shade='#2a2930', shoe='#2b2018', shoe2='#2b2018', pen=False,
                               iris='#2a1a10', eye_size=0.92, brow='#120c08')
people.PEOPLE['bunty'] = dict(people.PAPPU, name='bunty', height=840, head=110, shoulder=104, hip=88, belly=0.2,
                              skin='#b27448', skin_shade='#8c5531', skin_light='#d2925f', blush='#c86a50',
                              hair='#17110d', hair_light='#3d3129', style=None, mustache=False,
                              top='#e2457a', top_shade='#b72e5e', top_print='#f6c445', check=False, top_len=0.5,
                              bottom='#f1ece0', bottom_shade='#cfc6b4', shoe='#ffffff', shoe2='#e2457a', pen=False,
                              iris='#2a1a10', eye_size=1.05, brow='#17110d')
people.PEOPLE['meher'] = dict(people.TARA, name='meher', head=116, skin='#9c6440', skin_shade='#7a4a2c', skin_light='#bd8158',
                              blush='#d0685a', hair='#1c120e', hair_light='#4a3226', style='bun', ribbon='#f2c230',
                              top='#2fa58e', top_shade='#1f7d6a', top_print='#f2c230', bottom='#f2c230', bottom_shade='#d09a18',
                              shoe='#f4efe6', shoe2='#2fa58e', iris='#3a2214', eye_size=1.16)
people.PEOPLE['aunty'] = dict(people.DADI, name='aunty', hair='#2a1f1a', hair_light='#4a3a30', glasses=False, wrinkles=False,
                              hunch=0.0, top='#2f7d5a', top_shade='#215c41', saree_col='#f0c94a', saree_shade='#d4a92e',
                              border='#2f7d5a', border2='#e2457a', brow='#2a1f1a', skin='#c08a60', skin_light='#ddaa80')
people.PEOPLE['uncle'] = dict(people.PAPPU, name='uncle', height=800, belly=1.3, top='#f2efe6', top_shade='#d6d0c2',
                              top_print='#d6d0c2', check=False, bottom='#4a4a52', bottom_shade='#36363c', skin='#a8693e',
                              skin_shade='#82502c', skin_light='#c98a5c', hair='#8f8a84', hair_light='#c8c3bd', pen=False)
for _k in ('lallan', 'bunty', 'meher', 'aunty', 'uncle'):
    PEOPLE[_k] = people.PEOPLE[_k]
for _k, _v, _s in (('lallan', 'pappu', 1.26), ('bunty', 'pappu', 1.26), ('meher', 'tara', CAST['tara']['size']),
                   ('aunty', 'dadi', 1.2), ('uncle', 'pappu', 1.24)):
    CAST[_k] = dict(pal=None, kind='human', voice=_v, size=_s, sub='#ffffff')


# ------------------------------------------------------------------ new SFX: crowd gasp, crowd laugh, paper rustle
_sfx_orig = score.Mix.sfx_at


def _sfx(self, t, name):
    SR = score.SR
    if name == 'gasp':        # many short breathy inhales
        for k in range(9):
            m = int(0.45 * SR); tm = np.arange(m) / SR
            env = np.minimum(1, tm / 0.25) * np.exp(-np.maximum(0, tm - 0.25) * 18)
            self.add(self.sfx, t + self.rng.uniform(0, 0.15), score.lp(self.rng.standard_normal(m), self.rng.uniform(1800, 3200)) * env, 0.05)
    elif name == 'laugh':     # a ripple of "ha-ha" pulses from several voices
        for v in range(6):
            f0 = self.rng.uniform(140, 320)
            t0 = t + self.rng.uniform(0, 0.5)
            for k in range(int(self.rng.integers(4, 8))):
                m = int(0.13 * SR); tm = np.arange(m) / SR
                sg = (np.sin(2 * np.pi * f0 * tm) + 0.5 * np.sin(4 * np.pi * f0 * tm) + 0.3 * score.lp(self.rng.standard_normal(m), 2500))
                env = np.sin(np.pi * np.arange(m) / m) ** 2
                self.add(self.sfx, t0 + k * 0.19, sg * env * (1 - k * 0.08), 0.035)
    elif name == 'rustle':
        m = int(0.6 * SR); tm = np.arange(m) / SR
        sg = score.lp(self.rng.standard_normal(m), 5000) * (0.5 + 0.5 * np.abs(np.sin(tm * 40))) * np.exp(-tm * 4)
        self.add(self.sfx, t, sg, 0.07)
    else:
        _sfx_orig(self, t, name)


score.Mix.sfx_at = _sfx

YEL, BLU, RED, GRN = (0.98, 0.86, 0.45), (0.6, 0.85, 0.95), (1, 0.6, 0.5), (0.6, 0.95, 0.6)
BOLD = cairo.FONT_WEIGHT_BOLD
INK = (0.12, 0.1, 0.1)


def _rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def _star(ctx, x, y, r, col, a=1.0):
    ctx.new_sub_path()
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.45
        an = -math.pi / 2 + i * math.pi / 5
        (ctx.move_to if i == 0 else ctx.line_to)(x + rr * math.cos(an), y + rr * math.sin(an))
    ctx.close_path()
    setc(ctx, tuple(col[:3]) + (a,)); ctx.fill()


def both(*fs):
    def f(ctx, tl, tg, d):
        for g in fs:
            g(ctx, tl, tg, d)
    return f


# ================================================================ close-up backdrop (warm table blur)
def table_set(ctx, t, night=False, **kw):
    ctx.rectangle(-600, -800, W + 1200, H + 1600)
    stops = [(0, '#2e3460'), (1, '#0d1024')] if night else [(0, '#d9a066'), (1, '#6b3d22')]
    ctx.set_source(rad_grad(540, 1100, 50, 1500, stops)); ctx.fill()
    for (bx, by, br) in ((180, 400, 140), (930, 760, 100), (820, 1750, 160)):
        ctx.set_source(rad_grad(bx, by, 1, br, [(0, (1, 0.9, 0.6, 0.22)), (1, (1, 0.9, 0.6, 0))]))
        ctx.paint()


scisets.SETS['table'] = (table_set, None)
scisets.SETS['tablenight'] = (lambda ctx, t, **kw: table_set(ctx, t, night=True), None)


def _zodiac_ring(ctx, x, y, r, col, a):
    ctx.new_sub_path(); ctx.arc(x, y, r, 0, 2 * math.pi); setc(ctx, col + (a,)); ctx.set_line_width(4); ctx.stroke()
    ctx.new_sub_path(); ctx.arc(x, y, r * 0.62, 0, 2 * math.pi); ctx.stroke()
    for i in range(12):
        an = i * math.pi / 6
        ctx.move_to(x + math.cos(an) * r * 0.62, y + math.sin(an) * r * 0.62)
        ctx.line_to(x + math.cos(an) * r, y + math.sin(an) * r); ctx.stroke()
        _star(ctx, x + math.cos(an + 0.26) * r * 0.81, y + math.sin(an + 0.26) * r * 0.81, r * 0.08, col, a)
    _star(ctx, x, y, r * 0.35, col, a)


def newspaper_fx(ctx, tl, tg, d):
    """The morning paper's horoscope column; Pappu's sign circled, lines ticked off one by one."""
    bob = 4 * math.sin(tg * 1.2)
    ctx.save(); ctx.translate(540, 1170 + bob); ctx.rotate(-0.035); ctx.scale(0.9, 0.9)
    pw, ph = 420, 640
    ctx.rectangle(-pw + 12, -ph + 16, 2 * pw, 2 * ph); setc(ctx, (0, 0, 0, 0.25)); ctx.fill()
    ctx.rectangle(-pw, -ph, 2 * pw, 2 * ph); fill_stroke(ctx, '#efe7d2', 4, LINE)
    _text(ctx, 'GULLY TIMES', 0, -ph + 90, 76, INK, font='Cormorant Garamond', weight=BOLD)
    ctx.move_to(-pw + 30, -ph + 120); ctx.line_to(pw - 30, -ph + 120); setc(ctx, INK); ctx.set_line_width(4); ctx.stroke()
    _text(ctx, 'YOUR STARS TODAY', 0, -ph + 200, 58, (0.6, 0.12, 0.1), font='Kalam', weight=BOLD)
    _zodiac_ring(ctx, 0, -ph + 340, 95, (0.35, 0.25, 0.15), 0.8)
    # grey filler columns for the other signs
    for col in (-1, 1):
        for j in range(9):
            y = -ph + 490 + j * 30
            ctx.move_to(col * 40 if col > 0 else -pw + 40, y); ctx.line_to(pw - 40 if col > 0 else -40, y)
        setc(ctx, (0.6, 0.57, 0.5)); ctx.set_line_width(8); ctx.stroke()
    # Pappu's sign, the big box
    by = -ph + 790
    ctx.rectangle(-pw + 40, by, 2 * pw - 80, 420); fill_stroke(ctx, '#fff8e6', 3, (0.5, 0.45, 0.4))
    rows = [('Avoid the colour RED', 0.4), ('A surprise awaits you', 1.6), ('Lucky direction: EAST', 2.8)]
    for i, (txt, ts) in enumerate(rows):
        a = smooth((tl - ts) / 0.35)
        y = by + 100 + i * 115
        _text(ctx, txt, 10, y, 50, INK, font='Kalam', weight=BOLD, alpha=max(a, 0.25))
        if a > 0.01:   # Pappu's red pen circling it
            chalk_line(ctx, [(-pw + 70 + (2 * pw - 140) * u, y - 12 - 46 * math.sin(u * math.pi)) for u in np.linspace(0, 1, 18)] +
                       [(-pw + 70 + (2 * pw - 140) * u, y - 12 + 40 * math.sin(u * math.pi)) for u in np.linspace(1, 0, 18)],
                       a, 5, (0.85, 0.12, 0.12), 0.85)
    ctx.restore()
    # Pappu's thumb holding the corner
    ellipse(ctx, 170, 1700 + bob, 60, 95); fill_stroke(ctx, PAPPU['skin'], 5, LINE)


def letter_fx(ctx, tl, tg, d):
    """The 'personal' reading inside a gully envelope; the three sentences write themselves in."""
    bob = 4 * math.sin(tg * 1.1)
    ctx.save(); ctx.translate(540, 1190 + bob); ctx.rotate(0.03); ctx.scale(0.9, 0.9)
    # envelope behind
    ctx.save(); ctx.rotate(-0.12)
    ctx.rectangle(-400, 260, 800, 460); fill_stroke(ctx, '#d9b98a', 4, LINE)
    ctx.move_to(-400, 260); ctx.line_to(0, 520); ctx.line_to(400, 260); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    pw, ph = 380, 580
    ctx.rectangle(-pw, -ph, 2 * pw, 2 * ph); fill_stroke(ctx, '#fffdf5', 4, LINE)
    _text(ctx, 'YOUR PERSONAL READING', 0, -ph + 90, 46, (0.55, 0.15, 0.45), font='Kalam', weight=BOLD)
    _star(ctx, -pw + 50, -ph + 76, 22, (0.95, 0.75, 0.2)); _star(ctx, pw - 50, -ph + 76, 22, (0.95, 0.75, 0.2))
    _text(ctx, 'Dear Pappu ji,', -pw + 50, -ph + 190, 44, INK, font='Kalam', anchor='l', weight=BOLD)
    msg = ['You have a lot of ability', "you haven't used yet.", "You're friendly, but", 'sometimes need time alone.',
           'You worry more than', 'you show.']
    starts = [0.6, 0.6, 0.42 * d, 0.42 * d, 0.7 * d, 0.7 * d]
    y = -ph + 300
    for i, m in enumerate(msg):
        if i % 2 == 0:
            n = len(m) + len(msg[i + 1])
            k = min(1.0, max(0.0, (tl - starts[i]) / max(0.25 * d, 0.8)))
            shown = int(n * k)
        part = m[:max(0, shown)] if i % 2 == 0 else m[:max(0, shown - len(msg[i - 1]))]
        if part:
            _text(ctx, part, -pw + 50, y, 44, (0.15, 0.2, 0.45), font='Kalam', anchor='l', weight=BOLD)
        y += 70 if i % 2 == 0 else 110
    _text(ctx, '- Tara, Gully Astro Desk', pw - 40, ph - 60, 34, (0.45, 0.4, 0.4), font='Kalam', anchor='r')
    ctx.restore()


def letters_fx(t0):
    """Tara fans out all twenty letters: identical."""
    def f(ctx, tl, tg, d):
        k = smooth((tl - t0) / 1.0)
        if k < 0.01:
            return
        for i in range(20):
            col, row = i % 5, i // 5
            x = lerp(560, 170 + col * 185, k)
            y = lerp(900, 540 + row * 150, k)
            ctx.save(); ctx.translate(x, y); ctx.rotate((i % 3 - 1) * 0.06 * k)
            ctx.scale(0.75, 0.75)
            ctx.rectangle(-78, -92, 156, 184); fill_stroke(ctx, '#fffdf5', 3, LINE)
            ctx.rectangle(-60, -76, 120, 18); setc(ctx, (0.55, 0.15, 0.45, 0.8)); ctx.fill()
            for j in range(5):
                ctx.move_to(-60, -36 + j * 24); ctx.line_to(60 - (j % 2) * 24, -36 + j * 24)
            setc(ctx, (0.25, 0.3, 0.55, 0.7)); ctx.set_line_width(5); ctx.stroke()
            ctx.restore()
        a = smooth((tl - t0 - 1.4) / 0.4)
        if a > 0.01:
            ctx.save(); ctx.identity_matrix()
            ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.08); sc = 1.4 - 0.4 * a; ctx.scale(sc, sc)
            _rrect(ctx, -330, -70, 660, 140, 18); setc(ctx, (0.85, 0.15, 0.15, 0.9 * a)); ctx.set_line_width(10); ctx.stroke()
            _text(ctx, 'ALL THE SAME', 0, 28, 84, (0.85, 0.15, 0.15), font='Kalam', weight=BOLD, alpha=a)
            ctx.restore(); ctx.restore()
    return f


# ================================================================ props: Tara's reading stall, telescope
def stall(ctx, x, y, sc=1.0, t=0.0, **kw):
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    for lx in (-230, 230):
        ctx.move_to(lx, 0); ctx.line_to(lx - 20 * (1 if lx < 0 else -1), 200)
        setc(ctx, '#5a3a22'); ctx.set_line_width(14); ctx.stroke()
    ctx.rectangle(-280, -30, 560, 40); fill_stroke(ctx, '#a0703f', 5, LINE)
    ctx.rectangle(-270, 10, 540, 150); fill_stroke(ctx, '#2b2350', 4, LINE)
    for i in range(7):
        _star(ctx, -230 + i * 76, 30 + (i % 2) * 110, 12, (0.98, 0.85, 0.4))
    _text(ctx, 'FREE PERSONAL', 0, 72, 48, (0.98, 0.86, 0.45), font='Kalam', weight=BOLD)
    _text(ctx, 'READING', 0, 132, 56, (1, 1, 1), font='Kalam', weight=BOLD)
    for i in range(4):   # stack of envelopes
        ctx.save(); ctx.translate(-120 + i * 12, -50 - i * 8); ctx.rotate(-0.1 + i * 0.05)
        ctx.rectangle(-70, -40, 140, 80); fill_stroke(ctx, '#d9b98a', 3, LINE); ctx.restore()
    _zodiac_ring(ctx, 150, -90, 55, (0.55, 0.15, 0.45), 0.9)
    ctx.restore()


def telescope(ctx, x, y, sc=1.0, t=0.0, **kw):
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    for dx in (-110, 0, 110):
        ctx.move_to(0, -260); ctx.line_to(dx, 0); setc(ctx, '#3a3f4a'); ctx.set_line_width(10); ctx.stroke()
    ctx.save(); ctx.translate(0, -270); ctx.rotate(-0.55)
    ctx.rectangle(-170, -34, 340, 68); fill_stroke(ctx, '#e8e4dc', 5, LINE)
    ctx.rectangle(150, -42, 40, 84); fill_stroke(ctx, '#3a3f4a', 4, LINE)
    ctx.rectangle(-200, -16, 34, 32); fill_stroke(ctx, '#3a3f4a', 4, LINE)
    ctx.restore()
    ctx.restore()


PROPS.update(stall=stall, telescope=telescope)


def saturn_fx(ctx, tl, tg, d):
    """The eyepiece view: Saturn and its rings, sharpening into focus."""
    ctx.save(); ctx.identity_matrix()
    ctx.rectangle(0, 0, W, H); setc(ctx, (0.01, 0.01, 0.03)); ctx.fill()
    cx, cy, R = 540, 900, 420
    ctx.save(); ctx.new_sub_path(); ctx.arc(cx, cy, R, 0, 2 * math.pi); ctx.clip()
    ctx.set_source(rad_grad(cx, cy, 10, R, [(0, '#0b0f24'), (1, '#03040b')])); ctx.paint()
    r = _rng(30)
    for _ in range(60):
        ellipse(ctx, r.uniform(cx - R, cx + R), r.uniform(cy - R, cy + R), 2, 2); setc(ctx, (1, 1, 0.9, r.uniform(0.3, 0.8))); ctx.fill()
    f = smooth((tl - 0.2) / 1.6)
    blur = (1 - f) * 18
    sx, sy = cx + 6 * math.sin(tg * 0.7), cy + 4 * math.cos(tg * 0.6)
    for p in range(3 if blur > 1 else 1):
        a = 1.0 if blur <= 1 else 0.45
        off = (p - 1) * blur
        ctx.save(); ctx.translate(sx + off, sy); ctx.rotate(-0.38)
        # back half of the rings
        ctx.save(); ctx.scale(1, 0.3)
        for rr, col in ((215, (0.85, 0.78, 0.6)), (185, (0.7, 0.62, 0.45)), (160, (0.92, 0.85, 0.68))):
            ctx.new_sub_path(); ctx.arc(0, 0, rr, math.pi, 2 * math.pi); setc(ctx, col + (a,)); ctx.set_line_width(22); ctx.stroke()
        ctx.restore()
        ctx.new_sub_path(); ctx.arc(0, 0, 105, 0, 2 * math.pi)
        ctx.set_source(lin_grad(0, -105, 0, 105, [(0, (0.98, 0.88, 0.62, a)), (0.5, (0.9, 0.75, 0.5, a)), (1, (0.7, 0.55, 0.35, a))]))
        ctx.fill()
        for yb, cb in ((-40, (0.8, 0.65, 0.42)), (10, (0.85, 0.7, 0.48)), (50, (0.75, 0.6, 0.4))):
            ctx.save(); ctx.new_sub_path(); ctx.arc(0, 0, 105, 0, 2 * math.pi); ctx.clip()
            ctx.rectangle(-110, yb, 220, 14); setc(ctx, cb + (0.6 * a,)); ctx.fill(); ctx.restore()
        ctx.save(); ctx.scale(1, 0.3)
        for rr, col in ((215, (0.85, 0.78, 0.6)), (185, (0.7, 0.62, 0.45)), (160, (0.92, 0.85, 0.68))):
            ctx.new_sub_path(); ctx.arc(0, 0, rr, 0, math.pi); setc(ctx, col + (a,)); ctx.set_line_width(22); ctx.stroke()
        ctx.restore()
        ctx.restore()
    ctx.restore()
    ctx.new_sub_path(); ctx.arc(cx, cy, R, 0, 2 * math.pi); setc(ctx, (0.25, 0.27, 0.32)); ctx.set_line_width(26); ctx.stroke()
    a = smooth((tl - 2.0) / 0.5)
    _text(ctx, 'SATURN · tonight, for real', 540, 1460, 62, (1, 0.93, 0.7), font='Kalam', weight=BOLD, alpha=a)
    _text(ctx, 'about 1.3 billion km away', 540, 1545, 46, (0.75, 0.85, 1), font='Kalam', weight=BOLD, alpha=smooth((tl - 2.6) / 0.5))
    ctx.restore()


# ================================================================ the 30-rule cat constellation
CAT_STARS = [(330, 1240), (300, 1090), (290, 930), (320, 780), (370, 660), (360, 520), (390, 420), (450, 500),   # body, back, ear
             (540, 470), (630, 500), (690, 420), (720, 520), (710, 660), (760, 780), (790, 930), (780, 1090),   # head, ear, chest
             (750, 1240), (640, 1280), (540, 1290), (440, 1280),                                                # feet
             (840, 1250), (930, 1200), (980, 1100), (970, 980), (930, 900),                                      # tail
             (470, 600), (610, 600), (540, 660), (400, 650), (680, 650)]                                      # eyes, nose, heart
CAT_LINES = [list(range(0, 20)) + [0], [16, 20, 21, 22, 23, 24], [25], [26], [27, 28], [27, 29]]


def constellation(t0, t1, title=True):
    def f(ctx, tl, tg, d):
        n = len(CAT_STARS)
        ks = [smooth((tl - t0 - (t1 - t0) * i / n) / 0.35) for i in range(n)]
        for path in CAT_LINES:
            for a, b in zip(path, path[1:]):
                k = min(ks[a], ks[b])
                if k > 0.01:
                    chalk_line(ctx, [CAT_STARS[a], CAT_STARS[b]], k, 4, BLU, 0.55)
        for i, (x, y) in enumerate(CAT_STARS):
            if ks[i] < 0.01:
                continue
            tw = 0.8 + 0.2 * math.sin(tg * 3 + i)
            ctx.set_source(rad_grad(x, y, 1, 40, [(0, (1, 0.95, 0.7, 0.6 * ks[i])), (1, (1, 0.95, 0.7, 0))]))
            ctx.arc(x, y, 40, 0, 2 * math.pi); ctx.fill()
            _star(ctx, x, y, 16 * tw, (1, 0.95, 0.75), ks[i])
            _text(ctx, '#%d' % (i + 1), x + 26, y - 18, 26, (1, 0.95, 0.8), font='Kalam', anchor='l', weight=BOLD, alpha=0.85 * ks[i])
        if title:
            ctext(ctx, "30 RULES", 540, 900, 60, smooth((tl - t0) / 0.6), col=YEL)
            ctext(ctx, "ONE QUESTION", 540, 975, 50, smooth((tl - t0) / 0.6), col=YEL)
            ctext(ctx, 'How do we know?', 540, 1150, 52, smooth((tl - t1) / 0.6), col=GRN)
    return f


# ---- Ustad the barn owl (drawing copied from ep09)
GOLD, GOLD_D, CREAM, RIM = '#d9a65a', '#a97a3c', '#f7f0e2', '#c58a46'
def barn_owl(ctx, x, y, s, t, turn=0.0, eye=1.0, wings=0.0, sad=0.0, look=(0, 0)):
    """Barn owl standing, (x, y) = feet. turn -1..1 turns the face; wings 0 folded .. 1 spread and flapping."""
    ctx.save()
    hy = y - 235 * s
    # spread wings (behind the body)
    if wings > 0.01:
        fl = math.sin(t * 9) * 0.5 + 0.5
        for side in (-1, 1):
            ctx.save()
            ctx.translate(x + side * 40 * s, y - 150 * s)
            ctx.rotate(side * (-0.35 - 0.9 * wings * fl))
            ctx.scale(side, 1)
            ctx.move_to(0, 0)
            ctx.curve_to(80 * s, -90 * s, 220 * s * wings, -60 * s, 260 * s * wings, 20 * s)
            for k in range(5):   # feather tips
                ctx.line_to(260 * s * wings - k * 45 * s * wings, 40 * s + k * 14 * s)
                ctx.line_to(240 * s * wings - k * 45 * s * wings, 20 * s + k * 14 * s)
            ctx.curve_to(80 * s, 90 * s, 20 * s, 60 * s, 0, 30 * s)
            ctx.close_path()
            ctx.restore()
            ctx.set_source(lin_grad(x, y - 260 * s, x, y, [(0, GOLD), (1, '#e9cf9e')]))
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(3.5 * s)
            ctx.stroke()
    # body
    ellipse(ctx, x, y - 105 * s, 80 * s, 112 * s)
    ctx.set_source(rad_grad(x - 20 * s, y - 150 * s, 10 * s, 130 * s, [(0, '#e8bd74'), (1, GOLD_D)]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    ellipse(ctx, x, y - 92 * s, 60 * s, 88 * s)   # white chest
    ctx.set_source(rad_grad(x - 10 * s, y - 120 * s, 5 * s, 90 * s, [(0, '#fffaf0'), (1, '#efe3cc')]))
    ctx.fill()
    r = _rng(9)
    for _ in range(14):
        ellipse(ctx, x + r.uniform(-40, 40) * s, y - r.uniform(40, 160) * s, 2.6 * s, 2.6 * s)
        setc(ctx, (0.35, 0.25, 0.15, 0.6))
        ctx.fill()
    # folded wings with grey mottling
    if wings < 0.5:
        for side in (-1, 1):
            ellipse(ctx, x + side * 64 * s, y - 108 * s, 30 * s, 92 * s)
            ctx.set_source(lin_grad(0, y - 200 * s, 0, y - 20 * s, [(0, GOLD), (1, '#b89466')]))
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(3.5 * s)
            ctx.stroke()
            for k in range(4):
                ellipse(ctx, x + side * 64 * s, y - (170 - k * 34) * s, 6 * s, 3 * s)
                setc(ctx, (0.55, 0.55, 0.58, 0.7))
                ctx.fill()
    # feet
    for side in (-1, 1):
        for k in (-1, 0, 1):
            ellipse(ctx, x + side * 26 * s + k * 9 * s, y - 4 * s, 6 * s, 9 * s)
            fill_stroke(ctx, '#d8c3a5', 2 * s, LINE)
    # head
    ctx.translate(0, sad * 18 * s)
    ellipse(ctx, x, hy, 86 * s, 76 * s)
    ctx.set_source(rad_grad(x - 20 * s, hy - 30 * s, 10 * s, 100 * s, [(0, '#e8bd74'), (1, GOLD_D)]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    # heart-shaped face disc, slides and narrows as the head turns
    fx = x + turn * 38 * s
    w = 1 - 0.35 * abs(turn)
    ctx.move_to(fx, hy - 48 * s)
    ctx.curve_to(fx - 40 * w * s, hy - 80 * s, fx - 84 * w * s, hy - 50 * s, fx - 72 * w * s, hy + 4 * s)
    ctx.curve_to(fx - 60 * w * s, hy + 44 * s, fx - 20 * w * s, hy + 62 * s, fx, hy + 74 * s)
    ctx.curve_to(fx + 20 * w * s, hy + 62 * s, fx + 60 * w * s, hy + 44 * s, fx + 72 * w * s, hy + 4 * s)
    ctx.curve_to(fx + 84 * w * s, hy - 50 * s, fx + 40 * w * s, hy - 80 * s, fx, hy - 48 * s)
    ctx.close_path()
    ctx.set_source(rad_grad(fx, hy, 5 * s, 80 * s, [(0, '#ffffff'), (0.8, CREAM), (1, '#ead8bb')]))
    ctx.fill_preserve()
    setc(ctx, RIM)
    ctx.set_line_width(6 * s)
    ctx.stroke()
    # eyes: big, dark, kind
    for side in (-1, 1):
        ex, ey = fx + side * 30 * w * s, hy - 4 * s
        op = max(eye, 0.08) * (1 - 0.45 * sad)
        ellipse(ctx, ex, ey, 15 * s * w, 16 * s * op)
        setc(ctx, '#1a1210')
        ctx.fill()
        if op > 0.3:
            ellipse(ctx, ex - 4 * s + look[0] * 3 * s, ey - 6 * s + look[1] * 3 * s, 4.5 * s, 4.5 * s)
            setc(ctx, (1, 1, 1, 0.95))
            ctx.fill()
            ellipse(ctx, ex + 5 * s, ey + 5 * s, 2 * s, 2 * s)
            ctx.fill()
        if sad > 0.2:   # droopy lids
            ctx.move_to(ex - 16 * s, ey - 10 * s)
            ctx.line_to(ex + 16 * s, ey - 14 * s * (1 - 0.4 * side))
            setc(ctx, RIM)
            ctx.set_line_width(4 * s)
            ctx.stroke()
    # beak
    poly(ctx, [(fx - 7 * s, hy + 12 * s), (fx + 7 * s, hy + 12 * s), (fx, hy + 34 * s)])
    fill_stroke(ctx, '#e8c9b0', 2.5 * s, LINE)
    ctx.restore()


def owl_at(path, **kw):
    """fx helper: an owl whose position/turn/eye/wings can be animated with (tl, d) functions."""
    def f(ctx, tl, tg, d):
        x, y, s = path(tl, d)
        barn_owl(ctx, x, y, s, tg, **{k: V(v, tl, d) for k, v in kw.items()})
    return f


scisets.SETS['roofnight'] = (lambda ctx, t, **kw: scisets.rooftop(ctx, t, tod='night', **kw), None)


def _sky_dim(ctx, tl, tg, d):
    ctx.save(); ctx.identity_matrix(); ctx.rectangle(0, 0, W, 1420); setc(ctx, (0.02, 0.03, 0.1, 0.35)); ctx.fill(); ctx.restore()


# ================================================================ Kaalu's Lab boards
def board_stall(ctx, t, k):
    ctext(ctx, 'THE GULLY PERSONALITY TEST', 540, 420, 50, smooth(k * 6), col=YEL)
    a = smooth(k * 6 - 0.6)
    for i in range(5):   # birth-date cards
        x = 200 + i * 170
        chalk_line(ctx, [(x - 65, 560), (x + 65, 560), (x + 65, 680), (x - 65, 680), (x - 65, 560)], a, 5)
        ctext(ctx, ('12 Mar', '3 Aug', '29 Jan', '7 Oct', '18 Jun')[i], x, 636, 34, a)
    ctext(ctx, '20 neighbours: name + birth date', 540, 760, 42, a)
    b = smooth(k * 6 - 1.6)
    chalk_line(ctx, [(540, 800), (540, 900)], b, 7, BLU); chalk_line(ctx, [(515, 875), (540, 902), (565, 875)], b, 7, BLU)
    ctext(ctx, 'next day...', 540, 960, 46, b, col=BLU)
    c = smooth(k * 6 - 2.4)
    for i in range(4):   # sealed envelopes with names
        x = 210 + i * 220
        chalk_line(ctx, [(x - 90, 1020), (x + 90, 1020), (x + 90, 1140), (x - 90, 1140), (x - 90, 1020)], c, 5, YEL)
        chalk_line(ctx, [(x - 90, 1020), (x, 1085), (x + 90, 1020)], c, 4, YEL)
        ctext(ctx, ('Pappu', 'Dadi', 'Lallan', 'Bunty')[i], x, 1195, 36, c, col=YEL)
    ctext(ctx, 'a sealed, "personal" reading', 540, 1320, 48, smooth(k * 6 - 3.4))
    ctext(ctx, 'for each one', 540, 1390, 48, smooth(k * 6 - 3.6))


def board_score(ctx, t, k):
    ctext(ctx, 'HOW ACCURATE IS IT?', 540, 420, 58, smooth(k * 6))
    ctext(ctx, 'score it 1 to 5', 540, 500, 42, smooth(k * 6 - 0.3), col=BLU)
    counts = [0, 1, 2, 5, 12]     # 20 people: average (2*2 + 3*... ) -> 4.4
    base, bw = 1180, 130
    for i, c in enumerate(counts):
        a = smooth(k * 6 - 0.8 - i * 0.35)
        x = 240 + i * 150
        h = c * 46 * a
        if c:
            chalk_line(ctx, [(x - bw / 2 + 10, base), (x - bw / 2 + 10, base - h), (x + bw / 2 - 10, base - h), (x + bw / 2 - 10, base)],
                       a, 6, YEL if i >= 3 else CHALK)
        ctext(ctx, str(i + 1), x, base + 60, 48, a)
        if c and a > 0.5:
            ctext(ctx, str(c), x, base - h - 20, 36, a, col=YEL if i >= 3 else CHALK)
    chalk_line(ctx, [(150, base), (930, base)], smooth(k * 6 - 0.6), 5)
    ctext(ctx, 'Average: 4.4 / 5', 540, 1400, 80, smooth(k * 6 - 3.0), col=GRN)
    ctext(ctx, '"Spot on!"', 540, 1510, 56, smooth(k * 6 - 3.6), col=YEL)


def board_forer(ctx, t, k):
    ctext(ctx, '1949 · BERTRAM FORER', 540, 420, 56, smooth(k * 6), col=YEL)
    a = smooth(k * 6 - 0.6)
    for i in range(6):   # a row of students, same sheet each
        x = 190 + i * 140
        ctx.new_sub_path(); ctx.arc(x, 600, 34, 0, 2 * math.pi); setc(ctx, CHALK + (0.85 * a,)); ctx.set_line_width(5); ctx.stroke()
        chalk_line(ctx, [(x - 45, 700), (x, 640), (x + 45, 700)], a, 5)
        chalk_line(ctx, [(x - 32, 730), (x + 32, 730), (x + 32, 810), (x - 32, 810), (x - 32, 730)], a, 4, BLU)
    ctext(ctx, 'same reading for everyone', 540, 890, 46, a, col=BLU)
    ctext(ctx, 'rated 4.3 / 5', 540, 1000, 72, smooth(k * 6 - 1.6), col=GRN)
    b = smooth(k * 6 - 2.6)
    chalk_line(ctx, [(150, 1080), (930, 1080), (930, 1350), (150, 1350), (150, 1080)], b, 6, YEL)
    ctext(ctx, 'THE BARNUM EFFECT', 540, 1160, 60, b, col=YEL)
    ctext(ctx, 'vague + flattering', 540, 1240, 46, b)
    ctext(ctx, '= feels personal', 540, 1310, 46, b)
    ctext(ctx, 'fits almost anybody', 540, 1460, 56, smooth(k * 6 - 3.8), col=RED)


def board_blind(ctx, t, k):
    ctext(ctx, 'A BLIND TEST', 540, 420, 64, smooth(k * 6))
    a = smooth(k * 6 - 0.6)
    # a birth chart, and three personality profiles: pick the matching one
    ctx.new_sub_path(); ctx.arc(250, 700, 120, 0, 2 * math.pi * min(a, 1)); setc(ctx, YEL + (0.9 * a,)); ctx.set_line_width(6); ctx.stroke()
    for i in range(12):
        an = i * math.pi / 6
        chalk_line(ctx, [(250 + 70 * math.cos(an), 700 + 70 * math.sin(an)), (250 + 120 * math.cos(an), 700 + 120 * math.sin(an))], a, 3, YEL)
    ctext(ctx, 'chart', 250, 870, 40, a, col=YEL)
    b = smooth(k * 6 - 1.3)
    for i in range(3):
        y = 590 + i * 130
        chalk_line(ctx, [(560, y), (900, y), (900, y + 100), (560, y + 100), (560, y)], b, 5)
        ctext(ctx, 'profile ' + 'ABC'[i], 730, y + 64, 38, b)
    chalk_line(ctx, [(390, 700), (540, 700)], b, 6, BLU)
    ctext(ctx, '?', 465, 670, 60, b, col=BLU)
    c = smooth(k * 6 - 2.4)
    ctext(ctx, 'astrologers matched:', 540, 1080, 48, c)
    # two bars: guessing vs astrologers, same height
    for i, (lab, col) in enumerate((('guessing', CHALK), ('astrologers', YEL))):
        x = 380 + i * 320
        h = 200 * c
        chalk_line(ctx, [(x - 70, 1420), (x - 70, 1420 - h), (x + 70, 1420 - h), (x + 70, 1420)], c, 6, col)
        ctext(ctx, lab, x, 1480, 40, c, col=col)
    ctext(ctx, '1 in 3', 540, 1180, 44, smooth(k * 6 - 3.0), col=BLU)
    ctext(ctx, 'no better than chance', 540, 1590, 56, smooth(k * 6 - 3.8), col=RED)


def board_sky(ctx, t, k):
    ctext(ctx, 'WHAT THE SKY REALLY TELLS US', 540, 420, 48, smooth(k * 6), col=YEL)
    a = smooth(k * 6 - 0.6)
    # sun rising over a stone calendar
    ctx.new_sub_path(); ctx.arc(270, 700, 60, math.pi, 2 * math.pi); setc(ctx, YEL + (0.9 * a,)); ctx.set_line_width(6); ctx.stroke()
    for i in range(5):
        an = math.pi + (i + 0.5) * math.pi / 5
        chalk_line(ctx, [(270 + 80 * math.cos(an), 700 + 80 * math.sin(an)), (270 + 110 * math.cos(an), 700 + 110 * math.sin(an))], a, 4, YEL)
    for i in range(5):
        chalk_line(ctx, [(150 + i * 60, 720), (150 + i * 60, 820)], a, 14)
    ctext(ctx, 'calendars', 270, 890, 44, a)
    ctext(ctx, 'when to plant', 270, 950, 36, a, col=GRN)
    # boat steered by a star
    b = smooth(k * 6 - 1.6)
    _star(ctx, 810, 620, 26, YEL, b)
    chalk_line(ctx, [(700, 800), (920, 800), (880, 850), (740, 850), (700, 800)], b, 6)
    chalk_line(ctx, [(810, 800), (810, 680)], b, 4); chalk_line(ctx, [(815, 690), (880, 780), (815, 780)], b, 4)
    ctext(ctx, 'navigation', 810, 890, 44, b)
    ctext(ctx, 'which way is north', 810, 950, 36, b, col=GRN)
    c = smooth(k * 6 - 2.6)
    chalk_line(ctx, [(270, 1000), (500, 1130)], c, 6, BLU); chalk_line(ctx, [(810, 1000), (580, 1130)], c, 6, BLU)
    ctext(ctx, 'ASTRONOMY', 540, 1220, 76, c, col=BLU)
    ctext(ctx, 'real science', 540, 1300, 46, c)
    d = smooth(k * 6 - 3.6)
    ctext(ctx, 'If it fits everyone,', 540, 1460, 52, d, col=RED)
    ctext(ctx, "it isn't about you", 540, 1530, 52, d, col=RED)


scisets.BOARDS.update(gstall=board_stall, gscore=board_score, forer=board_forer, blind=board_blind, skyuse=board_sky)

# ================================================================ episode
EP = Episode(
    id='wos30', title="Who Wrote Pappu's Future?", subtitle='The Ways of Superstitions · Episode 30',
    nugget="Psst... everybody got the very same one!",
    nugget_sub="Kaalu's Rule #30. A reading that would suit anybody isn't really about you.",
    source='', tod='morning', rain=False, seed=30,
    quotes=[("Students rated an identical 'personal' description 4.3 out of 5 for accuracy. Vague, flattering statements feel personal: the Barnum (Forer) effect.",
             "B. R. Forer, Journal of Abnormal and Social Psychology, 1949"),
            ("In a double-blind test, astrologers matched birth charts to personality profiles no better than chance.",
             "S. Carlson, 'A double-blind test of astrology', Nature, 1985")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thirty rules, one superpower: ask "How do we know?" Thank you for testing with Kaalu and Tara. Season 4 coming soon!'

EP.lines([
    ('p1', 'pappu', "[excited]Today: avoid red! [surprised]A surprise awaits! [sure]Lucky direction: east!"),
    ('k1', 'kaalu', "[sarcastic]The shop is west."),
    ('p2', 'pappu', "[excited]Every day it matches me exactly! [question]How can that be fake?"),
    ('t1', 'tara', "[curious]Hmm... Chacha? [question]How do we know?"),
    ('k2', 'kaalu', "[sure]Tara offered free personal readings. [neutral]Name, birth date, done. Next day, everyone got a sealed envelope."),
    ('k3', 'kaalu', "[kind]You have a lot of ability you haven't used yet. You're friendly, but sometimes need time alone. You worry more than you show."),
    ('k4', 'kaalu', "[surprised]The gully scored it four point four out of five. [sarcastic]Spot on, they said."),
    ('t2', 'tara', "[joy]Chacha!"),
    ('k4b', 'kaalu', "[sure]Everyone got the same letter."),
    ('p3', 'pappu', "[shock]Arre baap re! [surprised]Dadi, yours says I worry more than I show too?"),
    ('k5', 'kaalu', "[sure]In 1949, a psychologist named Bertram Forer did exactly this with his students. Same reading for everyone. They rated it four point three out of five."),
    ('k6', 'kaalu', "Statements this vague and flattering fit almost anybody. [sure]It's called the Barnum effect."),
    ('k7', 'kaalu', "And when proper blind tests checked whether astrologers could match people to their charts... [sarcastic]they did no better than guessing."),
    ('d1', 'dadi', "[kind]The stars really did tell our ancestors things, beta. When to plant, when the rains come, which way is north."),
    ('k8', 'kaalu', "[sure]Exactly. The sky gave us calendars and ocean navigation. That's the start of astronomy. Real science."),
    ('k9', 'kaalu', "[kind]So it was natural to hope the stars knew our future too. [sure]Just remember: if it fits everyone, it isn't about you."),
    ('p4', 'pappu', "[shock]Saturn has rings? Real ones? [joy]Arre baap re, this is better than any horoscope!"),
    ('t3', 'tara', "[joy]Writing it down, Chacha!"),
    ('k10', 'kaalu', "Thirty rules. [sure]One superpower: ask, how do we know?"),
    ('k11', 'kaalu', "Kaalu's Rule number thirty. If it fits everyone, it tells you nothing."),
    ('k12', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions. [joy]See you in season four!"),
])

FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
PAPER = lambda tl, d: 'paper'


def LT(shot, lid, k=0.0):
    s = next(x for x in EP.shots if x.name == shot)
    st = dict(s.line_at)[lid]
    return st + k * EP.L[lid]['dur']


# ---- title: morning at the shop, Kaalu on the counter
EP.shot('title', dur=6.4, set='store', cam=move((540, 1150, 1.0), (560, 1210, 1.1)), music='intro', sfx=[(3.0, 'rustle')],
        actors=[Actor('kaalu', 'sit', at=(760, 1560), scale=0.8, eye=0.6, smile=0.3, look=(-0.5, -0.1), front=True)])

# ---- cold open: the horoscope column
EP.shot('paper', lines=['p1'], pre=0.5, post=0.8, set='table', fx=newspaper_fx, card='Today\'s stars: "A surprise awaits you"',
        music='playful', cam=move((540, 1080, 1.0), (540, 1060, 1.07)), sfx=[(0.1, 'rustle')])

# ---- Pappu marches east, the long way round, twice past his own shop
EP.shot('east', lines=['k1'], pre=1.8, post=2.2, set='store', counter=False, music='playful',
        cam=fixed(540, 1250, 0.95),
        actors=[Actor('pappu', 'walk', at=(-150, 1900), to=(1250, 1900), move=(0.0, 3.4), scale=1.0, hold='paper',
                      expr='proud', look=(0.6, 0.0)),
                Actor('pappu', 'walk', at=(-150, 1900), to=(1250, 1900), move=(3.6, 6.4), scale=1.0, hold='paper',
                      expr='happy', sweat=1.0, look=(0.6, 0.0)),
                Actor('kaalu', 'sit', at=(820, 1560), scale=0.8, eye=0.5, smile=0.3,
                      look=lambda tl, d: (math.cos(tl * 1.9) * 0.6, 0.0))])

# ---- the belief: every line circled
EP.shot('belief', lines=['p2', 't1'], pre=0.4, post=0.7, set='store', music='playful',
        cam=move((540, 1300, 1.0), (520, 1330, 1.1)),
        actors=[Actor('pappu', 'stand', at=(300, 1900), scale=1.0, arms='give', hold='paper', expr='joy', look=(0.6, -0.1), turn=0.25,
                      jump=lambda tl, d: 0.12 * max(0, math.sin(tl * 6)) if tl < 2.5 else 0),
                Actor('tara', 'stand', at=(800, 1890), scale=0.95, arms='book', book=True, expr='curious', look=(-0.8, -0.2),
                      turn=-0.3, tilt=0.06),
                Actor('kaalu', 'sit', at=(760, 1560), scale=0.7, glasses=1.0, smile=0.3, look=(-0.6, 0.0), front=True)])

# ---- Kaalu's Lab: the Gully Personality Test
EP.shot('lab_test', lines=['k2'], pre=1.0, post=1.0, board='gstall', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('stall', dur=3.4, set='courtyard', music='playful', cam=move((540, 1350, 1.0), (540, 1360, 1.06)), sfx=[(0.3, 'pop')],
        props_front=[('stall', 560, 1700, 1.0)],
        actors=[Actor('tara', 'stand', at=(560, 1560), scale=0.85, arms='wave', expr='joy', look=(0.0, 0.1)),
                Actor('lallan', 'stand', at=(150, 1900), scale=0.8, arms='hips', expr='curious', look=(0.6, -0.2), turn=0.3),
                Actor('aunty', 'stand', at=(940, 1900), scale=0.8, arms='relax', expr='curious', look=(-0.6, -0.2), turn=-0.3)])
EP.shot('letter', lines=['k3'], pre=0.6, post=1.0, set='table', fx=letter_fx, music='calm', sfx=[(0.2, 'rustle')],
        cam=move((540, 1080, 1.0), (540, 1080, 1.06)))
EP.shot('lab_score', lines=['k4'], pre=0.4, post=1.2, board='gscore', k=FILL, sfx=[(0.4, 'chalk')], music='playful',
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- the reveal: twenty identical letters
CROWD_BACK = [('lallan', 140, 'shock'), ('uncle', 400, 'shock'), ('bunty', 680, 'shock'), ('aunty', 940, 'shock')]
EP.shot('reveal', lines=['t2', 'k4b', 'p3'], pre=1.0, gap=1.0, post=1.6, set='courtyard', music='reveal', cam=fixed(540, 960, 1.0),
        sfx=[(0.6, 'pop'), (2.6, 'stamp')],
        fx=letters_fx(0.4),
        actors=[Actor(c, 'stand', at=(x, 1700), scale=0.62, arms=lambda tl, d: 'cover_eyes' if 3.2 < tl < 4.4 else ('up' if tl > 4.4 else 'relax'),
                      expr=lambda tl, d, e=e: e if tl < 4.0 else 'joy', look=(0, -0.3),
                      jump=lambda tl, d: 0.1 * max(0, math.sin(tl * 9)) if tl > 4.6 else 0) for c, x, e in CROWD_BACK] +
               [Actor('pappu', 'stand', at=(180, 1910), scale=0.78, arms='give', hold='paper', expr=lambda tl, d: 'shock' if tl < LT('reveal', 'p3', 0.5) else 'worried',
                      look=(0.6, -0.1), turn=0.3),
                Actor('dadi', 'stand', at=(430, 1910), scale=0.76, arms='give', hold='paper', expr='happy', look=(-0.4, -0.1), turn=-0.1),
                Actor('meher', 'stand', at=(680, 1910), scale=0.72, arms='cheer', expr='joy', look=(0.3, -0.2)),
                Actor('tara', 'stand', at=(920, 1910), scale=0.74, arms='point_up', book=True, expr='joy', look=(-0.6, -0.3), turn=-0.3)])

# ---- the science
EP.shot('lab_forer', lines=['k5', 'k6'], pre=0.6, post=1.2, board='forer', k=FILL, flash=0.3, music='playful',
        card='The Barnum effect: vague statements feel personal',
        sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_blind', lines=['k7'], pre=0.4, post=1.2, board='blind', k=FILL, sfx=[(0.4, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why do people believe it? Dadi and Tara under the night sky
EP.shot('dadi', lines=['d1'], pre=0.8, post=0.6, set='roofnight', tod='night', music='calm', fade=True,
        cam=move((540, 1300, 1.0), (540, 1200, 1.08)),
        actors=[Actor('dadi', 'stand', at=(380, 1880), scale=0.95, arms='point_up', expr='kind', look=(0.3, -0.8), turn=0.2),
                Actor('tara', 'stand', at=(720, 1890), scale=0.85, arms='book', book=True, expr='curious', look=(-0.2, -0.8), turn=-0.2)])
EP.shot('lab_sky', lines=['k8', 'k9'], pre=0.5, post=1.2, board='skyuse', k=FILL, flash=0.3, music='calm',
        card='Stars → calendars, navigation → astronomy',
        sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- the finale: a borrowed telescope on the roof
EP.shot('scope', dur=3.6, set='roofnight', tod='night', music='finale', cam=move((540, 1300, 0.95), (600, 1330, 1.1)),
        props_front=[('telescope', 640, 1820, 1.1)],
        actors=[Actor('pappu', 'stand', at=(820, 1900), scale=0.95, arms='grip', expr='curious', look=(-0.6, -0.4), turn=-0.3, lean=0.2),
                Actor('tara', 'stand', at=(260, 1900), scale=0.85, arms='point_up', book=True, expr='joy', look=(0.6, -0.5), turn=0.3),
                Actor('kaalu', 'sit', at=(470, 1560), scale=0.6, glasses=1.0, smile=0.5, look=(0.4, -0.4))])
EP.shot('saturn', lines=['p4'], pre=1.4, post=0.6, set='tablenight', fx=saturn_fx, music='finale', sfx=[(0.3, 'ting')],
        cam=fixed(540, 960, 1.0))
EP.shot('wow', lines=['t3'], pre=0.3, post=1.0, set='roofnight', tod='night', music='finale', cam=fixed(540, 1330, 0.95),
        props_front=[('telescope', 640, 1820, 1.1)],
        actors=[Actor('pappu', 'stand', at=(820, 1900), scale=0.95, arms='up', expr='joy', look=(-0.4, -0.3), turn=-0.3,
                      jump=lambda tl, d: 0.25 * max(0, math.sin(tl * 6))),
                Actor('tara', 'stand', at=(260, 1900), scale=0.85, arms='cheer', book=True, expr='joy', look=(0.6, -0.3), turn=0.3),
                Actor('kaalu', 'sit', at=(470, 1560), scale=0.6, glasses=1.0, smile=0.6, look=(0.4, -0.2))])

# ---- Season 3 recap: thirty rules as a cat-shaped constellation, the whole cast waving
EP.shot('recap', lines=['k10'], pre=4.6, post=2.0, set='roofnight', tod='night', music='wise', cam=fixed(540, 960, 1.0),
        sfx=[(0.6, 'chalk'), (3.0, 'ting')],
        fx=both(_sky_dim, constellation(0.4, 4.2), owl_at(lambda tl, d: (1000, 1440, 0.5), eye=1.0, wings=lambda tl, d: 0.5 + 0.5 * math.sin(tl * 4) if tl > 4.5 else 0.0)),
        actors=[Actor('lallan', 'stand', at=(90, 1930), scale=0.55, arms='wave', wave=1.0, expr='happy', look=(0.3, -0.2)),
                Actor('bunty', 'stand', at=(230, 1930), scale=0.55, arms='cheer', expr='joy', look=(0.3, -0.2)),
                Actor('dadi', 'stand', at=(370, 1930), scale=0.58, arms='wave', wave=1.0, expr='kind', look=(0.2, -0.2)),
                Actor('pappu', 'stand', at=(510, 1930), scale=0.6, arms='wave', wave=1.0, expr='joy', look=(0.1, -0.2)),
                Actor('tara', 'stand', at=(660, 1930), scale=0.58, arms='wave', wave=1.0, book=True, expr='joy', look=(-0.1, -0.2)),
                Actor('meher', 'stand', at=(800, 1930), scale=0.56, arms='wave', wave=1.0, expr='joy', look=(-0.2, -0.2)),
                Actor('kaalu', 'sit', at=(950, 1930), scale=0.55, glasses=1.0, smile=0.6, look=(-0.3, -0.2))])

# ---- Kaalu's Rule
EP.shot('end', lines=['k11', 'k12'], pre=0.8, post=3.0, set='roofnight', tod='night', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        fx=constellation(-20, -19, title=False),
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
