"""Episode 12: The Usefulness of the Useless (utility / self-worth). Remade 2026-12-22 like ep01/ep02: Whisker has the
same sore place, a kicked drum keeps everybody dry, and Tiger stays with Mithu. Voices: ElevenLabs (tts='eleven').
Episode-specific props (truck, men, steel drums, the tipped-over drum, rain, lightning) live in this file, so the shared
framework is untouched."""
import random
import numpy as np
from whisker.engine import *
from whisker.remake import *
import whisker.engine as eng

S = SPOTS
EP = Episode(
    id='ep12', title='The Usefulness of the Useless',
    nugget="Don't measure your worth by someone else's ruler.",
    nugget_sub='Somebody who stays is the best thing there is.',
    source='sage Zhuangzi, and Tao Te Ching 11', tod='dusk', rain=False, seed=12, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[warmly] Have you ever thought, everybody is good at something... except me? [softly] Tiger thought so too.'),
    ('co2', 'tiger', "[sad] Kaalu's good at catching. Bruno's good at being big. [voice breaking] And I'm good at nothing."),
    ('co3', 'narrator', '[whispers] But that night, a terrible storm was coming. And somebody very small would need the one thing that only Tiger could do.'),
    ('n1', 'narrator', '[warmly] In the alley, everybody had a job.'),
    ('n1b', 'narrator', 'Kaalu could catch a rat in the dark.'),
    ('n1c', 'narrator', 'Megh knew every kitchen window.'),
    ('n1d', 'narrator', 'Bruno could scare away any dog.'),
    ('n1e', 'narrator', '[amused] Even little Mithu could squeeze through any gap.'),
    ('t1', 'tiger', '[sad] Whisker, what am I good at?'),
    ('w1', 'whisker', '[warmly] Hm. What makes you ask?'),
    ('t2', 'tiger', "[upset] I tried to catch a rat, and it laughed at me. I tried to scare a dog, and he licked me. [voice breaking] I'm no use to anybody."),
    ('w2', 'whisker', "[softly] Oh, that's a sore place. I've got one just like it."),
    ('t3', 'tiger', '[surprised] You?'),
    ('w3', 'whisker', "[softly] I'm old, Tiger. I can't jump like I used to. Some days I sit here on this old drum, and I think, what use am I now?"),
    ('t4', 'tiger', "[shocked] But you're WHISKER! You're... [softly] you're the one I come home to."),
    ('w4', 'whisker', '[touched] Am I? [softly] Thank you. I needed to hear that.'),
    ('n2', 'narrator', '[worried] Just then, a big truck came rumbling into the alley. The men took the shiny drums, and the new crates, and the copper pipe.'),
    ('n3', 'narrator', '[softly] Then one of them came to the old blue drum. He gave it a kick. Useless, he said. And he left it there.'),
    ('t5', 'tiger', '[sad] Poor old drum. [softly] I know how you feel.'),
    ('n4', 'narrator', '[worried] And that night, the rain came. Hard, and cold, and sideways. And there was only one dry place in the whole alley.'),
    ('n5b', 'narrator', '[excited] In went Megh! In went Mithu! Kaalu, dripping wet. Bruno, squashing everybody. Tiger. And Whisker, last of all.'),
    ('t6', 'tiger', "[in awe] We're all inside the useless drum!"),
    ('n6', 'narrator', '[scared] Then came the thunder. And little Mithu started to shake.'),
    ('mi1', 'mithu', '[crying] I want it to stop! I want my mummy!'),
    ('t7', 'tiger', "[worried] I can't stop the thunder. [softly] I don't know what to do. [gently] Can I just... hold you?"),
    ('n7', 'narrator', '[softly] So Tiger curled himself around that shivering little kitten. And he purred. Low, and slow, and warm. All night long.'),
    ('mi2', 'mithu', '[happy] I slept! I slept the whole night! Tiger made the thunder go small!'),
    ('m1', 'megh', "[warmly] It wasn't just you, Mithu. I heard him purring, and I stopped being frightened too."),
    ('b1', 'bruno', "[gruffly] I wasn't frightened. [quietly] But it was nice."),
    ('t8', 'tiger', "[amazed] I didn't do anything. I only stayed."),
    ('w5', 'whisker', "[softly] I know. [warmly] I've had a lot of cold nights, Tiger. Somebody who stays is the best thing there is."),
    ('t9', 'tiger', "[curious] Do you ever feel like you're not good at anything? [softly] I do. It feels really heavy."),
    ('w6', 'whisker', '[gently] I do, too. [warmly] Then we can carry it together.'),
    ('t10', 'tiger', "[happy] Whisker? I think this is the best drum in the whole world. [giggles] And I think it's got the best cats in it."),
    ('w7', 'whisker', "[warmly] You don't have to be the fastest, little one. Or the biggest. [softly] I'm just so glad that you're here."),
])


# ---------------------------------------------------------------- helpers
def shot_named(name):
    return next(s for s in EP.shots if s.name == name)


def wt(shot, line, word=None, off=0.0):
    """Local time in `shot` when `word` of `line` is spoken (estimated from its position in the text)."""
    s = shot_named(shot)
    st = dict(s.line_at)[line]
    l = EP.L[line]
    k = l['text'].index(word) / len(l['text']) if word else 0
    return st + l['dur'] * k + off


def ds(y):
    return depth_scale(y)


def seg(tl, a, b):
    return smooth((tl - a) / max(b - a, 1e-6))


