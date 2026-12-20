"""The Ways of Money, Season 1, Episode 6: The Missing Ten Rupees (Indian notes and coins, the rupee sign, adding prices,
giving change by counting up; count your change at the shop). Crossover: Shunya, the talking zero from The Ways of
Numbers, introduced by the narrator (Kunal, 2026-12-15: introduce crossover characters).
Plan: the Money channel's 01-series-plan.md, S1E6, with the storybook narrator, a cold open cliffhanger and the
series intro (docs/rules/episodes.md). ElevenLabs voices.
Sums: bananas 40 + apples 30 = 70; paid 100; change 100 - 70 = 30 (counting up 70, 80, 90, 100)."""
from mon.engine import *
from mon.staging import *
from mon.intro import series_intro

EP = Episode(
    id='mon06', title='The Missing Ten Rupees', subtitle='The Ways of Money · Episode 6',
    nugget='Count your change, and count up from the price.',
    nugget_sub='Our money comes as coins and notes. To find the change, count up from the price to the money you gave.',
    source='', tod='morning', rain=False, seed=36, tts='eleven',
    quotes=[("NFO Grade 5, Unit 1", "Fundamentals of Money: denominations"),
            ("SCO International Finance Olympiad, Grade 3", "price and making change"),
            ("Class 3 Maths · Maths Mela", "Chapter 12: Give and Take")])
EP.source_head = 'Find this in your Olympiad and school books'
EP.syllabus = True
T, F, pick, after, at = timers(EP)

EP.lines([
    # 1 cold open: Gopal Bhaiya's fruit cart
    ('nr1', 'narrator', "[kind]On Saturday, Mumma sent Ira and Monty to Gopal Bhaiya's fruit cart, with one crisp hundred rupee note."),
    ('g1', 'gopal', "[kind]Bananas, forty rupees. Apples, thirty. That's seventy rupees."),
    ('nr2', 'narrator', "[curious]Ira paid with the hundred rupee note. Gopal Bhaiya gave back the change, and Monty stuffed it into his pocket."),
    ('m1', 'monty', "[proud]I'm in charge of the change!"),
    ('mu1', 'mumma', "[thinking]Ten... twenty. Only twenty rupees? There should be thirty."),
    ('m2', 'monty', "[shock]Somebody took our ten rupees!"),
    ('nr3', 'narrator', "[tense]Ten whole rupees had vanished. Was it Gopal Bhaiya? Was it a thief? Or... something else?"),
    # 2 paise ki paheli
    ('i1', 'ira', "[curious]Today's riddle. We paid with a hundred rupees. The fruit cost seventy. [question]How much change should come back?"),
    # 3 sikka uchhalo
    ('nr4', 'narrator', "[curious]Up on the shelf, Nani's old clay gullak began to rattle. Ting. Ting. Ting."),
    ('c1', 'chavanni', "[curious]A missing coin? In nineteen eighty-two, I rolled under a sofa and stayed there for six whole years. Coins hide all the time. Let's find out."),
    ('c2', 'chavanni', "[proud]Ab main chalti nahi... par sab jaanti hoon! Chalo, sikka uchhalo!"),
    ('c3', 'chavanni', "[kind]First, let's meet our money. Coins come as one, two, five, ten and twenty rupees. Notes come as ten, twenty, fifty, a hundred, two hundred and five hundred."),
    ('m3', 'monty', "[question]Which one is the biggest?"),
    ('c4', 'chavanni', "[smug]Not the biggest in size. The biggest number! A small ten rupee coin is worth more than five big one rupee coins."),
    ('c5', 'chavanni', "[kind]Now, the change. For sums, I know just the friend. Shunya!"),
    ('nr5', 'narrator', "[curious]Pop! In floated Shunya, the talking zero from The Ways of Numbers. He looks after the sums at Dadi's shop, in another colony."),
    ('s1', 'shunya', "[proud]Shunya se shuru! Somebody needs change counted? I taught Babloo this trick at Dadi's shop!"),
    ('s2', 'shunya', "[sure]Don't take away. Count up! The fruit cost seventy. Seventy... eighty, ninety, a hundred. Three tens. Thirty rupees!"),
    ('i2', 'ira', "[thinking]So Gopal Bhaiya should have given us thirty rupees."),
    ('m4', 'monty', "[worried]But my pocket only had twenty. Gopal Bhaiya kept ten!"),
    ('s3', 'shunya', "[sarcastic]Before you blame anyone, check your own pockets. All of them."),
    # 4 the twist: the cape pocket
    ('nr6', 'narrator', "[curious]Monty checked his shorts pocket. Empty. His shirt pocket. Empty. Then he checked the little pocket on his towel cape..."),
    ('m5', 'monty', "[shock]A ten rupee coin! I put it in my cape, so it could fly!"),
    ('i3', 'ira', "[sarcastic]Monty! We almost blamed Gopal Bhaiya."),
    ('mu2', 'mumma', "[kind]Next time, count the change at the shop, before you walk away. Then everybody knows it's right."),
    ('m6', 'monty', "[kind]Sorry, Gopal Bhaiya. Your change was perfect."),
    ('s4', 'shunya', "[joy]Sums solved! Bye, Chavanni-ji. Shunya se shuru!"),
    # 5 heart to heart
    ('nr7', 'narrator', "[kind]Little one, when you buy something, count your change before you leave the shop. And if something goes missing, look carefully before you blame anyone. Most lost coins are only hiding."),
    # 6 money words
    ('c6', 'chavanni', "Money Words! Rupee: the money of India. Change: the money that comes back when you pay more than the price. Counting up: adding on from the price, until you reach the money you gave."),
    # 7 try it at home
    ('i4', 'ira', "[excited]Play shop at home! Give each toy a price, pay with paper notes, and count up the change. Who can count it fastest?"),
    # 8 end
    ('c7', 'chavanni', "[sure]Count your change, and count up from the price."),
    ('cs', 'chavanni', "[kind]Count it, save it, grow it. This was The Ways of Money."),
])

