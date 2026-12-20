"""The Ways of Numbers, Season 1, Episode 8: Babloo Is Late Again (telling the time: hours, half past, minutes).
Interactive: three sums for the children, each with a 10 s wait for their answer (num/quiz.py; Kunal, 2026-12-19)."""
import math
from num.engine import *
from num.staging import *
from num.quiz import quiz
from num.intro import series_intro

EP = Episode(
    id='num08', title='Babloo Is Late Again', subtitle='The Ways of Numbers · Episode 8',
    nugget="The short hand tells the hour. The long hand tells the minutes.",
    nugget_sub="When the long hand is on 12, it is o'clock. When it is on 6, it is half past. One hour is 60 minutes.",
    source='', tod='morning', rain=False, seed=28, tts='eleven',
    quotes=[("Class 3 Maths · Maths Mela", "Chapter 13: Time Goes On"),
            ("Class 4 Maths · Maths Mela", "Chapter 12: Ticking Clocks and Turning Calendar")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True
T, F, pick, after, at = timers(EP)
SUMS = dict(set='sums')
CLK = lambda hm: ('clock', 1, hm)
WALL = dict(props_back=[('clock', 630, 385, 1.05, {'hm': '2:20'})])   # Dadi's wall clock, 20 past 2

EP.lines([
    # 1 cold open
    ('nr1', 'narrator', "[kind]Babloo had been late for cricket practice three times this week. And Coach had said: be at the ground at four o'clock, or you sit out the next match."),
    ('d1', 'dadi_n', "[curious]Babloo, are you not going for practice today?"),
    ('b1', 'babloo', "[happy]Not yet, Dadi. I'll just finish my comic first."),
    ('gi1', 'gilli', "[curious]Babloo, the long hand on Dadi's clock is pointing at the four."),
    # cliffhanger: ends on the open question, then the series intro
    ('c1', 'narrator', "[tense]Babloo looked up at the clock. His heart went thump."),
    ('c2', 'babloo', "[scared]The hand is on four? It's four o'clock already? [worried]I'm late again... or am I?"),
    # 2 short hand, long hand: sum 1
    ('c0', 'shunya', "[smug]Hold on, cricket star. Which hand are you looking at?"),
    ('s1', 'shunya', "[kind]A clock has two hands. The short hand tells the hour. The long hand tells the minutes. When the long hand is on twelve, it's exactly o'clock."),
    ('nr2', 'narrator', "[curious]Let's read Dadi's clock. The short hand is on two and the long hand is on twelve. What time is it? A, twelve o'clock? B, two o'clock? Or C, half past two?"),
    ('nr2r', 'narrator', "[curious]The short hand is on two. The long hand is on twelve. What time is it?"),
    ('n1', 'noor', "[happy]The short hand says the hour. Two o'clock!"),
    ('s2', 'shunya', "[sure]And now the long hand has moved to four. That's twenty minutes past two. Not four o'clock at all."),
    ('b2', 'babloo', "[surprised]Phew! I'm not late. I have time!"),
    # 3 minutes to wait: sum 2
    ('s3', 'shunya', "[kind]When the long hand goes all the way round, from twelve back to twelve, one hour has passed. That's sixty minutes."),
    ('nr3', 'narrator', "[curious]Practice is at four o'clock. Babloo checks again at three o'clock. How many minutes are left until practice? A, thirty? B, sixty? Or C, one hundred?"),
    ('nr3r', 'narrator', "[curious]Practice is at four o'clock. It is three o'clock now. How many minutes are left?"),
    ('b3', 'babloo', "[thinking]Three o'clock to four o'clock is one hour. And one hour is sixty minutes!"),
    # 4 when to leave: sum 3
    ('n2', 'noor', "[sure]But it takes thirty minutes to walk to the ground, Babloo. Half an hour."),
    ('nr4', 'narrator', "[kind]Your turn now. Babloo leaves at half past three. The walk takes thirty minutes. When does he reach the ground? A, three o'clock? B, four o'clock? Or C, five o'clock?"),
    ('nr4r', 'narrator', "[kind]Babloo leaves at half past three. The walk takes thirty minutes. When does he reach?"),
    ('n3', 'noor', "[joy]Half past three and half an hour more. Four o'clock, right on time!"),
    # 5 on time
    ('nr5', 'narrator', "[happy]That day, Babloo left at half past three. And for the first time all week, he was at the ground before Coach."),
    ('b4', 'babloo', "[kind]I always thought I was just slow, Dadi. But I couldn't read the clock. Now I can."),
    ('d2', 'dadi_n', "[joy]Shabash, beta. Now you can tell me when my chai is ready too."),
    ('gi2', 'gilli', "[smug]I don't need a clock. I know it's peanut time every time."),
    # 6 heart to heart
    ('nr6', 'narrator', "[kind]Little one, find a clock in your home. Which hand is short? Which hand is long? Ask someone to say a time, and see if you can find it on the clock."),
    ('s4', 'shunya', "[sure]The short hand tells the hour. [kind]This was The Ways of Numbers."),
])

# ================================================================ 1. cold open
EP.shot('practice', reel_lines=['nr1'], lines=['nr1', 'd1', 'b1'], pre=0.9, post=0.3, music='playful', **SHOP, **WALL,
        cam=move(WIDE, (560, 1240, 1.12)), sfx=[(0.3, 'birds')],
        actors=[gilli(look=(-0.5, 0.6), smile=0.6),
                babloo(arms='book', expr=pick('b1', 'neutral', 'happy'), look=(0.3, 0.4), turn=0.2),
                dadi(arms=pick('d1', 'hips', 'point_l'), expr='curious', look=(-0.8, -0.1))])
EP.shot('hand', reel_lines=['gi1'], lines=['gi1'], pre=0.2, post=0.4, **SHOP, **WALL,
        cam=move((840, 600, 1.4), (830, 590, 1.5)), sfx=[(at('gi1', 0.1), 'tick')],
        actors=[gilli(look=(-0.4, 0.4), smile=0.3, brows=0.6)])
EP.shot('cliffhanger', lines=['c1', 'c2'], pre=0.3, post=1.1, music='tension', **SHOP, **WALL,
        cam=move((540, 1250, 1.08), (500, 1380, 1.22)), sfx=[(0.4, 'tick'), (at('c2', 0.2, end=True), 'gulp')],
        actors=[gilli(look=(-0.2, 0.8), smile=-0.2, brows=1),
                babloo(arms=pick('c2', 'book', 'up'), expr=pick('c2', 'curious', 'shock'), look=(0.8, -0.6), turn=0.4,
                       shake=pick('c2', 0, 0.3)),
                dadi(arms='hips', expr='curious', look=(-0.8, -0.1))])
series_intro(EP)   # the same series intro in every episode (num/intro.py)

# ================================================================ 2. short hand, long hand: sum 1
EP.shot('hands', reel_lines=['s1'], lines=['c0', 's1'], pre=0.4, post=0.5, music='playful', **SUMS, sub='top',
        rows=[[CLK('3:00')]], row_y=(720,), row_s=2.4, cam=fixed(540, 960, 1.0), sfx=[(0.4, 'tick')],
        number=lambda tl, d: 'short hand: hour' if tl < F('s1', 0.55) else 'long hand: minutes',
        number_k=lambda tl, d: smooth((tl - F('s1', 0.3)) / 0.4), number_y=1000, number_size=70,
        actors=[shunya(at=SH_LOW, scale=1.0, smile=0.8, arms='present', look=(0, -0.5))])
quiz(EP, 1, 'nr2', 'The short hand is on 2. The long hand is on 12. What time is it?',
     ["12 o'clock", "2 o'clock", 'half past 2'], 1, pic=[CLK('2:00')], actors=card_cast(), at=(0.05, 0.72, 0.82, 0.92),
     reel_line='nr2r')
EP.shot('why1', lines=['n1', 's2', 'b2'], pre=0.3, post=0.5, **SUMS, music='playful', sub='top',
        rows=[[CLK('2:00')], [CLK('2:20')]], row_y=(640, 640), row_s=2.2,
        row_k=lambda tl, d: (1.0 - smooth((tl - T('s2')) / 0.3), smooth((tl - T('s2')) / 0.4)),
        number=lambda tl, d: "2 o'clock" if tl < T('s2') else '20 minutes past 2',
        number_k=lambda tl, d: smooth((tl - F('n1', 0.3)) / 0.4), number_y=1000, number_size=80,
        sfx=[(lambda: F('n1', 0.3), 'ding'), (lambda: T('s2'), 'tick'), (lambda: T('b2'), 'tada')],
        cam=fixed(540, 960, 1.0),
        actors=[shunya(at=SH_LOW, scale=0.9, smile=pick('b2', 0.7, 1.0), arms='present', look=(0, -0.6))])

# ================================================================ 3. minutes to wait: sum 2
EP.shot('round', lines=['s3'], pre=0.3, post=0.4, **SUMS, sub='top', music='playful',
        rows=[[CLK('3:00')]], row_y=(720,), row_s=2.4, cam=fixed(540, 960, 1.0),
        number=lambda tl, d: '1 hour = 60 minutes', number_k=lambda tl, d: smooth((tl - F('s3', 0.7)) / 0.4),
        number_y=1000, number_size=80, sfx=[(lambda: F('s3', 0.7), 'ding')],
        actors=[shunya(at=SH_LOW, scale=1.0, smile=0.8, arms='present', look=(0, -0.5))])
quiz(EP, 2, 'nr3', "Practice is at 4 o'clock. It is 3 o'clock now. How many minutes are left?", ['30', '60', '100'], 1,
     pic=[CLK('3:00'), 'to', CLK('4:00')], actors=card_cast(), at=(0.05, 0.74, 0.84, 0.93), reel_line='nr3r')
EP.shot('why2', lines=['b3'], pre=0.3, post=0.5, **SUMS, music='playful', sub='top',
        rows=[[CLK('3:00'), 'to', CLK('4:00')]], row_y=(700,), row_s=1.6,
        number=lambda tl, d: '1 hour' if tl < F('b3', 0.55) else '60 minutes',
        number_k=lambda tl, d: smooth((tl - F('b3', 0.2)) / 0.4), number_y=1000, number_size=100,
        sfx=[(lambda: F('b3', 0.2), 'pop'), (lambda: F('b3', 0.55), 'ding')], cam=fixed(540, 960, 1.0),
        actors=[shunya(at=SH_LOW, scale=0.9, smile=1.0, arms='present', look=(0, -0.6))])

# ================================================================ 4. when to leave: sum 3
EP.shot('walk', lines=['n2'], pre=0.3, post=0.4, reel=False, **SHOP, **WALL, cam=move(KIDS, (470, 1420, 1.3)),
        actors=[babloo(arms='down', expr='curious', look=(0.8, -0.4), turn=0.4),
                noor(arms='hips', expr='kind', look=(-0.7, -0.2), turn=-0.2)])
quiz(EP, 3, 'nr4', 'Babloo leaves at half past 3. The walk takes 30 minutes. When does he reach?',
     ["3 o'clock", "4 o'clock", "5 o'clock"], 1, pic=[CLK('3:30'), '+', '30 min'], actors=card_cast(),
     at=(0.05, 0.72, 0.82, 0.92), reel_line='nr4r')
EP.shot('why3', lines=['n3'], pre=0.3, post=0.6, **SUMS, music='playful', sub='top',
        rows=[[CLK('3:30'), '+', '30 min', '=', CLK('4:00')]], row_y=(700,), row_s=1.3,
        number=lambda tl, d: "4 o'clock", number_k=lambda tl, d: smooth((tl - F('n3', 0.55)) / 0.4),
        number_y=1000, number_size=100, sfx=[(lambda: F('n3', 0.55), 'ding')], cam=fixed(540, 960, 1.0),
        actors=[shunya(at=SH_LOW, scale=0.9, smile=1.0, arms='present', look=(0, -0.6))])

# ================================================================ 5. on time
EP.shot('ontime', reel=False, lines=['nr5'], pre=0.4, post=0.4, music='finale', set='lane_n', board_zeros=1.0,
        cam=move((540, 1220, 1.0), (500, 1300, 1.1)), sfx=[(0.3, 'footsteps')],
        actors=[babloo(at=(500, 1880), arms='cheer', expr='joy', look=(-0.6, -0.3), turn=-0.3, jump=bounce(0.6, 0.2))])
EP.shot('slow', reel=False, lines=['b4', 'd2', 'gi2'], pre=0.3, post=0.6, **SHOP, **WALL,
        cam=move((560, 1260, 1.05), (620, 1180, 1.12)), sfx=[(at('gi2', -0.2), 'boing')],
        actors=[gilli(look=(-0.6, 0.6), smile=pick('gi2', 0.6, 1.0), tail=pick('gi2', 0, 1)),
                babloo(arms=pick('b4', 'give', 'hips'), expr=pick('d2', 'kind', 'joy'), look=(0.8, -0.3), turn=0.4),
                dadi(at=(780, 1872), arms=pick('d2', 'down', 'clap'), expr='joy', look=(-0.8, -0.1))])
EP.shot('heart', lines=['nr6'], pre=0.4, post=0.8, music='wise', **SHOP, **WALL,
        cam=move(WIDE, (540, 1120, 1.05)),
        actors=[gilli(look=(-0.5, 0.5), smile=0.9),
                babloo(arms='wave', wave=0.6, expr='kind', look=(0.2, 0.2), turn=0.1),
                noor(expr='kind', look=(-0.2, 0.2), turn=-0.1, arms='wave', wave=0.4)])

# ================================================================ 6. end card
EP.shot('end', lines=['s4'], pre=0.8, post=3.0, set='lane_n', tod='sunset', board_zeros=1.0, slate='', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[shunya(at=(540, 1420), scale=1.1, smile=0.9, arms='wave', wave=0.4, look=(0, 0.3)),
                gilli('sit', at=(1000, 1150), scale=0.8, look=(-0.8, 0.3), smile=0.9)])
