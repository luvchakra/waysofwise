"""The Ways of Numbers, Season 1, Episode 10: Gilli's Peanut Problem (data handling: tally marks, reading a table).
Season 1 finale (the engine adds the End of Season 1 card). Interactive: three sums for the children, each with a
10 s wait for their answer (num/quiz.py; Kunal, 2026-12-19)."""
import math
from num.engine import *
from num.staging import *
from num.quiz import quiz
from num.intro import series_intro

EP = Episode(
    id='num10', title="Gilli's Peanut Problem", subtitle='The Ways of Numbers · Episode 10',
    nugget="Count it, mark it, then decide. The tally tells the truth.",
    nugget_sub="Make one mark for each sale. Every fifth mark crosses the four before it, so you can count in fives. The biggest count tells you what sells most.",
    source='', tod='morning', rain=False, seed=30, tts='eleven',
    quotes=[("Class 4 Maths · Maths Mela", "Chapter 14: Data Handling")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True
EP.season_thanks = 'Thank you for counting with Shunya, Noor, Babloo, Gilli and Dadi.'
T, F, pick, after, at = timers(EP)
SUMS = dict(set='sums')
TL = lambda n: ('tally', 1, str(n))
PN, TF, SM = ('peanut', 1), ('toffee', 1), ('samosa', 1)

EP.lines([
    # 1 cold open
    ('nr1', 'narrator', "[kind]Every month, a big van brought new stock to Ek Number Kirana Store. This month, Dadi could order only one big sack of snacks."),
    ('gi1', 'gilli', "[excited]Peanuts! Everybody loves peanuts. Peanuts are the best!"),
    ('b1', 'babloo', "[smug]No way. Toffees sell the most. Everyone knows that."),
    ('n1', 'noor', "[sure]What about samosas? The school children buy samosas every day."),
    # cliffhanger: ends on the open question, then the series intro
    ('c1', 'narrator', "[tense]Then the phone rang. It was the van driver."),
    ('c2', 'dadi_n', "[worried]He wants my order by this evening. If I choose the wrong snack, it will sit on my shelf all month. [scared]But which one sells the most?"),
    # 2 tally marks: sum 1
    ('c0', 'shunya', "[smug]Three opinions, one sack. Why guess when you can count?"),
    ('s1', 'shunya', "[kind]Today, every time a snack is sold, make one mark under its name. Four marks standing up, and the fifth goes across them, like a little gate. Then you can count in fives."),
    ('nr2', 'narrator', "[curious]By lunchtime, this was the tally under peanuts. One gate of five, and two more marks. How many peanut packets were sold? A, six? B, seven? Or C, nine?"),
    ('nr2r', 'narrator', "[curious]One gate of five and two more marks. How many peanut packets?"),
    ('n2', 'noor', "[happy]The gate is five. Then six, seven. Seven packets of peanuts!"),
    ('gi2', 'gilli', "[proud]Seven! Peanuts are winning. I told you."),
    # 3 the table: sum 2
    ('nr3', 'narrator', "[kind]By evening, Noor wrote all the counts in a neat table. Peanuts, eight. Toffees, twelve. Samosas, five."),
    ('nr4', 'narrator', "[curious]Look at the table. Which snack sold the most? A, peanuts? B, toffees? Or C, samosas?"),
    ('nr4r', 'narrator', "[curious]Peanuts eight, toffees twelve, samosas five. Which sold the most?"),
    ('b2', 'babloo', "[joy]Toffees! Twelve is the biggest number. I was right!"),
    ('gi3', 'gilli', "[sad]Oh. Not peanuts?"),
    # 4 how many more: sum 3
    ('s2', 'shunya', "[kind]Let's see how close it was, Gilli."),
    ('nr5', 'narrator', "[kind]Your turn now. Twelve toffees and eight peanut packets were sold. How many more toffees than peanuts? A, four? B, twenty? Or C, three?"),
    ('nr5r', 'narrator', "[kind]Twelve toffees, eight peanut packets. How many more toffees than peanuts?"),
    ('n3', 'noor', "[thinking]Count up from eight. Nine, ten, eleven, twelve. Four more!"),
    # 5 the order
    ('d1', 'dadi_n', "[joy]Then the big sack is toffees. And one small bag of peanuts, for someone special."),
    ('gi4', 'gilli', "[small]I really thought everyone loved what I love. But the tally doesn't lie."),
    ('b3', 'babloo', "[kind]It's okay, Gilli. I was sure too, and I was just lucky. Next time, we count first."),
    ('n4', 'noor', "[happy]And we can do the tally again next month. Maybe peanuts will win!"),
    # 6 heart to heart: the season ends
    ('nr6', 'narrator', "[kind]Little one, you've counted, shared, weighed, measured and found patterns with us all season. Next time you have to decide something, try counting first. Numbers are good friends. They always tell you the truth."),
    ('s3', 'shunya', "[sure]Count it, mark it, then decide. [kind]This was The Ways of Numbers."),
])

# ================================================================ 1. cold open
EP.shot('van', reel_lines=['nr1'], lines=['nr1', 'gi1'], pre=0.5, post=0.3, music='playful', **SHOP,
        cam=move(WIDE, (560, 1240, 1.12)), sfx=[(0.3, 'birds'), (at('gi1', -0.2), 'boing')],
        actors=[gilli(look=(-0.5, 0.6), smile=pick('gi1', 0.6, 1.0), tail=pick('gi1', 0, 1)),
                babloo(arms='down', expr='curious', look=(0.8, -0.3), turn=0.4),
                dadi(arms='hips', expr='thinking', look=(-0.8, -0.1))])
EP.shot('argue', reel_lines=['b1', 'n1'], lines=['b1', 'n1'], pre=0.2, post=0.4, **SHOP,
        cam=move(KIDS, (480, 1400, 1.3)),
        actors=[babloo(arms=pick('n1', 'hips', 'shrug'), hold=None, expr=pick('n1', 'smug', 'curious'), look=(0.8, -0.4), turn=0.4),
                noor(arms=pick('n1', 'down', 'hips'), expr=pick('n1', 'curious', 'smug'), look=(-0.7, -0.2), turn=-0.2)])
EP.shot('cliffhanger', lines=['c1', 'c2'], pre=0.3, post=1.1, music='tension', **SHOP,
        cam=move((540, 1250, 1.08), (620, 1300, 1.22)), sfx=[(0.4, 'bell'), (at('c2', 0.2, end=True), 'gulp')],
        actors=[gilli(look=(-0.2, 0.8), smile=-0.2, brows=1),
                babloo(arms='down', expr='worried', look=(0.8, -0.3), turn=0.4),
                dadi(arms=pick('c2', 'chin', 'shrug'), expr=pick('c2', 'thinking', 'worried'), look=(-0.8, -0.1),
                     shake=pick('c2', 0, 0.2))])
series_intro(EP)   # the same series intro in every episode (num/intro.py)

# ================================================================ 2. tally marks: sum 1
EP.shot('gate', reel_lines=['s1'], lines=['c0', 's1'], pre=0.4, post=0.5, music='playful', **SUMS, sub='top',
        rows=[[TL(1), TL(2), TL(3), TL(4), TL(5)]], row_y=(720,), row_s=1.3, cam=fixed(540, 960, 1.0),
        row_k=lambda tl, d: (smooth((tl - F('s1', 0.3)) / 0.5),), sfx=[(lambda: F('s1', 0.3), 'chalk')],
        number=lambda tl, d: '= 5', number_k=lambda tl, d: smooth((tl - F('s1', 0.75)) / 0.4), number_y=1000,
        number_size=110, actors=[shunya(at=SH_LOW, scale=1.0, smile=0.8, arms='present', look=(0, -0.5))])
quiz(EP, 1, 'nr2', 'The peanut tally: one gate of five and 2 more marks. How many?', ['6', '7', '9'], 1,
     pic=[PN, ':', TL(5), TL(2)], actors=card_cast(), at=(0.05, 0.75, 0.84, 0.93), reel_line='nr2r')
EP.shot('why1', lines=['n2', 'gi2'], pre=0.3, post=0.5, **SUMS, music='playful', sub='top',
        rows=[[TL(5), TL(2)]], row_y=(700,), row_s=1.6,
        number=lambda tl, d: ['5', '6', '7', '7 packets'][min(3, sum(tl > F('n2', f) for f in (0.3, 0.45, 0.7)))],
        number_k=lambda tl, d: smooth((tl - F('n2', 0.1)) / 0.3), number_y=1000, number_size=100,
        sfx=[(lambda f=f: F('n2', f), 'pop') for f in (0.1, 0.3, 0.45)] + [(lambda: F('n2', 0.7), 'ding')],
        cam=fixed(540, 960, 1.0),
        actors=[shunya(at=(400, 1400), scale=0.9, smile=0.9, arms='present', look=(0.3, -0.6)),
                gilli('sit', at=(760, 1460), scale=0.9, paws=pick('gi2', 'chest', 'up'), smile=1.0, look=(-0.5, -0.6))])

# ================================================================ 3. the table: sum 2
TABLE = [[PN, '8'], [TF, '12'], [SM, '5']]
EP.shot('table', lines=['nr3'], pre=0.3, post=0.4, **SUMS, sub='top', music='playful',
        rows=TABLE, row_y=(560, 760, 960), row_s=1.5, cam=fixed(540, 960, 1.0),
        row_k=lambda tl, d: tuple(smooth((tl - F('nr3', f)) / 0.3) for f in (0.6, 0.75, 0.88)),
        sfx=[(lambda f=f: F('nr3', f), 'pop') for f in (0.6, 0.75, 0.88)],
        actors=[shunya(at=(540, 1420), scale=0.9, smile=0.8, arms='present', look=(0, -0.6))])
quiz(EP, 2, 'nr4', 'Peanuts 8, toffees 12, samosas 5. Which sold the most?', ['peanuts', 'toffees', 'samosas'], 1,
     pic=[PN, '8', TF, '12', SM, '5'], actors=card_cast(), at=(0.05, 0.65, 0.78, 0.9), reel_line='nr4r')
EP.shot('why2', lines=['b2', 'gi3'], pre=0.3, post=0.5, **SUMS, music='playful', sub='top',
        rows=[[TF, '12'], [PN, '8'], [SM, '5']], row_y=(560, 760, 960), row_s=1.5,
        number=lambda tl, d: '12 is the most', number_k=lambda tl, d: smooth((tl - F('b2', 0.3)) / 0.4),
        number_y=1160, number_size=80, sfx=[(lambda: F('b2', 0.3), 'ding')], cam=fixed(540, 960, 1.0),
        actors=[shunya(at=(400, 1420), scale=0.9, smile=pick('gi3', 1.0, 0.3), arms='present', look=(0.3, -0.6)),
                gilli('sit', at=(760, 1460), scale=0.9, smile=pick('gi3', 0.4, -0.6), brows=pick('gi3', 0, 1), look=(-0.5, -0.6))])

# ================================================================ 4. how many more: sum 3
EP.shot('close', lines=['s2'], pre=0.3, post=0.4, reel=False, **SHOP, cam=move((800, 1100, 1.5), ON_SH),
        actors=[shunya(smile=0.8, arms='present', look=(0.5, 0.3)),
                gilli(look=(-0.6, 0.6), smile=-0.3, brows=1)])
quiz(EP, 3, 'nr5', '12 toffees and 8 peanut packets were sold. How many more toffees than peanuts?', ['4', '20', '3'], 0,
     pic=[TF, '12', '−', PN, '8'], actors=card_cast(), at=(0.05, 0.75, 0.85, 0.93), reel_line='nr5r')
EP.shot('why3', lines=['n3'], pre=0.3, post=0.6, **SUMS, music='playful', sub='top',
        rows=[['8', 'to', '12']], row_y=(700,), row_s=1.5,
        number=lambda tl, d: ['8', '9', '10', '11', '12', '4 more'][min(5, sum(tl > F('n3', f) for f in (0.35, 0.45, 0.55, 0.65, 0.8)))],
        number_k=lambda tl, d: smooth((tl - F('n3', 0.1)) / 0.3), number_y=1000, number_size=110,
        sfx=[(lambda f=f: F('n3', f), 'pop') for f in (0.35, 0.45, 0.55, 0.65)] + [(lambda: F('n3', 0.8), 'ding')],
        cam=fixed(540, 960, 1.0),
        actors=[shunya(at=SH_LOW, scale=0.9, smile=1.0, arms='present', look=(0, -0.6))])

# ================================================================ 5. the order
EP.shot('order', reel=False, lines=['d1', 'gi4', 'b3', 'n4'], pre=0.4, post=0.6, music='finale', **SHOP,
        cam=move((560, 1260, 1.05), (620, 1180, 1.12)), sfx=[(at('d1', -0.3), 'ting')],
        actors=[gilli(look=(-0.6, 0.6), smile=pick('b3', 0.0, 0.9), brows=pick('b3', 1, 0), tail=pick('n4', 0, 1)),
                babloo(at=(300, 1880), arms=pick('b3', 'down', 'give'), expr='kind', look=(0.8, -0.6), turn=0.4),
                noor(at=(540, 1872), expr=pick('n4', 'kind', 'joy'), look=(0.5, -0.5), turn=0.2, arms=pick('n4', 'down', 'cheer')),
                dadi(at=(780, 1872), arms=pick('d1', 'give', 'hips'), expr='joy', look=(-0.8, -0.1))])
EP.shot('heart', reel=False, lines=['nr6'], pre=0.4, post=0.8, music='wise', **SHOP,
        cam=move(WIDE, (540, 1120, 1.05)),
        actors=[gilli(look=(-0.5, 0.5), smile=0.9),
                babloo(arms='wave', wave=0.6, expr='kind', look=(0.2, 0.2), turn=0.1),
                noor(expr='kind', look=(-0.2, 0.2), turn=-0.1, arms='wave', wave=0.4),
                dadi(at=(800, 1872), arms='wave', wave=0.3, expr='kind', look=(-0.4, 0.2))])

# ================================================================ 6. end card
EP.shot('end', lines=['s3'], pre=0.8, post=3.0, set='lane_n', tod='sunset', board_zeros=1.0, slate='', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[shunya(at=(540, 1420), scale=1.1, smile=0.9, arms='wave', wave=0.4, look=(0, 0.3)),
                gilli('sit', at=(1000, 1150), scale=0.8, look=(-0.8, 0.3), smile=0.9)])
