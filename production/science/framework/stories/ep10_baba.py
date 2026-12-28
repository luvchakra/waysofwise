"""The Ways of Superstitions, Season 1, Episode 10 (season finale): The Miracle Baba of Gully No. 7 ("miracle" godmen)."""
import math
from wos.engine import *
from wos import extra10 as X

EP = Episode(
    id='wos10', title='The Miracle Baba of Gully No. 7', subtitle='The Ways of Superstitions · Episode 10 · Season finale',
    nugget="Ta-da! Is it magic, or Dadi's kitchen?",
    nugget_sub="Kaalu's Rule #10. Don't just believe. Don't just disbelieve. Test.",
    source='', tod='night', rain=False, seed=10,
    quotes=[("Curcumin in turmeric is yellow in acid and turns red in alkaline lime (chuna).", "Curcumin, a natural pH indicator"),
            ("Article 51A(h): a duty to develop the scientific temper, humanism and the spirit of inquiry and reform.",
             "Constitution of India; ‘scientific temper’, Jawaharlal Nehru, The Discovery of India (1946)")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu, Tara, Pappu Chacha and Dadi.'

EP.lines([
    ('b1', 'baba', "[excited]Bad luck? Black cat? Itchy palm? [sure]Fifty-one hundred rupees, and Baba removes it all!"),
    ('b2', 'baba', "[shock]Dekho! Dekho! The lemon is bleeding!"),
    ('k1', 'kaalu', "[sarcastic]He put me on the list. [disappointed]By name."),
    ('b3', 'baba', "[excited]Jai ho! [sure]Now... Baba walks on fire!"),
    ('p1', 'pappu', "[shock]Arre baap re! He walked on fire! [excited]Lemon bleeding! [sure]This is real power!"),
    ('t1', 'tara', "[curious]Chacha. [question]How do we know?"),
    ('k2', 'kaalu', "Next evening: Tara's Science Mela. [sarcastic]Free miracles."),
    ('t2', 'tara', "[excited]Turmeric on the lemon... and a knife dipped in chuna. [joy]Ta-da! A bleeding lemon!"),
    ('p2', 'pappu', "[shock]Arre! [surprised]Our Tara is also a Baba?"),
    ('k3', 'kaalu', "Miracle number one. Haldi has curcumin... a natural colour-changer."),
    ('k4', 'kaalu', "With acid, it stays yellow. [surprised]With something alkaline, like the chuna in paan... it turns red!"),
    ('k5', 'kaalu', "[sarcastic]That blood? [sure]Just chemistry from Dadi's kitchen."),
    ('k6', 'kaalu', "Miracle number two. [scared]Glowing coals look terrifying."),
    ('k7', 'kaalu', "But wood embers under ash pass heat slowly. And quick steps mean short contact."),
    ('k8', 'kaalu', "[surprised]A hot metal pan would burn you instantly. [sure]Physics, not power."),
    ('k9', 'kaalu', "[scared]Still dangerous. [sure]Don't try it."),
    ('d1', 'dadi', "[kind]Arre beta, when life feels out of control, people want someone who promises control."),
    ('d2', 'dadi', "That's not foolishness, Pappu. [kind]That's being human."),
    ('k11', 'kaalu', "A trick looks like magic, until you know the chemistry. [sure]So ask how do we know... before you hand over your savings."),
    ('k12', 'kaalu', "Jawaharlal Nehru called it... scientific temper."),
    ('k13', 'kaalu', "[surprised]Our Constitution makes it a fundamental duty: [sure]to develop the scientific temper, humanism, and the spirit of inquiry."),
    ('k14', 'kaalu', "[sarcastic]And Chamatkari Baba? [sure]Packed up, and left town."),
    ('p4', 'pappu', "[sure]Family group. Before you forward anything... [question]ask, how do we know?"),
    ('t3', 'tara', "[joy]Chacha! [surprised]That's my line!"),
    ('k15', 'kaalu', "[kind]Ten episodes. Ten rules."),
    ('k16', 'kaalu', "Kaalu's Rule number ten. Ask, how do we know? [joy]It's your superpower."),
    ('k17', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions. [joy]See you in season two!"),
])

SH = {}
TIN, PHONE = X.tin(), X.phone()


def shot(name, **kw):
    SH[name] = EP.shot(name, **kw)
    return SH[name]


def LT(sh, lid, off=0.0):
    """Local start time of line `lid` in shot `sh` (+off); only valid once the episode is built."""
    s = SH[sh]
    for i, t in getattr(s, 'line_at', ()):
        if i == lid:
            return t + off
    return 0.0


def LE(sh, lid, off=0.0):
    return LT(sh, lid) + EP.L[lid].get('dur', 0) + off


def after(sh, lid, a, b, off=0.0, end=False):
    """a before the line starts (or ends), b after."""
    return lambda tl, d: b if tl >= (LE(sh, lid, off) if end else LT(sh, lid, off)) else a


def ramp(sh, lid, off, length, end=False):
    return lambda tl, d: min(1.0, max(0.0, (tl - (LE(sh, lid, off) if end else LT(sh, lid, off))) / length))


FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))   # board draws in step with the lines
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))

