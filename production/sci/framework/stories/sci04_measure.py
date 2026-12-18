"""The Ways of Science, Season 1, Episode 4: How Long Is a Gappu? (measuring length, standard units, using a scale).
Script: production/sci/SEASON1.md (2026-12-18)."""
import math
from sci.engine import *
from sci.kit import *

EP = Episode(
    id='sci04', title='How Long Is a Gappu?', subtitle='The Ways of Science · Episode 4',
    nugget='Measure with units everyone shares.',
    nugget_sub='Start from the zero mark. Look straight at it. Write the number and the unit.',
    source='', tod='morning', rain=False, seed=14)
bind(EP)
school(EP, ("Class 6 Science · Curiosity", "Chapter 5: Measurement of Length and Motion"))
EP.poster_t = 9.0

EP.lines([
    # 1 cold open
    ('g1', 'gappu', "[proud]I've grown! I'm sure I'm taller than last Diwali."),
    ('m1', 'mili', "[smug]Prove it."),
    ('g2', 'gappu', "[sure]Easy. One, two, three, four, five handspans! I'm five Gappu-spans tall!"),
    ('m2', 'mili', "Let me check. One, two, three... [surprised]not even four Mili-spans."),
    ('g3', 'gappu', "[upset]You made me shorter!"),
    # 2 kyun
    ('m3', 'mili', "[curious]Question number four. Kyun did we get two different answers, for the same Gappu?"),
    # 3 wall's-eye view
    ('c1', 'chipku', "[joy]Arre! Measurement drama! My favourite. [sure]Your hands are different sizes. Mili's span is bigger, so she needs fewer of them."),
    ('c2', 'chipku', "Long ago in India, people measured with their bodies. An angul was a finger's width. A vitasti, a handspan. A hasta, from the elbow to the fingertip."),
    ('d1', 'dabba', "Fact loaded. Problem: every body is different. A hasta in one village was not a hasta in the next."),
    ('m4', 'mili', "[thinking]So when people sold cloth or land, they must have argued."),
    ('c3', 'chipku', "[sarcastic]Oh, plenty of arguing. [sure]So the world agreed on one standard unit of length. The metre."),
    ('d2', 'dabba', "One metre is one hundred centimetres. One centimetre is ten millimetres. The same in Pune, in Delhi, and on the Moon."),
    ('m5', 'mili', "[excited]Aai's measuring tape!"),
    ('g4', 'gappu', "[worried]Careful! Start from my feet."),
    ('c4', 'chipku', "[sure]Rule one: start from the zero mark. Rule two: look straight at the mark, not from the side."),
    ('m6', 'mili', "[thinking]From the side, the line seems to jump. Okay, straight on... [joy]one hundred and twelve centimetres!"),
    ('d3', 'dabba', "Recorded. Gappu: one hundred and twelve centimetres. Last Diwali: one hundred and six."),
    ('g5', 'gappu', "[joy]I grew! Six whole centimetres! Told you!"),
    # 4 the twist
    ('g6', 'gappu', "[smug]Now measure Chipku. Ha! He's all wiggly."),
    ('c5', 'chipku', "[surprised]Excuse me?"),
    ('m7', 'mili', "[thinking]A straight ruler won't work on a curvy tail..."),
    ('c6', 'chipku', "[sure]Use a thread. Lay it along the curve. Mark the end. Then pull it straight, and measure the thread."),
    ('m8', 'mili', "[joy]Chipku is... eleven centimetres long. Tail included."),
    ('c7', 'chipku', "[proud]Six of those are tail. Very stylish."),
    # 5 wonder words
    ('d4', 'dabba', "Wonder Words! Measurement: comparing something with a standard unit. Metre: the standard unit of length. Centimetre: one hundredth of a metre."),
    # 6 try it at home
    ('m9', 'mili', "[excited]Try it at home! Measure curvy things with a thread: a bangle, a leaf, the edge of a roti. And mark your height every month in your Kyun Diary!"),
    ('a1', 'aai', "[kind]On a paper stuck to the wall, please. Not on the wall."),
    # 7 end
    ('c8', 'chipku', "[sure]Measure with units everyone shares. [kind]Stay curious. This was The Ways of Science."),
])

# Gappu stands against the kitchen wall between the counter and the fridge
WALL_X, WALL_Y = 610, 1478
G_S = 0.9
G_PX = 540 * G_S                 # his height on the screen
TAPE_S = G_PX / 112 / 6          # tape_wall draws 6 px per cm at scale 1
G_SPAN, M_SPAN = G_PX / 5, G_PX / 3.8
WALLCAM = (620, 1240, 1.55)