# ---------------------------------------------------------------- episode props
def blue_drum(ctx, x, y, s=1.0, t=0.0, shake=0.0):
    """The old dented blue drum, upright."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(shake * 0.05)
    ctx.translate(-x + shake * 9, -y)
    setc(ctx, (0, 0, 0, 0.22))
    ellipse(ctx, x + 20 * s, y + 4 * s, 150 * s, 26 * s)
    ctx.fill()
    drum(ctx, x, y, s)
    w, h = 120 * s, 210 * s
    # the dent: a caved-in crescent on the side
    ctx.move_to(x + w * 0.2, y - h * 0.86)
    ctx.curve_to(x + w * 0.75, y - h * 0.7, x + w * 0.75, y - h * 0.45, x + w * 0.25, y - h * 0.36)
    ctx.curve_to(x + w * 0.5, y - h * 0.5, x + w * 0.5, y - h * 0.68, x + w * 0.2, y - h * 0.86)
    setc(ctx, '#12294a', 0.6)
    ctx.fill()
    ctx.move_to(x + w * 0.2, y - h * 0.86)
    ctx.curve_to(x + w * 0.75, y - h * 0.7, x + w * 0.75, y - h * 0.45, x + w * 0.25, y - h * 0.36)
    setc(ctx, '#9fc6ea', 0.55)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    # rust skirt round the bottom
    rnd = random.Random(7)
    for _ in range(26):
        setc(ctx, '#8a4a22', 0.5)
        ellipse(ctx, x + rnd.uniform(-w, w) * 0.95, y - rnd.uniform(0, h * 0.16), rnd.uniform(6, 20) * s, rnd.uniform(4, 10) * s)
        ctx.fill()
    ctx.restore()


def steel_drum(ctx, x, y, s=1.0, t=0.0):
    setc(ctx, (0, 0, 0, 0.2))
    ellipse(ctx, x + 10 * s, y + 3 * s, 132 * s, 22 * s)
    ctx.fill()
    w, h = 120 * s, 210 * s
    ctx.rectangle(x - w, y - h, 2 * w, h)
    ctx.set_source(lin_grad(x - w, 0, x + w, 0, [(0, '#6d7884'), (0.22, '#f7fbff'), (0.4, '#b9c4cf'), (0.7, '#dfe7ee'), (1, '#59636e')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * max(s, 0.5))
    ctx.stroke()
    for yy in (0.3, 0.64):
        ctx.move_to(x - w, y - h * yy)
        ctx.curve_to(x - w * 0.3, y - h * yy + 10 * s, x + w * 0.3, y - h * yy + 10 * s, x + w, y - h * yy)
        setc(ctx, '#7d8894')
        ctx.set_line_width(5 * s)
        ctx.stroke()
    ellipse(ctx, x, y - h, w, 26 * s)
    fill_stroke(ctx, '#eef3f7', 4 * max(s, 0.5))
    # sparkle
    k = 0.6 + 0.4 * math.sin(t * 3 + x)
    setc(ctx, (1, 1, 1, 0.9 * k))
    cx, cy = x - w * 0.5, y - h * 0.8
    for a in range(4):
        ctx.move_to(cx, cy)
        ctx.line_to(cx + math.cos(a * math.pi / 2) * 22 * s * k, cy + math.sin(a * math.pi / 2) * 22 * s * k)
    ctx.set_line_width(4 * s)
    ctx.stroke()


def new_crate(ctx, x, y, s=1.0, t=0.0):
    crate(ctx, x - 60 * s, y, 120 * s, 100 * s, '#e0b878')


def pipe(ctx, x, y, s=1.0, t=0.0, ang=-1.2):
    """Copper pipe; (x, y) = lower end."""
    L = 330 * s
    x2, y2 = x + math.cos(ang) * L, y + math.sin(ang) * L
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x, y); ctx.line_to(x2, y2)
    setc(ctx, LINE); ctx.set_line_width(26 * s); ctx.stroke()
    ctx.move_to(x, y); ctx.line_to(x2, y2)
    setc(ctx, '#c9713a'); ctx.set_line_width(19 * s); ctx.stroke()
    ctx.move_to(x - 4 * s, y - 4 * s); ctx.line_to(x2 - 4 * s, y2 - 4 * s)
    setc(ctx, '#f6b98a', 0.9); ctx.set_line_width(5 * s); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)


def truck(ctx, x, y, s=1.0, t=0.0, load=0, rumble=0.0):
    """Small goods truck seen from behind. (x, y) = ground centre. load = how much is in the bed (0-5)."""
    y += math.sin(t * 31) * 2.5 * rumble * s
    w, hb = 330 * s, 300 * s           # half width, tailgate height
    lw = max(4 * s, 2)
    setc(ctx, (0, 0, 0, 0.3))
    ellipse(ctx, x, y + 4 * s, w * 1.1, 36 * s)
    ctx.fill()
    for k in (-1, 1):                 # wheels
        ctx.rectangle(x + k * w * 0.72 - 55 * s, y - 130 * s, 110 * s, 130 * s)
        fill_stroke(ctx, '#1d1b1e', lw)
    # cab roof beyond the bed
    ctx.rectangle(x - w * 0.8, y - 900 * s, w * 1.6, 380 * s)
    fill_stroke(ctx, '#e7a531', lw)
    ctx.rectangle(x - w * 0.6, y - 840 * s, w * 1.2, 170 * s)
    fill_stroke(ctx, '#3d5566', lw)
    # load in the bed
    ld = int(load + 1e-6)
    spots = [(-0.55, 0), (0.5, 0), (0, 0), (-0.2, 1), (0.35, 1)]
    for i in range(min(ld, 5)):
        px, row = spots[i]
        yy = y - hb - 60 * s - row * 150 * s
        if i in (0, 1, 4):
            steel_drum(ctx, x + px * w, yy + 150 * s, 0.9 * s, t)
        else:
            new_crate(ctx, x + px * w, yy + 110 * s, 1.5 * s)
    # side rails
    for k in (-1, 1):
        ctx.rectangle(x + k * w - 12 * s, y - hb - 330 * s, 24 * s, 330 * s)
        fill_stroke(ctx, '#2e6b5e', lw)
    # tailgate
    ctx.rectangle(x - w, y - hb - 90 * s, 2 * w, hb)
    ctx.set_source(lin_grad(0, y - hb - 90 * s, 0, y - 90 * s, [(0, '#3f8f7c'), (1, '#2a6557')]))
    ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(lw); ctx.stroke()
    ctx.rectangle(x - w * 0.9, y - hb - 60 * s, 1.8 * w, hb * 0.5)
    setc(ctx, '#f3d27a'); ctx.set_line_width(lw * 0.8); ctx.stroke()
    ctx.select_font_face('Yatra One', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(66 * s)
    txt = 'HORN OK PLEASE'
    e = ctx.text_extents(txt)
    ctx.move_to(x - e.x_advance / 2, y - hb + 30 * s)
    setc(ctx, '#ffe9a8'); ctx.show_text(txt)
    for k in (-1, 1):                 # tail lights
        ctx.rectangle(x + k * w * 0.8 - 30 * s, y - 150 * s, 60 * s, 40 * s)
        fill_stroke(ctx, '#e0402c', lw * 0.7)
    ctx.rectangle(x - w * 0.9, y - 100 * s, w * 1.8, 30 * s)
    fill_stroke(ctx, '#35373c', lw * 0.7)
    if rumble:                        # exhaust puffs
        for k in range(3):
            ph = (t * 1.3 + k / 3) % 1
            setc(ctx, (0.75, 0.72, 0.7, 0.4 * (1 - ph)))
            ellipse(ctx, x - w * 0.6 - ph * 60 * s, y - 60 * s - ph * 90 * s, (30 + 50 * ph) * s, (24 + 40 * ph) * s)
            ctx.fill()


def man(ctx, x, y, s=1.0, t=0.0, walk=0.0, face=1, front=0, kick=0.0, carry=0.0, vest='#f08a24', shirt='#5d7fa3'):
    """Simple worker figure. (x, y) = feet; s scales a 1150-px-tall man. face ±1 = which way he leans/kicks."""
    H = 900 * s
    lw = max(4.2 * s * 1.2, 1.6)
    ph = t * 7 * walk
    bob = abs(math.sin(ph)) * 0.012 * H * walk
    hip_y, sh_y, head_y = y - 0.48 * H - bob, y - 0.80 * H - bob, y - 0.905 * H - bob
    setc(ctx, (0, 0, 0, 0.22))
    ellipse(ctx, x, y + 0.004 * H, 0.14 * H, 0.022 * H)
    ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)

    def limb(x0, y0, x1, y1, wd, col):
        ctx.move_to(x0, y0); ctx.line_to(x1, y1)
        setc(ctx, LINE); ctx.set_line_width(wd + 2 * lw); ctx.stroke()
        ctx.move_to(x0, y0); ctx.line_to(x1, y1)
        setc(ctx, col); ctx.set_line_width(wd); ctx.stroke()

    def leg(side, ang, col='#3b4252'):
        hx = x + side * 0.045 * H
        L = 0.47 * H
        fx, fy = hx + math.sin(ang) * L, hip_y + math.cos(ang) * L
        limb(hx, hip_y, fx, fy, 0.075 * H, col)
        ctx.save()
        ctx.translate(fx, fy)
        ctx.rotate(-ang * 0.8)
        ctx.rectangle(-0.045 * H if face > 0 else -0.075 * H, -0.035 * H, 0.12 * H, 0.05 * H)
        fill_stroke(ctx, '#2a2422', lw)
        ctx.restore()

    sw = math.sin(ph) * 0.32 * walk
    leg(-1, -sw, '#343a48')
    leg(1, sw + kick * 1.15 * face)
    # torso
    tw = 0.115 * H
    ctx.move_to(x - tw, sh_y)
    ctx.line_to(x + tw, sh_y)
    ctx.line_to(x + tw * 0.86, hip_y + 0.03 * H)
    ctx.line_to(x - tw * 0.86, hip_y + 0.03 * H)
    ctx.close_path()
    fill_stroke(ctx, shirt, lw)
    # vest
    ctx.move_to(x - tw * 0.98, sh_y + 0.01 * H)
    ctx.line_to(x + tw * 0.98, sh_y + 0.01 * H)
    ctx.line_to(x + tw * 0.9, hip_y - 0.03 * H)
    ctx.line_to(x - tw * 0.9, hip_y - 0.03 * H)
    ctx.close_path()
    fill_stroke(ctx, vest, lw)
    for yy in (0.36, 0.62):
        ctx.rectangle(x - tw * 0.94, sh_y + (hip_y - sh_y) * yy, tw * 1.88, 0.018 * H)
        setc(ctx, '#f4f0d0'); ctx.fill()
    if front:
        ctx.move_to(x, sh_y + 0.01 * H); ctx.line_to(x, hip_y - 0.03 * H)
        setc(ctx, LINE); ctx.set_line_width(lw * 0.7); ctx.stroke()
    # arms
    for side in (-1, 1):
        ax = x + side * tw * 1.05
        if carry:
            limb(ax, sh_y + 0.02 * H, ax + side * 0.01 * H, sh_y + 0.17 * H, 0.05 * H, shirt)
            limb(ax + side * 0.01 * H, sh_y + 0.17 * H, x + side * 0.07 * H, sh_y + 0.23 * H, 0.045 * H, '#b5804f')
        else:
            a = -side * math.sin(ph) * 0.3 * walk + side * 0.06
            limb(ax, sh_y + 0.02 * H, ax + math.sin(a) * 0.3 * H, sh_y + 0.02 * H + math.cos(a) * 0.3 * H, 0.05 * H, shirt)
            ctx.arc(ax + math.sin(a) * 0.32 * H, sh_y + 0.02 * H + math.cos(a) * 0.32 * H, 0.026 * H, 0, 6.3)
            fill_stroke(ctx, '#b5804f', lw)
    # neck + head
    ctx.rectangle(x - 0.025 * H, head_y + 0.04 * H, 0.05 * H, 0.06 * H)
    fill_stroke(ctx, '#a9764a', lw)
    r = 0.068 * H
    ctx.arc(x, head_y, r, 0, 6.3)
    fill_stroke(ctx, '#b5804f', lw)
    if front:
        ctx.arc(x, head_y - r * 0.15, r * 1.02, math.pi * 1.05, math.pi * 1.95)
        ctx.close_path()
        fill_stroke(ctx, '#1e1a1a', lw)
        for side in (-1, 1):
            ctx.arc(x + side * r * 0.36, head_y + r * 0.1, r * 0.09, 0, 6.3)
            setc(ctx, LINE); ctx.fill()
        ctx.move_to(x - r * 0.4, head_y + r * 0.5)
        ctx.curve_to(x - r * 0.15, head_y + r * 0.38, x + r * 0.15, head_y + r * 0.38, x + r * 0.4, head_y + r * 0.5)
        setc(ctx, '#1e1a1a'); ctx.set_line_width(r * 0.16); ctx.stroke()
    else:
        ctx.arc(x, head_y - r * 0.05, r * 1.03, math.pi * 0.85, math.pi * 2.15)
        ctx.close_path()
        fill_stroke(ctx, '#1e1a1a', lw)
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)


R0 = 250


def _hull(ctx, x, cy, R, dx, dy):
    """Outline of a cylinder lying on its side: mouth circle at (x, cy), far end offset by (dx, dy)."""
    a = math.atan2(dy, dx)
    ctx.new_path()
    ctx.arc(x + dx, cy + dy, R, a - math.pi / 2, a + math.pi / 2)
    ctx.arc(x, cy, R, a + math.pi / 2, a + 3 * math.pi / 2)
    ctx.close_path()


def drum_side(ctx, x, y, s=1.0, t=0.0, part='back', glow=0.35):
    """The blue drum lying on its side, open mouth toward us. (x, y) = ground under the mouth."""
    R = R0 * s
    cy = y - R
    dx, dy = -175 * s, -62 * s
    rim = 24 * s
    if part == 'back':
        setc(ctx, (0, 0, 0, 0.3))
        ellipse(ctx, x - 60 * s, y + 6 * s, R * 1.25, 40 * s)
        ctx.fill()
        _hull(ctx, x, cy, R, dx, dy)
        ctx.set_source(lin_grad(x, cy - R, x, cy + R, [(0, '#5d9bd0'), (0.3, '#2f6fa8'), (0.75, '#22507e'), (1, '#16324f')]))
        ctx.fill_preserve()
        setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
        ctx.save()
        _hull(ctx, x, cy, R, dx, dy)
        ctx.clip()
        for k in (0.36, 0.7):          # ribs
            ctx.arc(x + dx * k, cy + dy * k, R, 0, 6.3)
            setc(ctx, '#173a5e', 0.8); ctx.set_line_width(7 * s); ctx.stroke()
        rnd = random.Random(5)
        for _ in range(34):            # rust
            a = rnd.uniform(0, 6.3)
            k = rnd.uniform(0.2, 1)
            setc(ctx, '#9a5a2c', 0.4)
            ellipse(ctx, x + dx * k + math.cos(a) * R * 0.97, cy + dy * k + math.sin(a) * R * 0.97, rnd.uniform(8, 26) * s, rnd.uniform(6, 16) * s)
            ctx.fill()
        ctx.restore()
        # mouth rim + hollow
        ctx.arc(x, cy, R, 0, 6.3)
        fill_stroke(ctx, '#6fa7d6', 5)
        ctx.arc(x, cy, R - rim, 0, 6.3)
        ctx.set_source(rad_grad(x + 30 * s, cy + 90 * s, 10, R * 1.2, [(0, mix('#2a2030', '#e8a860', glow)), (0.6, mix('#17131d', '#7a4a34', glow)), (1, '#0d0b12')]))
        ctx.fill_preserve()
        setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
        # dent in the rim (top right)
        ctx.save()
        ctx.arc(x, cy, R - 3, 0, 6.3); ctx.arc_negative(x, cy, R - rim + 3, 6.3, 0); ctx.clip()
        ctx.arc(x + R * 0.62, cy - R * 0.7, 46 * s, 0, 6.3)
        setc(ctx, '#17385c', 0.55); ctx.fill()
        ctx.restore()
        # inner floor shading
        ctx.save()
        ctx.arc(x, cy, R - rim, 0, 6.3)
        ctx.clip()
        ellipse(ctx, x, y - rim - 10 * s, R * 0.9, 70 * s)
        setc(ctx, (1, 0.8, 0.55, 0.10 + 0.1 * glow)); ctx.fill()
        ctx.restore()
    else:                              # front lip, drawn over the cats' paws
        ctx.save()
        ctx.rectangle(x - R - 10, y - 46 * s, 2 * R + 20, 80 * s)
        ctx.clip()
        ctx.arc(x, cy, R - rim / 2, 0, 6.3)
        setc(ctx, LINE); ctx.set_line_width(rim + 8); ctx.stroke()
        ctx.arc(x, cy, R - rim / 2, 0, 6.3)
        setc(ctx, '#5f97c8'); ctx.set_line_width(rim); ctx.stroke()
        rnd = random.Random(9)
        for _ in range(8):
            a = rnd.uniform(1.2, 1.95)
            setc(ctx, '#9a5a2c', 0.55)
            ellipse(ctx, x + math.cos(a) * (R - rim / 2), cy + math.sin(a) * (R - rim / 2), rnd.uniform(8, 18) * s, 6 * s)
            ctx.fill()
        ctx.restore()


def cast_prop(ctx, x, y, s=1.0, t=0.0, items=(), tl=0.0, d=1.0, clip=None):
    """Draw actors from a prop layer, each visible only during [a, b) and optionally clipped to the drum mouth."""
    for it in items:
        a = it['a']() if callable(it.get('a')) else it.get('a', -1)
        b = it['b']() if callable(it.get('b')) else it.get('b', 1e9)
        if not (a <= tl < b):
            continue
        act = it['mk']() if callable(it['mk']) else it['mk']
        ctx.save()
        if it.get('clip') and clip:
            ctx.arc(clip[0], clip[1], clip[2], 0, 6.3)
            ctx.clip()
        act.draw(ctx, tl, t, d, EP)
        ctx.restore()


def rain_prop(ctx, x, y, s=1.0, t=0.0, amt=1.0):
    """Hard, slanted rain in screen space."""
    ctx.save()
    ctx.identity_matrix()
    f = int(t * FPS)
    rnd = random.Random(f * 7919)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for layer, (n, L, wd, al) in enumerate(((150, 70, 2.0, 0.16), (90, 120, 3.0, 0.24), (36, 190, 4.5, 0.3))):
        for _ in range(int(n * amt)):
            px, py = rnd.uniform(-200, W + 100), rnd.uniform(-100, H)
            ctx.move_to(px, py)
            ctx.line_to(px + L * 0.62, py + L)
            setc(ctx, (0.82, 0.88, 1.0, al))
            ctx.set_line_width(wd)
            ctx.stroke()
    # splashes on the ground
    for _ in range(int(40 * amt)):
        px, py = rnd.uniform(0, W), rnd.uniform(H * 0.72, H)
        ctx.arc(px, py, rnd.uniform(4, 12), math.pi, 2 * math.pi)
        setc(ctx, (0.85, 0.9, 1.0, 0.3))
        ctx.set_line_width(2)
        ctx.stroke()
    ctx.set_source(lin_grad(0, 0, 0, H, [(0, (0.05, 0.07, 0.16, 0.35)), (1, (0.05, 0.07, 0.16, 0.05))]))
    ctx.paint()
    ctx.restore()


def flash_prop(ctx, x, y, s=1.0, t=0.0, a=0.0):
    if a <= 0.01:
        return
    ctx.save()
    ctx.identity_matrix()
    setc(ctx, (0.9, 0.93, 1.0, min(a, 1) * 0.75))
    ctx.paint()
    ctx.restore()


def purr_prop(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Soft purr ripples drifting up."""
    for k in range(3):
        ph = (t * 0.45 + k / 3) % 1
        al = a * math.sin(ph * math.pi) * 0.75
        if al <= 0.02:
            continue
        px, py = x + k * 26 * s - 20 * s + math.sin(t * 2 + k) * 6 * s, y - ph * 110 * s
        ctx.move_to(px - 26 * s, py)
        ctx.curve_to(px - 13 * s, py - 16 * s, px - 13 * s, py + 16 * s, px, py)
        ctx.curve_to(px + 13 * s, py - 16 * s, px + 13 * s, py + 16 * s, px + 26 * s, py)
        setc(ctx, (1, 0.86, 0.6, al))
        ctx.set_line_width(5 * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
        ctx.set_line_cap(cairo.LINE_CAP_BUTT)


def rat(ctx, x, y, s=1.0, t=0.0):
    ctx.move_to(x - 30 * s, y - 8 * s)
    ctx.curve_to(x - 70 * s, y - 2 * s, x - 80 * s, y - 30 * s, x - 110 * s, y - 14 * s)
    setc(ctx, '#c79a94'); ctx.set_line_width(5 * s); ctx.stroke()
    ellipse(ctx, x, y - 18 * s, 38 * s, 20 * s)
    fill_stroke(ctx, '#8c8580', 3 * s)
    ctx.arc(x + 22 * s, y - 36 * s, 10 * s, 0, 6.3)
    fill_stroke(ctx, '#b9a9a4', 2.5 * s)
    ctx.arc(x + 30 * s, y - 20 * s, 3.5 * s, 0, 6.3)
    setc(ctx, LINE); ctx.fill()


PROPS.update(blue_drum=blue_drum, steel=steel_drum, newcrate=new_crate, pipe=pipe, truck=truck, man=man,
             drum_side=drum_side, cast=cast_prop, rain=rain_prop, flash=flash_prop, purr=purr_prop, rat=rat)
eng.foreground = lambda ctx, t: None     # this episode places the drum itself (it gets kicked and tipped over)

# ---------------------------------------------------------------- layout
B = (300, 1770)                 # the upright blue drum
BS = 1.45
BTOP = B[1] - 210 * BS          # its lid
W_ON = (232, BTOP + 4)          # Whisker's seat on the lid
T_ON = (392, BTOP + 6)          # Tiger's seat on the lid
ON_SC = 0.72
DRUM = ('blue_drum', B[0], B[1], BS)
ST = [(770, 1590), (900, 1680), (700, 1500)]      # steel drums
CR = [(585, 1440), (575, 1385)]                   # new crates (stacked)
PIPE0 = (60, 1640)
TRUCK = (540, 1075)
TS = 0.36
NOPUD = dict(puddle_on=False)


def steel(i, **k):
    x, y = ST[i]
    return ('steel', x, y, ds(y) * 0.62, k)


def crates():
    return [('newcrate', CR[0][0], CR[0][1], ds(CR[0][1])), ('newcrate', CR[1][0] + 6, CR[1][1] - 46, ds(CR[1][1]) * 0.9)]


JUNK = [steel(2), *crates(), steel(0), steel(1), ('pipe', PIPE0[0], PIPE0[1], 1.0)]
DAY = dict(**NOPUD, props_back=[*JUNK, DRUM])
W_SEAT = lambda **k: Actor('whisker', 'sit', at=W_ON, scale=ON_SC, **k)
T_SEAT = lambda pose='curl', **k: Actor('tiger', pose, at=T_ON, scale=ON_SC, **k)

# ---------------------------------------------------------------- shots
cw = lambda k0=1.8, k1=2.1: close('whisker', W_ON, k0, k1, ON_SC, dx=10)
ct = lambda k0=1.8, k1=2.2: close('tiger', T_ON, k0, k1, ON_SC, dx=10)
two = lambda z0=2.0, z1=2.2: move((330, BTOP - 70, z0), (330, BTOP - 75, z1))
T_SIT = lambda **k: T_SEAT('sit', **k)

# ---- cold open
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.2, music='calm', **DAY, cam=move((440, 1370, 1.5), (420, 1360, 1.8)), actors=[T_SIT(look=(0.3, 0.7), eye=0.9, **SAD)])
EP.shot('cold2', lines=['co2'], pre=0.1, post=0.4, **DAY, cam=ct(1.8, 2.3), props_front=[tear('tiger', T_ON, ON_SC, a=ease(0, 1, 5, 6))], actors=[T_SIT(look=ease_look((0.6, -0.1), (0, 0.7), 3.4, 4.4), eye=0.9, **SAD)])