# ---- title: the Baba's tent at night
shot('title', dur=6.6, set='tent', cam=move((540, 1080, 1.0), (540, 1130, 1.07)), music='intro',
     actors=[Actor('baba', 'stand', at=(800, 1650), scale=0.72, arms='up', expr='smug'),
             Actor('kaalu', 'sit', at=(170, 1840), scale=0.75, eye=0.7, smile=0.1, look=(0.7, -0.4))])

# ---- cold open: the lemon "bleeds"
shot('lemon', lines=['b1', 'b2', 'k1'], pre=0.4, post=0.6, set='tent', music='playful',
     cam=FnCam(lambda tl, d: (lerp(546, 602, smooth(tl / d)), 1330, lerp(1.02, 1.14, smooth(tl / d)))),   # the set ends at x 1080
     props_front=[('crowd', 830, 2000, 0.85, {'n': 3, 'seed': 4, 'jump': ramp('lemon', 'b2', 0.4, 0.3)})],
     actors=[Actor('baba', 'stand', at=(705, 1650), scale=0.72,
                   arms=lambda tl, d: 'up' if tl < LT('lemon', 'b2', -0.6) else 'book_point',
                   expr=lambda tl, d: 'smug' if tl < LT('lemon', 'b2') else 'joy',
                   prop=lambda tl, d: X.lemon(red=ramp('lemon', 'b2', -0.2, 0.5)(tl, d), drip=ramp('lemon', 'b2', 0.1, 1.5)(tl, d),
                                              knife=1.0 if tl > LT('lemon', 'b2', -0.6) else 0.0)
                   if tl > LT('lemon', 'b2', -0.6) else None),
             Actor('pappu', 'stand', at=(230, 1910), scale=0.95, front=True, arms='grip', prop=lambda tl, d: TIN,
                   expr=lambda tl, d: 'curious' if tl < LT('lemon', 'b2') else 'shock',
                   jump=lambda tl, d: 0.3 if LT('lemon', 'b2', 0.3) < tl < LT('lemon', 'b2', 0.7) else 0,
                   look=(0.7, -0.5), turn=0.3),
             Actor('kaalu', 'sit', at=(470, 1900), scale=0.72, eye=0.6, smile=0.0,
                   look=lambda tl, d: (0.6, -0.5) if tl < LT('lemon', 'k1') else (0, 0))])

# ---- the fire walk
shot('fire', lines=['b3', 'p1', 't1'], pre=0.4, post=0.8, set='tent', music='tension',
     cam=FnCam(lambda tl, d: (lambda k: (lerp(540, 626, k), lerp(1330, 1380, k), lerp(1.0, 1.2, k)))(
         smooth((tl - LT('fire', 't1', -0.8)) / 0.9))),
     sfx=[(1.5, 'sizzle'), (4.0, 'sizzle')],
     props_back=[('coals', 540, 1800, 1.0, {'heat': 1.0})],
     props_front=[('crowd', 300, 2030, 0.8, {'n': 3, 'seed': 8, 'jump': lambda tl, d: 0.5 if tl < LT('fire', 'p1', 1.5) else 0.0})],
     actors=[Actor('baba', 'walk', at=(170, 1790), to=(910, 1790), move=(1.2, 5.2), scale=0.7, arms='up', expr='smug'),
             Actor('pappu', 'stand', at=(830, 1950), scale=0.95, front=True, arms='grip', prop=lambda tl, d: TIN,
                   expr=lambda tl, d: 'joy' if tl < LT('fire', 't1') else 'worried', look=(-0.6, -0.3), turn=-0.25,
                   jump=lambda tl, d: 0.25 if LT('fire', 'p1') < tl < LT('fire', 'p1', 0.4) else 0),
             Actor('tara', 'stand', at=(590, 1990), scale=0.9, front=True,
                   arms=lambda tl, d: 'book' if tl < LT('fire', 't1', -0.4) else 'grip', book=lambda tl, d: tl < LT('fire', 't1', -0.4),
                   expr='curious', look=(0.8, -0.4), turn=0.35, tilt=0.05)])

