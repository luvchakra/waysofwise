"""The Ways of Superstitions, Season 2, Episode 20 (Season 2 finale): Forwarded Many Times (viral WhatsApp forwards).

Everything new for this episode (the phone close-up of the forward, the Fact-Check Desk, rope on the charpai,
the countdown clock, four Lab boards plus the lateral-reading and season-recap boards, new SFX and Hindi words) is
registered from this file at import time, so the shared framework stays untouched.
"""
import math
import numpy as np
from wos.engine import *
from wos import scisets, hindi, score
from wos.scisets import chalk_line, ctext, CHALK, _rng, _text
from wos.people import PEOPLE, PAPPU

hindi.WORDS.update({'charpai': 'चारपाई'})


# ---------------------------------------------------------------- new SFX: phone buzz, clock tick, typing taps
_sfx_orig = score.Mix.sfx_at


def _sfx(self, t, name):
    SR = score.SR
    if name == 'buzz':        # phone vibrating twice
        for k in range(2):
            m = int(0.35 * SR); tm = np.arange(m) / SR
            sg = np.sign(np.sin(2 * np.pi * 150 * tm)) * score.adsr(m, 0.01, 0.1, 0.9, 0.05)
            self.add(self.sfx, t + k * 0.5, score.lp(sg, 900), 0.05)
    elif name == 'tick':      # one clock tick
        m = int(0.06 * SR); tm = np.arange(m) / SR
        self.add(self.sfx, t, np.sin(2 * np.pi * 2400 * tm) * np.exp(-tm * 90) + score.lp(self.rng.standard_normal(m), 4000) * np.exp(-tm * 120) * 0.4, 0.12)
    elif name == 'typing':    # a burst of soft keyboard taps, about 2 s
        for k in range(14):
            m = int(0.04 * SR); tm = np.arange(m) / SR
            self.add(self.sfx, t + k * 0.14 + self.rng.uniform(0, 0.05), score.lp(self.rng.standard_normal(m), 3000) * np.exp(-tm * 110), 0.08)
    else:
        _sfx_orig(self, t, name)


score.Mix.sfx_at = _sfx

YEL, BLU, RED, GRN = (0.98, 0.86, 0.45), (0.6, 0.85, 0.95), (1, 0.6, 0.5), (0.6, 0.95, 0.6)
BOLD = cairo.FONT_WEIGHT_BOLD