D2 = (540, 1730)
MC = (D2[0], D2[1] - R0, R0 - 22)        # mouth clip circle
NIGHT = dict(**NOPUD, tod='night', rain=True, wet=1.0)
SIDE_B = ('drum_side', D2[0], D2[1], 1.0, dict(part='back'))
SIDE_F = ('drum_side', D2[0], D2[1], 1.0, dict(part='front'))
RAIN = ('rain', 0, 0, 1)
TLD = dict(tl=lambda tl, d: tl, d=lambda tl, d: d)


def flash(*times):
    def a(tl, d):
        v = 0
        for t0 in times:
            x = tl - t0
            if 0 <= x < 0.9:
                v = max(v, (1.0 if x < 0.08 else 0.25 if x < 0.16 else 0.9 * math.exp(-(x - 0.16) * 5)))
        return v
    return ('flash', 0, 0, 1, dict(a=a))


# seats inside the drum: (x, y, scale)
IN = dict(bruno=(430, 1650, 0.5), kaalu=(560, 1640, 0.5), megh=(715, 1640, 0.5), tiger=(505, 1716, 0.62),
          mithu=(452, 1722, 0.62), whisker=(640, 1722, 0.58))


def inside(char, pose='sit', dx=0, dy=0, **k):
    x, y, sc = IN[char]
    return Actor(char, pose, at=(x + dx, y + dy), scale=sc, **k)


