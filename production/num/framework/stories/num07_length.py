"""The Ways of Numbers, Season 1, Episode 7: How Long Is a Cricket Pitch? (length: steps, metres, centimetres).
Interactive: three sums for the children, each with a 10 s wait for their answer (num/quiz.py; Kunal, 2026-12-19)."""
import math
from num.engine import *
from num.staging import *
from num.quiz import quiz
from num.intro import series_intro

EP = Episode(
    id='num07', title='How Long Is a Cricket Pitch?', subtitle='The Ways of Numbers · Episode 7',
    nugget="Steps can be big or small. A metre is the same for everyone.",
    nugget_sub="1 metre = 100 centimetres. Two steps of 50 cm make 1 metre. Measure with a scale or a tape, not with steps.",
    source='', tod='morning', rain=False, seed=27, tts='eleven',
    quotes=[("Class 4 Maths · Maths Mela", "Chapter 6: Measuring Length")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True
T, F, pick, after, at = timers(EP)
SUMS = dict(set='sums')
L_ = dict(set='lane_n', board_zeros=1.0)
BAB_L, NOOR_L = (500, 1880), (260, 1875)
M1, CM50 = ('ruler', 1, '1 m'), ('ruler', 1, '50 cm')

EP.lines([
    # 1 cold open
    ('nr1', 'narrator', "[kind]It was the big Sunday match in the lane outside Ek Number Kirana Store. But first, somebody had to mark the pitch."),
    ('b1', 'babloo', "[proud]Twenty steps. One, two, three... twenty! There. That's our pitch."),
    ('n1', 'noor', "[angry]Babloo, those are baby steps! Watch. My twenty steps go all the way to the neem tree."),
    ('b2', 'babloo', "[angry]No! Mine is right!"),
    ('gi1', 'gilli', "[excited]My twenty steps are right here. Can we play on my pitch?"),
    # cliffhanger: ends on the open question, then the series intro
    ('c1', 'narrator', "[tense]Just then, the other team came running round the corner, bats on their shoulders."),
    ('c2', 'babloo', "[scared]They're here, and we don't even have a pitch! [worried]If we can't agree how long it is... is there no match today?"),
    # 2 the metre: sum 1
    ('c0', 'shunya', "[smug]Three people, three pitches. Hmm. Your steps are not the same size, are they?"),
    ('s1', 'shunya', "[kind]That's why we have the metre. A metre is the same for everyone. And one metre is one hundred centimetres. Dadi sells rope by the metre, with her wooden scale."),
    ('nr2', 'narrator', "[curious]Let's think like Shunya. One metre is one hundred centimetres. How many centimetres are there in two metres? A, twenty? B, one hundred and two? Or C, two hundred?"),
    ('nr2r', 'narrator', "[curious]One metre is one hundred centimetres. How many centimetres in two metres?"),
    ('n2', 'noor', "[happy]One hundred and one hundred more. Two hundred centimetres!"),
    # 3 Babloo's step: sum 2
    ('d1', 'dadi_n', "[curious]Babloo, stand straight and take one step. Let me measure it with my scale."),
    ('d2', 'dadi_n', "[sure]Fifty centimetres. Exactly half a metre."),
    ('nr3', 'narrator', "[curious]Babloo's step is fifty centimetres. How many of his steps make one metre? A, two? B, five? Or C, fifty?"),
    ('nr3r', 'narrator', "[curious]Babloo's step is fifty centimetres. How many of his steps make one metre?"),
    ('s2', 'shunya', "[joy]Two! Fifty and fifty make one hundred centimetres. Two of Babloo's steps make one metre."),
    ('b3', 'babloo', "[surprised]So my twenty steps were only ten metres. That's half a pitch!"),
    # 4 the rope: sum 3
    ('n3', 'noor', "[excited]A real pitch is about twenty metres. Let's measure with Dadi's rope!"),
    ('nr4', 'narrator', "[kind]Your turn now. The pitch must be twenty metres. Babloo and Noor have measured fifteen metres. How many more metres do they need? A, five? B, thirty-five? Or C, ten?"),
    ('nr4r', 'narrator', "[kind]The pitch is twenty metres. They have measured fifteen. How many more?"),
    ('b4', 'babloo', "[thinking]Fifteen... and five more makes twenty. Five more metres!"),
    # 5 the match
    ('nr5', 'narrator', "[happy]Five more metres of rope, and the stumps went in. Twenty metres, for both teams."),
    ('b5', 'babloo', "[kind]Sorry I shouted, Noor. I was scared we'd lose the match before it even started. Your steps and my steps were both wrong."),
    ('n4', 'noor', "[kind]And the metre was right. Now let's win this!"),
    ('gi2', 'gilli', "[proud]I'll be the umpire. I'm very fair. Mostly."),
    # 6 heart to heart
    ('nr6', 'narrator', "[kind]Little one, spread out your hand. From your thumb to your little finger is your hand span. Is it the same as Papa's or Amma's? That's why the whole world uses metres and centimetres."),
    ('s3', 'shunya', "[sure]A metre is the same for everyone. [kind]This was The Ways of Numbers."),
])

# ================================================================ 1. cold open
EP.shot('steps', reel_lines=['nr1', 'b1'], lines=['nr1', 'b1'], pre=0.9, post=0.3, music='playful', **L_,
        cam=move((540, 1200, 1.0), (560, 1300, 1.12)), sfx=[(0.3, 'birds'), (at('b1', 0.3), 'footsteps')],
        actors=[babloo(at=BAB_L, arms='bat', hold='ball', expr='proud', look=(-0.6, -0.3), turn=-0.3),
                noor(at=NOOR_L, arms='hips', expr='curious', look=(0.8, -0.2), turn=0.3)])
EP.shot('mine', reel_lines=['n1'], lines=['n1', 'b2', 'gi1'], pre=0.2, post=0.4, **L_,
        cam=move((540, 1250, 1.05), (480, 1330, 1.15)), sfx=[(at('gi1', -0.2), 'boing')],
        actors=[babloo(at=BAB_L, arms=pick('b2', 'bat', 'hips'), hold=pick('b2', 'ball', None), expr=pick('b2', 'curious', 'angry'),
                       look=(-0.6, -0.3), turn=-0.3),
                noor(at=NOOR_L, arms=pick('n1', 'point_r', 'hips'), expr=pick('b2', 'angry', 'smug'), look=(0.8, -0.2), turn=0.3),
                gilli('sit', at=(800, 1700), scale=0.85, look=(-0.7, -0.3), smile=pick('gi1', 0.4, 1.0), tail=pick('gi1', 0, 1))])
EP.shot('cliffhanger', lines=['c1', 'c2'], pre=0.3, post=1.1, music='tension', **L_,
        cam=move((540, 1250, 1.0), (460, 1380, 1.18)), sfx=[(0.3, 'footsteps'), (at('c2', 0.2, end=True), 'gulp')],
        actors=[babloo(at=BAB_L, arms=pick('c2', 'down', 'up'), expr=pick('c2', 'shock', 'worried'), look=(0.8, -0.3), turn=0.3,
                       shake=pick('c2', 0, 0.3)),
                noor(at=NOOR_L, arms='down', expr='worried', look=(0.8, -0.2), turn=0.3)])
series_intro(EP)   # the same series intro in every episode (num/intro.py)

# ================================================================ 2. the metre: sum 1
EP.shot('metre', reel_lines=['s1'], lines=['c0', 's1'], pre=0.4, post=0.5, music='playful', **SUMS, sub='top',
        rows=[[('foot', 1), ('foot', 1), ('foot', 1)], [M1, '=', '100 cm']], row_y=(620, 820), row_s=1.4,
        row_k=lambda tl, d: (1.0, smooth((tl - F('s1', 0.2)) / 0.5)), cam=fixed(540, 960, 1.0),
        sfx=[(lambda: F('s1', 0.2), 'pop')],
        actors=[shunya(at=SH_LOW, scale=1.0, smile=0.8, arms='present', look=(0, -0.5))])
quiz(EP, 1, 'nr2', '1 metre = 100 centimetres. How many centimetres in 2 metres?', ['20', '102', '200'], 2,
     pic=[M1, '+', M1, '=', '?'], actors=card_cast(), at=(0.05, 0.72, 0.82, 0.93), reel_line='nr2r')
EP.shot('why1', lines=['n2'], pre=0.3, post=0.5, **SUMS, music='playful', sub='top',
        rows=[[M1, '+', M1]], row_y=(700,), row_s=1.3,
        number=lambda tl, d: '100 cm + 100 cm' if tl < F('n2', 0.55) else '200 cm',
        number_k=lambda tl, d: smooth((tl - F('n2', 0.05)) / 0.4), number_y=1000, number_size=90,
        sfx=[(lambda: F('n2', 0.05), 'pop'), (lambda: F('n2', 0.55), 'ding')], cam=fixed(540, 960, 1.0),
        actors=[shunya(at=SH_LOW, scale=0.9, smile=1.0, arms='present', look=(0, -0.6))])

# ================================================================ 3. Babloo's step: sum 2
EP.shot('measure', lines=['d1', 'd2'], pre=0.3, post=0.4, reel=False, **L_,
        cam=move((540, 1250, 1.05), (420, 1340, 1.15)), sfx=[(at('d2', -0.3), 'ting')],
        actors=[babloo(at=(660, 1880), arms='down', expr=pick('d2', 'curious', 'surprised'), look=(-0.6, -0.3), turn=-0.3),
                dadi(at=(260, 1872), arms=pick('d2', 'down', 'book'), hold=pick('d2', None, 'ruler'), expr='kind',
                     look=(0.8, -0.1), turn=0.4)])
quiz(EP, 2, 'nr3', "Babloo's step is 50 cm. How many of his steps make 1 metre?", ['2', '5', '50'], 0,
     pic=[('foot', 1), '=', CM50, '?', '=', M1], actors=card_cast(), at=(0.05, 0.72, 0.82, 0.92), reel_line='nr3r')
EP.shot('why2', lines=['s2', 'b3'], pre=0.3, post=0.5, **SUMS, music='playful', sub='top',
        rows=[[CM50, '+', CM50], [M1]], row_y=(640, 840), row_s=1.3,
        row_k=lambda tl, d: (smooth((tl - F('s2', 0.05)) / 0.4), smooth((tl - F('s2', 0.6)) / 0.4)),
        number=lambda tl, d: '50 + 50 = 100 cm' if tl < T('b3') else '20 steps = 10 m',
        number_k=lambda tl, d: smooth((tl - F('s2', 0.3)) / 0.4), number_y=1060, number_size=80,
        sfx=[(lambda: F('s2', 0.05), 'pop'), (lambda: F('s2', 0.6), 'ding'), (lambda: T('b3'), 'boing')],
        cam=fixed(540, 960, 1.0),
        actors=[shunya(at=(540, 1420), scale=0.9, smile=pick('b3', 1.0, 0.5), arms='present', look=(0, -0.6))])

# ================================================================ 4. the rope: sum 3
EP.shot('rope', lines=['n3'], pre=0.3, post=0.4, reel=False, **L_, cam=move((540, 1250, 1.05), (420, 1340, 1.15)),
        actors=[noor(at=NOOR_L, arms='cheer', expr='joy', look=(0.8, -0.2), turn=0.3, jump=bounce(0.2, 0.2)),
                babloo(at=BAB_L, arms='down', expr='happy', look=(-0.6, -0.3), turn=-0.3)])
quiz(EP, 3, 'nr4', 'The pitch must be 20 m. They have measured 15 m. How many more metres?', ['5', '35', '10'], 0,
     pic=['15 m', '+', '?', '=', '20 m'], actors=card_cast(), at=(0.05, 0.75, 0.84, 0.93), reel_line='nr4r')
EP.shot('why3', lines=['b4'], pre=0.3, post=0.6, **SUMS, music='playful', sub='top',
        rows=[['15 m', '+', '5 m', '=', '20 m']], row_y=(700,), row_s=1.2,
        row_k=lambda tl, d: (smooth((tl - F('b4', 0.1)) / 0.4),),
        number=lambda tl, d: '5 more metres', number_k=lambda tl, d: smooth((tl - F('b4', 0.6)) / 0.4),
        number_y=1000, number_size=90, sfx=[(lambda: F('b4', 0.1), 'pop'), (lambda: F('b4', 0.6), 'ding')],
        cam=fixed(540, 960, 1.0),
        actors=[shunya(at=SH_LOW, scale=0.9, smile=1.0, arms='present', look=(0, -0.6))])

# ================================================================ 5. the match
EP.shot('match', reel=False, lines=['nr5', 'b5', 'n4', 'gi2'], pre=0.4, post=0.6, music='finale', **L_,
        cam=move((540, 1220, 1.0), (500, 1300, 1.1)), sfx=[(0.3, 'footsteps'), (at('gi2', -0.2), 'boing')],
        actors=[babloo(at=BAB_L, arms=pick('n4', 'give', 'bat'), hold=pick('n4', None, 'ball'), expr=pick('n4', 'kind', 'joy'),
                       look=(-0.6, -0.3), turn=-0.3),
                noor(at=NOOR_L, arms=pick('n4', 'down', 'cheer'), expr=pick('n4', 'kind', 'joy'), look=(0.8, -0.2), turn=0.3),
                gilli('sit', at=(800, 1700), scale=0.85, look=(-0.7, -0.3), smile=1.0, tail=pick('gi2', 0, 1))])
EP.shot('heart', lines=['nr6'], pre=0.4, post=0.8, music='wise', **L_,
        cam=move((540, 1220, 1.0), (540, 1160, 1.04)),
        actors=[babloo(at=BAB_L, arms='wave', wave=0.6, expr='kind', look=(-0.2, 0.2), turn=-0.1),
                noor(at=NOOR_L, expr='kind', look=(0.2, 0.2), turn=0.1, arms='wave', wave=0.4)])

# ================================================================ 6. end card
EP.shot('end', lines=['s3'], pre=0.8, post=3.0, set='lane_n', tod='sunset', board_zeros=1.0, slate='', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[shunya(at=(540, 1420), scale=1.1, smile=0.9, arms='wave', wave=0.4, look=(0, 0.3)),
                gilli('sit', at=(1000, 1150), scale=0.8, look=(-0.8, 0.3), smile=0.9)])