def _rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def _heart(ctx, x, y, r, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(r / 20, r / 20)
    ctx.move_to(0, 14); ctx.curve_to(-26, -4, -14, -24, 0, -10); ctx.curve_to(14, -24, 26, -4, 0, 14)
    ctx.restore(); setc(ctx, col); ctx.fill()


def _fwd_arrows(ctx, x, y, col, n=2):
    for i in range(n):
        ctx.move_to(x + i * 16, y - 10); ctx.line_to(x + 12 + i * 16, y); ctx.line_to(x + i * 16, y + 10)
    setc(ctx, col); ctx.set_line_width(3); ctx.stroke()


# ================================================================ the phone close-up (the forward, then Pappu's reply)
def phone_set(ctx, t, **kw):
    ctx.rectangle(-600, -800, W + 1200, H + 1600)
    ctx.set_source(rad_grad(540, 1300, 50, 1600, [(0, '#2e3460'), (1, '#0d1024')]))
    ctx.fill()
    for (bx, by, br) in ((180, 500, 120), (930, 820, 90), (820, 1750, 140)):
        ctx.set_source(rad_grad(bx, by, 1, br, [(0, (1, 0.8, 0.5, 0.18)), (1, (1, 0.8, 0.5, 0))]))
        ctx.paint()


scisets.SETS['phone'] = (phone_set, None)


def _phone_frame(ctx, tl, tg, title='FAMILY', members='47 members'):
    pw, ph = 300, 520
    ctx.set_source(rad_grad(0, 0, 100, 700, [(0, (0.6, 0.85, 1, 0.25)), (1, (0.6, 0.85, 1, 0))]))
    ctx.arc(0, 0, 700, 0, 2 * math.pi); ctx.fill()
    _rrect(ctx, -pw, -ph, 2 * pw, 2 * ph, 60)
    fill_stroke(ctx, '#1b1b22', 8, LINE)
    _rrect(ctx, -pw + 22, -ph + 60, 2 * pw - 44, 2 * ph - 110, 20)
    setc(ctx, '#e9e2d6'); ctx.fill()
    ctx.rectangle(-pw + 22, -ph + 60, 2 * pw - 44, 110)
    setc(ctx, '#2f7d6d'); ctx.fill()
    ellipse(ctx, -pw + 90, -ph + 115, 34, 34); setc(ctx, '#f0c36a'); ctx.fill()
    _text(ctx, title, -pw + 140, -ph + 112, 40, (1, 1, 1), font='Kalam', anchor='l', weight=BOLD)
    _heart(ctx, -pw + 300, -ph + 98, 18, (0.95, 0.25, 0.3))
    _text(ctx, members, -pw + 140, -ph + 152, 26, (0.85, 0.95, 0.9), font='Kalam', anchor='l')
    # unread badge counting up
    n = 47 + int(max(0, tl) * 9)
    ellipse(ctx, pw - 70, -ph + 115, 34, 30); setc(ctx, (0.2, 0.8, 0.4)); ctx.fill()
    _text(ctx, str(min(n, 999)), pw - 70, -ph + 126, 28, (1, 1, 1), font='Kalam', weight=BOLD)
    return pw, ph


def forward_fx(ctx, tl, tg, d):
    bob = 6 * math.sin(tg * 1.3) + 5 * math.sin(tg * 41) * (1 if (tl % 2.0) < 0.35 else 0)   # buzzing
    ctx.save()
    ctx.translate(540, 1160 + bob)
    ctx.rotate(-0.04)
    pw, ph = _phone_frame(ctx, tl, tg)
    bx0, by0 = -pw + 50, -ph + 200
    _rrect(ctx, bx0, by0, 2 * pw - 100, 760, 24)
    fill_stroke(ctx, '#fffdf7', 3, (0.6, 0.6, 0.6))
    _fwd_arrows(ctx, bx0 + 30, by0 + 38, (0.5, 0.5, 0.5))
    _text(ctx, 'Forwarded many times', bx0 + 70, by0 + 48, 28, (0.45, 0.45, 0.45), font='Kalam', anchor='l', weight=BOLD)
    rows = [('NASA CONFIRMS!!!', (0.85, 0.1, 0.1), 52, 0.3),
            ('Tonight 9:42 pm', (0.1, 0.1, 0.1), 44, 0.9),
            ('GRAVITY OFF', (0.85, 0.1, 0.1), 58, 1.5),
            ('for 5 minutes!!!', (0.1, 0.1, 0.1), 44, 1.9),
            ('Rare planet alignment', (0.25, 0.25, 0.3), 36, 2.6),
            ('Tie down everything!!', (0.25, 0.25, 0.3), 36, 3.0),
            ('Forward to 10 people', (0.75, 0.2, 0.1), 40, 3.6),
            ('or BAD LUCK!!', (0.75, 0.2, 0.1), 44, 3.9)]
    y = by0 + 130
    for txt, col, sz, ts in rows:
        a = smooth((tl - ts) / 0.3)
        if a > 0.01:
            _text(ctx, txt, 0, y, sz, col, font='Kalam', weight=BOLD, alpha=a)
        y += sz * 1.45
    # a tiny "planets" photo at the bottom of the bubble
    a = smooth((tl - 2.2) / 0.3)
    if a > 0.01:
        ctx.rectangle(-180, by0 + 560, 360, 170); setc(ctx, (0.05, 0.05, 0.15, a)); ctx.fill()
        for i, col in enumerate(((0.9, 0.6, 0.3), (0.5, 0.7, 1.0), (0.9, 0.8, 0.5), (0.8, 0.4, 0.3), (0.7, 0.7, 0.9))):
            ellipse(ctx, -140 + i * 70, by0 + 645 - 10 * math.sin(i), 18 + 6 * (i % 2), 18 + 6 * (i % 2)); setc(ctx, col + (a,)); ctx.fill()
    ctx.restore()
    ellipse(ctx, 840, 1400 + bob, 70, 110)
    fill_stroke(ctx, PAPPU['skin'], 5, LINE)


def reply_fx(ctx, tl, tg, d):
    bob = 5 * math.sin(tg * 1.3)
    ctx.save()
    ctx.translate(540, 1160 + bob)
    ctx.rotate(0.03)
    pw, ph = _phone_frame(ctx, 0, tg)
    # the old forward, greyed, struck out
    bx0, by0 = -pw + 50, -ph + 200
    _rrect(ctx, bx0, by0, 2 * pw - 140, 200, 20); fill_stroke(ctx, '#f4f1ea', 3, (0.7, 0.7, 0.7))
    _text(ctx, 'NASA CONFIRMS!!!', bx0 + 30, by0 + 70, 40, (0.6, 0.45, 0.45), font='Kalam', anchor='l', weight=BOLD)
    _text(ctx, 'GRAVITY OFF 9:42...', bx0 + 30, by0 + 130, 36, (0.6, 0.6, 0.6), font='Kalam', anchor='l', weight=BOLD)
    k = smooth((tl - 0.3) / 0.4)
    chalk_line(ctx, [(bx0 + 20, by0 + 100), (bx0 + 2 * pw - 160, by0 + 80)], k, 7, (0.85, 0.15, 0.15), 0.9)
    # Pappu's own message, typed out
    msg = ['Family, I checked', 'the source. FAKE.', 'nasa.gov: no such news.', 'Please don\'t forward.']
    total = sum(len(m) for m in msg)
    shown = int(total * min(1.0, max(0.0, (tl - 0.6) / max(d * 0.55, 1.0))))
    by1 = by0 + 260
    _rrect(ctx, -pw + 90, by1, 2 * pw - 130, 330, 22); fill_stroke(ctx, '#d8f5c4', 3, (0.5, 0.7, 0.45))
    y, used = by1 + 70, 0
    for m in msg:
        part = m[:max(0, shown - used)]
        used += len(m)
        if part:
            _text(ctx, part, -pw + 120, y, 38 if m != msg[2] else 32, (0.12, 0.2, 0.1) if m != msg[2] else (0.1, 0.35, 0.7),
                  font='Kalam', anchor='l', weight=BOLD)
        y += 66
    if shown >= total:
        _text(ctx, 'Sent - Pappu', pw - 60, by1 + 312, 24, (0.35, 0.5, 0.35), font='Kalam', anchor='r')
        # replies with folded hands / thumbs
        a = smooth((tl - d * 0.7) / 0.4)
        for i, (who, txt) in enumerate((('Dadi', 'Shabash beta!'), ('Bua', 'Thank you! Deleted.'))):
            yy = by1 + 380 + i * 120
            _rrect(ctx, -pw + 50, yy, 2 * pw - 180, 100, 18); fill_stroke(ctx, (1, 1, 0.98, a), 3, (0.7, 0.7, 0.7, a))
            _text(ctx, who, -pw + 80, yy + 36, 26, (0.2, 0.5, 0.4), font='Kalam', anchor='l', weight=BOLD, alpha=a)
            _text(ctx, txt, -pw + 80, yy + 78, 34, (0.15, 0.15, 0.15), font='Kalam', anchor='l', weight=BOLD, alpha=a)
    ctx.restore()
    ellipse(ctx, 240, 1420 + bob, 70, 110)
    fill_stroke(ctx, PAPPU['skin'], 5, LINE)


# ================================================================ rooftop props
def tulsi_pot(ctx, x, y, sc=1.0, t=0.0, **kw):
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    poly(ctx, [(-60, -80), (60, -80), (45, 30), (-45, 30)])
    fill_stroke(ctx, '#b4583a', 5, LINE)
    ctx.rectangle(-66, -92, 132, 20); fill_stroke(ctx, '#c96a48', 4, LINE)
    for i in range(9):
        a = -math.pi / 2 + (i - 4) * 0.22
        L = 70 + 20 * math.sin(i * 1.7)
        ctx.move_to(0, -90); ctx.line_to(math.cos(a) * L * 0.9, -90 + math.sin(a) * L)
        setc(ctx, '#3f6b2c'); ctx.set_line_width(5); ctx.stroke()
        ellipse(ctx, math.cos(a) * L * 0.9, -90 + math.sin(a) * L + 2 * math.sin(t * 2 + i), 14, 9); setc(ctx, '#5f9a3c'); ctx.fill()
    ctx.restore()


def desk(ctx, x, y, sc=1.0, t=0.0, **kw):
    """Tara's folding table with the hand-lettered sign."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    for lx in (-230, 230):
        ctx.move_to(lx, 0); ctx.line_to(lx - 20 * (1 if lx < 0 else -1), 200)
        setc(ctx, '#5a3a22'); ctx.set_line_width(14); ctx.stroke()
    ctx.rectangle(-280, -30, 560, 40); fill_stroke(ctx, '#a0703f', 5, LINE)
    # cloth front with the sign
    ctx.rectangle(-270, 10, 540, 150); fill_stroke(ctx, '#f3ead2', 4, LINE)
    _text(ctx, 'GULLY NO. 7', 0, 62, 44, (0.15, 0.25, 0.55), font='Kalam', weight=BOLD)
    _text(ctx, 'FACT-CHECK DESK', 0, 122, 52, (0.8, 0.2, 0.15), font='Kalam', weight=BOLD)
    # magnifying glass and a laptop-ish notebook on top
    ctx.rectangle(60, -90, 150, 60); fill_stroke(ctx, '#3a3f4a', 4, LINE)
    ctx.rectangle(70, -82, 130, 44); setc(ctx, '#8fd0f0'); ctx.fill()
    ctx.arc(-150, -60, 30, 0, 2 * math.pi); fill_stroke(ctx, (0.85, 0.95, 1, 0.6), 6, LINE)
    ctx.move_to(-128, -38); ctx.line_to(-90, -2); setc(ctx, LINE); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()


PROPS.update(tulsi=tulsi_pot, desk=desk)


def ropes(k_fn, which=(0, 1, 2, 3)):
    """Ropes from the charpai to the water-tank legs. k_fn(tl, d) -> 1 tied, 0 untied."""
    R = (((250, 1540), (60, 1300), 30), ((690, 1540), (1020, 1300), 30), ((260, 1680), (700, 1660), -60),
         ((300, 1600), (660, 1720), 50))

    def f(ctx, tl, tg, d):
        k = V(k_fn, tl, d)
        if k < 0.01:
            return
        for (a, b, sag) in [R[i] for i in which]:
            ctx.move_to(*a)
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag
            ctx.curve_to(lerp(a[0], mx, 0.6), lerp(a[1], my, 0.6), lerp(b[0], mx, 0.6), lerp(b[1], my, 0.6), *b)
            setc(ctx, (0.84, 0.72, 0.45, k)); ctx.set_line_width(9); ctx.stroke_preserve()
            setc(ctx, (0.45, 0.32, 0.18, 0.6 * k)); ctx.set_line_width(2); ctx.set_dash([10, 8]); ctx.stroke(); ctx.set_dash([])
    return f


def phone_hand(ctx, hands, s, lw, t):
    hx, hy = hands[1]
    ctx.save(); ctx.translate(hx, hy - 20 * s); ctx.rotate(-0.15); ctx.scale(s * 1.2, s * 1.2)
    ctx.rectangle(-22, -44, 44, 88); fill_stroke(ctx, '#2b2f36', 4, LINE)
    ctx.rectangle(-17, -36, 34, 68); setc(ctx, '#7fc4e8'); ctx.fill()
    ctx.restore()


PHONE = lambda tl, d: phone_hand


def clock_fx(t_hit_fn):
    """The countdown: a big digital clock card; at t_hit it reads 9:42 and the verdict appears."""
    def f(ctx, tl, tg, d):
        t_hit = t_hit_fn()
        ctx.save(); ctx.identity_matrix()
        sec = 57 + int(max(0, tl - (t_hit - 3.0)))
        txt = '9:41:%02d' % min(sec, 59) if tl < t_hit else '9:42:%02d' % min(int(tl - t_hit), 59)
        x, y = 540, 1560
        _rrect(ctx, x - 230, y - 80, 460, 140, 24); fill_stroke(ctx, (0.05, 0.06, 0.1, 0.85), 5, (0.4, 0.9, 0.6))
        _text(ctx, txt, x, y + 30, 92, (0.5, 1, 0.6) if tl >= t_hit else (1, 0.85, 0.4), font='Kalam', weight=BOLD)
        a = smooth((tl - t_hit - 1.2) / 0.5)
        if a > 0.01:
            _text(ctx, '9:42 pm · Gravity: still on', 540, 1740, 60, (1, 0.95, 0.85), font='Kalam', weight=BOLD, alpha=a, outline=(0.1, 0.05, 0.04))
        ctx.restore()
        # a paper fluttering down, normally
        k = (tl - t_hit - 0.4) / 3.0
        if 0 < k < 1:
            px = 640 + 60 * math.sin(k * 9)
            py = 900 + k * 800
            ctx.save(); ctx.translate(px, py); ctx.rotate(0.5 * math.sin(k * 9))
            ctx.rectangle(-40, -28, 80, 56); fill_stroke(ctx, '#fbf6ea', 3, LINE)
            for j in range(3):
                ctx.move_to(-28, -12 + j * 12); ctx.line_to(28, -12 + j * 12)
            setc(ctx, (0.5, 0.5, 0.6)); ctx.set_line_width(2); ctx.stroke()
            ctx.restore()
    return f


RULES = [('11', 'Keep the advice, drop the scary story'), ('12', 'Check the boring explanation first'),
         ('13', "Good manners don't need scary stories"), ('14', 'Rituals calm you. Practice teaches you'),
         ('15', "Can't be checked? Can't be trusted"), ('16', 'Ask what could change the result'),
         ('17', "Old isn't automatically safe"), ('18', 'Ask how it would even work'),
         ('19', 'Streaks happen. Check bigger numbers'), ('20', 'Before you forward, find the source')]


def tank_rules(t0, t1):
    """Season 2's rules chalked onto the water tank, one by one."""
    def f(ctx, tl, tg, d):
        for i, (n, txt) in enumerate(RULES):
            a = smooth((tl - t0 - (t1 - t0) * i / len(RULES)) / 0.4)
            if a <= 0.01:
                continue
            y = 680 + i * 68
            col = YEL if n == '20' else CHALK
            ctext(ctx, '#' + n, 195, y, 36, a, col=col, anchor='l')
            ctext(ctx, txt, 290, y, 33 if n != '20' else 35, a, col=col, anchor='l')
    return f


def title_rules(ctx, tl, tg, d):
    ctext(ctx, "SEASON 2 · KAALU'S RULES", 540, 625, 46, smooth(tl / 0.6), col=YEL)


def both(*fs):
    def f(ctx, tl, tg, d):
        for g in fs:
            g(ctx, tl, tg, d)
    return f


scisets.SETS['roofnight'] = (lambda ctx, t, **kw: scisets.rooftop(ctx, t, tod='night', **kw), None)


# ================================================================ Kaalu's Lab boards: the Fact-Check Desk checklist
def _check(ctx, x, y, a, col=GRN):
    chalk_line(ctx, [(x - 22, y), (x - 4, y + 20), (x + 30, y - 26)], a, 9, col)


def _header(ctx, k, n, title):
    ctext(ctx, 'FACT-CHECK DESK', 540, 400, 44, smooth(k * 6), col=YEL)
    for i in range(4):
        x = 360 + i * 120
        done = i < n - 1
        cur = i == n - 1
        ctx.new_sub_path(); ctx.arc(x, 470, 34, 0, 2 * math.pi)
        setc(ctx, (CHALK if cur else (0.7, 0.7, 0.65)) + (0.9 * smooth(k * 6),)); ctx.set_line_width(5); ctx.stroke()
        if done:
            _check(ctx, x, 470, smooth(k * 6))
        else:
            ctext(ctx, str(i + 1), x, 486, 40, smooth(k * 6), col=CHALK if cur else (0.7, 0.7, 0.65))
    ctext(ctx, title, 540, 590, 62, smooth(k * 6 - 0.3))


def board_source(ctx, t, k):
    _header(ctx, k, 1, 'WHO SAID IT?')
    a = smooth(k * 6 - 0.8)
    # a browser window
    chalk_line(ctx, [(150, 680), (930, 680), (930, 1240), (150, 1240), (150, 680)], a, 6)
    chalk_line(ctx, [(150, 750), (930, 750)], a, 5)
    for i in range(3):
        _c = smooth(k * 6 - 0.8)
        ctx.new_sub_path(); ctx.arc(190 + i * 36, 715, 10, 0, 2 * math.pi); setc(ctx, (RED, YEL, GRN)[i] + (0.9 * _c,)); ctx.fill()
    ctext(ctx, 'nasa.gov', 560, 730, 40, a, col=BLU)
    b = smooth(k * 6 - 1.4)
    chalk_line(ctx, [(220, 800), (860, 800), (860, 880), (220, 880), (220, 800)], b, 5)
    ctext(ctx, 'search: gravity off tonight', 540, 856, 38, b)
    c = smooth(k * 6 - 2.4)
    ctext(ctx, '0 results', 540, 1010, 80, c, col=RED)
    ctext(ctx, 'no such news', 540, 1120, 50, smooth(k * 6 - 3.0))
    ctext(ctx, 'Find the source', 540, 1420, 66, smooth(k * 6 - 3.8), col=YEL)
    _check(ctx, 830, 1400, smooth(k * 6 - 4.3))


def board_photo(ctx, t, k):
    _header(ctx, k, 2, 'CHECK THE PICTURE')
    a = smooth(k * 6 - 0.6)
    # the scary planets photo
    chalk_line(ctx, [(150, 700), (520, 700), (520, 980), (150, 980), (150, 700)], a, 6)
    for i in range(5):
        ctx.new_sub_path(); ctx.arc(190 + i * 75, 840 - 12 * math.sin(i), 20 + 6 * (i % 2), 0, 2 * math.pi)
        setc(ctx, CHALK + (0.8 * a,)); ctx.set_line_width(5); ctx.stroke()
    # reverse image search arrow + magnifier
    b = smooth(k * 6 - 1.6)
    chalk_line(ctx, [(560, 840), (700, 840)], b, 8, BLU)
    chalk_line(ctx, [(680, 815), (705, 840), (680, 865)], b, 8, BLU)
    ctx.new_sub_path(); ctx.arc(820, 820, 70, 0, 2 * math.pi * min(b, 1)); setc(ctx, BLU + (0.9 * b,)); ctx.set_line_width(8); ctx.stroke()
    chalk_line(ctx, [(870, 870), (930, 930)], b, 14, BLU)
    ctext(ctx, 'reverse image search', 540, 1060, 46, b, col=BLU)
    # found it: a film poster
    c = smooth(k * 6 - 2.6)
    chalk_line(ctx, [(330, 1120), (750, 1120), (750, 1460), (330, 1460), (330, 1120)], c, 6, YEL)
    ctext(ctx, 'PLANET PANIC', 540, 1210, 50, c, col=YEL)
    ctext(ctx, 'a sci-fi movie', 540, 1290, 40, c)
    ctext(ctx, '(2014)', 540, 1360, 44, c, col=YEL)
    ctext(ctx, 'old photo, new lie', 540, 1580, 58, smooth(k * 6 - 3.8), col=RED)


def board_pull(ctx, t, k):
    _header(ctx, k, 3, 'HOW WOULD IT WORK?')
    a = smooth(k * 5 - 0.6)
    ex, ey = 200, 1000
    ctx.new_sub_path(); ctx.arc(ex, ey, 70, 0, 2 * math.pi * min(a, 1)); setc(ctx, BLU + (0.9 * a,)); ctx.set_line_width(7); ctx.stroke()
    ctext(ctx, 'Earth', ex, ey + 125, 40, a, col=BLU)
    # planets in a line, far away, with tiny arrows
    b = smooth(k * 5 - 1.3)
    for i, r in enumerate((16, 22, 34, 28)):
        x = 520 + i * 115
        ctx.new_sub_path(); ctx.arc(x, 760, r, 0, 2 * math.pi); setc(ctx, CHALK + (0.85 * b,)); ctx.set_line_width(5); ctx.stroke()
    chalk_line(ctx, [(470, 760), (900, 760)], b, 2, CHALK, 0.4)
    ctext(ctx, 'planets in a line', 690, 680, 40, b)
    chalk_line(ctx, [(330, 930), (355, 920)], b, 4, CHALK)
    ctext(ctx, 'tiny tug', 420, 880, 36, b)
    # the Moon, close, with a big arrow
    c = smooth(k * 5 - 2.6)
    mx, my = 520, 1230
    ctx.new_sub_path(); ctx.arc(mx, my, 40, 0, 2 * math.pi); setc(ctx, YEL + (0.9 * c,)); ctx.set_line_width(6); ctx.stroke()
    chalk_line(ctx, [(275, 1060), (460, 1195)], c, 12, YEL)
    chalk_line(ctx, [(420, 1200), (465, 1198), (455, 1155)], c, 10, YEL)
    ctext(ctx, 'Moon', mx + 110, my + 15, 44, c, col=YEL)
    ctext(ctx, 'over 10,000x', 760, 1330, 46, c, col=YEL)
    ctext(ctx, 'stronger pull', 760, 1390, 40, c, col=YEL)
    ctext(ctx, 'every day... nobody floats', 540, 1590, 52, smooth(k * 5 - 3.8), col=GRN)


def board_chain(ctx, t, k):
    _header(ctx, k, 4, 'FORWARD OR BAD LUCK?')
    a = smooth(k * 6 - 0.6)
    # 1 -> 10 -> 100 -> 1000 tree
    ctext(ctx, '1', 540, 720, 56, a)
    rows = [(10, 820), (100, 940), (1000, 1060)]
    for i, (n, y) in enumerate(rows):
        b = smooth(k * 6 - 1.0 - i * 0.5)
        cnt = 3 + i * 2
        for j in range(cnt):
            x = 540 + (j - (cnt - 1) / 2) * (420 / max(cnt - 1, 1) + i * 25)
            chalk_line(ctx, [(540 if i == 0 else x * 0.85 + 81, y - 80), (x, y - 30)], b, 3, CHALK, 0.6)
            ctx.new_sub_path(); ctx.arc(x, y, 12, 0, 2 * math.pi); setc(ctx, CHALK + (0.8 * b,)); ctx.fill()
        ctext(ctx, f'{n:,}', 900, y + 14, 40, b, col=YEL)
    ctext(ctx, 'scary + urgent + "share now"', 540, 1200, 44, smooth(k * 6 - 2.6))
    # the stamp
    c = smooth((k * 6 - 3.3) / 0.25)
    if c > 0.01:
        ctx.save(); ctx.translate(540, 1420); ctx.rotate(-0.12); sc = 1.5 - 0.5 * c; ctx.scale(sc, sc)
        _rrect(ctx, -310, -80, 620, 160, 18); setc(ctx, (0.95, 0.35, 0.3, 0.9 * c)); ctx.set_line_width(10); ctx.stroke()
        _text(ctx, 'CHAIN LETTER', 0, 26, 82, (0.95, 0.35, 0.3), font='Kalam', weight=BOLD, alpha=c)
        ctx.restore()
    ctext(ctx, 'same trick, new phone', 540, 1620, 50, smooth(k * 6 - 4.4), col=BLU)


def board_sideways(ctx, t, k):
    ctext(ctx, 'READ SIDEWAYS', 540, 420, 66, smooth(k * 6))
    a = smooth(k * 6 - 0.5)
    # the message, in the middle
    chalk_line(ctx, [(390, 700), (690, 700), (690, 1100), (390, 1100), (390, 700)], a, 6, RED)
    ctext(ctx, 'THE', 540, 800, 40, a, col=RED)
    ctext(ctx, 'FORWARD', 540, 860, 44, a, col=RED)
    for j in range(4):
        chalk_line(ctx, [(420, 930 + j * 40), (660, 930 + j * 40)], a, 3, CHALK, 0.5)
    # step out sideways to check who is behind it
    tabs = [('Who sent it first?', 200, 640), ('Who made it?', 880, 640), ('Fact-checkers say?', 200, 1240),
            ('Official site?', 880, 1240)]
    for i, (txt, x, y) in enumerate(tabs):
        b = smooth(k * 6 - 1.3 - i * 0.5)
        sx = 390 if x < 540 else 690
        sy = 760 if y < 900 else 1040
        chalk_line(ctx, [(sx, sy), (x + (90 if x < 540 else -90), y + (40 if y < 900 else -40))], b, 6, YEL)
        ctext(ctx, txt, x, y, 38, b, col=YEL)
    ctext(ctx, 'check WHO is behind it', 540, 1450, 54, smooth(k * 6 - 3.6), col=GRN)
    ctext(ctx, 'before you read on', 540, 1530, 50, smooth(k * 6 - 4.0), col=GRN)


scisets.BOARDS.update(source=board_source, photo=board_photo, pull=board_pull, chain=board_chain, sideways=board_sideways)

# ================================================================ episode
EP = Episode(
    id='wos20', title="Will Gravity Switch Off Tonight?", subtitle='The Ways of Superstitions · Episode 20',
    nugget="Hold on to your sofa! Or... just check first.",
    nugget_sub="Kaalu's Rule #20. Scary, urgent and from someone you love is exactly when to check.",
    source='', tod='dusk', rain=False, seed=20,
    quotes=[("The Moon's tidal pull on Earth is more than 10,000 times stronger than any planet's, even Venus at its closest.",
             "Tidal force falls with the cube of distance; NASA planetary fact sheets"),
            ("Professional fact-checkers read laterally: they leave a page to find out who is behind it before reading on.",
             "S. Wineburg & S. McGrew, Stanford History Education Group, 2019")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Ten rules, one question: "How do we know?" Thank you for testing with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu', "[shock]Arre baap re! Gravity is switching off tonight! [excited]Tie everything down! Dadi, hold the tulsi!"),
    ('k1', 'kaalu', "[sarcastic]I'm a cat. I land on my feet. [sure]Even in space."),
    ('p2', 'pappu', "[excited]It says NASA! [sure]It has three exclamation marks! It must be true!"),
    ('t1', 'tara', "[curious]Hmm... Chacha? [question]How do we know?"),
    ('k2', 'kaalu', "[sure]Welcome to the Gully Number Seven Fact-Check Desk. [neutral]Step one: who actually said it?"),
    ('k3', 'kaalu', "NASA's own website... [sarcastic]nothing. Not one word about gravity taking a holiday."),
    ('k4', 'kaalu', "Step two: the photo. [surprised]A reverse image search finds it... in an old sci-fi movie!"),
    ('k5', 'kaalu', "Step three: how would it even work? [sure]Planets lining up barely tug on Earth at all."),
    ('k6', 'kaalu', "The Moon pulls on us far more, every single day. [sarcastic]And nobody floats."),
    ('k7', 'kaalu', "Step four: forward to ten people, or bad luck? [sure]That's a chain letter. Same trick, new phone."),
    ('d1', 'dadi', "[kind]Arre beta, Uncle sends it because he cares about us. [sure]He's not lying. He's worried."),
    ('k8', 'kaalu', "Forwards spread because they're scary, urgent, and come from people we trust."),
    ('k9', 'kaalu', "So fact-checkers read sideways. [sure]They leave the message and check who's behind it, before believing a word."),
    ('p3', 'pappu', "[scared]Three... two... one..."),
    ('p4', 'pappu', "[surprised]Gravity... [sarcastic]still working."),
    ('t2', 'tara', "[joy]Writing it down, Chacha!"),
    ('p5', 'pappu', "[sure]Family, I checked the source. Fake. [kind]Please don't forward."),
    ('k10', 'kaalu', "Ten rules this season. [sure]And every one of them starts with the same question."),
    ('t3', 'tara', "[question]How do we know?"),
    ('k11', 'kaalu', "Kaalu's Rule number twenty. Before you forward, find the source."),
    ('k12', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions. [joy]See you in season three!"),
])

FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))