def huddle(mithu_shake=0.0, tiger=None, mithu=None, whisker=None, awake=1.0):
    """The six cats packed in the drum. Returns cast items (all clipped to the mouth)."""
    sh = (lambda tl, d: V(mithu_shake, tl, d) * math.sin(tl * 46) * 5)
    acts = [
        inside('bruno', eye=0.0 if awake < 0.5 else 0.5, look=(0.3, 0.3), smile=0.2),
        inside('kaalu', eye=0.6 * awake, look=(-0.3, 0.4)),
        inside('megh', eye=0.7 * awake, look=(-0.6, 0.2), tilt=-0.1),
        tiger or inside('tiger', eye=0.9, look=(-0.3, 0.3)),
        mithu or Actor('mithu', 'sit', at=(IN['mithu'][0], IN['mithu'][1]), scale=IN['mithu'][2], eye=1.0, look=(0.2, -0.5),
                       brows=-0.4, head_dx=sh, tilt=lambda tl, d: sh(tl, d) * 0.004),
        whisker or inside('whisker', eye=0.3, smile=0.5, look=(-0.6, 0.2)),
    ]
    return [dict(mk=a, clip=True) for a in acts]

EP.shot('cliffhanger', lines=['co3'], pre=0.4, post=0.9, **NIGHT, cam=move((540, 1050, 1.0), (540, 1420, 1.5), 0.5, 7), props_back=[SIDE_B], props_front=[SIDE_F, RAIN, flash(0.6, 4.6)])
intro_slot(EP, **NOPUD)
EP.shot('title', dur=4.2, cam=move((540, 800, 1.02), (540, 960, 1.02)), music='intro', **DAY, rays=0.3, actors=[W_SEAT(eye=0.6, smile=0.3), T_SEAT(eye=0.7, head_lift=0.2)])

