"""The Ways of Numbers, Season 1, Episode 6: The Samosa Is a Triangle (shapes: sides and corners).
Interactive: three sums for the children, each with a 10 s wait for their answer (num/quiz.py; Kunal, 2026-12-19)."""
import math
from num.engine import *
from num.staging import *
from num.quiz import quiz
from num.intro import series_intro

EP = Episode(
    id='num06', title='The Samosa Is a Triangle', subtitle='The Ways of Numbers · Episode 6',
    nugget="Count the sides and the corners, and the shape tells you its name.",
    nugget_sub="A triangle has 3 sides and 3 corners. A square has 4 equal sides. A rectangle has 4 sides, opposite sides equal. A circle has no corners.",
    source='', tod='morning', rain=False, seed=26, tts='eleven',
    quotes=[("Class 3 Maths · Maths Mela", "Chapter 5: Fun with Shapes"),
            ("Class 4 Maths · Maths Mela", "Chapter 1: Shapes Around Us")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True
T, F, pick, after, at = timers(EP)
SUMS = dict(set='sums')
TRI, SQ, RECT, CIR = ('shape', 1, 'triangle'), ('shape', 1, 'square'), ('shape', 1, 'rectangle'), ('shape', 1, 'circle')
SAM = ('samosa', 1)

EP.lines([
    # 1 cold open
    ('nr1', 'narrator', "[kind]It was Shape Day at Noor's school. Every child had to bring one thing shaped like a triangle, one like a square and one like a circle."),
    ('n1', 'noor', "[excited]Dadi's shop has everything! Babloo, quick, help me find them."),
    ('b1', 'babloo', "[proud]Easy! A laddoo for the triangle. It's round and yummy."),
    ('gi1', 'gilli', "[curious]Round and yummy... is that what a triangle is?"),
    # cliffhanger: ends on the open question, then the series intro
    ('c1', 'narrator', "[tense]The school bell would ring in ten minutes. And Noor's bag still had nothing in it."),
    ('c2', 'noor', "[scared]Babloo, if we bring the wrong shapes, I'll be the only one with nothing to show! [worried]How do we even know what a triangle is?"),
    # 2 sides and corners: sum 1
    ('c0', 'shunya', "[smug]A laddoo for a triangle? Hmm. Let's count before we pack."),
    ('s1', 'shunya', "[kind]Every shape has a secret code. Count its straight sides and count its corners, the pointy bits. The code tells you its name."),
    ('nr2', 'narrator', "[curious]Let's look at Dadi's samosa. Count its straight sides with your finger. How many sides does a triangle have? A, two? B, three? Or C, four?"),
    ('nr2r', 'narrator', "[curious]Look at the samosa. How many sides does a triangle have?"),
    ('n2', 'noor', "[happy]One, two, three! Three sides and three corners. The samosa is a triangle!"),
    ('b2', 'babloo', "[worried]And my laddoo has no corners at all. Oops."),
    # 3 the biscuit: sum 2
    ('s2', 'shunya', "[sure]Now look at Dadi's biscuit tin. Every biscuit is flat, with four straight sides, all the same length."),
    ('nr3', 'narrator', "[curious]A shape with four sides, all of them the same length. What is it? A, a square? B, a triangle? Or C, a circle?"),
    ('nr3r', 'narrator', "[curious]Four sides, all the same length. What shape is the biscuit?"),
    ('s3', 'shunya', "[joy]A square! Four equal sides and four corners. And Dadi's khata is a rectangle: four sides too, but two long ones and two short ones."),
    ('b3', 'babloo', "[thinking]So round things are circles. No sides, no corners. Like a roti!"),
    # 4 Gilli's snack: sum 3
    ('gi2', 'gilli', "[excited]Can I help pack the samosas? I'll be very careful with the corners."),
    ('nr4', 'narrator', "[kind]Your turn now. Gilli nibbles every corner of two samosas. How many corners does she nibble? A, three? B, five? Or C, six?"),
    ('nr4r', 'narrator', "[kind]Gilli nibbles every corner of two samosas. How many corners?"),
    ('b4', 'babloo', "[thinking]One samosa has three corners. Two samosas have three and three. That's six corners!"),
    ('gi3', 'gilli', "[small]The corners are the crunchiest part. Sorry, Dadi."),
    # 5 Noor's bag
    ('d1', 'dadi_n', "[kind]Here. A fresh samosa, a biscuit and a roti. A triangle, a square and a circle. Now run!"),
    ('n3', 'noor', "[kind]I was scared I'd have nothing to show, Babloo. But now I can tell everyone the secret code of each shape."),
    ('b5', 'babloo', "[proud]And I'll never call a laddoo a triangle again."),
    # 6 heart to heart
    ('nr5', 'narrator', "[kind]Little one, look around your home. A door, a clock, a slice of bread. Count the sides and the corners. Shapes are hiding everywhere, waiting for you to find them."),
    ('s4', 'shunya', "[sure]Count the sides and the corners. [kind]This was The Ways of Numbers."),
])

# ================================================================ 1. cold open
EP.shot('shapeday', reel_lines=['nr1', 'n1'], lines=['nr1', 'n1'], pre=0.9, post=0.3, music='playful', **SHOP,
        cam=move(WIDE, (560, 1240, 1.12)), sfx=[(0.3, 'birds')],
        actors=[gilli(look=(-0.5, 0.6), smile=0.6),
                babloo(arms='down', expr='curious', look=(0.8, -0.3), turn=0.4),
                noor(arms=pick('n1', 'down', 'point_l'), expr=pick('n1', 'happy', 'joy'), look=(-0.7, -0.2), turn=-0.2)])
EP.shot('laddoo', reel_lines=['b1'], lines=['b1', 'gi1'], pre=0.2, post=0.4, **SHOP,
        cam=move(KIDS, (520, 1300, 1.25)), sfx=[(at('gi1', -0.2), 'boing')],
        actors=[gilli('sit', at=(930, 1430), look=(-0.7, -0.3), smile=pick('gi1', 0.8, 0.1), brows=pick('gi1', 0, 1)),
                babloo(arms='hold_up', hold='laddoo', expr='proud', look=(0.8, -0.6), turn=0.4),
                noor(at=(720, 1872), expr=pick('gi1', 'happy', 'curious'), look=(-0.7, -0.2), turn=-0.2)])
EP.shot('cliffhanger', lines=['c1', 'c2'], pre=0.3, post=1.1, music='tension', **SHOP,
        cam=move((540, 1250, 1.08), (500, 1380, 1.22)), sfx=[(0.4, 'bell'), (at('c2', 0.2, end=True), 'gulp')],
        actors=[gilli(look=(-0.2, 0.8), smile=-0.2, brows=1),
                babloo(arms='shrug', expr='worried', look=(0.8, -0.3), turn=0.4),
                noor(arms=pick('c2', 'down', 'up'), expr=pick('c2', 'worried', 'shock'), look=(-0.7, -0.2), turn=-0.2,
                     shake=pick('c2', 0, 0.3))])
series_intro(EP)   # the same series intro in every episode (num/intro.py)

# ================================================================ 2. sides and corners: sum 1
EP.shot('code', reel_lines=['s1'], lines=['c0', 's1'], pre=0.4, post=0.5, music='playful', **SUMS, sub='top',
        rows=[[('shape', 1, 'triangle.dots'), ('shape', 1, 'square.dots'), CIR]], row_y=(720,), row_s=1.5,
        row_k=lambda tl, d: (smooth((tl - T('s1')) / 0.5),), cam=fixed(540, 960, 1.0), sfx=[(lambda: T('s1'), 'pop')],
        actors=[shunya(at=SH_LOW, scale=1.0, smile=0.8, arms='present', look=(0, -0.5))])
quiz(EP, 1, 'nr2', 'How many sides does a triangle have?', ['2', '3', '4'], 1,
     pic=[SAM, '=', TRI], actors=card_cast(), at=(0.05, 0.74, 0.84, 0.93), reel_line='nr2r')
EP.shot('why1', lines=['n2', 'b2'], pre=0.3, post=0.5, **SUMS, music='playful', sub='top',
        rows=[[SAM, '=', ('shape', 1, 'triangle.dots')]], row_y=(700,), row_s=1.6,
        number=lambda tl, d: ['1', '1, 2', '1, 2, 3', '3 sides, 3 corners'][min(3, sum(tl > F('n2', f) for f in (0.12, 0.2, 0.4)))],
        number_k=lambda tl, d: smooth((tl - F('n2', 0.02)) / 0.3), number_y=1000, number_size=80,
        sfx=[(lambda f=f: F('n2', f), 'pop') for f in (0.02, 0.12, 0.2)] + [(lambda: F('n2', 0.4), 'ding')],
        cam=fixed(540, 960, 1.0),
        actors=[shunya(at=(400, 1400), scale=0.9, smile=pick('b2', 0.9, 0.3), arms='present', look=(0.3, -0.6))])

# ================================================================ 3. the biscuit: sum 2
EP.shot('tin', lines=['s2'], pre=0.3, post=0.4, reel=False, **SHOP, cam=move((800, 1100, 1.5), ON_SH),
        actors=[shunya(smile=0.8, arms='present', look=(-0.5, 0.3))])
quiz(EP, 2, 'nr3', 'A shape with 4 sides, all the same length. What is it?', ['a square', 'a triangle', 'a circle'], 0,
     pic=[('shape', 1, 'square.dots')], actors=card_cast(), at=(0.05, 0.62, 0.76, 0.89), reel_line='nr3r')
EP.shot('why2', lines=['s3', 'b3'], pre=0.3, post=0.5, **SUMS, music='playful', sub='top',
        rows=[[('shape', 1, 'square.dots')], [('shape', 1, 'rectangle.dots')], [CIR]], row_y=(600, 800, 1000), row_s=1.5,
        row_k=lambda tl, d: (smooth((tl - F('s3', 0.02)) / 0.4), smooth((tl - F('s3', 0.45)) / 0.4), smooth((tl - T('b3')) / 0.4)),
        number=lambda tl, d: 'square' if tl < F('s3', 0.45) else ('rectangle' if tl < T('b3') else 'circle: no corners'),
        number_k=lambda tl, d: smooth((tl - F('s3', 0.02)) / 0.3), number_y=1180, number_size=80,
        sfx=[(lambda: F('s3', 0.02), 'ding'), (lambda: F('s3', 0.45), 'pop'), (lambda: T('b3'), 'pop')],
        cam=fixed(540, 960, 1.0),
        actors=[shunya(at=(540, 1420), scale=0.9, smile=1.0, arms='present', look=(0, -0.6))])

# ================================================================ 4. Gilli's snack: sum 3
EP.shot('pack', lines=['gi2'], pre=0.3, post=0.4, reel=False, **SHOP, cam=move(ON_TIN, (985, 480, 2.5)),
        actors=[gilli(look=(-0.4, 0.4), smile=1.0, tail=1.0, jump=bounce(0.2, 0.2))])
quiz(EP, 3, 'nr4', 'Gilli nibbles every corner of 2 samosas. How many corners?', ['3', '5', '6'], 2,
     pic=[SAM, SAM], actors=card_cast(), at=(0.05, 0.72, 0.82, 0.92), reel_line='nr4r')
EP.shot('why3', lines=['b4', 'gi3'], pre=0.3, post=0.6, **SUMS, music='playful', sub='top',
        rows=[[('shape', 1, 'triangle.dots'), ('shape', 1, 'triangle.dots')]], row_y=(700,), row_s=1.6,
        number=lambda tl, d: '3' if tl < F('b4', 0.4) else ('3 + 3' if tl < F('b4', 0.7) else '3 + 3 = 6'),
        number_k=lambda tl, d: smooth((tl - F('b4', 0.1)) / 0.4), number_y=1000, number_size=100,
        sfx=[(lambda: F('b4', 0.1), 'pop'), (lambda: F('b4', 0.4), 'pop'), (lambda: F('b4', 0.7), 'ding')],
        cam=fixed(540, 960, 1.0),
        actors=[shunya(at=(400, 1400), scale=0.9, smile=1.0, arms='present', look=(0.3, -0.6)),
                gilli('sit', at=(760, 1460), scale=0.9, paws=pick('gi3', 'chest', 'up'), smile=pick('gi3', 0.8, -0.2),
                      brows=pick('gi3', 0, 1), look=(-0.5, -0.6))])

# ================================================================ 5. Noor's bag
EP.shot('bag', reel=False, lines=['d1', 'n3', 'b5'], pre=0.4, post=0.6, music='finale', **SHOP,
        cam=move((560, 1260, 1.05), (620, 1180, 1.12)), sfx=[(at('d1', -0.3), 'ting')],
        actors=[gilli(look=(-0.6, 0.6), smile=0.9, tail=1.0),
                babloo(at=(300, 1880), arms=pick('b5', 'down', 'hips'), expr=pick('b5', 'happy', 'proud'), look=(0.8, -0.3), turn=0.4),
                noor(at=(540, 1872), expr=pick('d1', 'happy', 'kind'), look=(0.5, -0.3), turn=0.2, arms=pick('n3', 'clap', 'give')),
                dadi(at=(780, 1872), arms=pick('d1', 'give', 'clap'), expr='kind', look=(-0.8, -0.1))])
EP.shot('heart', reel=False, lines=['nr5'], pre=0.4, post=0.8, music='wise', **SHOP,
        cam=move(WIDE, (540, 1120, 1.05)),
        actors=[gilli(look=(-0.5, 0.5), smile=0.9),
                babloo(arms='wave', wave=0.6, expr='kind', look=(0.2, 0.2), turn=0.1),
                noor(expr='kind', look=(-0.2, 0.2), turn=-0.1, arms='wave', wave=0.4)])

# ================================================================ 6. end card
EP.shot('end', lines=['s4'], pre=0.8, post=3.0, set='lane_n', tod='sunset', board_zeros=1.0, slate='', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[shunya(at=(540, 1420), scale=1.1, smile=0.9, arms='wave', wave=0.4, look=(0, 0.3)),
                gilli('sit', at=(1000, 1150), scale=0.8, look=(-0.8, 0.3), smile=0.9)])
