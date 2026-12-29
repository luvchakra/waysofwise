"""The Ways of Science, Season 1, Episode 4: How Long Is a Gappu? (measuring length, standard units, using a scale).
Script: production/sci/SEASON1.md (2026-12-18)."""
import math
from sci.engine import *
from sci.kit import *

EP = Episode(
    id='sci04', title='How Long Is a Gappu?', subtitle='The Ways of Science · Episode 4',
    nugget="Whose hand are we using? Yours or mine?",
    nugget_sub='Start from the zero mark. Look straight at it. Write the number and the unit.',
    source='', tod='morning', rain=False, seed=14, title_hold=2.4)   # shorter: the series intro now comes first
bind(EP)
school(EP, ("Class 6 Science · Curiosity", "Chapter 5: Measurement of Length and Motion"))
EP.poster_t = 9.0

EP.lines([
    # storybook narration (production/sci/narration/narration.py, the founder 2026-12-19: child story feel, heart to heart)
    ('n1', 'narrator', "[kind]Do you know that feeling, when you are sure you've grown taller? Gappu knew it. On the first day of the month, he stood very, very straight."),
    ('n2', 'narrator', "[curious]On the wall, someone with a very long tail had been counting too."),
    ('n3', 'narrator', "[thinking]Two hands. Two answers. So who was right? Maybe... nobody."),
    ('n4', 'narrator', "[excited]Mili ran to Aai's sewing box, and came back with the long yellow measuring tape."),
    ('n5', 'narrator', "[curious]Mili bent down, looked straight at the tape, and read the number very carefully."),
    ('n6', 'narrator', "[kind]Gappu held his breath. Had he really grown? What do you think?"),
    ('n7', 'narrator', "[smug]But Gappu was not finished. He had spotted someone else to measure."),
    ('n8', 'narrator', "[thinking]Rulers are straight. Tails are not. This needed a cleverer plan."),
    ('n9', 'narrator', "[curious]Mili pulled the thread straight along the ruler, and found the mark."),
    ('n10', 'narrator', "[kind]And here is something to remember. Every one of us grows at our own speed. Big or small, a centimetre or ten, every bit of you counts."),
    ('n11', 'narrator', "[joy]Now, how tall are you today, little scientist? Let's find out."),
    # cold-open cliffhanger (rule: setup -> GOOD cliffhanger -> intro), Chipku unseen behind the tube light
    ('c0', 'chipku', "[smug]Five spans tall, AND less than four? [curious]Hmm... one of these hands is not telling the truth. Or maybe both!"),
    # 1 cold open
    ('g1', 'gappu', "[proud]I've grown! I'm sure I'm taller than last Diwali."),
    ('m1', 'mili', "[smug]Prove it."),
    ('g2', 'gappu', "[sure]Easy. One, two, three, four, five handspans! I'm five Gappu-spans tall!"),
    ('m2', 'mili', "Let me check. One, two, three... [surprised]not even four Mili-spans."),
    ('g3', 'gappu', "[upset]You made me shorter!"),
    # 2 why
    ('m3', 'mili', "[curious]Question number four. Why did we get two different answers, for the same Gappu?"),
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
    ('m9', 'mili', "[excited]Try it at home! Measure curvy things with a thread: a bangle, a leaf, the edge of a roti. And mark your height every month in your Why Diary!"),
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
EP.shot('taller', lines=['n1', 'g1', 'm1'], pre=0.8, post=0.4, music='morning', **K, cam=move((540, 1240, 1.05), (560, 1300, 1.2)),
        actors=[gappu_wall(arms=pick('g1', 'down', 'up'), expr='proud', jump=lambda tl, d: bounce(0.15, 6, T('g1'), T('g1', 1.5))(tl, d)),
                mili_by(arms=pick('m1', 'down', 'hips'), expr=pick('m1', 'curious', 'smug'))])
EP.shot('gspans', lines=['g2'], pre=0.3, post=0.3, **K, cam=fixed(*WALLCAM), sfx=[(at('g2', 0.9 + i * 0.55), 'tap') for i in range(5)],
        props_back=[('span_marks', WALL_X - 120, WALL_Y, 1.0, dict(span=G_SPAN, col='#3e8fd6',
                                                                   n=lambda tl, d: min(5.0, max(0.0, (tl - T('g2', 0.9)) / 0.55))))],
        actors=[gappu_wall(arms='point_l', expr='proud', look=(-0.5, -0.3))])
EP.shot('mspans', lines=['m2', 'g3'], pre=0.3, post=0.5, **K, cam=fixed(*WALLCAM),
        sfx=[(at('m2', 0.9 + i * 0.6), 'tap') for i in range(4)] + [(at('g3', end=True), 'wahwah')],
        props_back=[('span_marks', WALL_X + 120, WALL_Y, 1.0, dict(span=M_SPAN, col='#e0482e',
                                                                   n=lambda tl, d: min(3.8, max(0.0, (tl - T('m2', 0.9)) / 0.6))))],
        actors=[gappu_wall(arms=pick('g3', 'down', 'fist'), expr=pick('g3', 'curious', 'angry'), look=(0.5, -0.3)),
                mili_by(arms='point_r', expr=pick('m2', 'curious', 'shock', 2.6))])

# cliffhanger: the camera drifts up to the tube light, where somebody unseen has been counting too
EP.shot('cliffhanger', lines=['c0'], pre=0.4, post=0.9, **K, music='none', sfx=[(0.2, 'tiptoe'), (at('c0', end=True), 'slide_down')],
        cam=move((700, 700, 1.4), (780, 470, 1.9)), actors=[])
series_intro()

# ================================================================ 2. episode title, then why?
EP.shot('title', dur=4.3, music='intro', **K, cam=move((540, 1120, 1.0), (540, 1220, 1.08)),
        actors=[dabba(look=(-0.3, -0.4)), gappu(expr='angry', arms='fist', look=(0.2, -0.8)),
                mili(arms='book', book=True, expr='curious', look=(0.2, -0.8))])
diary('diary', 'm3', ('Q4. Why did we get', 'two answers for', 'the same Gappu?'), 'span')

# ================================================================ 3. wall's-eye view
EP.shot('chipku_in', lines=['n2', 'c1'], pre=1.4, post=0.5, music='reveal', **K, sfx=[(at('c1', -1.3), 'tap'), (at('c1', -1.0), 'tap')],
        cam=FnCam(lambda tl, d: move((860, 420, 2.0), ON_CH, 0, 1.6).at(tl - T('c1', -1.6), d)),
        actors=[Actor('chipku', 'wall', at=(860, 300), to=CH, move=(at('c1', -1.4), at('c1', -0.3)), scale=0.62,
                      walk=lambda tl, d: 1 - smooth((tl - T('c1', -0.5)) / 0.3), look=(0, 0.5), smile=0.7, brows=0.4)])
screen('body', ['n3', 'c2', 'd1'], mode=pick('d1', 'checks', 'eyes'), eyes='droop', music='calm',
       checks=lambda tl, d: checks('OLD INDIAN UNITS', [('Angul', 'a finger'), ('Vitasti', 'a handspan'),
                                                        ('Hasta', 'elbow to fingertip')],
                                   k=max(0, (tl - T('c2', 2.6)) / 1.4)))
EP.shot('argue', lines=['m4', 'c3'], pre=0.2, post=0.4, **K, music='none', cam=move((480, 1200, 1.0), (560, 1040, 1.2)),
        actors=[chipku(smile=pick('c3', 0.3, 0.7, 1.6), brows=0.3), dabba(look=(-0.4, -0.6)),
                gappu(at=(480, 1885), expr='curious', look=(0.4, -0.9)),
                mili(at=(220, 1872), arms='chin', expr='thinking', look=(0.6, -0.6))])
screen('metre', ['d2'], mode=pick('d2', 'eyes', 'big', 0.4), big=('1 METRE', '100 cm', '1 cm = 10 mm'),
       sfx=[(at('d2', 0.4), 'ding')])
EP.shot('tape', lines=['n4', 'm5', 'g4', 'c4'], pre=0.3, post=0.3, **K, music='discovery', sfx=[(at('m5', 0.1), 'slide_up')], cam=move((560, 1300, 1.15), WALLCAM),
        props_back=[('tape_wall', WALL_X + 110, WALL_Y, TAPE_S, dict(k=lambda tl, d: smooth((tl - T('g4')) / 1.4)))],
        actors=[gappu_wall(arms='down', expr=pick('g4', 'happy', 'worried'), look=(0.6, -0.2)),
                mili_by(arms=pick('m5', 'up', 'down'), expr='joy')])
EP.shot('reading', lines=['n5', 'm6'], pre=0.3, post=0.4, **K, cam=move((WALL_X + 110, WALL_Y - 470, 3.0), (WALL_X + 110, WALL_Y - 480, 3.3)),
        sfx=[(at('m6', end=True, dt=-1.6), 'ding')],
        props_back=[('tape_wall', WALL_X + 110, WALL_Y, TAPE_S, dict(mark=lambda tl, d: 112 if tl > T('m6', -1.8, end=True) else None))],
        actors=[gappu_wall(expr='worried', look=(0.6, -0.6))])
screen('recorded', ['n6', 'd3'], mode=pick('d3', 'eyes', 'big', 0.4), music='none', big=('GAPPU', '112 cm', 'last Diwali: 106 cm'),
       sfx=[(at('d3', 0.4), 'ding')])
EP.shot('grew', lines=['g5'], pre=0.2, post=0.6, **K, cam=fixed(*WALLCAM), music='triumph', sfx=[(0.1, 'tada')],
        props_back=[('tape_wall', WALL_X + 110, WALL_Y, TAPE_S, dict(mark=112, old=106))],
        actors=[Actor('gappu', 'stand', at=(WALL_X - 60, WALL_Y), scale=G_S, arms='cheer', expr='joy', look=(0.4, -0.3),
                      jump=bounce(0.3, 6))])

# ================================================================ 4. the twist: measuring a curve
EP.shot('wiggly', lines=['n7', 'g6', 'c5', 'm7'], pre=0.3, post=0.3, **K, music='twist', sfx=[(at('c5', end=True), 'slide_down')], cam=move((480, 1200, 1.0), (560, 1040, 1.2)),
        actors=[chipku(smile=pick('c5', 0.4, 0.0), brows=pick('c5', 0.0, 0.8), puff=pick('c5', 0.0, 0.8)),
                dabba(eyes='happy', look=(-0.4, -0.6)),
                gappu(at=(480, 1885), expr='smug', arms='point_up', look=(0.4, -0.9)),
                mili(at=(220, 1872), arms='chin', expr='thinking', look=(0.6, -0.6))])
EP.shot('thread', lines=['n8', 'c6'], pre=0.3, post=1.6, set='table', music='none', cam=fixed(540, 900, 1.0),
        props_front=[('thread', 540, 640, 1.4, dict(k=lambda tl, d: smooth((tl - T('c6', 0.4, end=True)) / 1.4)))],
        actors=[Actor('chipku', 'wall', at=(540, 640), scale=1.4, smile=0.6, look=(0, 0.6))])
EP.shot('eleven', lines=['n9', 'm8', 'c7'], pre=0.2, post=0.6, set='table', cam=fixed(540, 900, 1.0),
        sfx=[(at('m8', 0.3), 'ding'), (at('c7', end=True), 'sparkle')],
        props_front=[('thread', 540, 640, 1.4, dict(k=1.0))],
        actors=[Actor('chipku', 'wall', at=(540, 640), scale=1.4, smile=pick('c7', 0.6, 1.0), brows=pick('c7', 0.0, 0.4),
                      look=(0, 0.6), tail_wag=pick('c7', 0.0, 1.0))])

# ================================================================ 5-7
words('d4', [('MEASUREMENT', 'comparing something with a standard unit'), ('METRE', 'the standard unit of length'),
             ('CENTIMETRE', 'one hundredth of a metre')])
EP.shot('try', lines=['n11', 'm9', 'a1'], pre=0.4, post=0.8, **K, fade=True, music='home',
        cam=move((540, 1240, 1.05), (560, 1300, 1.12)),
        props_back=[('tape_wall', WALL_X + 110, WALL_Y, TAPE_S, dict(mark=112, old=106))],
        actors=[aai(arms=pick('a1', 'down', 'point_up'), look=(-0.7, -0.1)),
                dabba(at=(700, 1885), eyes='happy', look=(-0.5, -0.4)),
                gappu(at=(470, 1890), expr='happy', look=(0.6, -0.3)),
                mili(at=(230, 1880), arms='book', book=True, expr='happy', look=(0.6, 0.2))])

# ================================================================ 7. end card on the terrace (heart line, then Chipku)
EP.shot('end', lines=['n10', 'c8'], pre=0.8, post=3.0, set='terrace', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[chipku(at=(250, 1480), scale=0.75, ang=0.0, smile=0.6, look=(0.4, 0.2))])

# ================================================================ big on-screen lists (rows appear as they are said)
EP.board(['tape'], 'How to measure', [
    ('c4', 'zero mark', 'Start from the zero mark'),
    ('c4', 'look straight', 'Look straight at the mark'),
])
EP.board(['thread', 'eleven'], 'Measuring a curve', [
    ('c6', 'thread', 'Lay a thread on the curve'),
    ('c6', 'Mark', 'Mark the end'),
    ('c6', 'pull it straight', 'Pull it straight, measure it'),
    ('m8', 'eleven', 'Chipku: 11 cm'),
])
EP.board(['try'], 'Try it at home!', [
    ('m9', 'thread', 'Measure curvy things with a thread'),
    ('m9', 'bangle', 'A bangle, a leaf, a roti'),
    ('m9', 'height', 'Mark your height every month'),
])