# ---- everybody had a job
EP.shot('good', lines=['n1'], pre=0.4, post=0.3, cam=move((540, 1300, 1.25), (540, 1340, 1.4)), music='playful', **DAY,
        actors=[Actor('kaalu', 'sit', at=(700, 1700), look=(-0.4, 0.2)), Actor('megh', 'sit', at=(800, 1560), look=(-0.6, 0)),
                Actor('bruno', 'sit', at=(560, 1830), look=(0.3, -0.3), smile=0.4),
                Actor('mithu', 'walk', at=(850, 1800), to=(790, 1800), move=(0, 3)),
                W_SEAT(eye=0.35, smile=0.3), T_SEAT(eye=0.8, head_lift=0.4, look=(0.8, 0))])
EP.shot('kaalu', lines=['n1b'], pre=0.2, post=0.2, tod='night', **NOPUD, glow=0.4,
        cam=move((720, 1640, 2.0), (790, 1650, 2.0), 1.2, 2.4),
        props_back=[DRUM, ('rat', ease(880, 930, 0, 1.6), 1745, 1.0, dict(show=lambda tl, d: 1 if tl < 1.75 else 0))],
        sfx=[(1.75, 'whoosh')],
        actors=[Actor('kaalu', 'walk', at=(560, 1750), to=(840, 1750), move=(1.6, 1.95), then='sit', mood='alert', tail_up=0.3,
                      look=(0.8, 0.3), smile=ease(0, 1, 2.2, 2.8))])
EP.shot('megh', lines=['n1c'], pre=0.2, post=0.2, **NOPUD, glow=1.0, cam=move((300, 1180, 1.9), (290, 1260, 2.1)),
        props_back=[DRUM, ('fish', 380, ease(1010, 1392, 1.2, 1.9), 0.7)], sfx=[(1.9, 'tap')],
        actors=[Actor('megh', 'sit', at=(300, 1400), look=lambda tl, d: (0.5, -0.8 + 1.6 * seg(tl, 1.2, 1.9)), smile=0.8, tail=1)])
EP.shot('bruno', lines=['n1d'], pre=0.2, post=0.2, **NOPUD, cam=move((560, 1560, 1.9), (560, 1520, 2.2)),
        props_back=[DRUM], sfx=[(0.6, 'thud')],
        actors=[Actor('bruno', 'sit', at=(560, 1800), scale=ease(0.86, 1.0, 0.4, 1.2), fur_spiky=ease(0, 1, 0.4, 1.2),
                      brows=1.0, mood='alert', look=(0.4, 0), smile=0.3)])