# ---- the Science Mela, next evening
shot('mela', lines=['k2', 't2', 'p2'], pre=0.6, post=0.9, set='mela', music='playful', fade=True,
     cam=move((540, 1300, 1.0), (560, 1330, 1.1)),
     sfx=[(0.3, 'birds')],
     props_back=[('mela_banner', 540, 800, 1.0)],
     props_front=[('mela_table', 520, 1560, 0.82, {'red': ramp('mela', 't2', 0.0, 0.6, end=True),
                                                  'drip': ramp('mela', 't2', 0.3, 1.5, end=True)}),
                  ('crowd', 1020, 2010, 0.75, {'n': 2, 'seed': 2, 'jump': ramp('mela', 'p2', 0.2, 0.3, end=True)})],
     actors=[Actor('tara', 'stand', at=(520, 1880), scale=0.92, arms=lambda tl, d: 'give' if tl < LE('mela', 't2', -0.8) else 'cheer',
                   expr=lambda tl, d: 'curious' if tl < LE('mela', 't2', -0.8) else 'joy', look=(0, 0.3),
                   jump=lambda tl, d: 0.2 if LE('mela', 't2', -0.8) < tl < LE('mela', 't2', -0.4) else 0),
             Actor('pappu', 'stand', at=(950, 1930), scale=0.95, front=True, arms=lambda tl, d: 'down' if tl < LT('mela', 'p2') else 'shrug',
                   expr=lambda tl, d: 'curious' if tl < LT('mela', 'p2') else 'shock', look=(-0.8, 0.1), turn=-0.3),
             Actor('kaalu', 'sit', at=(130, 1880), scale=0.7, eye=0.7, smile=0.4, look=(0.6, -0.3))])