# ================================================================ 1. cold open: Gopal Bhaiya's fruit cart
EP.shot('cart', lines=['nr1', 'g1'], pre=0.8, post=0.3, music='playful', **H,
        cam=move((420, 1240, 1.0), (380, 1300, 1.1)), sfx=[(0.3, 'footsteps')],
        actors=[gopal(at=(240, 1880), scale=0.95, arms=pick('g1', 'down', 'point_r'), expr='kind', look=(0.6, -0.1), turn=0.3),
                ira(at=(560, 1880), hold='note100', arms='give', expr='happy', look=(-0.6, -0.2), turn=-0.3),
                monty(at=(760, 1880), arms='hips', expr='joy', look=(-0.6, -0.2), turn=-0.3)])
EP.shot('change', lines=['nr2', 'm1'], pre=0.2, post=0.4, **H, cam=move((460, 1300, 1.1), (480, 1300, 1.16)),
        sfx=[(at('nr2', 2.4), 'ting'), (at('nr2', 2.8), 'ting')],
        actors=[gopal(at=(240, 1880), scale=0.95, arms=lambda tl, d: 'give' if tl < F('nr2', 0.7) else 'down', expr='kind',
                      look=(0.6, -0.1), turn=0.3),
                ira(at=(500, 1880), hold='diary', expr='happy', look=(-0.6, -0.2), turn=-0.3),
                monty(at=(720, 1880), arms=pick('m1', 'give', 'hips'), hold=pick('m1', 'coin10', None), expr='proud',
                      look=(-0.6, -0.2), turn=-0.3)])
EP.shot('home', lines=['mu1', 'm2'], pre=0.3, post=0.3, **K, tiffins=8, cam=move((560, 1300, 1.05), (580, 1300, 1.12)),
        sfx=[(at('mu1', 0.2), 'ting'), (at('mu1', 0.9), 'ting')],
        actors=[mumma(at=(820, 1880), arms='give', hold='coin10', expr=pick('mu1', 'kind', 'worried', dt=1.5), look=(-0.7, -0.2)),
                monty(at=(520, 1880), arms=pick('m2', 'down', 'both_up'), expr=pick('m2', 'curious', 'shock'), look=(0.6, -0.3), turn=0.3,
                      jump=lambda tl, d: hop(tl, d) if tl > T('m2') else 0),
                ira(at=(250, 1880), hold='diary', expr='curious', look=(0.6, -0.3), turn=0.3)])