EP.shot('mithu', lines=['n1e'], pre=0.2, post=0.3, **NOPUD, cam=move((560, 1420, 2.2), (600, 1410, 2.5)),
        props_back=[*JUNK[:3]], props_front=[('newcrate', 520, 1500, 0.9), ('newcrate', 700, 1500, 0.9)],
        actors=[Actor('mithu', 'walk', at=(420, 1480), to=(608, 1480), move=(0.3, 2.6), then='sit', scale=0.5, smile=1,
                      look=(0, 0.2))])


# ---- a sore place
EP.shot('good_at', lines=['t1', 'w1'], pre=0.3, gap=0.3, post=0.2, music='sad', **DAY, cam=two(), actors=[W_SEAT(look=(0.8, 0.1), eye=0.85, brows=-0.3, smile=0.7), T_SIT(look=ease_look((0, 0.7), (-0.8, 0), 1.0, 1.8), **SAD)])
EP.shot('no_use', lines=['t2'], pre=0.2, post=0.5, **DAY, cam=two(2.15, 2.4), props_front=[tear('tiger', T_ON, ON_SC, a=ease(0, 1, 7, 8))], actors=[W_SEAT(look=TO_R, eye=0.85, brows=-0.6), T_SIT(look=ease_look((-0.6, 0), (0, 0.7), 5.5, 6.5), eye=0.9, brows=ease(0.6, -1, 5, 6), smile=-1.5)])
EP.shot('sore_place', lines=['w2', 't3'], pre=0.3, gap=0.3, post=0.2, **DAY, cam=two(2.05, 2.25), actors=[W_SEAT(look=TO_R, eye=0.8, brows=-0.7, smile=0.2, tilt=0.08), T_SIT(look=TO_L, eye=1.1, brows=-0.6, smile=-0.5)])
EP.shot('old', lines=['w3'], pre=0.3, post=0.5, music='wise', **DAY, cam=two(2.15, 2.4), actors=[W_SEAT(look=ease_look((0.6, 0), (-0.2, 0.7), 1.6, 2.8), eye=0.8, brows=-0.9, smile=-0.4), T_SIT(look=TO_L, eye=1.1, brows=-0.7, smile=-0.4)])
EP.shot('come_home_to', lines=['t4', 'w4'], pre=0.1, gap=0.5, post=0.8, music='home', **DAY, cam=two(2.05, 2.3), actors=[W_SEAT(look=ease_look((0, 0.6), (0.8, 0), 0.4, 1.2), eye=0.9, brows=-0.7, smile=ease(-0.4, 1.1, 4, 7)), T_SIT(look=TO_L, eye=1.1, brows=-0.5, smile=ease(-0.2, 1, 3, 5))])


# ---- the truck
def carry_path(u0, u1, src, lift=1.0):
    """Returns (x, y, scale-factor) functions for an item carried from src to the truck between u0..u1."""
    def k(tl, d):
        return seg(tl / d, u0, u1)
    fx = lambda tl, d: lerp(src[0], TRUCK[0], k(tl, d))
    fy0 = lambda tl, d: lerp(src[1], TRUCK[1] - 40, k(tl, d))
    up = lambda tl, d: seg(tl / d, u0 - 0.03, u0 + 0.02) * lift
    fy = lambda tl, d: fy0(tl, d) - up(tl, d) * 340 * ds(fy0(tl, d))
    show = lambda tl, d: 1 if tl / d < u1 else 0
    return fx, fy, fy0, show


def carried(kind, u0, u1, src, sc):
    fx, fy, fy0, show = carry_path(u0, u1, src)
    return (kind, fx, fy, lambda tl, d: ds(fy0(tl, d)) * sc, dict(show=show))


def worker(legs, vest='#f08a24', shirt='#5d7fa3'):
    """legs: [(u0, u1, (x0, y0), (x1, y1), carrying)] in order."""
    def cur(tl, d):
        u = tl / d
        for u0, u1, a, b, c in legs:
            if u < u1:
                k = min(max((u - u0) / (u1 - u0), 0), 1)
                return lerp(a[0], b[0], k), lerp(a[1], b[1], k), c, (1 if 0 < k < 1 else 0), (1 if b[1] > a[1] else 0)
        u0, u1, a, b, c = legs[-1]
        return b[0], b[1], 0, 0, 1
    return ('man', lambda tl, d: cur(tl, d)[0] + 78 * ds(cur(tl, d)[1]) * (1 if cur(tl, d)[2] else 0), lambda tl, d: cur(tl, d)[1] + 12,
            lambda tl, d: ds(cur(tl, d)[1]),
            dict(carry=lambda tl, d: cur(tl, d)[2], walk=lambda tl, d: cur(tl, d)[3], front=lambda tl, d: cur(tl, d)[4],
                 vest=vest, shirt=shirt))


TK = (TRUCK[0], TRUCK[1] - 40)
LOAD = lambda tl, d: sum(1 for u in (0.26, 0.42, 0.58, 0.8, 0.98) if tl / d >= u)
MAN_A = worker([(0.0, 0.07, (540, 1130), ST[0], 0), (0.08, 0.26, ST[0], TK, 1), (0.27, 0.39, (640, 1120), ST[1], 0),
                (0.40, 0.58, ST[1], TK, 1), (0.59, 0.80, (640, 1120), ST[2], 0), (0.81, 0.98, ST[2], TK, 1)])
MAN_B = worker([(0.0, 0.2, (470, 1130), CR[0], 0), (0.22, 0.42, CR[0], TK, 1), (0.43, 0.6, (450, 1120), (130, 1640), 0),
                (0.62, 0.8, (130, 1640), TK, 1), (0.82, 1.0, (450, 1120), (470, 1300), 0)], vest='#d8e23a', shirt='#8a5a4a')
WATCH = [Actor('megh', 'sit', at=(288, 1172), scale=0.5, look=(0.8, 0.4), mood='alert', brows=0.4)]

