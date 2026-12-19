"""The Ways of Numbers, Season 1, Episode 3: The Laddoo Order (equal groups, counting in jumps, multiplication).
Interactive: three sums for the children, each with a 10 s wait for their answer (num/quiz.py; Kunal, 2026-12-19)."""
import math
from num.engine import *
from num.staging import *
from num.quiz import quiz
from num.intro import series_intro

EP = Episode(
    id='num03', title='The Laddoo Order', subtitle='The Ways of Numbers · Episode 3',
    nugget="When every group has the same number, count in jumps.",
    nugget_sub="4 boxes of 5 is 5, 10, 15, 20. Four fives make twenty: 4 × 5 = 20. That is multiplication.",
    source='', tod='morning', rain=False, seed=23, tts='eleven',
    quotes=[("Class 3 Maths · Maths Mela", "Chapter 7: Raksha Bandhan"),
            ("Class 4 Maths · Maths Mela", "Chapter 9: Equal Groups")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True
T, F, pick, after, at = timers(EP)
SUMS = dict(set='sums')
L5 = ('laddoo', 5)

EP.lines([
    # 1 cold open
    ('nr1', 'narrator', "[kind]It was the morning of Raksha Bandhan, and Ek Number Kirana Store smelled of fresh laddoos."),
    ('d1', 'dadi_n', "[excited]A big order today! Four boxes for the Sharma family, with five laddoos in each box."),
    ('b1', 'babloo', "[proud]I'll count them all! One... two... three..."),
    ('gi1', 'gilli', "[excited]And I'll taste them all! One... two..."),
    ('n1', 'noor', "[shock]Gilli! Those are for the boxes!"),
    ('c0', 'shunya', "[sarcastic]One by one by one? At this speed, Raksha Bandhan will be over by next year."),
    # cliffhanger: ends on the open question, then the series intro
    ('c1', 'narrator', "[tense]Then Dadi's phone buzzed. It was the Sharma family. They would be here in ten minutes!"),
    ('c2', 'dadi_n', "[worried]Ten minutes? Babloo! How many laddoos are in the boxes?"),
    ('c3', 'babloo', "[scared]Um... seven?"),
    # 2 counting in jumps: sum 1
    ('s1', 'shunya', "[kind]When every group has the same number, you don't count one by one. You jump!"),
    ('nr2', 'narrator', "[curious]Let's jump together. There are four boxes, and five laddoos in each box. How many laddoos in all? A, nine? B, twenty? Or C, twenty-five?"),
    ('nr2r', 'narrator', "[curious]Four boxes, five laddoos in each. How many laddoos in all?"),
    ('n2', 'noor', "[excited]Jump in fives! Five, ten, fifteen, twenty! Four fives make twenty."),
    ('s2', 'shunya', "[proud]Four times five is twenty. That's multiplication: adding equal groups, fast."),
    ('b2', 'babloo', "[surprised]Like running between the wickets! Two runs at a time is faster than one."),
    # 3 Gilli's peanut packets: sum 2
    ('gi2', 'gilli', "[proud]Look! I packed my peanuts for my cousins. Ten in every packet!"),
    ('nr3', 'narrator', "[curious]Gilli made three packets, with ten peanuts in each. How many peanuts did she pack? A, thirteen? B, thirty? Or C, three hundred?"),
    ('nr3r', 'narrator', "[curious]Three packets, ten peanuts in each. How many peanuts?"),
    ('s3', 'shunya', "[joy]Jump in tens! Ten, twenty, thirty. Three tens make thirty. And who sits at the end of thirty? Me!"),
    ('gi3', 'gilli', "[worried]Thirty peanuts... and I only ate one. Okay, two."),
    # 4 the rakhi plate: sum 3
    ('n3', 'noor', "[happy]Now the rakhi plate. Babloo, put the toffees in neat rows."),
    ('b3', 'babloo', "[proud]Three rows, six toffees in each row. Done!"),
    ('nr4', 'narrator', "[kind]Your turn now. Three rows, with six toffees in each row. How many toffees are on the plate? A, eighteen? B, nine? Or C, sixteen?"),
    ('nr4r', 'narrator', "[kind]Three rows, six toffees in each. How many toffees?"),
    ('b4', 'babloo', "[excited]Jump in sixes! Six, twelve, eighteen! Three sixes make eighteen!"),
    # 5 the order goes out
    ('d2', 'dadi_n', "[joy]Four boxes, packed and counted. Shabash, my little mathematicians!"),
    ('b5', 'babloo', "[kind]Counting in jumps made me feel so fast, Dadi. Like a real cricketer."),
    ('gi4', 'gilli', "[question]Is there an equal group for me too?"),
    ('d3', 'dadi_n', "[kind]One laddoo each. Equal for everybody."),
    # 6 heart to heart
    ('nr5', 'narrator', "[kind]Little one, look around you. Socks come in twos, hands have five fingers, a packet can hold ten. When things come in equal groups, count in jumps. Numbers love to jump with you."),
    ('s4', 'shunya', "[sure]When every group is the same, count in jumps. [kind]This was The Ways of Numbers."),
])

# ================================================================ 1. cold open
EP.shot('order', lines=['nr1', 'd1'], pre=0.9, post=0.3, music='playful', **SHOP,
        cam=move(WIDE, (560, 1240, 1.12)), sfx=[(0.3, 'birds')],
        actors=[gilli(look=(-0.5, 0.6), smile=0.8),
                babloo(arms='down', expr='curious', look=(0.8, -0.3), turn=0.4),
                dadi(arms=pick('d1', 'down', 'up'), expr=pick('d1', 'kind', 'joy'), look=(-0.8, -0.1))])
EP.shot('onebyone', lines=['b1', 'gi1', 'n1'], pre=0.2, post=0.4, **SHOP,
        cam=move((560, 1260, 1.1), (600, 1200, 1.15)), sfx=[(at('n1', -0.2), 'boing')],
        actors=[gilli(look=(-0.6, 0.6), smile=1.0, cheeks=pick('gi1', 0, 1), nut=0, tail=1.0),
                babloo(arms='point_r', expr='thinking', look=(0.8, -0.2), turn=0.4),
                noor(arms=pick('n1', 'down', 'up'), expr=pick('n1', 'happy', 'shock'), look=(0.7, -0.6), turn=0.4,
                     jump=after('n1', 0.25, 0, 0, 0.5))])
EP.shot('tease', reel=False, lines=['c0'], pre=0.6, post=0.8, **SHOP,
        cam=move((800, 1100, 1.6), ON_SH), sfx=[(0.3, 'ting')],
        actors=[shunya(alpha=lambda tl, d: smooth((tl - 0.3) / 0.6), smile=0.7, brows=-0.6, arms='hips', look=(-0.6, 0.4))])
EP.shot('cliffhanger', lines=['c1', 'c2', 'c3'], pre=0.4, post=1.1, music='tension', **SHOP,
        cam=move((540, 1250, 1.08), (500, 1380, 1.22)),
        sfx=[(0.3, 'blip'), (0.7, 'blip'), (1.1, 'blip'), (at('c3', 0.2, end=True), 'gulp')],
        actors=[gilli(look=(-0.6, 0.6), cheeks=1, scared=pick('c2', 0, 1)),
                babloo(arms=pick('c3', 'point_r', 'shrug'), expr=pick('c2', 'thinking', 'worried'), look=(0.8, -0.3), turn=0.4,
                       shake=pick('c3', 0, 0.3)),
                dadi(arms=pick('c2', 'down', 'hips'), expr=pick('c2', 'curious', 'shock'), look=(-0.8, -0.1))])
series_intro(EP)   # the same series intro in every episode (num/intro.py)

# ================================================================ 2. jumps: sum 1
EP.shot('jump', lines=['s1'], pre=0.4, post=0.5, music='playful', **SUMS, sub='top',
        rows=[[L5, L5], [L5, L5]], row_y=(640, 860), row_s=1.25,
        row_k=lambda tl, d: (smooth((tl - 0.3) / 0.5), smooth((tl - 0.6) / 0.5)), number='',
        cam=fixed(540, 960, 1.0), sfx=[(0.3, 'pop'), (0.6, 'pop')],
        actors=[shunya(at=SH_LOW, scale=1.1, smile=0.8, arms=lambda tl, d: 'present' if tl < F('s1', 0.7) else 'up', look=(0, -0.5))])
quiz(EP, 1, 'nr2', '4 boxes with 5 laddoos in each box. How many laddoos in all?', ['9', '20', '25'], 1,
     pic=[L5, L5, L5, L5], actors=card_cast(), at=(0.05, 0.74, 0.83, 0.92), reel_line='nr2r')
EP.shot('why1', lines=['n2', 's2'], pre=0.3, post=0.5, **SUMS, music='playful', sub='top',
        rows=[[L5], [L5], [L5], [L5]], row_y=(560, 700, 840, 980), row_s=1.1,
        row_k=lambda tl, d: tuple(smooth((tl - F('n2', 0.25 + 0.12 * i)) / 0.3) for i in range(4)),
        number=lambda tl, d: str(5 * sum(tl > F('n2', 0.25 + 0.12 * i) for i in range(4))) if tl < T('s2') else '4 × 5 = 20',
        number_k=lambda tl, d: smooth((tl - F('n2', 0.25)) / 0.3), number_y=1180, number_size=110,
        sfx=[(lambda i=i: F('n2', 0.25 + 0.12 * i), 'pop') for i in range(4)] + [(at('s2', 0.2), 'ding')],
        cam=fixed(540, 960, 1.0),
        actors=[shunya(at=(540, 1420), scale=0.9, smile=0.9, arms=pick('s2', 'point_up', 'present'), look=(0, -0.6))])
EP.shot('wickets', lines=['b2'], pre=0.2, post=0.4, reel=False, **SHOP, cam=move(KIDS, (480, 1400, 1.3)),
        actors=[babloo(arms='bat', hold='ball', expr='joy', look=(0.6, -0.4), turn=0.3, jump=bounce(0.2, 0.2)),
                noor(expr='happy', look=(-0.7, -0.2), turn=-0.2, arms='clap')])

# ================================================================ 3. Gilli's packets: sum 2
EP.shot('packets', lines=['gi2'], pre=0.3, post=0.4, reel=False, **SHOP, cam=move(ON_TIN, (985, 480, 2.5)),
        actors=[gilli(look=(-0.4, 0.4), smile=1.0, tail=1.0, jump=bounce(0.2, 0.2))])
quiz(EP, 2, 'nr3', 'Gilli makes 3 packets with 10 peanuts in each. How many peanuts?', ['13', '30', '300'], 1,
     pic=[('packet', 3, '10')], actors=card_cast(), at=(0.05, 0.74, 0.84, 0.92), reel_line='nr3r')
EP.shot('why2', lines=['s3', 'gi3'], pre=0.3, post=0.5, **SUMS, music='playful', sub='top',
        rows=[[('packet', 3, '10')]], row_y=(700,), row_s=1.6,
        number=lambda tl, d: ('10' if tl < F('s3', 0.18) else '20' if tl < F('s3', 0.25) else '30') if tl < F('s3', 0.45) else '3 × 10 = 30',
        number_k=lambda tl, d: smooth((tl - F('s3', 0.1)) / 0.3), number_y=1000, number_size=120,
        sfx=[(lambda: F('s3', 0.11), 'pop'), (lambda: F('s3', 0.18), 'pop'), (lambda: F('s3', 0.25), 'pop'), (lambda: F('s3', 0.8), 'ting')],
        cam=fixed(540, 960, 1.0),
        actors=[shunya(at=(400, 1400), scale=0.9, smile=1.0, arms=lambda tl, d: 'up' if tl > F('s3', 0.8) else 'present', look=(0.3, -0.6)),
                gilli('sit', at=(760, 1460), scale=0.9, paws=pick('gi3', 'chest', 'up'), smile=pick('gi3', 0.8, -0.2),
                      brows=pick('gi3', 0, 1), look=(-0.5, -0.6))])

# ================================================================ 4. the rakhi plate: sum 3
EP.shot('plate', lines=['n3', 'b3'], pre=0.3, post=0.4, reel=False, **SHOP, cam=move(KIDS, (470, 1420, 1.3)),
        actors=[babloo(arms=pick('b3', 'down', 'hips'), expr=pick('b3', 'curious', 'proud'), look=(0.8, -0.4), turn=0.4),
                noor(arms=pick('n3', 'point_l', 'clap'), expr='happy', look=(-0.7, -0.2), turn=-0.2)])
quiz(EP, 3, 'nr4', '3 rows on the rakhi plate, with 6 toffees in each row. How many toffees?', ['18', '9', '16'], 0,
     pic=[('toffee', 6)], actors=card_cast(), at=(0.05, 0.74, 0.83, 0.92), reel_line='nr4r')
EP.shot('why3', lines=['b4'], pre=0.3, post=0.6, **SUMS, music='playful', sub='top',
        rows=[[('toffee', 6)], [('toffee', 6)], [('toffee', 6)]], row_y=(600, 740, 880), row_s=1.3,
        row_k=lambda tl, d: tuple(smooth((tl - F('b4', 0.3 + 0.13 * i)) / 0.3) for i in range(3)),
        number=lambda tl, d: str(6 * sum(tl > F('b4', 0.3 + 0.13 * i) for i in range(3))) if tl < F('b4', 0.72) else '3 × 6 = 18',
        number_k=lambda tl, d: smooth((tl - F('b4', 0.3)) / 0.3), number_y=1080, number_size=110,
        sfx=[(lambda i=i: F('b4', 0.3 + 0.13 * i), 'pop') for i in range(3)] + [(lambda: F('b4', 0.72), 'ding')],
        cam=fixed(540, 960, 1.0),
        actors=[shunya(at=(540, 1420), scale=0.9, smile=1.0, arms='present', look=(0, -0.6))])

# ================================================================ 5. the order goes out
EP.shot('done', lines=['d2', 'b5', 'gi4', 'd3'], pre=0.4, post=0.6, music='finale', reel=False, **SHOP,
        cam=move((560, 1260, 1.05), (620, 1180, 1.12)), sfx=[(at('d2', -0.3), 'ting')],
        actors=[gilli(look=(-0.6, 0.6), smile=pick('d3', 0.6, 1.0), tail=pick('d3', 0.0, 1.0)),
                babloo(arms=pick('b5', 'cheer', 'hips'), expr=pick('b5', 'joy', 'kind'), look=(0.8, -0.3), turn=0.4),
                noor(at=(560, 1872), expr='joy', look=(0.5, -0.3), turn=0.2, arms='clap'),
                dadi(at=(780, 1872), arms=pick('d3', 'clap', 'give'), expr='joy', look=(-0.8, -0.1))])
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