EP.shot('cliffhanger', lines=['nr3'], pre=0.3, post=1.2, music='tension', **H, sky_tod='dusk',
        cam=move((380, 1240, 1.05), (300, 1340, 1.35)), sfx=[(at('nr3', -0.4, end=True), 'gulp')],
        actors=[gopal(at=(260, 1880), scale=0.95, arms='down', expr='kind', look=(0.5, -0.1), turn=0.3)])
series_intro(EP)

# ================================================================ 2. paise ki paheli
paheli_shot(EP, 'i1', ['Paid ₹100.', 'Fruit cost ₹70.', 'How much change', 'comes back?'], T)

# ================================================================ 3. sikka uchhalo
gullak_wakes(EP, 'nr4', 'c1', T, F)
uchhalo_shot(EP, 'c2', T, F, at)
MONEY = [dict(kind='coin', x=150, y=800, s=1.5, val='1'), dict(kind='coin', x=330, y=800, s=1.6, val='2'),
         dict(kind='coin', x=510, y=800, s=1.7, val='5', at=0.2), dict(kind='coin', x=690, y=800, s=1.8, val='10', at=0.3),
         dict(kind='coin', x=880, y=800, s=1.9, val='20', at=0.4),
         dict(kind='note', x=230, y=1040, s=1.4, val='10'), dict(kind='note', x=540, y=1040, s=1.4, val='20', at=1.1),
         dict(kind='note', x=850, y=1040, s=1.4, val='50', at=1.2), dict(kind='note', x=230, y=1240, s=1.4, val='100', at=1.3),
         dict(kind='note', x=540, y=1240, s=1.4, val='200', at=1.4), dict(kind='note', x=850, y=1240, s=1.4, val='500', at=1.5)]
for i, it in enumerate(MONEY):
    it.setdefault('at', 0 if i < 5 else 1)
board_shot(EP, 'money', ['c3', 'm3', 'c4'], T, MONEY, [('c3', 'Coins'), ('c3', 'Notes')], title='Our money: ₹',
           music='wise', chav=dict(arms='present'))
EP.shot('shunya', lines=['c5', 'nr5', 's1'], pre=0.2, post=0.4, **R, music='playful',
        cam=move((480, 1240, 1.05), (480, 1200, 1.1)), sfx=[(lambda: F('nr5', 0.05), 'pop'), (lambda: F('nr5', 0.1), 'whoosh')],
        actors=[chavanni(arms=pick('nr5', 'up', 'hips'), smile=0.9),
                shunya(at=(640, 1000), scale=0.85, alpha=lambda tl, d: smooth((tl - F('nr5', 0.05)) / 0.4), smile=0.9,
                       look=(-0.5, 0.4)),
                monty(arms='both_up', expr='joy', look=(0.3, -0.8), turn=0.1),
                ira(expr='curious', hold='diary', look=(0.6, -0.7), turn=0.3)])
COUNT = [dict(kind='text', x=540, y=780, s=1.3, txt='₹70'),
         dict(kind='coin', x=260, y=1040, s=2.4, val='10', cap='80', cap_dy=50, cap_size=56),
         dict(kind='coin', x=540, y=1040, s=2.4, val='10', cap='90', cap_dy=50, cap_size=56),
         dict(kind='coin', x=820, y=1040, s=2.4, val='10', cap='100', cap_dy=50, cap_size=56),
         dict(kind='text', x=520, y=1400, s=0.9, txt='Change: ₹30', col='#a8f0b8')]
cs_ = board_shot(EP, 'countup', ['s2', 'i2', 'm4', 's3'], T, COUNT,
                 [('s2', 'seventy'), ('s2', 'eighty'), ('s2', 'ninety'), ('s2', 'hundred'), ('s2', 'Thirty')],
                 title='Count up!', chav=dict(arms='hips'))