def LT(shot, lid, k=0.0):
    """Shot-local time of line lid (+k * its duration), after build."""
    s = next(x for x in EP.shots if x.name == shot)
    st = dict(s.line_at)[lid]
    return st + k * EP.L[lid]['dur']


# ---- title: the rooftop at dusk, the phone already buzzing
EP.shot('title', dur=6.6, set='rooftop', tod='dusk', cam=move((540, 1200, 1.0), (560, 1260, 1.12)), music='intro',
        sfx=[(2.5, 'buzz'), (4.5, 'buzz')],
        actors=[Actor('kaalu', 'sit', at=(300, 1700), scale=0.8, eye=0.6, smile=0.3, look=(0.6, -0.2))])

# ---- cold open: the forward
EP.shot('forward', dur=6.0, set='phone', fx=forward_fx, card='Forwarded many times', music='tension',
        cam=move((540, 1160, 1.0), (540, 1120, 1.08)), sfx=[(0.1, 'buzz'), (2.1, 'buzz'), (4.1, 'buzz')], tod='dusk')

# ---- Pappu ties the charpai to the tank; Dadi hugs the tulsi; Kaalu unbothered
EP.shot('tie', lines=['p1', 'k1'], pre=0.4, post=0.6, set='rooftop', tod='dusk', music='playful',
        cam=move((540, 1350, 0.95), (540, 1380, 1.05)), fx=ropes(lambda tl, d: smooth((tl - 0.5) / 2.0)),
        props_back=[('charpai', 470, 1500, 0.95)],
        props_front=[('tulsi', 830, 1820, 0.9)],
        actors=[Actor('pappu', 'stand', at=(300, 1900), scale=1.0, arms=lambda tl, d: 'grip' if tl < 3.5 else 'up',
                      expr=lambda tl, d: 'shock' if tl < 3.5 else 'worried', sweat=1.0, look=(0.4, 0.0), turn=0.2,
                      jump=lambda tl, d: 0.2 if 3.4 < tl < 3.7 else 0),
                Actor('dadi', 'stand', at=(830, 1870), scale=0.97, arms='shell', expr='worried', look=(-0.5, 0.2), turn=-0.3),
                Actor('kaalu', 'sit', at=(560, 1450), scale=0.75, eye=0.55, smile=0.4, look=(0.2, 0.1))])

