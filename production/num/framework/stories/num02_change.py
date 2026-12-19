"""The Ways of Numbers, Season 1, Episode 2: Babloo Minds the Shop (adding and taking away money, giving change).
Interactive: three sums for the children, each with a 10 s wait for their answer (num/quiz.py; Kunal, 2026-12-19)."""
import math
from num.engine import *
from num.staging import *
from num.quiz import quiz
from num.intro import series_intro

EP = Episode(
    id='num02', title='Babloo Minds the Shop', subtitle='The Ways of Numbers · Episode 2',
    nugget="To find the change, count up from the price to the money you gave.",
    nugget_sub="Add the prices to know what to pay. Count up from the price to the note to know the change.",
    source='', tod='morning', rain=False, seed=22, tts='eleven',
    quotes=[("Class 3 Maths · Maths Mela", "Chapter 12: Give and Take")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True
T, F, pick, after, at = timers(EP)

EP.lines([
    # 1 cold open
    ('nr1', 'narrator', "[kind]One sleepy afternoon, Dadi had to go to the post office. And for the very first time, she left Babloo in charge of Ek Number Kirana Store."),
    ('d1', 'dadi_n', "[sure]Babloo, mind the shop. Write every sale in the khata. And give the right change!"),
    ('b1', 'babloo', "[proud]Don't worry, Dadi. I'm the boss now."),
    ('gi1', 'gilli', "[excited]Boss Babloo! Can the boss give me free peanuts?"),
    ('b2', 'babloo', "[smug]No free peanuts. Business is business."),
    ('c0', 'shunya', "[sarcastic]The boss counts on his fingers... and Dadi left him the money box. Oh, this will be fun."),
    # cliffhanger: ends on the open question, then the series intro
    ('c1', 'narrator', "[tense]Then the shop bell rang. Ting! The very first customer walked in... holding out a big, crisp note."),
    ('c2', 'babloo', "[scared]Uh oh. Dadi said give the right change. [worried]But how much IS the right change?"),
    # 2 the first customer
    ('nr2', 'narrator', "[curious]The very first customer was Noor, with a list from her Ammi."),
    ('n1', 'noor', "[happy]One bag of rice and one bag of sugar, please, shopkeeper."),
    ('b3', 'babloo', "[thinking]Rice is sixty. Sugar is fifty. That's... um..."),
    ('nr3', 'narrator', "[curious]Can you help Babloo? Noor buys rice for sixty rupees and sugar for fifty rupees. How much must she pay? Is it A, one hundred rupees? B, one hundred and ten? Or C, one hundred and twenty?"),
    ('nr3r', 'narrator', "[curious]Can you help Babloo? Rice is sixty rupees, sugar is fifty. How much must Noor pay?"),
    ('s1', 'shunya', "[kind]Sixty is six tens. Fifty is five tens. Six tens and five tens make eleven tens. And eleven tens is one hundred and ten!"),
    ('b4', 'babloo', "[proud]One hundred and ten rupees, please, madam!"),
    # 3 the change
    ('n2', 'noor', "[happy]Here you go. A two hundred rupee note."),
    ('b5', 'babloo', "[sure]Easy! Here's your change. One hundred rupees."),
    ('gi2', 'gilli', "[scared]Wait, wait, wait! Boss, stop!"),
    ('nr4', 'narrator', "[curious]Hmm. Is Babloo right? Noor paid with a two hundred rupee note for one hundred and ten rupees of shopping. How much change should she get back? A, ninety rupees? B, one hundred? Or C, eighty?"),
    ('nr4r', 'narrator', "[curious]Is Babloo right? Two hundred rupees for one hundred and ten of shopping. How much change?"),
    ('s2', 'shunya', "[sure]Do it like Dadi does. Count up from the price. One hundred and ten... and ninety more makes two hundred. So the change is ninety rupees."),
    ('b6', 'babloo', "[worried]I almost gave away ten whole rupees! Sorry, Noor."),
    ('n3', 'noor', "[kind]That's okay. Counting up is a good trick. Even I'll use it."),
    # 4 Gilli's shopping
    ('gi3', 'gilli', "[excited]My turn! I've saved ten rupees. One peanut packet for five, and three toffees, please!"),
    ('nr5', 'narrator', "[kind]Now it's your turn to be the shopkeeper. Gilli has ten rupees. A packet of peanuts is five rupees, and three toffees cost one rupee each. How much money does Gilli have left? A, two rupees? B, three rupees? Or C, five rupees?"),
    ('nr5r', 'narrator', "[kind]Your turn, shopkeeper! Gilli has ten rupees. Peanuts for five, three toffees for one each. What's left?"),
    ('gi4', 'gilli', "[joy]Ten take away five is five. Five take away three is two! Two rupees left!"),
    ('gi5', 'gilli', "[excited]That's two more toffees. Business is business!"),
    # 5 Dadi comes back
    ('d2', 'dadi_n', "[curious]So, boss. How did it go?"),
    ('b7', 'babloo', "[kind]I was scared I'd get it wrong, Dadi. But counting up made it easy. Look, every sale is in the khata."),
    ('d3', 'dadi_n', "[joy]Not one rupee wrong. Shabash, Babloo!"),
    ('s3', 'shunya', "[smug]Well... he had a little help."),
    # 6 heart to heart
    ('nr6', 'narrator', "[kind]Little one, the next time you go to a shop with Amma or Papa, count the change in your head. Start at the price and count up to the note. You might surprise them."),
    ('s4', 'shunya', "[sure]To find the change, count up from the price. [kind]This was The Ways of Numbers."),
])

# ================================================================ 1. cold open
EP.shot('leave', reel_lines=['d1'], lines=['nr1', 'd1'], pre=0.9, post=0.3, music='playful', **SHOP,
        cam=move(WIDE, (560, 1240, 1.12)), sfx=[(0.3, 'birds')],
        actors=[gilli(eye=0.8, look=(-0.5, 0.6)),
                babloo(arms='hips', expr='proud', look=(0.8, -0.3), turn=0.4),
                dadi(arms=pick('d1', 'down', 'point_l'), expr=pick('d1', 'kind', 'sure'), look=(-0.8, -0.1))])
EP.shot('boss', reel=False, lines=['b1', 'gi1', 'b2'], pre=0.2, post=0.4, **SHOP,
        cam=move(KIDS, (520, 1300, 1.25)),
        actors=[gilli('sit', at=(760, 1430), look=(-0.7, -0.3), smile=1.0, tail=1.0, jump=lambda tl, d: 0.2 * abs(math.sin(tl * 6)) if T('gi1') < tl < T('gi1', end=True) else 0),
                babloo(arms=pick('b2', 'hips', 'point_r'), expr=pick('b2', 'proud', 'smug'), look=(0.8, -0.6), turn=0.4),
                Actor('dadi_n', 'walk', at=(780, 1872), to=(1400, 1872), move=(0.2, 2.6), scale=1.08, look=(0.8, -0.1), turn=0.3)])
EP.shot('tease', reel=False, lines=['c0'], pre=0.6, post=0.8, **SHOP,
        cam=move((800, 1100, 1.6), ON_SH), sfx=[(0.3, 'ting')],
        actors=[shunya(alpha=lambda tl, d: smooth((tl - 0.3) / 0.6), smile=0.8, brows=-0.6, arms='hips', look=(-0.6, 0.4))])
EP.shot('cliffhanger', lines=['c1', 'c2'], pre=0.4, post=1.1, music='tension', **SHOP,
        cam=move((540, 1250, 1.08), (500, 1380, 1.22)), sfx=[(0.5, 'bell'), (at('c2', 0.3, end=True), 'gulp')],
        actors=[babloo(arms=pick('c2', 'hips', 'cover_eyes', dt=1.6), expr=pick('c2', 'proud', 'worried'), look=(0.8, -0.4),
                       turn=0.4, shake=pick('c2', 0, 0.3, dt=1.6)),
                gilli(look=(-0.6, 0.6), scared=pick('c2', 0, 1), smile=pick('c2', 0.5, -0.3))])
series_intro(EP)   # the same series intro in every episode (num/intro.py)

# ================================================================ 2. Noor's shopping: sum 1
EP.shot('noor_in', reel_lines=['n1'], lines=['nr2', 'n1', 'b3'], pre=0.4, post=0.4, music='playful', **SHOP,
        cam=move((480, 1380, 1.2), (470, 1400, 1.3)), sfx=[(0.3, 'bell')],
        actors=[babloo(arms=pick('b3', 'hips', 'chin'), expr=pick('b3', 'proud', 'thinking'), look=(0.8, -0.4), turn=0.4),
                Actor('noor', 'walk', at=(1300, 1872), to=NOOR_AT, move=(0.2, 2.2), scale=1.15, arms=pick('n1', 'down', 'give'),
                      expr='happy', look=(-0.8, -0.2), turn=-0.3)])
quiz(EP, 1, 'nr3', 'Noor buys rice for ₹60 and sugar for ₹50. How much must she pay?',
     ['₹100', '₹110', '₹120'], 1, pic=[('bag', 1, 'RICE'), '₹60', '+', ('bag', 1, 'SUGAR'), '₹50', '=', '?'],
     actors=card_cast(), at=(0.05, 0.70, 0.80, 0.90), reel_line='nr3r')
EP.shot('why1', lines=['s1'], pre=0.3, post=0.6, **GLOW, music='playful', sub='top',
        number=lambda tl, d: '60 + 50' if tl < F('s1', 0.75) else '110', number_k=lambda tl, d: smooth(tl / 0.5),
        number_y=800, number_size=150, sfx=[(lambda: F('s1', 0.75), 'ding')], cam=fixed(540, 960, 1.0),
        actors=[shunya(at=SH_LOW, scale=1.1, smile=0.9, arms=lambda tl, d: 'present' if tl < F('s1', 0.75) else 'up', look=(0, -0.5))])
EP.shot('pay', reel=False, lines=['b4'], pre=0.2, post=0.4, **SHOP, cam=move(KIDS, (480, 1400, 1.3)),
        actors=[babloo(arms='give', expr='proud', look=(0.8, -0.4), turn=0.4),
                noor(expr='happy', look=(-0.7, -0.2), turn=-0.2)])

# ================================================================ 3. the change: sum 2
EP.shot('note', reel_lines=['n2', 'b5'], lines=['n2', 'b5', 'gi2'], pre=0.2, post=0.4, **SHOP,
        cam=move((560, 1240, 1.1), (620, 1150, 1.15)), sfx=[(at('gi2', -0.2), 'boing')],
        actors=[gilli(look=(-0.6, 0.6), scared=pick('gi2', 0, 1), shake=pick('gi2', 0, 1), smile=pick('gi2', 0.5, -0.3)),
                babloo(arms=pick('b5', 'down', 'give'), expr=pick('gi2', 'proud', 'shock'), look=(0.8, -0.4), turn=0.4),
                noor(arms=pick('b5', 'give', 'down'), expr='happy', look=(-0.7, -0.2), turn=-0.2)])
quiz(EP, 2, 'nr4', 'Noor pays for ₹110 of shopping with a ₹200 note. How much change should she get?',
     ['₹90', '₹100', '₹80'], 0, pic=[('note', 1, '200'), '−', '₹110', '=', '?'],
     actors=card_cast(), at=(0.05, 0.73, 0.83, 0.92), reel_line='nr4r')
EP.shot('why2', lines=['s2'], pre=0.3, post=0.6, **GLOW, music='playful', sub='top',
        number=lambda tl, d: '110' if tl < F('s2', 0.55) else ('110 + 90' if tl < F('s2', 0.75) else '200'),
        number_k=lambda tl, d: smooth(tl / 0.5), number_y=800, number_size=150, cam=fixed(540, 960, 1.0),
        sfx=[(lambda: F('s2', 0.55), 'pop'), (lambda: F('s2', 0.75), 'ding')],
        actors=[shunya(at=SH_LOW, scale=1.1, smile=0.8, arms=lambda tl, d: 'point_up' if tl < F('s2', 0.75) else 'present', look=(0, -0.5))])
EP.shot('sorry', reel=False, lines=['b6', 'n3'], pre=0.2, post=0.4, **SHOP, cam=move(KIDS, (470, 1420, 1.3)),
        actors=[babloo(arms=pick('n3', 'cover_eyes', 'give'), expr=pick('n3', 'worried', 'kind'), look=(0.8, -0.4), turn=0.4),
                noor(arms=pick('n3', 'down', 'hips'), expr='kind', look=(-0.7, -0.2), turn=-0.2)])

# ================================================================ 4. Gilli's shopping: sum 3
EP.shot('gilli_buy', reel=False, lines=['gi3'], pre=0.3, post=0.4, **SHOP, cam=move(ON_TIN, (985, 480, 2.5)),
        actors=[gilli(look=(-0.4, 0.4), smile=1.0, tail=1.0, jump=bounce(0.2, 0.2))])
quiz(EP, 3, 'nr5', 'Gilli has ₹10. Peanuts cost ₹5 and 3 toffees cost ₹1 each. How much is left?',
     ['₹2', '₹3', '₹5'], 0, pic=[('coin', 2, '5'), '−', ('packet', 1, '₹5'), '−', ('toffee', 3)],
     actors=card_cast(), at=(0.05, 0.77, 0.85, 0.93), reel_line='nr5r')
EP.shot('why3', reel_lines=['gi4'], lines=['gi4', 'gi5'], pre=0.3, post=0.6, **GLOW, music='playful', sub='top',
        number=lambda tl, d: '10 − 5' if tl < F('gi4', 0.35) else ('5 − 3' if tl < F('gi4', 0.7) else '2'),
        number_k=lambda tl, d: smooth(tl / 0.5), number_y=800, number_size=150, cam=fixed(540, 960, 1.0),
        sfx=[(lambda: F('gi4', 0.35), 'pop'), (lambda: F('gi4', 0.7), 'ding')],
        actors=[gilli('sit', at=(540, 1420), scale=1.0, paws=pick('gi4', 'count', 'up', 0, True), smile=1.0, look=(0, -0.6),
                      jump=lambda tl, d: 0.2 * abs(math.sin(tl * 6)) if tl > T('gi5') else 0)])

# ================================================================ 5. Dadi comes back
EP.shot('back', reel=False, lines=['d2', 'b7', 'd3', 's3'], pre=0.4, post=0.6, music='finale', **SHOP,
        cam=move((560, 1260, 1.05), (600, 1200, 1.12)), sfx=[(0.2, 'footsteps'), (at('s3', -0.4), 'ting')],
        actors=[shunya(smile=pick('s3', 0.6, 0.9), brows=pick('s3', 0, -0.5), arms='hips', look=(-0.7, 0.6)),
                babloo(arms=pick('d3', 'give', 'cheer'), expr=pick('d3', 'kind', 'joy'), look=(0.8, -0.3), turn=0.4,
                       jump=lambda tl, d: 0.22 * abs(math.sin(tl * 6)) if T('d3') < tl < T('s3') else 0),
                Actor('dadi_n', 'walk', at=(1400, 1872), to=DADI_AT, move=(0.0, 1.8), scale=1.08,
                      arms=pick('d3', 'hips', 'clap'), expr=pick('d3', 'curious', 'joy'), look=(-0.8, -0.1), turn=-0.3)])
EP.shot('heart', lines=['nr6'], pre=0.4, post=0.8, music='wise', **SHOP,
        cam=move(WIDE, (540, 1120, 1.05)),
        actors=[gilli(look=(-0.5, 0.5), smile=0.9),
                babloo(arms='wave', wave=0.6, expr='kind', look=(0.2, 0.2), turn=0.1),
                noor(expr='kind', look=(-0.2, 0.2), turn=-0.1, arms='wave', wave=0.4)])

# ================================================================ 6. end card
EP.shot('end', lines=['s4'], pre=0.8, post=3.0, set='lane_n', tod='sunset', board_zeros=1.0, slate='', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[shunya(at=(540, 1420), scale=1.1, smile=0.9, arms='wave', wave=0.4, look=(0, 0.3)),
                gilli('sit', at=(1000, 1150), scale=0.8, look=(-0.8, 0.3), smile=0.9)])
