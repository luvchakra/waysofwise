"""The Ways of Numbers, Season 1, Episode 9: The Rangoli Code (patterns that repeat and grow; symmetry).
Interactive: three sums for the children, each with a 10 s wait for their answer (num/quiz.py; Kunal, 2026-12-19)."""
import math
from num.engine import *
from num.staging import *
from num.quiz import quiz
from num.intro import series_intro

EP = Episode(
    id='num09', title='The Rangoli Code', subtitle='The Ways of Numbers · Episode 9',
    nugget="A pattern is a rule that repeats. Find the rule, and you know what comes next.",
    nugget_sub="Red, yellow, red, yellow: the next is red. 2, 4, 6: add 2 each time, so 8 comes next. A symmetric design is the same on both sides.",
    source='', tod='sunset', rain=False, seed=29, tts='eleven',
    quotes=[("Class 4 Maths · Maths Mela", "Chapter 3: Pattern Around Us"),
            ("Class 4 Maths · Maths Mela", "Chapter 11: Fun with Symmetry")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True
T, F, pick, after, at = timers(EP)
SUMS = dict(set='sums')
FL = lambda c, n=1: ('flower', n, c)
BAB_L, NOOR_L = (500, 1880), (260, 1875)


def border(n_done):
    """The rangoli border on the ground in front of everyone (props_front, so nobody hides it): red, yellow, red,
    yellow... n_done flowers made."""
    out = []
    for i in range(n_done):
        out.append(('flower', 120 + i * 105, 1780, 1.25, {'col': 'ry'[i % 2]}))
    return out


def L_(n_done=5, lit=0):
    diyas = [('diya', x, 1690, 1.0) for x in (110, 990)][:lit]
    return dict(set='lane_n', board_zeros=1.0, tod='sunset', props_front=border(n_done) + diyas)


EP.lines([
    # 1 cold open
    ('nr1', 'narrator', "[kind]It was Diwali evening. Dadi had started a rangoli border in front of the shop, red flower, yellow flower, red flower, yellow flower."),
    ('d1', 'dadi_n', "[sure]Noor, Babloo, finish the border for me. Keep the same pattern. I have customers waiting."),
    ('gi1', 'gilli', "[small]Oops. I sat on the basket of flowers. Now they're all mixed up."),
    ('b1', 'babloo', "[worried]Gilli! Now we can't see which colour Dadi used next!"),
    # cliffhanger: ends on the open question, then the series intro
    ('c1', 'narrator', "[tense]The sun was going down. Soon the diyas would be lit, and everyone would come to see the rangoli."),
    ('c2', 'noor', "[scared]If we put the wrong colours, Dadi's rangoli will be spoiled on Diwali! [worried]Babloo, what comes next?"),
    # 2 the rule: sum 1
    ('c0', 'shunya', "[smug]A smudged rangoli and two panicking children. Happy Diwali to me."),
    ('s1', 'shunya', "[kind]A pattern is a rule that repeats. Look at what Dadi made. Find the rule, and you'll know exactly what comes next."),
    ('nr2', 'narrator', "[curious]Look at the border. Red, yellow, red, yellow, red. What comes next? A, yellow? B, red? Or C, blue?"),
    ('nr2r', 'narrator', "[curious]Red, yellow, red, yellow, red. What comes next?"),
    ('n1', 'noor', "[happy]The rule is red, then yellow, again and again. So after red comes yellow!"),
    # 3 a growing pattern: sum 2
    ('d2', 'dadi_n', "[kind]Good. Now the diyas. Put two diyas in the first row, four in the second, six in the third."),
    ('nr3', 'narrator', "[curious]Two, four, six. This pattern grows. How many diyas go in the fourth row? A, seven? B, eight? Or C, ten?"),
    ('nr3r', 'narrator', "[curious]Two, four, six diyas. How many in the fourth row?"),
    ('s2', 'shunya', "[joy]Eight! The rule is add two each time. Six and two make eight."),
    ('b2', 'babloo', "[proud]A pattern can repeat, and a pattern can grow. I get it!"),
    # 4 the middle: sum 3
    ('n2', 'noor', "[curious]And the big flower in the middle? Dadi's rangolis are always the same on both sides."),
    ('s3', 'shunya', "[sure]That's called symmetry. Fold it down the middle and both halves match, like the wings of a butterfly."),
    ('nr4', 'narrator', "[kind]Your turn now. The left half of the rangoli has three flowers. The right half must match it. How many flowers are there in all? A, three? B, five? Or C, six?"),
    ('nr4r', 'narrator', "[kind]The left half has three flowers. The right half matches. How many in all?"),
    ('b3', 'babloo', "[thinking]Three on this side, three on that side. Six flowers!"),
    # 5 Diwali
    ('nr5', 'narrator', "[happy]Just as the sun went down, the last flower went in, and Dadi lit the diyas, one row at a time."),
    ('d3', 'dadi_n', "[joy]It's perfect! Who knew my rangoli had a secret code?"),
    ('n3', 'noor', "[kind]I was so scared we'd spoil it, Dadi. But the pattern told us what to do."),
    ('gi2', 'gilli', "[proud]And I sat in the middle. For symmetry."),
    # 6 heart to heart
    ('nr6', 'narrator', "[kind]Little one, patterns are all around you. The tiles on your floor, the beads on a bracelet, the days of the week. Look for the rule, and you'll always know what comes next."),
    ('s4', 'shunya', "[sure]A pattern is a rule that repeats. [kind]This was The Ways of Numbers."),
])

# ================================================================ 1. cold open
EP.shot('rangoli', reel_lines=['nr1', 'd1'], lines=['nr1', 'd1'], pre=0.9, post=0.3, music='playful', **L_(5),
        cam=move((540, 1200, 1.0), (560, 1260, 1.06)), sfx=[(0.3, 'birds')],
        actors=[noor(at=NOOR_L, expr='happy', look=(0.6, 0.3), turn=0.3),
                babloo(at=(540, 1880), expr='happy', look=(-0.4, 0.3), turn=-0.2),
                dadi(at=(880, 1872), arms=pick('d1', 'down', 'hips'), expr='kind', look=(-0.8, 0.1))])
EP.shot('oops', reel_lines=['gi1', 'b1'], lines=['gi1', 'b1'], pre=0.2, post=0.4, **L_(5),
        cam=move((540, 1300, 1.1), (560, 1380, 1.2)), sfx=[(0.2, 'boing')],
        actors=[gilli('sit', at=(640, 1660), scale=0.9, look=(-0.4, 0.5), smile=-0.2, brows=1, cheeks=1),
                noor(at=NOOR_L, expr='worried', look=(0.6, 0.3), turn=0.3),
                babloo(at=(860, 1880), arms='hips', expr=pick('b1', 'shock', 'worried'), look=(-0.7, 0.2), turn=-0.3)])
EP.shot('cliffhanger', lines=['c1', 'c2'], pre=0.3, post=1.1, music='tension', **L_(5),
        cam=move((540, 1250, 1.05), (460, 1380, 1.2)), sfx=[(0.4, 'whoosh'), (at('c2', 0.2, end=True), 'gulp')],
        actors=[noor(at=NOOR_L, arms=pick('c2', 'down', 'up'), expr=pick('c2', 'worried', 'shock'), look=(0.8, -0.2), turn=0.3,
                     shake=pick('c2', 0, 0.3)),
                babloo(at=(620, 1880), arms='shrug', expr='worried', look=(-0.6, -0.2), turn=-0.3)])
series_intro(EP)   # the same series intro in every episode (num/intro.py)

# ================================================================ 2. the rule: sum 1
EP.shot('rule', reel_lines=['s1'], lines=['c0', 's1'], pre=0.4, post=0.5, music='playful', **SUMS, sub='top',
        rows=[[FL('r'), FL('y'), FL('r'), FL('y')]], row_y=(720,), row_s=1.6, cam=fixed(540, 960, 1.0),
        row_k=lambda tl, d: (smooth((tl - T('s1')) / 0.5),), sfx=[(lambda: T('s1'), 'pop')],
        actors=[shunya(at=SH_LOW, scale=1.0, smile=0.8, arms='present', look=(0, -0.5))])
quiz(EP, 1, 'nr2', 'Red, yellow, red, yellow, red. What comes next?', ['yellow', 'red', 'blue'], 0,
     pic=[FL('r'), FL('y'), FL('r'), FL('y'), FL('r'), '?'], actors=card_cast(), at=(0.05, 0.72, 0.82, 0.92),
     reel_line='nr2r')
EP.shot('why1', lines=['n1'], pre=0.3, post=0.5, **SUMS, music='playful', sub='top',
        rows=[[FL('r'), FL('y'), FL('r'), FL('y'), FL('r'), FL('y')]], row_y=(700,), row_s=1.3,
        number=lambda tl, d: 'red, then yellow' if tl < F('n1', 0.6) else 'next: yellow',
        number_k=lambda tl, d: smooth((tl - F('n1', 0.1)) / 0.4), number_y=1000, number_size=80,
        sfx=[(lambda: F('n1', 0.1), 'pop'), (lambda: F('n1', 0.6), 'ding')], cam=fixed(540, 960, 1.0),
        actors=[shunya(at=SH_LOW, scale=0.9, smile=1.0, arms='present', look=(0, -0.6))])

# ================================================================ 3. a growing pattern: sum 2
EP.shot('diyas', lines=['d2'], pre=0.3, post=0.4, reel=False, **L_(6),
        cam=move((540, 1250, 1.05), (640, 1340, 1.15)),
        actors=[dadi(at=(800, 1872), arms='hold_up', hold='diya', expr='kind', look=(-0.8, 0.1)),
                babloo(at=(560, 1880), expr='curious', look=(0.6, -0.4), turn=0.3)])
quiz(EP, 2, 'nr3', '2 diyas, then 4, then 6. How many diyas in the fourth row?', ['7', '8', '10'], 1,
     pic=['2,', '4,', '6,', '?'], actors=card_cast(), at=(0.05, 0.72, 0.82, 0.92), reel_line='nr3r')
EP.shot('why2', lines=['s2', 'b2'], pre=0.3, post=0.5, **SUMS, music='playful', sub='top',
        rows=[[('diya', 2)], [('diya', 4)], [('diya', 6)], [('diya', 8)]], row_y=(520, 660, 800, 940), row_s=1.0,
        row_k=lambda tl, d: (1, 1, 1, smooth((tl - F('s2', 0.05)) / 0.4)),
        number=lambda tl, d: '6 + 2 = 8' if tl < T('b2') else 'repeat or grow',
        number_k=lambda tl, d: smooth((tl - F('s2', 0.4)) / 0.4), number_y=1130, number_size=80,
        sfx=[(lambda: F('s2', 0.05), 'pop'), (lambda: F('s2', 0.4), 'ding')], cam=fixed(540, 960, 1.0),
        actors=[shunya(at=(540, 1420), scale=0.9, smile=1.0, arms='present', look=(0, -0.6))])

# ================================================================ 4. the middle: sum 3
EP.shot('mirror', lines=['n2', 's3'], pre=0.3, post=0.4, **SUMS, sub='top', music='playful',
        rows=[[FL('y'), FL('r'), FL('p', 1), FL('r'), FL('y')]], row_y=(720,), row_s=1.5, cam=fixed(540, 960, 1.0),
        number=lambda tl, d: 'both halves match', number_k=lambda tl, d: smooth((tl - F('s3', 0.4)) / 0.4),
        number_y=1000, number_size=80, sfx=[(lambda: F('s3', 0.4), 'ding')],
        actors=[shunya(at=SH_LOW, scale=1.0, smile=0.8, arms='present', look=(0, -0.5))])
quiz(EP, 3, 'nr4', 'The left half has 3 flowers. The right half matches. How many flowers in all?', ['3', '5', '6'], 2,
     pic=[FL('r', 3), '|', '?'], actors=card_cast(), at=(0.05, 0.75, 0.85, 0.93), reel_line='nr4r')
EP.shot('why3', lines=['b3'], pre=0.3, post=0.6, **SUMS, music='playful', sub='top',
        rows=[[FL('r', 3), '|', FL('r', 3)]], row_y=(700,), row_s=1.3,
        number=lambda tl, d: '3 + 3 = 6', number_k=lambda tl, d: smooth((tl - F('b3', 0.6)) / 0.4),
        number_y=1000, number_size=100, sfx=[(lambda: F('b3', 0.6), 'ding')], cam=fixed(540, 960, 1.0),
        actors=[shunya(at=SH_LOW, scale=0.9, smile=1.0, arms='present', look=(0, -0.6))])

# ================================================================ 5. Diwali
EP.shot('lit', reel=False, lines=['nr5', 'd3', 'n3', 'gi2'], pre=0.4, post=0.6, music='finale', **L_(9, 2),
        cam=move((540, 1220, 1.0), (540, 1280, 1.08)), sfx=[(0.4, 'ting'), (at('gi2', -0.2), 'boing')],
        actors=[noor(at=NOOR_L, arms=pick('n3', 'clap', 'give'), expr=pick('n3', 'joy', 'kind'), look=(0.6, 0.1), turn=0.3),
                gilli('sit', at=(560, 1660), scale=0.85, look=(-0.3, -0.5), smile=1.0, tail=pick('gi2', 0, 1)),
                dadi(at=(840, 1872), arms=pick('d3', 'hold_up', 'clap'), hold=pick('d3', 'diya', None), expr='joy', look=(-0.8, 0.0))])
EP.shot('heart', reel=False, lines=['nr6'], pre=0.4, post=0.8, music='wise', **L_(9, 2),
        cam=move((540, 1220, 1.0), (540, 1160, 1.04)),
        actors=[noor(at=NOOR_L, expr='kind', look=(0.2, 0.2), turn=0.1, arms='wave', wave=0.4),
                babloo(at=(620, 1880), arms='wave', wave=0.6, expr='kind', look=(-0.2, 0.2), turn=-0.1)])

# ================================================================ 6. end card
EP.shot('end', lines=['s4'], pre=0.8, post=3.0, set='lane_n', tod='sunset', board_zeros=1.0, slate='', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[shunya(at=(540, 1420), scale=1.1, smile=0.9, arms='wave', wave=0.4, look=(0, 0.3)),
                gilli('sit', at=(1000, 1150), scale=0.8, look=(-0.8, 0.3), smile=0.9)])
