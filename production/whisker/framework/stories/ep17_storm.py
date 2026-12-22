"""Episode 17: The Quiet Morning at the Tea Stall (was: A Storm Does Not Last All Day) (sadness). Remade 2026-12-22 like season 1: the old tea stall man has died,
Whisker cries too, and the two of them miss him together. Voices: ElevenLabs (tts='eleven').
Everything special to this episode lives here and is process-local: the tea stall with a roller shutter and
its two keepers, the tarp corner, rain, grey skies, tears, the "stone" in Tiger's chest, and three sounds."""
import random
import numpy as np
from whisker.engine import *
from whisker.remake import *
import whisker.engine as E
import whisker.score as SC
from whisker.sets import PROPS, TOD, cardboard

EP = Episode(
    id='ep17', title='The Quiet Morning at the Tea Stall',
    nugget='Some days are for sitting close and listening to the rain.',
    source='Tao Te Ching, chapter 23 · Zen: "When sad, be sad"', tod='morning', rain=False, seed=17, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[warmly] Every single morning, the old man at the tea stall filled a little steel bowl for the cats. [softly] And then, one morning, he didn\'t.'),
    ('co2', 'tiger', "[worried] Whisker? The bowl's empty. Where is he?"),
    ('co3', 'narrator', "[softly] Whisker didn't say anything at all. [whispers] And when Tiger looked up... Whisker was crying."),
    ('n1', 'narrator', '[warmly] The old man had a white moustache, and very kind hands. Long ago, when Whisker was small and hungry, he fed him for one whole, cold winter.'),
    ('n2', 'narrator', "[gently] He was very, very old. And in the night, he died. [softly] He wouldn't be coming back to the stall any more."),
    ('w1', 'whisker', '[sad] He was my friend, Tiger.'),
    ('t1', 'tiger', "[quietly] I've got a funny feeling. Just here. [sad] It's like I swallowed a stone."),
    ('w2', 'whisker', "[softly] I've got one too. That's what missing somebody feels like."),
    ('t2', 'tiger', "[surprised] But you're Whisker. I thought you never got sad."),
    ('w3', 'whisker', '[gently] I get just as sad as you do. [softly] I loved him a lot. So it hurts a lot.'),
    ('t3', 'tiger', '[sad] How do we make it stop?'),
    ('w4', 'whisker', "[softly] I don't think we do. I think we let it rain."),
    ('n3', 'narrator', '[softly] And that evening, it did rain. It was long, and soft, and steady.'),
    ('n4', 'narrator', "[gently] Tiger cried into Whisker's side. And Whisker cried too. And nobody said, don't cry."),
    ('w5', 'whisker', '[fondly] He used to sing to me, you know. [amused] He was a terrible singer.'),
    ('t4', 'tiger', '[small laugh] Really?'),
    ('w6', 'whisker', '[chuckles] Even the crows flew away.'),
    ('t5', 'tiger', "[giggles] Poor crows! [worried] Oh. I'm laughing. Is that all right?"),
    ('w7', 'whisker', "[warmly] Of course it is. He'd like that."),
    ('t6', 'tiger', '[quietly] Will it always feel like this?'),
    ('w8', 'whisker', "[softly] Listen to the rain. It sounds as if it'll never, ever stop. [gently] But it always gets softer. And we'll wait together."),
    ('n5', 'narrator', '[softly] It rained all that night. And the next day, the sky was pale, and very quiet.'),
    ('n6', 'narrator', '[playful] And on the third morning, the shutter of the tea stall went rattle, rattle, rattle... and up!'),
    ('n7', 'narrator', "[warmly] And there stood a young man, with the very same smile. He was the old man's grandson."),
    ('n8', 'narrator', '[softly] He filled the little steel bowl. He put it down, in the very same spot. [amused] And then, he sang. Terribly.'),
    ('t7', 'tiger', '[delighted] Whisker! He sings just like him!'),
    ('w9', 'whisker', '[laughs softly] He does. [emotional] He really does.'),
    ('t8', 'tiger', "[thoughtful] The stone's still here. [softly] But it's smaller. And there's something warm next to it."),
    ('w10', 'whisker', "[softly] That's him, I think. [warmly] That's where we keep him now."),
    ('t9', 'tiger', '[gently] Do you miss somebody, too? [softly] What do you remember about them?'),
    ('w11', 'whisker', '[warmly] You can cry about them. And you can laugh about them. [gently] And you can always tell somebody a story about them.'),
    ('t10', 'tiger', '[sleepy] Whisker? Tell me another one. [softly] About when he sang.'),
    ('w12', 'whisker', "[softly] Let it rain, little one. No storm lasts all day. [warmly] And you don't have to sit in it alone."),
])


# ------------------------------------------------------------------ skies for this episode
TOD['grey'] = dict(sky=('#565e6e', '#808a9a', '#a9afb8', '#c6c9cb'), sun=(0.75, 0.78, 0.85), glow=0.7, lamp=0.0,
                   tint=(0.84, 0.89, 0.97), rays=0.0)
TOD['rainnight'] = dict(sky=('#10162c', '#222c4c', '#353e60', '#4a5070'), sun=(0.45, 0.5, 0.75), glow=1.0, lamp=1.0,
                        tint=(0.60, 0.68, 0.92), rays=0.0)
TOD['pale'] = dict(sky=('#a9bccd', '#cfdae2', '#ecefea', '#faf6ec'), sun=(1, 0.98, 0.9), glow=0.0, lamp=0.0,
                   tint=(0.95, 0.99, 1.03), rays=0.35)

# ------------------------------------------------------------------ extra sounds (this episode only)
_sfx_orig = SC.Mix.sfx_at


def _sfx(self, t, name):
    SR = SC.SR
    if name == 'rumble':            # soft, far-off thunder
        m = int(5.0 * SR); tm = np.arange(m) / SR
        n = SC.lp(SC.lp(self.rng.standard_normal(m), 120), 180)
        env = np.exp(-tm * 0.8) * (0.55 + 0.45 * np.sin(2 * np.pi * 1.3 * tm + 1) ** 2) * np.minimum(tm / 0.4, 1)
        s = n * env
        self.add(self.sfx, t, s / (np.max(np.abs(s)) + 1e-9), 0.2)
    elif name == 'rattle':          # a roller shutter going up
        m = int(2.4 * SR); tm = np.arange(m) / SR
        s = np.zeros(m)
        k, tt = 0, 0.0
        while tt < 2.1:
            n = int(0.09 * SR); tn = np.arange(n) / SR
            f0 = self.rng.uniform(900, 1700)
            c = (self.rng.standard_normal(n) * 0.6 + np.sin(2 * np.pi * f0 * tn) + 0.5 * np.sin(2 * np.pi * f0 * 2.31 * tn)) * np.exp(-tn * 55)
            i = int(tt * SR)
            s[i:i + n] += c[:max(0, min(n, m - i))] * (0.6 + 0.4 * self.rng.random())
            tt += 0.105 - 0.03 * min(tt / 2.1, 1) + self.rng.uniform(-0.01, 0.01)
            k += 1
        s = SC.lp(s, 4200) + SC.lp(self.rng.standard_normal(m), 260) * 0.5 * np.sin(np.pi * np.minimum(tm / 2.2, 1)) ** 2
        self.add(self.sfx, t, s / (np.max(np.abs(s)) + 1e-9), 0.16)
    elif name == 'pour':            # water into a steel bowl
        m = int(1.5 * SR); tm = np.arange(m) / SR
        n = self.rng.standard_normal(m)
        s = (SC.lp(n, 3400) - SC.lp(n, 900)) * np.sin(np.pi * tm / 1.5) ** 1.5
        for _ in range(16):
            tt = self.rng.uniform(0.1, 1.3)
            q = int(0.06 * SR); tq = np.arange(q) / SR
            f0 = self.rng.uniform(500, 1300)
            i = int(tt * SR)
            s[i:i + q] += (np.sin(2 * np.pi * np.cumsum(f0 * (1 + 2.5 * tq / 0.06)) / SR) * np.exp(-tq * 50) * 0.8)[:m - i]
        self.add(self.sfx, t, s / (np.max(np.abs(s)) + 1e-9), 0.09)
    else:
        _sfx_orig(self, t, name)