cs_.actors.append(shunya(at=(170, 1440), scale=0.55, smile=0.9, look=(0.5, -0.4)))

# ================================================================ 4. the twist: the cape pocket
EP.shot('pockets', lines=['nr6', 'm5'], pre=0.3, post=0.3, **R, cam=move((520, 1300, 1.05), (540, 1360, 1.25)),
        sfx=[(lambda: F('nr6', 0.95), 'ting'), (at('m5', 0.1), 'tada')],
        actors=[monty(at=(540, 1880), arms=lambda tl, d: 'coin_up' if tl > F('nr6', 0.95) else 'wipe',
                      hold=lambda tl, d: 'coin10' if tl > F('nr6', 0.95) else None,
                      expr=pick('m5', 'curious', 'shock'), look=(0, 0.3), jump=lambda tl, d: hop(tl, d) if tl > T('m5') else 0)])
EP.shot('found', lines=['i3', 'mu2', 'm6', 's4'], pre=0.2, post=0.6, **R, music='finale',
        cam=move((520, 1260, 1.02), (520, 1240, 1.06)),
        actors=[chavanni(arms='hips', smile=0.9),
                shunya(at=(700, 980), scale=0.7, smile=0.9, look=(-0.4, 0.4),
                       alpha=lambda tl, d: 1.0 - smooth((tl - T('s4', 0.3, end=True)) / 0.4)),
                mumma(at=(820, 1880), arms='down', expr='kind', look=(-0.7, -0.2)),
                monty(at=(520, 1880), arms=pick('m6', 'coin_up', 'down'), hold='coin10', expr=pick('m6', 'joy', 'kind'),
                      look=(0.5, -0.3), turn=0.2),
                ira(at=(240, 1880), hold='diary', arms='hips', expr='smug', look=(0.6, -0.3), turn=0.3)])

# ================================================================ 5. heart to heart
EP.shot('heart', lines=['nr7'], pre=0.4, post=0.8, **H, music='wise', sky_tod='sunset',
        cam=move((480, 1200, 1.0), (480, 1150, 1.05)),
        actors=[gopal(at=(260, 1880), scale=0.95, arms='wave', wave=0.3, expr='happy', look=(0.5, -0.1), turn=0.2),
                monty(at=(540, 1880), arms='wave', wave=0.4, expr='kind', look=(-0.4, -0.2), turn=-0.1),
                ira(at=(780, 1880), hold='diary', expr='kind', look=(-0.4, -0.2), turn=-0.1)])

# ================================================================ 6. money words, 7. try it at home, 8. end
words_shot(EP, 'c6', [('RUPEE', 'the money of India: ₹'), ('CHANGE', 'money that comes back to you'),
                      ('COUNTING UP', 'adding on from the price')], T, at)
EP.shot('try', lines=['i4'], pre=0.4, post=0.8, **R, fade=True, cam=move((400, 1340, 1.08), (420, 1300, 1.14)),
        actors=[chavanni(arms='hips', smile=0.9),
                ira(arms=lambda tl, d: 'up' if tl < F('i4', 0.2) else 'give', hold='note20', expr='joy', look=(0.6, -0.3), turn=0.3),
                monty(arms='coin_up', hold='coin10', expr='joy', look=(-0.7, -0.3), turn=-0.2, jump=bounce(0.5, 0.15, 5))])
end_shot(EP, ['c7', 'cs'])

# The 2:59 Reel copy (MON_REEL=1) keeps the hook, the riddle, Shunya's counting up and the found coin.
REEL_CUT = ('rattle', 'rollout', 'uchhalo', 'money', 'heart', 'words', 'try')
REEL_LINES = dict(shunya=['nr5', 's1'], countup=['s2', 'm4', 's3'], found=['i3', 'm6', 's4'])
for _s in EP.shots:
    if _s.name in REEL_CUT:
        _s.reel = False
    if _s.name in REEL_LINES:
        _s.reel_lines = REEL_LINES[_s.name]