# ---- the Fact-Check Desk opens
EP.shot('desk', lines=['p2', 't1'], pre=0.4, post=0.7, set='rooftop', tod='dusk', music='playful',
        cam=move((540, 1360, 1.0), (520, 1380, 1.1)), sfx=[(0.3, 'pop')],
        props_front=[('desk', 640, 1720, 1.0)],
        actors=[Actor('pappu', 'stand', at=(220, 1900), scale=1.0, arms='point_up', prop=PHONE, expr='joy', look=(0.6, -0.2),
                      turn=0.25, jump=lambda tl, d: 0.15 * max(0, math.sin(tl * 6)) if tl < 3.0 else 0),
                Actor('tara', 'stand', at=(680, 1660), scale=0.95, arms='book', book=True, expr='curious', look=(-0.8, -0.2),
                      turn=-0.3, tilt=0.06),
                Actor('kaalu', 'sit', at=(930, 1560), scale=0.7, glasses=1.0, smile=0.3, look=(-0.6, 0.0))])

# ---- Kaalu's Lab: the Fact-Check Desk checklist
EP.shot('lab_source', lines=['k2', 'k3'], pre=1.0, post=1.0, board='source', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_photo', lines=['k4'], pre=0.4, post=1.2, board='photo', k=FILL, sfx=[(0.4, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_pull', lines=['k5', 'k6'], pre=0.4, post=1.2, board='pull', k=FILL, sfx=[(0.4, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_chain', lines=['k7'], pre=0.4, post=1.2, board='chain', k=FILL, sfx=[(0.4, 'chalk'), (3.6, 'stamp')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why do people believe it? Dadi and her own phone
EP.shot('dadi', lines=['d1'], pre=0.6, post=0.6, set='courtyard', music='calm', fade=True,
        cam=move((440, 1250, 1.1), (400, 1230, 1.3)),
        props_front=[('charpai', 400, 1500, 1.0)],
        actors=[Actor('dadi', 'sit', at=(400, 1816), scale=1.0, arms='give', prop=PHONE, expr='kind', look=(0.5, -0.1), turn=0.25),
                Actor('tara', 'stand', at=(800, 1880), scale=0.95, arms='book', book=True, expr='kind', look=(-0.8, -0.3), turn=-0.3)])
EP.shot('lab_sideways', lines=['k8', 'k9'], pre=0.5, post=1.2, board='sideways', k=FILL, flash=0.3, music='calm',
        card="Lateral reading: check who's behind a claim before you read on",
        sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- 9:42 pm: the countdown on the roof
EP.shot('countdown', lines=['p3', 'p4', 't2'], pre=1.8, gap=1.6, post=1.0, set='roofnight', tod='night', music='tension',
        cam=move((540, 1330, 0.86), (540, 1350, 0.92)),
        fx=both(ropes(lambda tl, d: 1 - smooth((tl - LT('countdown', 'p4', 0.6)) / 1.2), (2, 3)), clock_fx(lambda: LT('countdown', 'p3', 1.0) + 0.4)),
        props_back=[('charpai', 470, 1500, 0.95)],
        actors=[Actor('pappu', 'sit', at=(470, 1700), scale=1.0, arms=lambda tl, d: 'cover_eyes' if tl < LT('countdown', 'p4') else 'shrug',
                      expr=lambda tl, d: 'tense' if tl < LT('countdown', 'p4') else 'curious', sweat=1.0, look=(0, -0.4)),
                Actor('tara', 'stand', at=(860, 1880), scale=0.95, arms=lambda tl, d: 'book' if tl < LT('countdown', 't2') else 'cheer',
                      book=True, expr=lambda tl, d: 'curious' if tl < LT('countdown', 't2') else 'joy', look=(-0.6, -0.3), turn=-0.3,
                      jump=lambda tl, d: 0.3 * max(0, math.sin((tl - LT('countdown', 't2')) * 6)) if tl > LT('countdown', 't2') else 0),
                Actor('dadi', 'stand', at=(170, 1880), scale=0.97, arms='shell', expr=lambda tl, d: 'worried' if tl < LT('countdown', 'p4') else 'happy',
                      look=(0.6, -0.2), turn=0.3),
                Actor('kaalu', 'sit', at=(1000, 1420), scale=0.65, eye=0.5, smile=0.5, look=(-0.4, 0.0))])

# ---- Pappu fact-checks the family group
EP.shot('reply', lines=['p5'], pre=1.0, post=1.6, set='phone', fx=reply_fx, music='finale', sfx=[(0.6, 'typing'), (3.4, 'pop')],
        cam=move((540, 1160, 1.0), (540, 1180, 1.06)), tod='night')

# ---- Season 2 recap: the rules chalked on the water tank, the whole cast under the stars
EP.shot('recap', lines=['k10', 't3'], pre=0.6, post=1.2, set='roofnight', tod='night', music='wise',
        cam=fixed(540, 960, 1.0), sfx=[(0.6, 'chalk'), (2.4, 'chalk')],
        fx=both(title_rules, tank_rules(0.6, 6.0)),
        actors=[Actor('pappu', 'stand', at=(140, 1910), scale=0.7, arms='hips', expr='proud', look=(0.4, -0.3), turn=0.3),
                Actor('dadi', 'stand', at=(330, 1915), scale=0.68, arms='pray', expr='kind', look=(0.4, -0.3), turn=0.3),
                Actor('tara', 'stand', at=(920, 1915), scale=0.68, arms=lambda tl, d: 'book' if tl < LT('recap', 't3') else 'point_up',
                      book=True, expr='joy', look=(-0.4, -0.3), turn=-0.3),
                Actor('kaalu', 'sit', at=(640, 1880), scale=0.65, glasses=1.0, smile=0.5, look=(-0.2, -0.3))])

# ---- Kaalu's Rule
EP.shot('end', lines=['k11', 'k12'], pre=0.8, post=3.0, set='roofnight', tod='night', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
