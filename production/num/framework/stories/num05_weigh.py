"""The Ways of Numbers, Season 1, Episode 5: The Missing Kilo (weighing: kilograms and grams).
Interactive: three sums for the children, each with a 10 s wait for their answer (num/quiz.py; the founder, 2026-12-19)."""
import math
from num.engine import *
from num.staging import *
from num.quiz import quiz
from num.intro import series_intro

EP = Episode(
    id='num05', title='The Missing Kilo', subtitle='The Ways of Numbers · Episode 5',
    nugget="How many little weights make one big kilo?",
    nugget_sub="1 kg = 1000 g. Two 500 g weights make 1 kg; so do four 250 g weights. 1 kg and 500 g is 1500 g.",
    source='', tod='morning', rain=False, seed=25, tts='eleven',
    quotes=[("Class 3 Maths · Maths Mela", "Chapter 11: Filling and Lifting"),
            ("Class 4 Maths · Maths Mela", "Chapter 8: Weigh it, Pour it")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True
T, F, pick, after, at = timers(EP)
SUMS = dict(set='sums')
KG = ('weight', 1, '1 kg')
G500 = ('weight', 1, '500 g')
G250 = ('weight', 1, '250 g')

EP.lines([
    # 1 cold open
    ('nr1', 'narrator', "[kind]Every kirana store has a heart. In Dadi's shop, it was the old weighing scale, with its shiny iron weights."),
    ('d1', 'dadi_n', "[sure]Babloo, weigh one kilo of rice for Noor's Ammi. The one kilo weight is on the scale."),
    ('b1', 'babloo', "[shock]Dadi! The one kilo weight is gone! There's only a five hundred gram weight and some small ones."),
    ('gi1', 'gilli', "[worried]Um... I didn't take it. I definitely did not take it."),
    # cliffhanger: ends on the open question, then the series intro
    ('c1', 'narrator', "[tense]Just then, the shop door swung open. Noor's Ammi was here... and she was in a hurry."),
    ('c2', 'babloo', "[scared]One kilo of rice, right now? With no one kilo weight? Dadi, what do we do?"),
    # 2 (after the intro) Shunya has an idea
    ('c0', 'shunya', "[smug]No one kilo weight? Hmm. Who says you need one?"),
    # 2 two 500 g: sum 1
    ('s1', 'shunya', "[kind]A kilogram is a thousand grams. So you can make one kilo out of smaller weights, if they add up to a thousand."),
    ('nr2', 'narrator', "[curious]Let's help Babloo. One kilogram is one thousand grams. How many five hundred gram weights make one kilogram? A, two? B, five? Or C, ten?"),
    ('nr2r', 'narrator', "[curious]One kilogram is one thousand grams. How many five hundred gram weights make one kilo?"),
    ('n1', 'noor', "[excited]Two! Five hundred and five hundred make one thousand. That's one kilo!"),
    ('b2', 'babloo', "[worried]But we only have ONE five hundred gram weight."),
    # 3 four 250 g: sum 2
    ('s2', 'shunya', "[sure]Then look at the small ones. They say two hundred and fifty grams."),
    ('nr3', 'narrator', "[curious]How many two hundred and fifty gram weights balance one kilogram? A, two? B, four? Or C, twenty-five?"),
    ('nr3r', 'narrator', "[curious]How many two hundred and fifty gram weights balance one kilogram?"),
    ('s3', 'shunya', "[joy]Two hundred and fifty, five hundred, seven hundred and fifty, one thousand. Four of them make one kilo! Each one is a quarter of a kilo."),
    ('b3', 'babloo', "[proud]Four small weights on this side, rice on that side... it balances! One kilo of rice!"),
    # 4 Noor's bag: sum 3
    ('n2', 'noor', "[happy]And half a kilo of sugar too, please. That's five hundred grams."),
    ('nr4', 'narrator', "[kind]Your turn now. Noor buys one kilogram of rice and five hundred grams of sugar. How heavy is her bag? A, one kilo five hundred grams? B, six hundred grams? Or C, one thousand grams?"),
    ('nr4r', 'narrator', "[kind]One kilo of rice and five hundred grams of sugar. How heavy is Noor's bag?"),
    ('b4', 'babloo', "[thinking]One kilo is a thousand grams. A thousand and five hundred makes fifteen hundred grams. One kilo and five hundred grams!"),
    # 5 the missing kilo
    ('d2', 'dadi_n', "[curious]Gilli. What is that shiny thing in your tin?"),
    ('gi2', 'gilli', "[worried]It's... a pillow? It's very good for naps. Sorry, Dadi."),
    ('b5', 'babloo', "[kind]It's okay, Gilli. I was scared without the big weight, but now I know a kilo can be made in lots of ways."),
    # 6 heart to heart
    ('nr5', 'narrator', "[kind]Little one, the next time you carry a bag of vegetables or your school bag, feel how heavy it is. More than a kilo, or less? Your two hands are a little weighing scale too."),
    ('s4', 'shunya', "[sure]One kilogram is a thousand grams. [kind]This was The Ways of Numbers."),
])

# ================================================================ 1. cold open
EP.shot('scale', reel_lines=['d1'], lines=['nr1', 'd1'], pre=0.9, post=0.3, music='playful', **SHOP,
        cam=move(WIDE, (560, 1240, 1.12)), sfx=[(0.3, 'birds')],
        actors=[gilli(look=(-0.5, 0.6), smile=0.6),
                babloo(arms='down', expr='curious', look=(0.8, -0.3), turn=0.4),
                dadi(arms=pick('d1', 'down', 'point_l'), expr='kind', look=(-0.8, -0.1))])
EP.shot('gone', reel_lines=['b1'], lines=['b1', 'gi1'], pre=0.2, post=0.4, **SHOP,
        cam=move((560, 1260, 1.1), (680, 1100, 1.2)), sfx=[(0.1, 'boing')],
        actors=[gilli(look=(-0.2, 0.8), smile=pick('gi1', 0.3, -0.2), brows=pick('gi1', 0, 1), shake=pick('gi1', 0, 0.6)),
                babloo(arms='up', expr='shock', look=(0.6, -0.4), turn=0.4, jump=after('b1', 0.2, 0, 0, 0.5)),
                dadi(at=(780, 1872), arms='hips', expr='curious', look=(-0.8, -0.1))])
EP.shot('cliffhanger', lines=['c1', 'c2'], pre=0.3, post=1.1, music='tension', **SHOP,
        cam=move((540, 1250, 1.08), (500, 1380, 1.22)), sfx=[(0.4, 'bell'), (at('c2', 0.2, end=True), 'gulp')],
        actors=[gilli(look=(-0.2, 0.8), smile=-0.2, brows=1),
                babloo(arms=pick('c2', 'down', 'up'), expr=pick('c2', 'curious', 'shock'), look=(0.8, -0.3), turn=0.4,
                       shake=pick('c2', 0, 0.3)),
                dadi(arms='hips', expr='worried', look=(-0.8, -0.1))])
series_intro(EP)   # the same series intro in every episode (num/intro.py)

# ================================================================ 2. two 500 g: sum 1
EP.shot('thousand', reel_lines=['s1'], lines=['c0', 's1'], pre=0.4, post=0.5, music='playful', **SUMS, sub='top',
        rows=[[KG, '=', '1000 g']], row_y=(720,), row_s=1.5, cam=fixed(540, 960, 1.0), sfx=[(0.4, 'pop')],
        actors=[shunya(at=SH_LOW, scale=1.0, smile=0.8, arms='present', look=(0, -0.5))])
quiz(EP, 1, 'nr2', '1 kg = 1000 g. How many 500 g weights make 1 kg?', ['2', '5', '10'], 0,
     pic=[('weight', 1, '500 g'), '+', '?', '=', KG], actors=card_cast(), at=(0.05, 0.75, 0.84, 0.93), reel_line='nr2r')
EP.shot('why1', lines=['n1', 'b2'], pre=0.3, post=0.5, **SUMS, music='playful', sub='top',
        rows=[[G500, '+', G500, '=', KG]], row_y=(700,), row_s=1.4,
        number=lambda tl, d: '500 g + 500 g = 1000 g', number_k=lambda tl, d: smooth((tl - F('n1', 0.3)) / 0.4),
        number_y=1000, number_size=70, sfx=[(lambda: F('n1', 0.3), 'ding')], cam=fixed(540, 960, 1.0),
        actors=[shunya(at=(400, 1400), scale=0.9, smile=pick('b2', 0.9, 0.3), arms='present', look=(0.3, -0.6))])

# ================================================================ 3. four 250 g: sum 2
quiz(EP, 2, 'nr3', 'How many 250 g weights balance 1 kg?', ['2', '4', '25'], 1,
     pic=[G250, '+', '?', '=', KG], actors=card_cast(), at=(0.05, 0.66, 0.78, 0.90), reel_line='nr3r')
EP.shot('why2', lines=['s3'], pre=0.3, post=0.5, **SUMS, music='playful', sub='top',
        rows=[[('weight', 4, '250 g')]], row_y=(700,), row_s=1.5,
        row_k=lambda tl, d: (smooth((tl - F('s3', 0.05)) / 0.4),),
        number=lambda tl, d: ['250 g', '500 g', '750 g', '1000 g = 1 kg'][min(3, sum(tl > F('s3', f) for f in (0.12, 0.24, 0.38)))],
        number_k=lambda tl, d: smooth((tl - F('s3', 0.02)) / 0.3), number_y=1000, number_size=90,
        sfx=[(lambda f=f: F('s3', f), 'pop') for f in (0.02, 0.12, 0.24)] + [(lambda: F('s3', 0.38), 'ding')],
        cam=fixed(540, 960, 1.0),
        actors=[shunya(at=SH_LOW, scale=0.9, smile=1.0, arms=lambda tl, d: 'up' if tl > F('s3', 0.38) else 'present', look=(0, -0.6))])
EP.shot('balance', lines=['b3'], pre=0.2, post=0.4, reel=False, **SHOP, cam=move(KIDS, (480, 1400, 1.3)),
        actors=[babloo(arms='cheer', expr='joy', look=(0.6, -0.4), turn=0.3, jump=bounce(0.4, 0.2)),
                noor(expr='happy', look=(-0.7, -0.2), turn=-0.2, arms='clap')])

# ================================================================ 4. Noor's bag: sum 3
EP.shot('sugar', lines=['n2'], pre=0.3, post=0.4, reel=False, **SHOP, cam=move(KIDS, (470, 1420, 1.3)),
        actors=[babloo(arms='down', expr='happy', look=(0.8, -0.4), turn=0.4),
                noor(arms='give', expr='happy', look=(-0.7, -0.2), turn=-0.2)])
quiz(EP, 3, 'nr4', 'Noor buys 1 kg of rice and 500 g of sugar. How heavy is her bag?',
     ['1 kg 500 g', '600 g', '1000 g'], 0, pic=[('bag', 1, 'RICE'), KG, '+', ('bag', 1, 'SUGAR'), G500],
     actors=card_cast(), at=(0.05, 0.62, 0.80, 0.91), reel_line='nr4r')
EP.shot('why3', lines=['b4'], pre=0.3, post=0.6, **SUMS, music='playful', sub='top',
        rows=[[KG, '+', G500]], row_y=(700,), row_s=1.5,
        number=lambda tl, d: '1000 g + 500 g' if tl < F('b4', 0.55) else '1500 g = 1 kg 500 g',
        number_k=lambda tl, d: smooth((tl - F('b4', 0.2)) / 0.4), number_y=1000, number_size=76,
        sfx=[(lambda: F('b4', 0.2), 'pop'), (lambda: F('b4', 0.55), 'ding')], cam=fixed(540, 960, 1.0),
        actors=[shunya(at=SH_LOW, scale=0.9, smile=1.0, arms='present', look=(0, -0.6))])

# ================================================================ 5. the missing kilo
EP.shot('found', reel=False, lines=['d2', 'gi2', 'b5'], pre=0.4, post=0.6, music='finale', **SHOP,
        cam=move((620, 1100, 1.15), (600, 1200, 1.1)), sfx=[(at('gi2', -0.2), 'boing')],
        actors=[gilli(look=(-0.6, 0.6), smile=pick('b5', -0.1, 0.9), brows=pick('b5', 1, 0), scared=pick('gi2', 0, 0.6)),
                babloo(arms=pick('b5', 'hips', 'give'), expr=pick('b5', 'curious', 'kind'), look=(0.8, -0.6), turn=0.4),
                dadi(at=(780, 1872), arms=pick('d2', 'point_up', 'hips'), expr='curious', look=(0.2, -0.8))])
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