CLEAR = [('truck', TRUCK[0], ease(1000, TRUCK[1], 0.2, 2.6), ease(TS * 0.6, TS, 0.2, 2.6), dict(load=LOAD, rumble=lambda tl, d: 1 if tl < 2.8 else 0))]
EP.shot('clearing', lines=['n2'], pre=0.4, post=0.4, **NOPUD, music='tension', cam=move((500, 1240, 1.25), (500, 1250, 1.35)),
        props_back=[('truck', TRUCK[0], TRUCK[1], TS, dict(load=LOAD)),
                    ('steel', ST[2][0], ST[2][1], ds(ST[2][1]) * 0.62, dict(show=lambda tl, d: tl / d < 0.81)),
                    carried('steel', 0.81, 0.98, ST[2], 0.62),
                    ('newcrate', CR[0][0], CR[0][1], ds(CR[0][1]), dict(show=lambda tl, d: tl / d < 0.22)),
                    ('newcrate', CR[1][0] + 6, CR[1][1] - 46, ds(CR[1][1]) * 0.9, dict(show=lambda tl, d: tl / d < 0.22)),
                    carried('newcrate', 0.22, 0.42, CR[0], 1.0),
                    ('pipe', PIPE0[0], PIPE0[1], 1.0, dict(show=lambda tl, d: tl / d < 0.62)),
                    MAN_B, MAN_A,
                    ('steel', ST[0][0], ST[0][1], ds(ST[0][1]) * 0.62, dict(show=lambda tl, d: tl / d < 0.08)),
                    carried('steel', 0.08, 0.26, ST[0], 0.62),
                    ('steel', ST[1][0], ST[1][1], ds(ST[1][1]) * 0.62, dict(show=lambda tl, d: tl / d < 0.40)),
                    carried('steel', 0.40, 0.58, ST[1], 0.62),
                    DRUM],
        props_front=[('pipe', lambda tl, d: carry_path(0.62, 0.8, (130, 1640))[0](tl, d) - 60 * ds(carry_path(0.62, 0.8, (130, 1640))[2](tl, d)),
                     carry_path(0.62, 0.8, (130, 1640))[1], lambda tl, d: ds(carry_path(0.62, 0.8, (130, 1640))[2](tl, d)) * 1.1,
                     dict(ang=-0.12, show=lambda tl, d: 0.62 <= tl / d < 0.8))],

        actors=[W_SEAT(eye=0.9, look=(0.7, -0.4), brows=-0.6), T_SIT(eye=1, look=(0.6, -0.5), brows=-0.8, smile=-0.8)])
MX = 690
KT = lambda: wt('kick', 'n3', 'kick')
shk = lambda tl, d: 0 if tl < KT() else math.sin((tl - KT()) * 38) * math.exp(-(tl - KT()) * 3.2)
WT_L, WW_L = (210, 1520), (1, 1)
EP.shot('kick', lines=['n3'], pre=0.3, post=0.5, **NOPUD, cam=move((470, 1360, 1.2), (440, 1390, 1.3)),
        props_back=[('truck', TRUCK[0], TRUCK[1], TS, dict(load=5)), ('blue_drum', B[0], B[1], BS, dict(shake=shk))],
        props_front=[('man', MX, ease(1420, 1830, 0.2, 3.0), lambda tl, d: ds(lerp(1420, 1830, seg(tl, 0.2, 3.0))),
                      dict(walk=lambda tl, d: 1 if 0.2 < tl < 3.0 else 0, front=1, vest='#d8e23a', shirt='#8a5a4a', face=-1,
                           kick=lambda tl, d: seg(tl, KT() - 0.28, KT()) * (1 - seg(tl, KT() + 0.05, KT() + 0.5))))],
        actors=[W_SEAT(eye=1, look=(0.7, -0.4), brows=-0.8), T_SIT(look=(0.7, -0.3), brows=-0.8, smile=-1, fur_spiky=lambda tl, d: seg(tl, KT(), KT() + 0.15) * (1 - seg(tl, KT() + 1.2, KT() + 2.5)))])
EP.shot('poor_drum', lines=['t5'], pre=0.5, post=0.7, music='sad', tod='sunset', **NOPUD, props_back=[DRUM], cam=two(2.1, 2.35), actors=[W_SEAT(look=(0.6, 0.4), eye=0.75, brows=-0.7), T_SIT(look=(0, 0.9), eye=0.85, paw_raise=lambda tl, d: 0.3 * abs(math.sin(tl * 2.5)), **SAD)])

# ---- the night of rain
EP.shot('rain', lines=['n4'], pre=0.6, post=0.4, music='tension', fade=True, **NIGHT, cam=move((540, 1000, 1.0), (540, 1470, 1.7), 2.5, 8), props_back=[SIDE_B], props_front=[SIDE_F, RAIN, flash(0.3)])
# cats run in one by one, timed to the narration
ORDER = [('megh', 'Megh', -1), ('mithu', 'Mithu', 1), ('kaalu', 'Kaalu', -1), ('bruno', 'Bruno', 1), ('tiger', 'Tiger', -1),
         ('whisker', 'Whisker', 1)]


def run_in_items():
    items = []
    for char, word, side in ORDER:
        x, y, sc = IN[char]
        lip = (D2[0] + side * 50, D2[1] + 6)
        start = (D2[0] + side * 640, D2[1] + 40)
        pose = 'walk' if char == 'whisker' else 'run'
        lead = 2.6 if char == 'whisker' else 1.3
        ta = (lambda word=word: wt('run_in', 'n5b', word, 0.55))
        items.append(dict(a=(lambda ta=ta, lead=lead: ta() - lead), b=ta,
                          mk=(lambda char=char, pose=pose, start=start, lip=lip, ta=ta, lead=lead:
                              Actor(char, pose, at=start, to=lip, move=(ta() - lead, ta()), then=None, scale=0.66))))
        items.append(dict(a=ta, clip=True,
                          mk=(lambda char=char, lip=lip, x=x, y=y, sc=sc, ta=ta:
                              Actor(char, 'sit', at=(lip[0], lip[1] - 30), to=(x, y), move=(ta(), ta() + 0.45), scale=sc,
                                    eye=0.5 if char == 'whisker' else 0.9, smile=0.5 if char == 'whisker' else 0,
                                    look=(0, 0.2)))))
    # draw order: back row first
    rank = {'bruno': 0, 'kaalu': 1, 'megh': 2, 'tiger': 3, 'mithu': 4, 'whisker': 5}
    ins = sorted(items[1::2], key=lambda it: rank[it['mk'].__defaults__[0]])
    return ins + items[0::2]

EP.shot('run_in', lines=['n5b'], pre=0.4, post=0.7, music='playful', **NIGHT, cam=move((540, 1450, 1.45), (540, 1480, 1.6)),
        props_back=[SIDE_B, ('cast', 0, 0, 1, dict(items=run_in_items(), clip=MC, **TLD))], props_front=[SIDE_F, RAIN])


def INN(glow=0.6, amt=0.5, fl=(), items=(), extra=()):
    return dict(props_back=[('drum_side', D2[0], D2[1], 1.0, dict(part='back', glow=glow)), ('cast', 0, 0, 1, dict(items=items, clip=MC, **TLD)), *extra],
                props_front=[SIDE_F, ('rain', 0, 0, 1, dict(amt=amt)), flash(*fl)], **NIGHT)