SC.Mix.sfx_at = _sfx

# ------------------------------------------------------------------ layout
STALL, SS = (900, 1440), 0.9
BOWL, BS = (742, 1498), 0.62
DRUM = (300, 1800, 1.1)
LID_Y = DRUM[1] - 210 * DRUM[2]            # 1569
W_ON = (285, LID_Y + 7)                    # Whisker curled on the drum (mirrored: head to the right)
W_ON_S = 0.72
T_G = (505, 1812)                          # Tiger on the ground beside the drum
W_T, T_T = (512, 1800), (622, 1802)        # under the tarp, on the cardboard
W_D, T_D = (245, LID_Y + 5), (368, LID_Y + 8)   # both on the drum
WD_S, TD_S = 0.78, 0.82


def sit_head(char, at, scale=None, dx=0.0, dy=0.0):
    """(hx, hy, hs) of a sitting cat's head."""
    s = (scale if scale is not None else depth_scale(at[1])) * CAST[char]['size']
    return at[0] + dx * s, at[1] - 205 * s + dy * s, s * CAST[char]['pal']['head']


def curl_head(at, scale, lift=0.0, flip=True):
    return at[0] + (112 if flip else -112) * scale, at[1] - 92 * scale - lift * 40 * scale, scale * 0.95


# ------------------------------------------------------------------ people
def person(ctx, x, y, s, old=False, nod=0.0, t=0.0):
    """Stall keeper seen from the chest up. (x, y) = where the body meets the counter top."""
    skin, skin_d = '#c98f63', '#a9714a'
    kurta = '#efe5cf' if old else '#5b8fc2'
    kurta_d = '#cdbf9f' if old else '#3f6f9f'
    hair = '#f4f1ea' if old else '#211b1b'
    lw = 3.2 * s
    # torso
    ctx.move_to(x - 78 * s, y + 4 * s)
    ctx.curve_to(x - 80 * s, y - 60 * s, x - 62 * s, y - 86 * s, x - 22 * s, y - 96 * s)
    ctx.line_to(x + 22 * s, y - 96 * s)
    ctx.curve_to(x + 62 * s, y - 86 * s, x + 80 * s, y - 60 * s, x + 78 * s, y + 4 * s)
    ctx.close_path()
    ctx.set_source(lin_grad(x - 80 * s, 0, x + 80 * s, 0, [(0, kurta_d), (0.4, kurta), (1, kurta_d)]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    # placket and buttons
    setc(ctx, kurta_d)
    ctx.set_line_width(2.4 * s)
    ctx.move_to(x, y - 92 * s)
    ctx.line_to(x, y - 20 * s)
    ctx.stroke()
    for k in range(3):
        ellipse(ctx, x, y - (78 - k * 20) * s, 2.6 * s, 2.6 * s)
        setc(ctx, '#fff7e6' if not old else '#9a8a6a')
        ctx.fill()
    if old:      # winter muffler
        ctx.move_to(x - 34 * s, y - 100 * s)
        ctx.curve_to(x - 20 * s, y - 80 * s, x + 20 * s, y - 80 * s, x + 34 * s, y - 100 * s)
        ctx.line_to(x + 30 * s, y - 116 * s)
        ctx.curve_to(x + 14 * s, y - 104 * s, x - 14 * s, y - 104 * s, x - 30 * s, y - 116 * s)
        ctx.close_path()
        fill_stroke(ctx, '#9c3a3a', lw * 0.8)
        ctx.rectangle(x + 12 * s, y - 96 * s, 20 * s, 46 * s)
        fill_stroke(ctx, '#8a3030', lw * 0.8)
    else:        # neck
        ctx.rectangle(x - 13 * s, y - 116 * s, 26 * s, 24 * s)
        setc(ctx, skin_d)
        ctx.fill()
    # head (nods about the neck)
    ctx.save()
    ctx.translate(x, y - 104 * s)
    ctx.rotate(0.16 * nod)
    ctx.translate(-x, -(y - 104 * s))
    hx, hy = x, y - 146 * s + nod * 7 * s
    for side in (-1, 1):
        ellipse(ctx, hx + side * 36 * s, hy + 2 * s, 7 * s, 11 * s)
        fill_stroke(ctx, skin_d, lw * 0.7)
    ellipse(ctx, hx, hy, 35 * s, 41 * s)
    ctx.set_source(rad_grad(hx - 8 * s, hy - 10 * s, 4 * s, 48 * s, [(0, '#dba577'), (1, skin)]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    # hair
    ctx.save()
    ellipse(ctx, hx, hy, 35 * s, 41 * s)
    ctx.clip()
    if old:
        for side in (-1, 1):
            ellipse(ctx, hx + side * 36 * s, hy - 12 * s, 14 * s, 26 * s)
            setc(ctx, hair)
            ctx.fill()
    else:
        ellipse(ctx, hx - 2 * s, hy - 34 * s, 42 * s, 26 * s)
        setc(ctx, hair)
        ctx.fill()
        ellipse(ctx, hx - 32 * s, hy - 16 * s, 10 * s, 20 * s)
        ctx.fill()
        ellipse(ctx, hx + 32 * s, hy - 16 * s, 10 * s, 20 * s)
        ctx.fill()
    ctx.restore()
    if old:      # forehead lines
        setc(ctx, skin_d)
        ctx.set_line_width(1.6 * s)
        for k in range(2):
            ctx.move_to(hx - 16 * s, hy - (24 + k * 7) * s)
            ctx.curve_to(hx - 6 * s, hy - (26 + k * 7) * s, hx + 6 * s, hy - (26 + k * 7) * s, hx + 16 * s, hy - (24 + k * 7) * s)
            ctx.stroke()
    # brows and smiling eyes
    setc(ctx, hair if not old else '#e6e2d8')
    ctx.set_line_width(4 * s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for side in (-1, 1):
        ctx.move_to(hx + side * 22 * s, hy - 15 * s)
        ctx.curve_to(hx + side * 16 * s, hy - 19 * s, hx + side * 10 * s, hy - 18 * s, hx + side * 6 * s, hy - 15 * s)
        ctx.stroke()
    setc(ctx, '#2a1c16')
    ctx.set_line_width(3 * s)
    for side in (-1, 1):
        ctx.move_to(hx + side * 21 * s, hy - 4 * s)
        ctx.curve_to(hx + side * 17 * s, hy - 10 * s, hx + side * 10 * s, hy - 10 * s, hx + side * 7 * s, hy - 4 * s)
        ctx.stroke()
        if old:
            ctx.set_line_width(1.4 * s)
            ctx.move_to(hx + side * 23 * s, hy - 3 * s)
            ctx.line_to(hx + side * 28 * s, hy - 6 * s)
            ctx.move_to(hx + side * 23 * s, hy - 1 * s)
            ctx.line_to(hx + side * 28 * s, hy + 1 * s)
            ctx.stroke()
            ctx.set_line_width(3 * s)
    # nose
    setc(ctx, skin_d)
    ctx.set_line_width(2.6 * s)
    ctx.move_to(hx - 1 * s, hy - 4 * s)
    ctx.curve_to(hx - 6 * s, hy + 6 * s, hx - 5 * s, hy + 10 * s, hx + 4 * s, hy + 9 * s)
    ctx.stroke()
    # smile under the moustache
    setc(ctx, '#7a3a30')
    ctx.set_line_width(2.6 * s)
    ctx.move_to(hx - 13 * s, hy + 22 * s)
    ctx.curve_to(hx - 6 * s, hy + 30 * s, hx + 6 * s, hy + 30 * s, hx + 13 * s, hy + 22 * s)
    ctx.stroke()
    # moustache
    for side in (-1, 1):
        ctx.move_to(hx, hy + 12 * s)
        ctx.curve_to(hx + side * 8 * s, hy + 8 * s, hx + side * 20 * s, hy + 10 * s, hx + side * 29 * s, hy + (8 if old else 16) * s)
        ctx.curve_to(hx + side * 22 * s, hy + 22 * s, hx + side * 8 * s, hy + 22 * s, hx, hy + 17 * s)
        ctx.close_path()
        fill_stroke(ctx, hair, 2 * s)
    ctx.restore()


def hand(ctx, x, y, s=1.0, t=0.0):
    """A hand coming down from the upper left, holding a bowl rim at (x, y)."""
    ctx.save()
    ctx.translate(x, 0)
    ctx.scale(-1, 1)
    ctx.translate(-x, 0)
    _hand(ctx, x, y, s)
    ctx.restore()


def _hand(ctx, x, y, s):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ax, ay = x + 150 * s, y - 520 * s
    ex, ey = x + 58 * s, y - 200 * s
    for col, w in ((LINE, 62), ('#5b8fc2', 55)):
        ctx.move_to(ax, ay)
        ctx.line_to(ex, ey)
        setc(ctx, col)
        ctx.set_line_width(w * s)
        ctx.stroke()
    for col, w in ((LINE, 44), ('#c98f63', 37)):
        ctx.move_to(ex, ey)
        ctx.line_to(x + 16 * s, y - 44 * s)
        setc(ctx, col)
        ctx.set_line_width(w * s)
        ctx.stroke()
    ellipse(ctx, x + 10 * s, y - 26 * s, 30 * s, 26 * s)
    fill_stroke(ctx, '#c98f63', 3 * s)
    for k in range(4):                         # fingers over the far rim
        fx = x - 20 * s + k * 13 * s
        ctx.move_to(fx, y - 20 * s)
        ctx.line_to(fx - 3 * s, y + 6 * s)
        setc(ctx, LINE)
        ctx.set_line_width(13 * s)
        ctx.stroke()
        ctx.move_to(fx, y - 20 * s)
        ctx.line_to(fx - 3 * s, y + 6 * s)
        setc(ctx, '#d39a6c')
        ctx.set_line_width(9 * s)
        ctx.stroke()


# ------------------------------------------------------------------ the tea stall
def stall(ctx, x, y, s=1.0, t=0.0, shut=1.0, who=0.0, old=0.0, stove=0.0, steam=0.0, nod=0.0, glasses=0.0, jug=0.0):
    CT, D, OT, AT = 150, 26, 372, 440        # counter top, depth of the top, opening top, awning top

    def X(u):
        return x + u * s

    def Y(v):
        return y - v * s
    # ground shadow
    setc(ctx, (0, 0, 0, 0.22))
    ellipse(ctx, x, y + 4 * s, 190 * s, 18 * s)
    ctx.fill()
    # inside
    ctx.rectangle(X(-150), Y(OT), 300 * s, (OT - CT - D) * s)
    ctx.set_source(lin_grad(0, Y(OT), 0, Y(CT), [(0, '#2c1b14'), (1, mix('#5a3a24', '#b4703a', 0.5 * stove))]))
    ctx.fill()
    ctx.rectangle(X(-150), Y(318), 300 * s, 8 * s)
    setc(ctx, '#7a5232')
    ctx.fill()
    for k, col in enumerate(('#d8b46a', '#c96a4a', '#e6d9b8', '#8fae6a', '#d8b46a')):
        ctx.rectangle(X(-128 + k * 34), Y(350), 24 * s, 32 * s)
        fill_stroke(ctx, mix(col, '#2c1b14', 0.35 * (1 - stove * 0.6)), 2 * s)
        ctx.rectangle(X(-128 + k * 34), Y(356), 24 * s, 6 * s)
        setc(ctx, '#a03a2a', 0.8)
        ctx.fill()
    if who > 0.5:
        ctx.save()
        ctx.rectangle(X(-150), Y(OT), 300 * s, (OT - CT - D) * s)
        ctx.clip()
        person(ctx, X(34), Y(CT + D - 4), s * 1.05, old=old > 0.5, nod=nod, t=t)
        ctx.restore()
    # roller shutter
    if shut > 0.01:
        top, hgt = Y(OT), shut * (OT - CT - D) * s
        ctx.rectangle(X(-150), top, 300 * s, hgt)
        ctx.set_source(lin_grad(X(-150), 0, X(150), 0, [(0, '#7d878c'), (0.35, '#aab3b6'), (1, '#6f797e')]))
        ctx.fill()
        setc(ctx, (0.2, 0.24, 0.27, 0.55))
        ctx.set_line_width(2.2 * s)
        yy = top + hgt
        while yy > top:
            ctx.move_to(X(-150), yy)
            ctx.line_to(X(150), yy)
            yy -= 13 * s
        ctx.stroke()
        rnd = random.Random(4)
        ctx.save()
        ctx.rectangle(X(-150), top, 300 * s, hgt)
        ctx.clip()
        for _ in range(9):                    # rust
            setc(ctx, '#8a5a34', 0.3)
            ellipse(ctx, X(rnd.uniform(-140, 140)), top + hgt - rnd.uniform(0, 190) * s, rnd.uniform(6, 20) * s, rnd.uniform(3, 9) * s)
            ctx.fill()
        ctx.restore()
        ctx.rectangle(X(-150), top + hgt - 12 * s, 300 * s, 12 * s)
        fill_stroke(ctx, '#565f64', 2.5 * s)
        ctx.rectangle(X(-12), top + hgt - 9 * s, 24 * s, 6 * s)
        setc(ctx, '#2e3336')
        ctx.fill()
        if shut > 0.97:                       # padlock
            ctx.arc(X(0), Y(CT + D) - 2 * s, 7 * s, math.pi, 0)
            setc(ctx, '#3a3a3a')
            ctx.set_line_width(3 * s)
            ctx.stroke()
            ctx.rectangle(X(-9), Y(CT + D) - 3 * s, 18 * s, 14 * s)
            fill_stroke(ctx, '#c9a24a', 2 * s)
    # frame posts
    for px in (-158, 146):
        ctx.rectangle(X(px), Y(OT + 6), 12 * s, (OT + 6 - CT) * s)
        fill_stroke(ctx, '#5a3a20', 3 * s)
    # counter front and top
    ctx.rectangle(X(-160), Y(CT), 320 * s, CT * s)
    ctx.set_source(lin_grad(0, Y(CT), 0, y, [(0, '#8f4f2c'), (1, '#4d2716')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    ctx.rectangle(X(-136), Y(CT - 22), 272 * s, (CT - 44) * s)
    setc(ctx, '#2f6f72')
    ctx.fill_preserve()
    setc(ctx, '#e8c27a')
    ctx.set_line_width(3 * s)
    ctx.stroke()
    ctx.select_font_face('Yatra One', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(62 * s)
    e = ctx.text_extents('CHAI')
    ctx.move_to(x - e.x_advance / 2, Y(CT / 2) + 22 * s)
    setc(ctx, '#f4dba0')
    ctx.show_text('CHAI')
    ctx.new_path()
    poly(ctx, [(X(-164), Y(CT)), (X(164), Y(CT)), (X(152), Y(CT + D)), (X(-152), Y(CT + D))])
    fill_stroke(ctx, '#b0703e', 3.5 * s)
    # stove, kettle, glasses on the counter top
    kx, ky = X(-88), Y(CT + D * 0.5)
    ctx.rectangle(kx - 34 * s, ky - 12 * s, 68 * s, 14 * s)
    fill_stroke(ctx, '#3a3a3e', 2.5 * s)
    if stove > 0.02:
        fl = 0.8 + 0.2 * math.sin(t * 17) * math.sin(t * 5.3)
        ctx.set_source(rad_grad(kx, ky - 14 * s, 2, 85 * s, [(0, (1, 0.72, 0.3, 0.85 * stove * fl)), (1, (1, 0.6, 0.2, 0))]))
        ellipse(ctx, kx, ky - 14 * s, 85 * s, 60 * s)
        ctx.fill()
        for k in range(5):
            fx = kx + (k - 2) * 11 * s
            poly(ctx, [(fx - 5 * s, ky - 12 * s), (fx + 5 * s, ky - 12 * s), (fx + math.sin(t * 13 + k) * 2 * s, ky - (22 + 6 * math.sin(t * 9 + k * 2)) * s * stove)])
            setc(ctx, '#58b6ff' if k % 2 else '#ffb23a', 0.95 * stove)
            ctx.fill()
    ky2 = ky - 16 * s
    ctx.move_to(kx + 26 * s, ky2 - 22 * s)                   # spout
    ctx.line_to(kx + 54 * s, ky2 - 46 * s)
    setc(ctx, LINE)
    ctx.set_line_width(11 * s)
    ctx.stroke()
    ctx.move_to(kx + 26 * s, ky2 - 22 * s)
    ctx.line_to(kx + 53 * s, ky2 - 45 * s)
    setc(ctx, '#b89148')
    ctx.set_line_width(6 * s)
    ctx.stroke()
    ellipse(ctx, kx, ky2 - 26 * s, 36 * s, 30 * s)
    ctx.set_source(lin_grad(kx - 36 * s, 0, kx + 36 * s, 0, [(0, '#9a7632'), (0.35, '#e9cd84'), (1, '#8a6a2c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    ellipse(ctx, kx, ky2 - 54 * s, 20 * s, 6 * s)
    fill_stroke(ctx, '#b89148', 2.5 * s)
    ctx.arc(kx, ky2 - 56 * s, 22 * s, math.pi * 1.08, math.pi * 1.92)
    setc(ctx, '#2a2422')
    ctx.set_line_width(5 * s)
    ctx.stroke()
    ng = int(round(glasses * 4))
    for k in range(ng):
        gx = X(6 + k * 30)
        poly(ctx, [(gx - 10 * s, ky - 34 * s), (gx + 10 * s, ky - 34 * s), (gx + 8 * s, ky - 2 * s), (gx - 8 * s, ky - 2 * s)])
        fill_stroke(ctx, (1, 0.97, 0.9, 0.6), 2 * s)
        poly(ctx, [(gx - 9.4 * s, ky - 24 * s), (gx + 9.4 * s, ky - 24 * s), (gx + 8 * s, ky - 3 * s), (gx - 8 * s, ky - 3 * s)])
        setc(ctx, '#c47a3a', 0.92)
        ctx.fill()
    if jug > 0.5:
        jx = X(118)
        poly(ctx, [(jx - 14 * s, ky - 44 * s), (jx + 14 * s, ky - 44 * s), (jx + 17 * s, ky - 2 * s), (jx - 17 * s, ky - 2 * s)])
        fill_stroke(ctx, '#c8ced4', 2.5 * s)
    if steam > 0.02:
        for k in range(4):
            ph = t * 0.45 + k * 0.25
            f = ph % 1
            setc(ctx, (1, 1, 1, 0.34 * (1 - f) * steam))
            ellipse(ctx, kx + 56 * s + math.sin(ph * 6) * 12 * s, ky2 - 56 * s - f * 150 * s, (9 + f * 30) * s, (8 + f * 22) * s)
            ctx.fill()
    # awning
    for k in range(6):
        x0, x1 = X(-176 + k * 58.7), X(-176 + (k + 1) * 58.7)
        ctx.move_to(x0, Y(AT))
        ctx.line_to(x1, Y(AT))
        ctx.line_to(x1, Y(OT + 4))
        ctx.curve_to(x1 - 10 * s, Y(OT - 14), x0 + 10 * s, Y(OT - 14), x0, Y(OT + 4))
        ctx.close_path()
        fill_stroke(ctx, '#d84b3a' if k % 2 == 0 else '#f2e2c4', 3 * s)


# ------------------------------------------------------------------ the corner: clutter, tarp, drum
def clutter(ctx, x, y, s=1.0, t=0.0):
    scrap_pile(ctx, 612, 1062, 0.42)
    crate(ctx, 268, 1118, 62, 52)
    crate(ctx, 280, 1070, 46, 42, '#b98a5a')
    dustbin(ctx, 392, 1206, 0.6)
    crate(ctx, 690, 1200, 54, 46, '#9a6c42')


TARP_B = ((18, 1252), (690, 1228))        # back edge
TARP_F = ((-30, 1352), (716, 1336))       # front edge


def tarp(ctx, x, y, s=1.0, t=0.0, wet=0.0):
    (bx0, by0), (bx1, by1) = TARP_B
    (fx0, fy0), (fx1, fy1) = TARP_F
    sag = 26 + 5 * math.sin(t * 0.9)
    # back poles and ropes
    setc(ctx, '#6a4a2a')
    ctx.set_line_width(9)
    ctx.move_to(bx1 - 4, by1)
    ctx.line_to(bx1 - 4, 1640)
    ctx.stroke()
    setc(ctx, (0.85, 0.82, 0.74, 0.9))
    ctx.set_line_width(2.2)
    ctx.move_to(bx0, by0)
    ctx.line_to(0, 1150)
    ctx.stroke()
    # soft shade under the tarp
    ctx.rectangle(0, fy1 - 10, 712, 330)
    ctx.set_source(lin_grad(0, fy1, 0, fy1 + 320, [(0, (0.05, 0.05, 0.1, 0.30)), (1, (0.05, 0.05, 0.1, 0))]))
    ctx.fill()
    # sheet
    ctx.move_to(bx0, by0)
    ctx.curve_to(lerp(bx0, bx1, 0.33), by0 + 14, lerp(bx0, bx1, 0.66), by1 + 14, bx1, by1)
    ctx.line_to(fx1, fy1)
    ctx.curve_to(lerp(fx1, fx0, 0.33), fy1 + sag, lerp(fx1, fx0, 0.66), fy0 + sag, fx0, fy0)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.set_source(lin_grad(0, by1, 0, fy0 + sag, [(0, '#3f86c4'), (0.6, '#2c68a6'), (1, '#1f4f86')]))
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    rnd = random.Random(6)
    for k in range(9):                    # creases
        u = (k + 0.5) / 9
        setc(ctx, (1, 1, 1, 0.10) if k % 2 else (0, 0.05, 0.2, 0.16))
        ctx.set_line_width(rnd.uniform(5, 12))
        ctx.move_to(lerp(bx0, bx1, u) + rnd.uniform(-10, 10), by0 - 10)
        ctx.line_to(lerp(fx0, fx1, u) + rnd.uniform(-14, 14), fy0 + sag + 10)
        ctx.stroke()
    ctx.rectangle(420, 1262, 70, 46)      # patch
    setc(ctx, '#d8a23a', 0.85)
    ctx.fill()
    if wet > 0.02:                        # pooled water sheen
        setc(ctx, (0.8, 0.9, 1, 0.22 * wet))
        ellipse(ctx, 330, 1322, 190, 20)
        ctx.fill()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    # front hem
    ctx.move_to(fx1, fy1)
    ctx.curve_to(lerp(fx1, fx0, 0.33), fy1 + sag, lerp(fx1, fx0, 0.66), fy0 + sag, fx0, fy0)
    setc(ctx, '#163c68')
    ctx.set_line_width(8)
    ctx.stroke()
    # front pole
    ctx.rectangle(fx1 - 12, fy1 - 4, 11, 1846 - fy1)
    fill_stroke(ctx, '#7a5632', 3)
    # run-off from the hem
    if wet > 0.02:
        rnd = random.Random(15)
        for k in range(int(34 * wet)):
            u = rnd.uniform(0.02, 0.98)
            xx = lerp(fx0, fx1, u)
            y0 = lerp(fy0, fy1, u) + sag * 4 * u * (1 - u) * 0.75 + 3
            per = rnd.uniform(0.7, 1.4)
            f = ((t + rnd.uniform(0, 3)) % per) / per
            yy = y0 + f * f * 470
            setc(ctx, (0.86, 0.93, 1, 0.6 * (1 - f * 0.5)))
            ctx.set_line_width(2.6)
            ctx.move_to(xx, yy)
            ctx.line_to(xx, yy + 20 + 22 * f)
            ctx.stroke()


def corner_card(ctx, x, y, s=1.0, t=0.0):
    cardboard(ctx)


SKY_POLY = [(0, -700), (0, -50), (400, 560), (400, 1000), (680, 1000), (680, 560), (1080, -50), (1080, -700)]


def gloom(ctx, x, y, s=1.0, t=0.0, a=1.0, dark=0.0):
    """Grey rain clouds, clipped to the open sky between the walls."""
    if a <= 0.01:
        return
    ctx.save()
    poly(ctx, SKY_POLY)
    ctx.clip()
    c0, c1, c2 = mix('#3c4352', '#12172a', dark), mix('#6d7584', '#252c44', dark), mix('#9aa0aa', '#3a405a', dark)
    ctx.rectangle(0, -700, 1080, 1700)
    ctx.set_source(lin_grad(0, -100, 0, 1000, [(0, c0[:3] + (0.94 * a,)), (0.6, c1[:3] + (0.86 * a,)), (1, c2[:3] + (0.5 * a,))]))
    ctx.fill()
    rnd = random.Random(23)
    for k in range(16):
        cx = (rnd.uniform(-200, 1280) + t * rnd.uniform(5, 13)) % 1500 - 210
        cy = rnd.uniform(-60, 640)
        for j in range(5):
            setc(ctx, mix(c0, c2, rnd.random() * 0.8), 0.33 * a)
            ellipse(ctx, cx + j * 52 - 100 + rnd.uniform(-12, 12), cy + rnd.uniform(-16, 16), rnd.uniform(70, 130), rnd.uniform(26, 44))
            ctx.fill()
    ctx.restore()


def rings(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Raindrop rings on the wet ground."""
    rnd = random.Random(31)
    for k in range(int(46 * a)):
        yy = 1040 + rnd.random() ** 1.3 * 860
        f = (yy - 1000) / 900
        hw = lerp(130, 560, f)
        xx = 540 + rnd.uniform(-hw, hw)
        per = rnd.uniform(0.7, 1.3)
        g = ((t + rnd.uniform(0, 4)) % per) / per
        if TARP_F[0][1] + 60 < yy and xx < 700:      # dry under the tarp
            continue
        setc(ctx, (0.9, 0.95, 1, 0.5 * (1 - g)))
        ctx.set_line_width(1.6 + f)
        ellipse(ctx, xx, yy, (5 + g * 26) * (0.5 + f), (2 + g * 8) * (0.5 + f))
        ctx.stroke()


# ------------------------------------------------------------------ feelings
def tears(ctx, x, y, s=1.0, t=0.0, a=1.0, drops=1.0, es=1.0):
    """Wet fur under both eyes and a slow tear. (x, y) = head centre, s = head scale."""
    if a <= 0.01:
        return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for side in (-1, 1):
        ex, ey = x + side * 30 * s, y - 2 * s + 15 * s * es
        ctx.move_to(ex - 9 * s, ey)                         # brimming lower lid
        ctx.curve_to(ex - 4 * s, ey + 6 * s, ex + 4 * s, ey + 6 * s, ex + 9 * s, ey)
        setc(ctx, (0.80, 0.92, 1.0, 0.85 * a))
        ctx.set_line_width(4.5 * s)
        ctx.stroke()
        ctx.move_to(ex + side * 2 * s, ey + 4 * s)          # damp track
        ctx.curve_to(ex + side * 5 * s, ey + 16 * s, ex + side * 7 * s, ey + 26 * s, ex + side * 8 * s, ey + 38 * s)
        setc(ctx, (0.72, 0.86, 1.0, 0.42 * a))
        ctx.set_line_width(5 * s)
        ctx.stroke()
        if drops > 0.02:
            per = 3.4
            f = ((t * 0.9 + (0.0 if side < 0 else 1.6)) % per) / per
            if f < 0.75:
                g = f / 0.75
                dx, dy = ex + side * (2 + 6 * g) * s, ey + (5 + 40 * g * g) * s
                ctx.move_to(dx, dy - 9 * s)
                ctx.curve_to(dx + 6 * s, dy - 1 * s, dx + 5 * s, dy + 6 * s, dx, dy + 6 * s)
                ctx.curve_to(dx - 5 * s, dy + 6 * s, dx - 6 * s, dy - 1 * s, dx, dy - 9 * s)
                setc(ctx, (0.84, 0.95, 1.0, 0.95 * a * drops * (1 - g ** 4)))
                ctx.fill_preserve()
                setc(ctx, (0.35, 0.5, 0.7, 0.6 * a * drops * (1 - g ** 4)))
                ctx.set_line_width(1.2 * s)
                ctx.stroke()
                setc(ctx, (1, 1, 1, 0.9 * a * drops * (1 - g ** 4)))
                ellipse(ctx, dx - 1.6 * s, dy - 0.5 * s, 1.5 * s, 2.2 * s)
                ctx.fill()


def stone(ctx, x, y, s=1.0, t=0.0, a=1.0, size=1.0, warm=0.0):
    """The heavy feeling in Tiger's chest: a grey stone. warm > 0 adds a small glow beside it."""
    if a <= 0.01:
        return
    k = s * size
    throb = 1 + 0.035 * math.sin(t * 1.8)
    ctx.set_source(rad_grad(x, y, 4 * s, 78 * s, [(0, (0.1, 0.1, 0.2, 0.42 * a)), (1, (0.1, 0.1, 0.2, 0))]))
    ellipse(ctx, x, y, 78 * s, 78 * s)
    ctx.fill()
    if warm > 0.01:
        wx, wy = x + 40 * s, y - 6 * s
        pulse = 0.85 + 0.15 * math.sin(t * 2.4)
        ctx.set_source(rad_grad(wx, wy, 1, 62 * s * pulse, [(0, (1, 0.93, 0.62, 0.95 * warm * a)), (0.3, (1, 0.72, 0.3, 0.55 * warm * a)), (1, (1, 0.6, 0.2, 0))]))
        ellipse(ctx, wx, wy, 62 * s * pulse, 62 * s * pulse)
        ctx.fill()
        setc(ctx, (1, 0.97, 0.8, warm * a))
        ellipse(ctx, wx, wy, 9 * s, 9 * s)
        ctx.fill()
    ctx.save()
    ctx.translate(x - 6 * s * (1 if warm > 0.01 else 0), y)
    ctx.scale(k * throb, k * throb)
    ctx.move_to(-30, 8)
    ctx.curve_to(-34, -12, -18, -26, 2, -25)
    ctx.curve_to(22, -27, 36, -12, 33, 6)
    ctx.curve_to(31, 22, 12, 27, -6, 26)
    ctx.curve_to(-20, 26, -28, 20, -30, 8)
    ctx.close_path()
    ctx.set_source(lin_grad(-30, -26, 20, 26, [(0, hexc('#aeb4bd', a)), (0.55, hexc('#7d838e', a)), (1, hexc('#4f5560', a))]))
    ctx.fill_preserve()
    setc(ctx, (0.14, 0.14, 0.18, a))
    ctx.set_line_width(3.2 / max(k, 0.3))
    ctx.stroke()
    setc(ctx, (0.25, 0.27, 0.32, 0.7 * a))
    ctx.set_line_width(2 / max(k, 0.3))
    ctx.move_to(-12, -14)
    ctx.line_to(-4, -2)
    ctx.line_to(-10, 8)
    ctx.move_to(10, 4)
    ctx.line_to(18, 12)
    ctx.stroke()
    setc(ctx, (1, 1, 1, 0.35 * a))
    ellipse(ctx, -8, -16, 9, 3.5)
    ctx.fill()
    ctx.restore()


PROPS.update(stall17=stall, clutter17=clutter, tarp17=tarp, card17=corner_card, gloom17=gloom, rings17=rings,
             tears17=tears, stone17=stone, hand17=hand)

# ------------------------------------------------------------------ rain in front of the lens; no stock drum
RAIN = {}


def _foreground(ctx, tg):
    s = EP.shot_at(tg)
    amt = V(RAIN.get(s.name, 0.0), tg - s.start, s.dur)
    if amt <= 0.01:
        return
    ctx.save()
    ctx.identity_matrix()
    rnd = random.Random(8)
    for k in range(int(210 * amt)):
        near = rnd.random()
        sp = 1.25 + near * 1.35
        x = rnd.uniform(-40, 1160)
        y = ((rnd.random() + tg * sp) % 1.0) * 2200 - 140
        ln = 36 + 80 * near
        setc(ctx, (0.86, 0.92, 1.0, 0.09 + 0.17 * near))
        ctx.set_line_width(1.3 + 1.7 * near)
        ctx.move_to(x - y * 0.035, y)
        ctx.line_to(x - y * 0.035 - ln * 0.035, y + ln)
        ctx.stroke()
    ctx.rectangle(0, 0, W, H)               # rain haze
    setc(ctx, (0.75, 0.8, 0.9, 0.07 * min(amt, 1)))
    ctx.fill()
    ctx.restore()


E.foreground = _foreground


class M(Actor):
    """Actor that can be mirrored (flip), tipped (lean, radians) and shown for a time window."""

    def __init__(self, *a, flip=False, show=None, lean=0.0, **k):
        super().__init__(*a, **k)
        self.flip, self.show, self.lean = flip, show, lean

    def draw(self, ctx, tl, tg, d, ep):
        if self.show and not (self.show[0] <= tl < self.show[1]):
            return
        x, y = self.at
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(V(self.lean, tl, d))
        if self.flip:
            ctx.scale(-1, 1)
        ctx.translate(-x, -y)
        super().draw(ctx, tl, tg, d, ep)
        ctx.restore()


def SH(name, st=None, bowl=0.0, rain=0.0, gloom=0.0, dark=0.0, back=(), front=(), drum=True, **kw):
    """One shot on this episode's set. st = tea stall options; bowl: None hides it, 0 dry, 1 full."""
    sk = dict(shut=1.0)
    sk.update(st or {})
    pb = [('gloom17', 0, 0, 1, dict(a=gloom, dark=dark)), ('clutter17', 0, 0, 1), ('stall17', STALL[0], STALL[1], SS, sk),
          ('tarp17', 0, 0, 1, dict(wet=rain)), ('card17', 0, 0, 1)]
    if drum:
        pb.append(('drum', *DRUM))
    if bowl is not None:
        pb.append(('bowl', BOWL[0], BOWL[1], BS, dict(water=bowl)))
    pb += list(back)
    pf = list(front)
    if rain:
        RAIN[name] = rain
        pf.append(('rings17', 0, 0, 1, dict(a=rain)))
    kw.setdefault('wet', 1.0 if rain else 0.35)
    return EP.shot(name, props=False, puddle_on=False, rain=bool(rain), props_back=pb, props_front=pf, **kw)


def w_drum(**k):
    d = dict(eye=0.5, head_lift=0.55, look=(-0.85, -0.05), smile=0.0, blink=True)
    d.update(k)
    return M('whisker', 'curl', at=W_ON, scale=W_ON_S, flip=True, **d)


def tears_on(h, **k):
    return ('tears17', h[0], h[1], h[2], k)


WH_ON = curl_head(W_ON, W_ON_S, 0.55)
TG_H = sit_head('tiger', T_G)
TWO_A = (430, 1610, 2.0)                 # Tiger on the ground, Whisker on the drum
TWO_T = ((W_T[0] + T_T[0]) / 2 + 10, 1650, 2.25)   # under the tarp
STALL_CAM = (800, 1250, 1.95)
SEPIA = (1.10, 0.96, 0.76)

# ------------------------------------------------------------------ shots
def fr(a, b, f0, f1):
    """Eased a -> b between fractions f0..f1 of the shot."""
    return lambda tl, d: lerp(a, b, smooth((tl / d - f0) / max(f1 - f0, 1e-6)))


def fr2(a, b, f0, f1):
    return lambda tl, d: tuple(lerp(a[i], b[i], smooth((tl / d - f0) / max(f1 - f0, 1e-6))) for i in range(len(a)))

# ------------------------------------------------------------------ staging: both cats share the big drum, under the tarp
DRUM = (400, 1830, 1.6)
LID = DRUM[1] - 210 * DRUM[2]                # 1494
WD, TD = (322, LID + 8), (512, LID + 8)
WSC, TSC = 0.66, 0.74
T_NEAR = (446, LID + 10)                     # Tiger tucked into Whisker's side
Wh = lambda **k: Actor('whisker', 'sit', at=WD, scale=WSC, tail_side=-1, **k)
Ti = lambda **k: Actor('tiger', 'sit', at=TD, scale=TSC, **k)
TWO = lambda z0=1.85, z1=2.0: move((425, LID - 130, z0), (425, LID - 135, z1))
CW = lambda z0=2.2, z1=2.6: move((WD[0] + 10, LID - 115, z0), (WD[0] + 8, LID - 125, z1))
CT = lambda z0=2.3, z1=2.7: move((TD[0], LID - 110, z0), (TD[0], LID - 118, z1))
STW = lambda **k: tears_on(sit_head('whisker', WD, WSC), **k)
CHEST = (TD[0], TD[1] - 86 * TSC * CAST['tiger']['size'])
SEPIA = (1.10, 0.96, 0.76)
OLDMAN = dict(shut=0.0, who=1, old=1, stove=1, steam=1, glasses=1, nod=lambda tl, d: 0.5 + 0.5 * math.sin(tl * 0.9))
SUN = dict(tod='sunset', rays=0.2)
BLUE = dict(brows=-0.8, smile=-0.9)

# ---- cold open: the bowl
SH('cold1', lines=['co1'], pre=0.5, post=0.5, music='calm', rays=0.4, bowl=1, st=OLDMAN, cam=move((790, 1270, 1.7), (780, 1300, 2.0)),
   actors=[Actor('whisker', 'eat', at=(655, 1500), face=1, scale=0.42)])
SH('cold2', lines=['co2'], pre=0.8, post=0.4, fade=True, music='sad', rays=0.2, cam=move((740, 1350, 1.9), (715, 1390, 2.3)),
   actors=[Actor('tiger', 'sit', at=(640, 1516), look=ease_look((0.8, 0.7), (-0.8, -0.3), 1.4, 2.2), brows=-0.7, smile=-0.8, eye=1)])
SH('cliffhanger', lines=['co3'], pre=0.4, post=1.2, rays=0.2, cam=CW(2.0, 2.7), front=[STW(a=ease(0, 1, 3.6, 5), drops=ease(0, 1, 5, 6))],
   actors=[Wh(look=(0.6, 0.5), eye=0.8, blink=False, **BLUE)])
intro_slot(EP, puddle_on=False)
SH('title', dur=4.2, music='intro', rays=0.25, cam=move((540, 960, 1.0), (560, 1100, 1.06)))

# ---- missing somebody
SH('memory', lines=['n1'], pre=0.6, post=0.5, fade=True, card='A winter, long ago', tint=SEPIA, rays=0.5, music='wise', st=OLDMAN, bowl=1,
   cam=move((790, 1290, 1.8), (780, 1310, 2.15)), actors=[Actor('whisker', 'eat', at=(674, 1500), face=1, scale=0.36)])
SH('died', lines=['n2'], pre=0.6, post=0.8, fade=True, music='sad', **SUN, sfx=[(0.4, 'bell')], cam=move((560, 1360, 1.25), (520, 1390, 1.4)),
   actors=[Wh(look=(0.8, -0.2), eye=0.75, head_dy=5, **BLUE), Ti(look=(0.8, -0.2), eye=0.9, head_dy=4, **BLUE),
           Actor('mithu', 'sit', at=(690, 1660), look=(0.7, -0.6), eye=0.9, **BLUE), Actor('megh', 'sit', at=(810, 1640), look=(0.4, -0.6), eye=0.8, **BLUE)])
SH('friend', lines=['w1'], pre=0.4, post=0.5, **SUN, cam=CW(2.2, 2.5), front=[STW(drops=0.7)], actors=[Wh(look=(0.7, 0.2), eye=0.75, blink=False, **BLUE)])
SH('stone', lines=['t1'], pre=0.3, post=0.6, **SUN, cam=CT(2.2, 2.7), front=[('stone17', CHEST[0], CHEST[1], 0.46, dict(a=ease(0, 0.95, 3.6, 5)))],
   actors=[Ti(look=ease_look((-0.7, 0), (0, 0.9), 1.6, 2.6), eye=0.9, brows=-0.9, smile=-1)])
SH('one_too', lines=['w2'], pre=0.3, post=0.4, **SUN, cam=TWO(1.85, 2.0),
   actors=[Wh(look=(0.7, 0.1), eye=0.75, brows=-0.7, smile=-0.2, tilt=0.06), Ti(look=(-0.7, 0), eye=0.95, **BLUE)])
SH('never_sad', lines=['t2', 'w3'], pre=0.2, gap=0.5, post=0.6, music='wise', **SUN, cam=TWO(1.95, 2.15),
   actors=[Wh(look=(0.7, 0.1), eye=0.75, brows=-0.7, smile=0.1, tilt=0.07), Ti(look=(-0.7, 0), eye=1, brows=-0.7, smile=ease(-0.2, -0.9, 6, 8))])
SH('let_it_rain', lines=['t3', 'w4'], pre=0.3, gap=0.6, post=1.6, **SUN, sfx=[(7.0, 'rumble')], gloom=fr(0, 1, 0.5, 0.95),
   cam=FnCam(fr2((425, LID - 135, 2.0), (500, 1060, 1.2), 0.55, 0.97)),
   actors=[Wh(look=ease_look((0.7, 0.1), (0.2, -0.9), 4.6, 5.6), eye=0.8, brows=-0.6, smile=0.2), Ti(look=ease_look((-0.7, 0), (0, -0.9), 6.4, 7.2), eye=0.95, **BLUE)])

# ---- rain
SH('rain', lines=['n3'], pre=0.6, post=0.7, fade=True, tod='grey', gloom=1.0, rain=fr(0.35, 0.9, 0, 0.4), music='sad', sfx=[(0.3, 'rumble')],
   cam=move((540, 1180, 1.02), (500, 1330, 1.25)), actors=[Wh(look=(0.6, -0.2), eye=0.75, **BLUE), Ti(look=(0.5, -0.2), eye=0.9, **BLUE)])
WET = dict(tod='grey', gloom=1.0, rain=0.7)
LEAN = lambda a=-0.12, **k: M('tiger', 'sit', at=T_NEAR, scale=TSC, lean=a, **k)
SNUG = lambda z0, z1: move((400, LID - 130, z0), (398, LID - 135, z1))
SH('cry', lines=['n4'], pre=0.4, post=1.2, fade=True, **WET, cam=SNUG(2.0, 2.4), front=[STW(drops=0.8)],
   actors=[Wh(look=(0.6, 0.6), eye=0.6, brows=-0.8, smile=-0.2, tilt=0.08, blink=False), LEAN(look=(0, 0.6), brows=-1.0, smile=-1, eye=ease(0.7, 0.0, 1, 2), blink=False, head_dx=shaky(0.9))])
NIGHT = dict(tod='rainnight', gloom=1.0, dark=1.0, rain=0.5)
SH('singer', lines=['w5', 't4', 'w6'], pre=0.7, gap=0.4, post=0.5, fade=True, card='Very late', music='calm', **NIGHT, cam=SNUG(2.0, 2.2),
   actors=[Wh(look=ease_look((0.1, -0.6), (0.7, 0.3), 3.4, 4.4), eye=0.75, brows=-0.4, smile=ease(0.3, 1.2, 4, 6)), LEAN(-0.08, look=ease_look((0, 0.4), (-0.6, -0.3), 5, 6), eye=0.95, brows=-0.6, smile=ease(-0.6, 0.9, 6, 8))])
SH('laughing', lines=['t5', 'w7'], pre=0.1, gap=0.5, post=0.6, **NIGHT, cam=SNUG(2.1, 2.3),
   actors=[Wh(look=(0.7, 0.3), eye=0.75, brows=-0.4, smile=1.1, tilt=0.08), LEAN(-0.05, look=(-0.6, -0.3), eye=1, brows=lambda tl, d: -0.2 if tl < 1.8 else -0.8, smile=lambda tl, d: 1.3 if tl < 1.8 else 0.0 if tl < 6 else 0.7)])
SH('softer', lines=['t6', 'w8'], pre=0.4, gap=0.7, post=1.2, music='wise', tod='rainnight', gloom=1.0, dark=1.0, rain=fr(0.6, 0.2, 0.4, 1.0), cam=SNUG(2.1, 2.4),
   actors=[Wh(look=fr2((0.7, 0.3), (0.6, -0.5), 0.3, 0.42), eye=0.75, brows=-0.5, smile=0.5), LEAN(-0.12, look=fr2((-0.6, -0.3), (0.4, -0.4), 0.4, 0.5), eye=fr(0.95, 0.35, 0.6, 0.95), brows=-0.7, smile=fr(-0.6, 0.4, 0.6, 0.9))])
SH('pale', lines=['n5'], pre=0.5, post=0.7, fade=True, tod='pale', wet=1.0, music='calm', sfx=[(0.6, 'drips'), (3.0, 'drips')], cam=move((540, 1260, 1.15), (520, 1180, 1.06)),
   actors=[Wh(look=(0.5, -0.5), eye=0.75, brows=-0.5), Ti(look=(0.2, -0.6), eye=0.9, brows=-0.6, smile=-0.3)])

# ---- the shutter goes up
MORN = dict(tod='morning', wet=0.6)
OPEN = dict(shut=0.0, who=1, stove=1, steam=1, glasses=1, jug=1)
SH('shutter', lines=['n6'], pre=0.7, post=0.9, fade=True, card='The third morning', music='reveal', rays=0.45, **MORN,
   st=dict(shut=ease(1.0, 0.0, 4.0, 6.6), who=1, glasses=0), sfx=[(3.8, 'rattle')], cam=move((790, 1262, 1.8), (800, 1240, 2.0)))
SH('grandson', lines=['n7'], pre=0.3, post=0.8, music='calm', rays=0.5, **MORN, st=dict(shut=0.0, who=1, stove=1, steam=ease(0, 1, 3, 5), glasses=0, jug=1),
   cam=move((815, 1215, 2.1), (825, 1180, 2.5), 0.4, 4.6))


def bowl_y(tl, d):
    return lerp(BOWL[1] - 190, BOWL[1], smooth((tl - 2.6) / 1.9))


def hand_y(tl, d):
    return bowl_y(tl, d) - 34 * BS - 330 * smooth((tl - 5.0) / 1.2)


SING = lambda tl, d: 0.5 + 0.5 * math.sin(tl * 4.2) if tl > 7 else 0.0
SH('same_spot', lines=['n8'], pre=0.3, post=1.0, rays=0.5, **MORN, bowl=None, sfx=[(0.6, 'pour'), (4.45, 'thud')],
   st=dict(OPEN, who=lambda tl, d: 1 if tl > 6.2 else 0, nod=SING),
   cam=FnCam(lambda tl, d: tuple(lerp(a, b, smooth((tl - 5.4) / 1.8)) for a, b in ((765, 815), (1530, 1220), (3.0, 2.2)))),
   front=[('bowl', BOWL[0], bowl_y, BS, dict(water=1)), ('hand17', BOWL[0] - 6, hand_y, 0.5, dict(show=lambda tl, d: 1 if tl < 6.2 else 0))])
SH('just_like_him', lines=['t7', 'w9'], pre=0.3, gap=0.4, post=0.8, music='reveal', rays=0.5, **MORN, bowl=1, st=OPEN, cam=TWO(1.85, 2.1),
   front=[STW(a=ease(0, 0.8, 3, 4.5), drops=0.4)],
   actors=[Wh(look=(0.8, -0.1), eye=0.8, brows=-0.7, smile=1.1, blink=False), Ti(look=ease_look((0.8, -0.1), (-0.7, 0), 1, 1.8), eye=1, brows=-0.4, smile=1.3)])
SH('warm', lines=['t8'], pre=0.4, post=0.8, music='calm', rays=0.5, **MORN, bowl=1, st=OPEN, cam=CT(2.3, 2.7),
   front=[('stone17', CHEST[0], CHEST[1], 0.46, dict(a=0.95, size=fr(1.0, 0.62, 0.3, 0.55), warm=fr(0, 1, 0.55, 0.8)))],
   actors=[Ti(look=(0, 0.9), eye=0.9, brows=-0.5, smile=fr(-0.4, 0.8, 0.5, 0.85))])
SH('keep_him', lines=['w10'], pre=0.3, post=0.9, music='home', rays=0.5, **MORN, bowl=1, st=OPEN, cam=TWO(1.95, 2.2),
   actors=[Wh(look=(0.7, 0.2), eye=0.75, brows=-0.5, smile=0.9, tilt=0.08), Ti(look=(-0.7, 0), eye=0.95, brows=-0.5, smile=0.8)])
SH('tiger_asks', lines=['t9'], pre=0.4, post=2.0, music='calm', rays=0.5, **MORN, bowl=1, st=OPEN, cam=CT(2.2, 2.6), actors=[Ti(look=EYES, eye=1, brows=-0.5, smile=0.3, tilt=ease(0, 0.12, 2, 3.4))])
SH('tell_a_story', lines=['w11'], pre=0.2, post=0.7, rays=0.5, **MORN, bowl=1, st=OPEN, cam=CW(2.1, 2.4), actors=[Wh(look=EYES, eye=0.85, brows=-0.4, smile=0.9, tilt=0.06)])
SH('another_one', lines=['t10'], pre=0.6, post=4.2, fade=True, music='home', **SUN, bowl=1, st=OPEN, cam=move((400, LID - 130, 2.1), (450, LID - 200, 1.5), 3, 8),
   actors=[Wh(look=(0.7, 0.3), eye=0.75, brows=-0.4, smile=1.1, tilt=0.06), LEAN(-0.1, look=(-0.6, -0.3), eye=ease(0.8, 0.0, 4, 7), smile=1, brows=-0.4)])
story_end(EP, 't10')
SH('end', lines=['w12'], pre=0.9, post=3.5, music='wise', **SUN, bowl=1, st=OPEN, cam=move((500, 1290, 1.2), (500, 1270, 1.28)),
   actors=[Wh(look=EYES, eye=0.8, smile=0.9, brows=-0.3), LEAN(-0.1, eye=0.0, smile=0.9)])

# the 2:59 download copy: the bowl, the crying, the singing and the shutter stay
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('one_too', 'laughing', 'softer', 'pale', 'tiger_asks', 'tell_a_story', 'friend', 'memory'),
               hold={'another_one': 2.2, 'end': 1.8})