# ---- Kaalu's Lab: turmeric chemistry
shot('lab_turmeric', lines=['k3', 'k4', 'k5'], pre=0.8, post=1.0, board='turmeric', k=FILL, flash=0.35, music='playful',
     sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
# ---- fire walking physics
shot('lab_fire', lines=['k6', 'k7', 'k8', 'k9'], pre=0.4, post=1.2, board='firewalk', k=FILL, sfx=[(0.5, 'chalk')],
     music='tension', **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- so why do people believe it? Dadi and an embarrassed Pappu
shot('dadi', lines=['d1', 'd2', 'k11'], pre=0.6, post=0.8, set='courtyard', music='calm', fade=True,
     cam=FnCam(lambda tl, d: (lambda k: (lerp(470, 560, k), lerp(1250, 1300, k), lerp(1.1, 1.0, k)))(
         smooth((tl - LT('dadi', 'k11', -0.6)) / 1.0))),
     props_front=[('charpai', 470, 1520, 1.0)],
     actors=[Actor('dadi', 'sit', at=(330, 1830), scale=0.95, arms=lambda tl, d: 'shell' if tl < LT('dadi', 'd1') else 'give',
                   expr='kind', look=(0.6, 0.0), turn=0.25),
             Actor('pappu', 'sit', at=(600, 1820), scale=1.0, arms='fan', wave=lambda tl, d: 0.0,
                   expr=lambda tl, d: 'worried' if tl < LT('dadi', 'd2', 0.8) else 'kind', look=(-0.5, 0.1), turn=-0.2,
                   sweat=lambda tl, d: 1.0 if tl < LT('dadi', 'd1') else 0.0),
             Actor('kaalu', 'sit', at=(900, 1900), scale=0.72, front=True, smile=0.3, look=(-0.5, -0.4))])

# ---- the big idea: Nehru and Article 51A(h)
shot('lab_temper', lines=['k12', 'k13'], pre=0.6, post=1.4, board='temper', k=FILL, flash=0.3, music='wise',
     sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- the Baba has gone
shot('gone', lines=['k14'], pre=0.6, post=0.8, set='tent', gone=True, music='playful',
     cam=move((540, 1300, 1.0), (580, 1380, 1.12)),
     actors=[Actor('kaalu', 'sit', at=(360, 1800), scale=0.85, smile=0.6, eye=0.75, look=(0.6, -0.3))])


# ---- Pappu's first fact-check, on the rooftop at sunset
def _chat(ctx, tl, tg, d):
    """The family group chat, with Pappu's message typing itself in."""
    from wos.art import setc, fill_stroke, ellipse
    from wos.scisets import _text
    import cairo
    a = smooth((tl - 0.2) / 0.5)
    if a <= 0.01:
        return
    x0, y0, w, h = 210, 500, 660, 520
    ctx.save()
    ctx.push_group()
    ctx.rectangle(x0 - 16, y0 - 16, w + 32, h + 32)
    setc(ctx, '#1c1d21')
    ctx.fill()
    ctx.rectangle(x0, y0, w, h)
    setc(ctx, '#ece5dd')
    ctx.fill()
    ctx.rectangle(x0, y0, w, 90)
    setc(ctx, '#1f7a5c')
    ctx.fill()
    _text(ctx, 'Family Group', x0 + 30, y0 + 60, 44, '#ffffff', font='Inter', anchor='l', weight=cairo.FONT_WEIGHT_BOLD)
    # an earlier forward
    ctx.rectangle(x0 + 24, y0 + 120, 480, 150)
    setc(ctx, '#ffffff')
    ctx.fill()
    _text(ctx, 'Forwarded', x0 + 44, y0 + 160, 28, '#888888', font='Inter', anchor='l')
    _text(ctx, 'Baba removes ALL bad luck!!', x0 + 44, y0 + 205, 32, '#333333', font='Inter', anchor='l')
    _text(ctx, 'Send to 10 people!!!', x0 + 44, y0 + 248, 32, '#333333', font='Inter', anchor='l')
    # Pappu's message types in during his line
    msg = ['Family, before you forward', 'anything... ask:', 'HOW DO WE KNOW?']
    t0, t1 = LT('rooftop', 'p4', 0.2), LE('rooftop', 'p4', -0.2)
    n = int(sum(len(m) for m in msg) * min(max((tl - t0) / max(t1 - t0, 0.1), 0), 1))
    if n > 0:
        ctx.rectangle(x0 + w - 24 - 520, y0 + 300, 520, 190)
        setc(ctx, '#d9fdd3')
        ctx.fill()
        y = y0 + 350
        for m in msg:
            part = m[:max(n, 0)]
            n -= len(m)
            if part:
                _text(ctx, part, x0 + w - 24 - 500, y, 34, '#1f3a2a', font='Inter', anchor='l', weight=cairo.FONT_WEIGHT_BOLD)
            y += 50
        if tl > t1 + 0.3:
            _text(ctx, '✓✓', x0 + w - 50, y0 + 478, 26, '#3a9be0', font='Inter', anchor='r')
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


shot('rooftop', lines=['p4', 't3'], pre=0.5, post=0.8, set='rooftop', tod='sunset', music='finale', fade=True,
     cam=fixed(540, 960, 1.0), fx=_chat, sfx=[(0.6, 'tap')],
     actors=[Actor('dadi', 'stand', at=(250, 1890), scale=0.78, arms='pray', expr=lambda tl, d: 'kind' if tl < LT('rooftop', 't3') else 'joy',
                   look=(0.6, -0.2), turn=0.3),
             Actor('tara', 'stand', at=(470, 1930), scale=0.8, arms=lambda tl, d: 'book' if tl < LT('rooftop', 't3') else 'cheer',
                   book=lambda tl, d: tl < LT('rooftop', 't3'), expr=lambda tl, d: 'curious' if tl < LT('rooftop', 't3') else 'joy',
                   jump=lambda tl, d: 0.25 if LT('rooftop', 't3') < tl < LT('rooftop', 't3', 0.4) else 0, look=(0.7, -0.2), turn=0.3),
             Actor('pappu', 'stand', at=(760, 1900), scale=0.85, arms='give', prop=lambda tl, d: PHONE,
                   expr=lambda tl, d: 'thinking' if tl < LE('rooftop', 'p4') else 'proud', look=(0.2, 0.5), turn=-0.2),
             Actor('kaalu', 'sit', at=(990, 1900), scale=0.7, front=True, smile=0.5, look=(-0.6, -0.3))])

# ---- season recap: all ten rules
shot('lab_rules', lines=['k15'], pre=0.8, post=5.0, board='rules', k=FILL, flash=0.3, music='wise',
     sfx=[(0.05, 'ting'), (0.6, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- Kaalu's Rule #10 and the season sign-off
shot('end', lines=['k16', 'k17'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='finale',
     cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
     actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])


# sound cues tied to line timing, added once the episode is timed
_build0 = EP.build


def _build():
    ep = _build0()
    SH['lemon'].sfx += [(LT('lemon', 'b2', -0.5), 'chop'), (LT('lemon', 'b2', 0.4), 'gasp')]
    SH['fire'].sfx += [(LE('fire', 'b3', 0.2), 'gasp'), (LT('fire', 'p1', 1.2), 'cheer')]
    SH['mela'].sfx += [(LE('mela', 't2', -0.6), 'gasp'), (LE('mela', 'p2', 0.1), 'laugh')]
    SH['rooftop'].sfx += [(LE('rooftop', 'p4', 0.1), 'pop')]
    return ep


EP.build = _build
