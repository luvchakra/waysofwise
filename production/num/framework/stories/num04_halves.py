"""The Ways of Numbers, Season 1, Episode 4: Half for You, Half for Me (halves, quarters, fair shares).
Interactive: three sums for the children, each with a 10 s wait for their answer (num/quiz.py; Kunal, 2026-12-19)."""
import math
from num.engine import *
from num.staging import *
from num.quiz import quiz
from num.intro import series_intro

EP = Episode(
    id='num04', title='Half for You, Half for Me', subtitle='The Ways of Numbers · Episode 4',
    nugget="A half is one of two equal parts. A fair share is an equal share.",
    nugget_sub="Two equal parts: each is one half. Four equal parts: each is one fourth, a quarter. Half of 8 is 4.",
    source='', tod='morning', rain=False, seed=24, tts='eleven',
    quotes=[("Class 3 Maths · Maths Mela", "Chapter 8: Fair Share"),
            ("Class 4 Maths · Maths Mela", "Chapter 5: Sharing and Measuring")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True
T, F, pick, after, at = timers(EP)
SUMS = dict(set='sums')

EP.lines([
    # 1 cold open
    ('nr1', 'narrator', "[kind]It was lunchtime at Ek Number Kirana Store, and there was one big, warm roti left in Dadi's tiffin."),
    ('b1', 'babloo', "[proud]I'll share it. Half for you, Noor, and half for me!"),
    ('n1', 'noor', "[angry]Babloo! That's not half! Your piece is so much bigger!"),
    ('gi1', 'gilli', "[excited]I'll be the judge! Judges get a piece, right?"),
    ('c0', 'shunya', "[sarcastic]Two pieces are not always two halves. Somebody here is about to find out."),
    # cliffhanger: ends on the open question, then the series intro
    ('c1', 'noor', "[angry]That's not fair! Dadi! Babloo is cheating!"),
    ('c2', 'narrator', "[tense]Footsteps. Dadi was coming. Babloo had just a few seconds to make it fair. But how do you cut one roti into two pieces that are truly the same?"),
    # 2 what a half is: sum 1
    ('s1', 'shunya', "[kind]A half is one of two EQUAL parts. If you fold it and the two parts match exactly, they're halves."),
    ('b2', 'babloo', "[worried]Mine is bigger... so these aren't halves. Sorry, Noor."),
    ('nr2', 'narrator', "[curious]So how should Noor and Babloo share one roti fairly? What does each of them get? A, one half? B, one third? Or C, one fourth?"),
    ('nr2r', 'narrator', "[curious]Noor and Babloo share one roti equally. What does each of them get?"),
    ('s2', 'shunya', "[sure]Two children, two equal parts. Each part is one half. One roti is two halves."),
    # 3 quarters: sum 2
    ('d1', 'dadi_n', "[kind]Here comes Gilli's cousin too. And look, I made one more roti. Now four of you will share it."),
    ('nr3', 'narrator', "[curious]Dadi cuts one roti into four equal parts, one for each child. What is each part called? A, one half? B, one fourth? Or C, one third?"),
    ('nr3r', 'narrator', "[curious]One roti, four equal parts. What is each part called?"),
    ('s3', 'shunya', "[joy]Four equal parts, so each part is one fourth. We also call it a quarter. Two quarters together make one half!"),
    ('gi2', 'gilli', "[happy]A quarter for me! The perfect size for a squirrel."),
    # 4 half of eight laddoos: sum 3
    ('n2', 'noor', "[curious]Dadi gave us eight laddoos for later. Babloo, we'll take half each. Fairly this time."),
    ('nr4', 'narrator', "[kind]Now you be the judge. There are eight laddoos, and Noor gets half of them. How many laddoos does Noor get? A, two? B, six? Or C, four?"),
    ('nr4r', 'narrator', "[kind]Eight laddoos. Noor gets half of them. How many does she get?"),
    ('b3', 'babloo', "[thinking]Make two equal groups. One for you, one for me... four and four! Half of eight is four."),
    # 5 the fair share feeling
    ('b4', 'babloo', "[kind]You know, Noor... the bigger piece didn't feel good. An equal share tastes better."),
    ('n3', 'noor', "[joy]Much better. Thank you, Babloo."),
    ('gi3', 'gilli', "[proud]Judge Gilli says: case closed!"),
    # 6 heart to heart
    ('nr5', 'narrator', "[kind]Little one, the next time you share a chocolate or a mango with someone you love, try to make two halves that match exactly. Sharing fairly makes everybody smile, and that's the sweetest part."),
    ('s4', 'shunya', "[sure]A half is one of two equal parts. [kind]This was The Ways of Numbers."),
])

# ================================================================ 1. cold open
EP.shot('lunch', reel_lines=['b1'], lines=['nr1', 'b1'], pre=0.9, post=0.3, music='playful', **SHOP,
        cam=move(WIDE, (480, 1300, 1.15)), sfx=[(0.3, 'birds')],
        actors=[gilli(look=(-0.5, 0.6), smile=0.8),
                babloo(arms=pick('b1', 'down', 'give'), expr=pick('b1', 'happy', 'proud'), look=(0.8, -0.3), turn=0.4),
                noor(expr='happy', look=(-0.7, -0.2), turn=-0.2)])
EP.shot('notfair', reel_lines=['n1'], lines=['n1', 'gi1'], pre=0.2, post=0.4, **SUMS, sub='top',
        rows=[[('roti_split', 1)]], row_y=(700,), row_s=2.6,
        number='', cam=fixed(540, 960, 1.0),
        actors=[noor(at=(330, 1880), arms='hips', expr=pick('gi1', 'angry', 'curious'), look=(0.6, -0.6), turn=0.3),
                gilli('sit', at=(800, 1500), scale=0.9, smile=1.0, paws='up', look=(-0.6, -0.6), jump=bounce(0.0, 0.15))])
EP.shot('tease', reel=False, lines=['c0'], pre=0.6, post=0.8, **SHOP,
        cam=move((800, 1100, 1.6), ON_SH), sfx=[(0.3, 'ting')],
        actors=[shunya(alpha=lambda tl, d: smooth((tl - 0.3) / 0.6), smile=0.7, brows=-0.6, arms='hips', look=(-0.6, 0.4))])
EP.shot('cliffhanger', lines=['c1', 'c2'], pre=0.3, post=1.1, music='tension', **SHOP,
        cam=move((540, 1250, 1.08), (500, 1380, 1.22)), sfx=[(at('c2', 0.1), 'footsteps'), (at('c2', 1.4), 'footsteps'), (at('c2', 0.2, end=True), 'gulp')],
        actors=[babloo(arms=pick('c2', 'give', 'cover_eyes', dt=2.5), expr=pick('c1', 'proud', 'worried', end=True),
                       look=(0.8, -0.4), turn=0.4, shake=pick('c2', 0, 0.3, dt=2.5)),
                noor(arms=pick('c1', 'hips', 'point_l', end=True), expr='angry', look=(-0.7, -0.4), turn=-0.2)])
series_intro(EP)   # the same series intro in every episode (num/intro.py)

# ================================================================ 2. halves: sum 1
EP.shot('fold', lines=['s1', 'b2'], pre=0.4, post=0.5, music='playful', **SUMS, sub='top',
        rows=lambda tl, d: [[('roti', 1, '2/1'), ' ', ('roti', 1, '2/0')]] if tl > F('s1', 0.6) else [[('roti', 1, '1/0')]],
        row_y=(700,), row_s=2.2, cam=fixed(540, 960, 1.0), sfx=[(lambda: F('s1', 0.6), 'whoosh')],
        actors=[shunya(at=SH_LOW, scale=1.0, smile=0.8, arms=lambda tl, d: 'present' if tl < F('s1', 0.6) else 'point_up', look=(0, -0.5))])
quiz(EP, 1, 'nr2', 'Noor and Babloo share 1 roti equally. What does each of them get?',
     ['one half', 'one third', 'one fourth'], 0, pic=[('roti', 1, '2/1')],
     actors=card_cast(), at=(0.05, 0.70, 0.80, 0.90), reel_line='nr2r')
EP.shot('why1', lines=['s2'], pre=0.3, post=0.5, **SUMS, music='playful', sub='top',
        rows=[[('roti', 1, '2/1'), ' ', ('roti', 1, '2/1')]], row_y=(680,), row_s=2.0,
        number=lambda tl, d: '½ + ½ = 1' if tl > F('s2', 0.6) else '½', number_k=lambda tl, d: smooth((tl - F('s2', 0.3)) / 0.4),
        number_y=1000, number_size=130, sfx=[(lambda: F('s2', 0.3), 'pop'), (lambda: F('s2', 0.6), 'ding')],
        cam=fixed(540, 960, 1.0),
        actors=[shunya(at=SH_LOW, scale=1.0, smile=0.9, arms='present', look=(0, -0.5))])

# ================================================================ 3. quarters: sum 2
EP.shot('four', lines=['d1'], pre=0.3, post=0.4, reel=False, **SHOP, cam=move((560, 1260, 1.05), (620, 1220, 1.1)),
        actors=[gilli(look=(-0.6, 0.6), smile=1.0, tail=1.0),
                babloo(expr='happy', look=(0.8, -0.3), turn=0.4),
                noor(at=(560, 1872), expr='happy', look=(0.5, -0.3), turn=0.2),
                dadi(at=(780, 1872), arms='give', expr='kind', look=(-0.8, -0.1))])
quiz(EP, 2, 'nr3', 'Dadi cuts 1 roti into 4 equal parts. What is each part called?',
     ['one half', 'one fourth', 'one third'], 1, pic=[('roti', 1, '4/1')],
     actors=card_cast(), at=(0.05, 0.72, 0.82, 0.91), reel_line='nr3r')
EP.shot('why2', lines=['s3', 'gi2'], pre=0.3, post=0.5, **SUMS, music='playful', sub='top',
        rows=lambda tl, d: [[('roti', 1, '4/1')]] if tl < F('s3', 0.7) else [[('roti', 1, '4/2')]], row_y=(680,), row_s=2.4,
        number=lambda tl, d: '¼  a quarter' if tl < F('s3', 0.7) else '¼ + ¼ = ½', number_k=lambda tl, d: smooth((tl - F('s3', 0.2)) / 0.4),
        number_y=1000, number_size=110, sfx=[(lambda: F('s3', 0.2), 'pop'), (lambda: F('s3', 0.7), 'ding')],
        cam=fixed(540, 960, 1.0),
        actors=[shunya(at=(400, 1400), scale=0.9, smile=1.0, arms='present', look=(0.3, -0.6)),
                gilli('sit', at=(760, 1460), scale=0.9, paws=pick('gi2', 'chest', 'up'), smile=1.0, look=(-0.5, -0.6))])

# ================================================================ 4. half of eight: sum 3
EP.shot('eight', lines=['n2'], pre=0.3, post=0.4, reel=False, **SHOP, cam=move(KIDS, (470, 1420, 1.3)),
        actors=[babloo(arms='down', expr='kind', look=(0.8, -0.4), turn=0.4),
                noor(arms='give', expr='curious', look=(-0.7, -0.2), turn=-0.2)])
quiz(EP, 3, 'nr4', 'There are 8 laddoos. Noor gets half of them. How many laddoos does Noor get?', ['2', '6', '4'], 2,
     pic=[('laddoo', 8)], actors=card_cast(), at=(0.05, 0.76, 0.85, 0.93), reel_line='nr4r')
EP.shot('why3', lines=['b3'], pre=0.3, post=0.6, **SUMS, music='playful', sub='top',
        rows=lambda tl, d: [[('laddoo', 8)]] if tl < F('b3', 0.3) else [[('laddoo', 4)], [('laddoo', 4)]],
        row_y=(640, 820), row_s=1.5,
        number=lambda tl, d: '' if tl < F('b3', 0.55) else 'half of 8 = 4', number_k=lambda tl, d: smooth((tl - F('b3', 0.55)) / 0.4),
        number_y=1040, number_size=110, sfx=[(lambda: F('b3', 0.3), 'whoosh'), (lambda: F('b3', 0.7), 'ding')],
        cam=fixed(540, 960, 1.0),
        actors=[shunya(at=(540, 1420), scale=0.9, smile=1.0, arms='present', look=(0, -0.6))])

# ================================================================ 5. the fair share feeling
EP.shot('fair', reel_lines=['b4', 'n3'], lines=['b4', 'n3', 'gi3'], pre=0.4, post=0.6, music='finale', **SHOP,
        cam=move((560, 1260, 1.05), (600, 1200, 1.12)), sfx=[(at('gi3', -0.3), 'ting')],
        actors=[gilli(look=(-0.6, 0.6), smile=1.0, tail=pick('gi3', 0.0, 1.0), jump=lambda tl, d: 0.2 * abs(math.sin(tl * 6)) if tl > T('gi3') else 0),
                babloo(arms='give', expr='kind', look=(0.8, -0.3), turn=0.4),
                noor(expr=pick('n3', 'curious', 'joy'), arms=pick('n3', 'down', 'clap'), look=(-0.7, -0.2), turn=-0.2)])
EP.shot('heart', lines=['nr5'], pre=0.4, post=0.8, music='wise', **SHOP,
        cam=move(WIDE, (540, 1120, 1.05)),
        actors=[gilli(look=(-0.5, 0.5), smile=0.9),
                babloo(arms='wave', wave=0.6, expr='kind', look=(0.2, 0.2), turn=0.1),
                noor(expr='kind', look=(-0.2, 0.2), turn=-0.1, arms='wave', wave=0.4)])

# ================================================================ 6. end card
EP.shot('end', lines=['s4'], pre=0.8, post=3.0, set='lane_n', tod='sunset', board_zeros=1.0, slate='', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[shunya(at=(540, 1420), scale=1.1, smile=0.9, arms='wave', wave=0.4, look=(0, 0.3)),
                gilli('sit', at=(1000, 1150), scale=0.8, look=(-0.8, 0.3), smile=0.9)])