def gappu_wall(**kw):
    kw.setdefault('look', (0.2, -0.1))
    kw.setdefault('turn', 0.0)
    return gappu(at=(WALL_X, WALL_Y), scale=G_S, **kw)


def mili_by(**kw):
    kw.setdefault('look', (0.8, -0.3))
    return mili(at=(330, 1700), scale=1.0, **kw)


# ================================================================ 1. cold open
EP.shot('taller', lines=['g1', 'm1'], pre=0.8, post=0.4, music='playful', **K, cam=move((540, 1240, 1.05), (560, 1300, 1.2)),
        actors=[gappu_wall(arms='up', expr='proud', jump=bounce(0.15, 6, 0, 1.5)),
                mili_by(arms=pick('m1', 'down', 'hips'), expr=pick('m1', 'curious', 'smug'))])
EP.shot('gspans', lines=['g2'], pre=0.3, post=0.3, **K, cam=fixed(*WALLCAM), sfx=[(at('g2', 0.9 + i * 0.55), 'tap') for i in range(5)],
        props_back=[('span_marks', WALL_X - 120, WALL_Y, 1.0, dict(span=G_SPAN, col='#3e8fd6',
                                                                   n=lambda tl, d: min(5.0, max(0.0, (tl - T('g2', 0.9)) / 0.55))))],
        actors=[gappu_wall(arms='point_l', expr='proud', look=(-0.5, -0.3))])
EP.shot('mspans', lines=['m2', 'g3'], pre=0.3, post=0.5, **K, cam=fixed(*WALLCAM), sfx=[(at('m2', 0.9 + i * 0.6), 'tap') for i in range(4)],
        props_back=[('span_marks', WALL_X + 120, WALL_Y, 1.0, dict(span=M_SPAN, col='#e0482e',
                                                                   n=lambda tl, d: min(3.8, max(0.0, (tl - T('m2', 0.9)) / 0.6))))],
        actors=[gappu_wall(arms=pick('g3', 'down', 'fist'), expr=pick('g3', 'curious', 'angry'), look=(0.5, -0.3)),
                mili_by(arms='point_r', expr=pick('m2', 'curious', 'shock', 2.6))])

# ================================================================ 2. kyun?
diary('diary', 'm3', ('Q4. Kyun did we get', 'two answers for', 'the same Gappu?'), 'span')
EP.shot('title', dur=6.8, music='intro', **K, cam=move((540, 1120, 1.0), (540, 1220, 1.08)),
        actors=[dabba(look=(-0.3, -0.4)), gappu(expr='angry', arms='fist', look=(0.2, -0.8)),
                mili(arms='book', book=True, expr='curious', look=(0.2, -0.8))])

# ================================================================ 3. wall's-eye view
EP.shot('chipku_in', lines=['c1'], pre=1.2, post=0.4, music='reveal', **K, sfx=[(0.3, 'tap'), (0.6, 'tap')],
        cam=move((860, 420, 2.0), ON_CH, 0, 1.4),
        actors=[Actor('chipku', 'wall', at=(860, 300), to=CH, move=(0.2, 1.2), scale=0.62, walk=ease(1, 0, 1.0, 1.3),
                      look=(0, 0.5), smile=0.7, brows=0.4)])
screen('body', ['c2', 'd1'], mode=pick('d1', 'checks', 'eyes'), eyes='droop', music='calm',
       checks=lambda tl, d: checks('OLD INDIAN UNITS', [('Angul', 'a finger'), ('Vitasti', 'a handspan'),
                                                        ('Hasta', 'elbow to fingertip')],
                                   k=max(0, (tl - T('c2', 2.6)) / 1.4)))
EP.shot('argue', lines=['m4', 'c3'], pre=0.2, post=0.4, **K, cam=move((480, 1200, 1.0), (560, 1040, 1.2)),
        actors=[chipku(smile=pick('c3', 0.3, 0.7, 1.6), brows=0.3), dabba(look=(-0.4, -0.6)),
                gappu(at=(480, 1885), expr='curious', look=(0.4, -0.9)),
                mili(at=(220, 1872), arms='chin', expr='thinking', look=(0.6, -0.6))])
screen('metre', ['d2'], mode=pick('d2', 'eyes', 'big', 0.4), big=('1 METRE', '100 cm', '1 cm = 10 mm'),
       sfx=[(at('d2', 0.4), 'ding')])