EP.shot('all_inside', lines=['t6'], pre=0.3, post=0.6, music='reveal', cam=move((540, 1500, 1.9), (530, 1570, 2.4)), **INN(items=huddle(tiger=inside('tiger', eye=1.1, look=(0.4, -0.6), smile=1.2, tilt=giggle(0.05, 5)))))
EP.shot('thunder', lines=['n6', 'mi1'], pre=0.5, gap=0.2, post=0.3, music='sad', cam=move((500, 1560, 2.2), (470, 1610, 3.0)), **INN(0.5, 0.8, (0.25, 3.4), huddle(mithu_shake=1.0, mithu=inside('mithu', eye=1, look=(0.2, 0.2), brows=-1, smile=-1.6))))
EP.shot('hold_you', lines=['t7'], pre=0.3, post=0.6, cam=move((490, 1600, 2.8), (490, 1610, 3.2)), **INN(0.55, 0.6, (), huddle(mithu_shake=0.8, tiger=inside('tiger', eye=1, look=ease_look((0.2, -0.5), (-0.7, 0.4), 2.2, 3.2), brows=-0.8, smile=-0.2, tilt=ease(0, -0.14, 5, 7)), mithu=inside('mithu', eye=1, look=(0.7, 0), brows=-1, smile=-1))))
EP.shot('purr', lines=['n7'], pre=0.4, post=1.4, music='calm', cam=move((495, 1625, 3.1), (520, 1560, 2.2), 3.5, 9), **INN(0.75, ease(0.7, 0.25), (), huddle(
    awake=0.0,
    tiger=Actor('tiger', 'curl', at=(IN['tiger'][0] + 28, IN['tiger'][1] - 34), scale=0.7, eye=ease(0.7, 0.0, 5, 8), head_lift=0.25, smile=1, look=(-0.5, 0.4)),
    mithu=Actor('mithu', 'curl', at=(IN['mithu'][0] + 22, IN['mithu'][1] - 20), scale=0.62, eye=ease(0.9, 0.0, 2.5, 5.5), head_lift=ease(0.4, 0.0, 2.5, 5.5), smile=ease(0, 1, 3, 6)),
    whisker=inside('whisker', eye=0.0, eye_open_r=ease(0.6, 0, 4, 6), smile=0.8)), [('purr', 520, 1600, 0.5, dict(a=ease(0, 1, 1.2, 3)))]))

# ---- the morning after
MORN = dict(**NOPUD, tod='morning', wet=1.0)
TOPY = D2[1] - 2 * R0 + 6
T_TOP, W_TOP = (470, TOPY + 4), (640, TOPY + 8)

SIDE_M = ('drum_side', D2[0], D2[1], 1.0, dict(part='back', glow=0.8))

MSET = dict(props_back=[SIDE_M, SIDE_F], **MORN)   # the cats sit in front of the drum: its rim goes behind their heads
MI, TI, ME, BR = (415, 1850), (580, 1845), (725, 1775), (270, 1790)
EP.shot('slept', lines=['mi2'], pre=0.9, post=0.3, fade=True, music='morning', card='Morning', **MSET, rays=0.5, cam=move((520, 1560, 1.6), (520, 1610, 1.9), 0.5, 3.0),
        actors=[Actor('mithu', 'sit', at=MI, look=EYES, smile=1.4, eye=1.1, head_dy=lambda tl, d: -6 * abs(math.sin(tl * 5))), Actor('tiger', 'sit', at=TI, look=TO_L, eye=1, brows=-0.4, smile=0.5)])
EP.shot('frightened_too', lines=['m1', 'b1'], pre=1.2, gap=0.4, post=0.6, **MSET, rays=0.5, cam=move((519, 1590, 1.36), (519, 1590, 1.4)),
        actors=[Actor('bruno', 'walk', at=(-160, 1800), to=BR, move=(0, 1.3), then='sit', look=ease_look((0.8, 0), (-0.5, 0.4), 7, 8), eye=0.85, smile=0.4), Actor('mithu', 'sit', at=MI, look=(0.7, 0), smile=1), Actor('megh', 'walk', at=(1200, 1785), to=ME, move=(0, 1.2), face=-1, then='sit', look=(-0.7, 0.1), smile=1.1), Actor('tiger', 'sit', at=TI, look=lambda tl, d: (0.8, 0) if tl < 6.5 else (-0.8, 0), eye=1.1, brows=-0.6, smile=0.6)])
W_T = lambda **k: Actor('whisker', 'sit', at=W_TOP, scale=0.8, **k)
T_T = lambda **k: Actor('tiger', 'sit', at=T_TOP, scale=0.8, **k)

WTS = 0.8
tm = lambda z0=1.8, z1=2.0: move((555, TOPY - 40, z0), (555, TOPY - 45, z1))
EP.shot('only_stayed', lines=['t8'], pre=0.6, post=0.4, music='home', fade=True, **MSET, rays=0.4, cam=tm(1.7, 1.9), actors=[W_T(look=(-0.7, 0), eye=0.8, smile=0.9), T_T(look=ease_look((0.3, 0.7), (0.8, 0), 1.6, 2.4), eye=1, brows=-0.6, smile=0.4)])
EP.shot('who_stays', lines=['w5'], pre=0.3, post=0.7, **MSET, rays=0.4, cam=tm(1.9, 2.15), actors=[T_T(look=(0.8, 0), eye=0.9, smile=0.6), W_T(look=ease_look((-0.7, 0), (0.2, -0.5), 1.0, 2.0), eye=0.8, brows=-0.5, smile=ease(0.3, 1.1, 5, 8), tilt=-0.08)])
EP.shot('tiger_asks', lines=['t9'], pre=0.3, post=1.6, **MSET, rays=0.4, cam=tm(1.95, 2.2), actors=[W_T(look=(-0.7, 0), eye=0.7, smile=0.8), T_T(look=EYES, eye=1, brows=-0.7, smile=ease(0.3, -0.7, 3.5, 5), tilt=ease(0, 0.14, 1.5, 3))])
EP.shot('carry_it', lines=['w6'], pre=0.2, post=0.7, **MSET, rays=0.4, cam=tm(1.9, 2.1), actors=[W_T(look=ease_look((0, 0), (-0.8, 0), 1.6, 2.4), eye=0.8, brows=-0.5, smile=0.9, head_dx=ease(0, -14, 2, 4)), T_T(look=TO_R, eye=1, brows=-0.6, smile=ease(-0.4, 1, 2, 4), tilt=ease(0, 0.12, 2, 4))])
EP.shot('best_drum', lines=['t10'], pre=0.3, post=4.2, **MSET, rays=0.5, cam=move((555, TOPY - 40, 1.9), (540, 1400, 1.25), 3.5, 8.5), actors=[W_T(look=(-0.7, 0), eye=0.8, smile=1.2), T_T(look=ease_look((0.8, 0), EYES, 4, 5), smile=1.4, tilt=giggle(0.05))])
story_end(EP, 't10')
EP.shot('end', lines=['w7'], pre=0.8, post=3.5, **NOPUD, tod='sunset', rays=0.4, music='wise', cam=move((540, 1230, 1.25), (540, 1225, 1.33)),
        props_back=[('drum_side', D2[0], D2[1], 1.0, dict(part='back', glow=1.0)), ('cast', 0, 0, 1, dict(items=[dict(mk=Actor('mithu', 'curl', at=(520, 1716), scale=0.62, smile=1), clip=True)], clip=MC, **TLD))], props_front=[SIDE_F],
        actors=[Actor('tiger', 'curl', at=(T_TOP[0] - 10, T_TOP[1]), scale=0.8, smile=1, eye=0.0), W_T(look=EYES, eye=0.8, smile=1)])

# time passes or the place changes here: dip to black instead of a hard cut
soften(EP, 'kaalu', 'megh', 'bruno', 'mithu', 'good_at')

# the 2:59 download copy: no list of jobs; the sore place, the drum and the long night stay
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('good', 'kaalu', 'megh', 'bruno', 'mithu', 'frightened_too', 'tiger_asks', 'carry_it'),
               hold={'best_drum': 2.0, 'end': 1.8})