EP.shot('tape', lines=['m5', 'g4', 'c4'], pre=0.3, post=0.3, **K, cam=move((560, 1300, 1.15), WALLCAM),
        props_back=[('tape_wall', WALL_X + 110, WALL_Y, TAPE_S, dict(k=lambda tl, d: smooth((tl - T('g4')) / 1.4)))],
        actors=[gappu_wall(arms='down', expr=pick('g4', 'happy', 'worried'), look=(0.6, -0.2)),
                mili_by(arms=pick('m5', 'up', 'down'), expr='joy')])
EP.shot('reading', lines=['m6'], pre=0.3, post=0.4, **K, cam=move((WALL_X + 110, WALL_Y - 470, 3.0), (WALL_X + 110, WALL_Y - 480, 3.3)),
        sfx=[(at('m6', end=True, dt=-1.6), 'ding')],
        props_back=[('tape_wall', WALL_X + 110, WALL_Y, TAPE_S, dict(mark=lambda tl, d: 112 if tl > T('m6', -1.8, end=True) else None))],
        actors=[gappu_wall(expr='worried', look=(0.6, -0.6))])
screen('recorded', ['d3'], mode=pick('d3', 'eyes', 'big', 0.4), big=('GAPPU', '112 cm', 'last Diwali: 106 cm'),
       sfx=[(at('d3', 0.4), 'ding')])
EP.shot('grew', lines=['g5'], pre=0.2, post=0.6, **K, cam=fixed(*WALLCAM), music='playful',
        props_back=[('tape_wall', WALL_X + 110, WALL_Y, TAPE_S, dict(mark=112, old=106))],
        actors=[Actor('gappu', 'stand', at=(WALL_X - 60, WALL_Y), scale=G_S, arms='cheer', expr='joy', look=(0.4, -0.3),
                      jump=bounce(0.3, 6))])

# ================================================================ 4. the twist: measuring a curve
EP.shot('wiggly', lines=['g6', 'c5', 'm7'], pre=0.3, post=0.3, **K, cam=move((480, 1200, 1.0), (560, 1040, 1.2)),
        actors=[chipku(smile=pick('c5', 0.4, 0.0), brows=pick('c5', 0.0, 0.8), puff=pick('c5', 0.0, 0.8)),
                dabba(eyes='happy', look=(-0.4, -0.6)),
                gappu(at=(480, 1885), expr='smug', arms='point_up', look=(0.4, -0.9)),
                mili(at=(220, 1872), arms='chin', expr='thinking', look=(0.6, -0.6))])
EP.shot('thread', lines=['c6'], pre=0.3, post=1.6, set='table', cam=fixed(540, 900, 1.0),
        props_front=[('thread', 540, 640, 1.4, dict(k=lambda tl, d: smooth((tl - T('c6', 0.4, end=True)) / 1.4)))],
        actors=[Actor('chipku', 'wall', at=(540, 640), scale=1.4, smile=0.6, look=(0, 0.6))])
EP.shot('eleven', lines=['m8', 'c7'], pre=0.2, post=0.6, set='table', cam=fixed(540, 900, 1.0),
        props_front=[('thread', 540, 640, 1.4, dict(k=1.0))],
        actors=[Actor('chipku', 'wall', at=(540, 640), scale=1.4, smile=pick('c7', 0.6, 1.0), brows=pick('c7', 0.0, 0.4),
                      look=(0, 0.6), tail_wag=pick('c7', 0.0, 1.0))])

# ================================================================ 5-7
words('d4', [('MEASUREMENT', 'comparing something with a standard unit'), ('METRE', 'the standard unit of length'),
             ('CENTIMETRE', 'one hundredth of a metre')])
EP.shot('try', lines=['m9', 'a1'], pre=0.4, post=0.8, **K, fade=True,
        cam=move((540, 1240, 1.05), (560, 1300, 1.12)),
        props_back=[('tape_wall', WALL_X + 110, WALL_Y, TAPE_S, dict(mark=112, old=106))],
        actors=[aai(arms=pick('a1', 'down', 'point_up'), look=(-0.7, -0.1)),
                dabba(at=(700, 1885), eyes='happy', look=(-0.5, -0.4)),
                gappu(at=(470, 1890), expr='happy', look=(0.6, -0.3)),
                mili(at=(230, 1880), arms='book', book=True, expr='happy', look=(0.6, 0.2))])
end('c8')
