"""The Ways of Money, Season 1, Episode 7: Dollars at the Haat (every country has its own money; a bank or money
changer can change one money into another; the rate moves a little every day).
Plan: the Money channel's 01-series-plan.md, S1E7, with the storybook narrator, a cold open cliffhanger and the
series intro (docs/rules/episodes.md). ElevenLabs voices.
Sums: one dollar is about ninety rupees (about 92 in December 2026, rounded and said as "about");
ten dollars = 90 x 10 = about 900 rupees; oranges 60, so 840 left for the gullak."""
from mon.engine import *
from mon.staging import *
from mon.intro import series_intro

EP = Episode(
    id='mon07', title='Dollars at the Haat', subtitle='The Ways of Money · Episode 7',
    nugget='Every country has its own money, and a bank can change it.',
    nugget_sub="India has the rupee, America has the dollar. To spend money from far away, change it at a bank first.",
    source='', tod='morning', rain=False, seed=37, tts='eleven',
    quotes=[("NFO Grade 5, Unit 1", "Fundamentals of Money: What is Currency Exchange?"),
            ("SCO International Finance Olympiad, Grade 5", "Foundations of Money: currencies")])
EP.source_head = 'Find this in your Olympiad and school books'
EP.syllabus = True
T, F, pick, after, at = timers(EP)

EP.lines([
    # 1 cold open: a present from far away
    ('nr1', 'narrator', "[kind]On Sunday morning, a letter came for Ira, all the way from Mausi in America. Inside was a birthday card, and a crisp green note."),
    ('i1', 'ira', "[excited]Ten dollars! Mausi sent me ten whole dollars!"),
    ('nr2', 'narrator', "[curious]Ira ran straight to the Sunday haat, to buy the biggest bag of oranges on Gopal Bhaiya's cart."),
    ('g1', 'gopal', "[kind]Arre, beta, what is this? I only take rupees. I can't use this note at my cart."),
    ('m1', 'monty', "[shock]Then it's only paper! Didi, I'll swap you one toffee for it!"),
    ('nr3', 'narrator', "[tense]Was Mausi's present only a piece of green paper? Or was it worth much, much more than a toffee?"),
    # 2 paise ki paheli
    ('i2', 'ira', "[curious]Today's riddle. In India, we pay with rupees. [question]What money do people use in America?"),
    # 3 sikka uchhalo
    ('nr4', 'narrator', "[curious]Up on the shelf, Nani's old clay gullak began to rattle. Ting. Ting. Ting."),
    ('c1', 'chavanni', "[curious]A dollar? I met one once, in a tourist's pocket at the Taj Mahal, in nineteen seventy-nine. Very green. Very proud. Let's find out."),
    ('c2', 'chavanni', "[proud]Ab main chalti nahi... par sab jaanti hoon! Chalo, sikka uchhalo!"),
    ('c3', 'chavanni', "[kind]Every country has its own money. India has the rupee. America has the dollar. Japan has the yen, and England has the pound."),
    ('m2', 'monty', "[question]So which one is the real money?"),
    ('c4', 'chavanni', "[smug]All of them! Each one is real money in its own country. Gopal Bhaiya's cart is in India, so he takes rupees."),
    ('i3', 'ira', "[thinking]Then how do I turn my dollars into rupees?"),
    ('c5', 'chavanni', "[kind]You change them, at a bank or a money changer. Ask Papa to take you."),
    # 4 at the bank
    ('nr5', 'narrator', "[kind]So Papa took Ira to Bharosa Bank, at the colony gate."),
    ('p1', 'papa', "[kind]Today, one dollar is worth about ninety rupees. The number changes a little every day, so the bank checks it every morning."),
    ('i4', 'ira', "[thinking]So ten dollars is ten nineties..."),
    ('c6', 'chavanni', "[sure]Count on in nineties. Ninety, a hundred and eighty, two hundred and seventy... ten times. Ten dollars is about nine hundred rupees!"),
    ('m3', 'monty', "[shock]Nine hundred rupees? And I offered one toffee!"),
    # 5 back at the haat
    ('nr6', 'narrator', "[kind]That evening, Ira went back to the haat, with rupees in her purse."),
    ('g2', 'gopal', "[joy]Now that's money I can take! A big bag of oranges, sixty rupees."),
    ('i5', 'ira', "[kind]And the rest goes into my gullak. Thank you, Mausi!"),
    ('m4', 'monty', "[kind]Sorry, Didi. No more toffee swaps."),
    # 6 heart to heart
    ('nr7', 'narrator', "[kind]Little one, every country has its own money, and each one is worth something real. When a present comes from far away, a grown-up can change it at a bank, into the money of the place where you live."),
    # 7 money words
    ('c7', 'chavanni', "Money Words! Currency: the money of a country. Dollar: the money of America. Changing money: swapping one country's money for another's, at a bank."),
    # 8 try it at home
    ('i6', 'ira', "[excited]Ask a grown-up to show you money from another country, in a book or on a phone. Can you find the rupee sign, the dollar sign and the pound sign?"),
    # 9 end
    ('c8', 'chavanni', "[sure]Every country has its own money, and a bank can change it."),
    ('cs', 'chavanni', "[kind]Count it, save it, grow it. This was The Ways of Money."),
])

# ================================================================ 1. cold open: a present from far away
EP.shot('letter', lines=['nr1', 'i1'], pre=0.8, post=0.3, music='playful', **R, cam=move((520, 1300, 1.05), (520, 1340, 1.15)),
        sfx=[(0.3, 'whoosh')],
        actors=[ira(at=(500, 1880), arms=pick('i1', 'give', 'up'), hold=pick('i1', 'letter', 'dollar'), expr=pick('i1', 'curious', 'joy'),
                    look=(0, -0.4), jump=lambda tl, d: hop(tl, d) if tl > T('i1') else 0)])
EP.shot('cart', lines=['nr2', 'g1', 'm1'], pre=0.3, post=0.4, **H, cam=move((420, 1240, 1.0), (400, 1300, 1.08)),
        sfx=[(0.2, 'footsteps')],
        actors=[gopal(at=(240, 1880), scale=0.95, arms=pick('g1', 'down', 'shrug'), expr=pick('g1', 'happy', 'worried'),
                      look=(0.6, -0.1), turn=0.3),
                ira(at=(540, 1880), arms='give', hold='dollar', expr=pick('g1', 'joy', 'sad', dt=1.5), look=(-0.6, -0.2), turn=-0.3),
                monty(at=(780, 1880), arms=pick('m1', 'hips', 'give'), expr=pick('m1', 'curious', 'smug'),
                      look=(-0.6, -0.2), turn=-0.3)])
EP.shot('cliffhanger', lines=['nr3'], pre=0.3, post=1.2, music='tension', **H, sky_tod='dusk',
        cam=move((540, 1240, 1.05), (540, 1340, 1.35)), sfx=[(at('nr3', -0.4, end=True), 'gulp')],
        actors=[ira(at=(540, 1880), arms='give', hold='dollar', expr='worried', look=(0, -0.3))])
series_intro(EP)

# ================================================================ 2. paise ki paheli
paheli_shot(EP, 'i2', ['In India we pay', 'with rupees (₹).', 'What money do they', 'use in America?'], T)

# ================================================================ 3. sikka uchhalo
gullak_wakes(EP, 'nr4', 'c1', T, F)
uchhalo_shot(EP, 'c2', T, F, at)
WORLD = [dict(kind='note', x=270, y=800, s=2.2, val='100', cap='India: rupee', cap_dy=58, cap_size=46),
         dict(kind='note', x=810, y=800, s=2.2, val='10', sym='$', col='#9fcf8a', cap='America: dollar', cap_dy=58, cap_size=46),
         dict(kind='note', x=270, y=1200, s=2.2, val='1000', sym='¥', col='#c9b8e8', cap='Japan: yen', cap_dy=58, cap_size=46),
         dict(kind='note', x=810, y=1200, s=2.2, val='10', sym='£', col='#f0b08a', cap='England: pound', cap_dy=58, cap_size=46)]
for i, it in enumerate(WORLD):
    it['at'] = i
board_shot(EP, 'world', ['c3', 'm2', 'c4'], T, WORLD, [('c3', 'rupee'), ('c3', 'dollar'), ('c3', 'yen'), ('c3', 'pound')],
           title='Every country has its own money', music='wise', chav=dict(arms='present'))
EP.shot('howto', lines=['i3', 'c5'], pre=0.2, post=0.4, **R, cam=move((520, 1240, 1.05), (520, 1220, 1.1)),
        actors=[chavanni(arms=pick('c5', 'hips', 'present'), smile=0.9),
                ira(hold='dollar', arms='give', expr=pick('c5', 'curious', 'happy'), look=(0.4, -0.7), turn=0.2),
                monty(arms='hips', expr='curious', look=(0.3, -0.8), turn=0.1)])

# ================================================================ 4. at the bank
EP.shot('bank', lines=['nr5', 'p1', 'i4'], pre=0.3, post=0.3, **B, inside=True, music='playful',
        cam=move((520, 1260, 1.02), (540, 1300, 1.1)),
        actors=[papa(at=(760, 1880), arms=pick('p1', 'down', 'point_l'), expr='kind', look=(-0.6, -0.2)),
                ira(at=(420, 1880), hold='dollar', arms='give', expr=pick('i4', 'happy', 'thinking'), look=(0.6, -0.4), turn=0.3)])
RATE = [dict(kind='note', x=250, y=800, s=1.8, val='1', sym='$', col='#9fcf8a'),
        dict(kind='text', x=480, y=800, s=1.0, txt='='),
        dict(kind='text', x=760, y=800, s=1.0, txt='about ₹90'),
        dict(kind='text', x=540, y=1010, s=0.85, txt='90, 180, 270 ...', col='#ffffff'),
        dict(kind='note', x=250, y=1220, s=1.8, val='10', sym='$', col='#9fcf8a'),
        dict(kind='text', x=480, y=1220, s=1.0, txt='='),
        dict(kind='text', x=760, y=1220, s=1.0, txt='about ₹900', col='#a8f0b8')]
for i, it in enumerate(RATE):
    it['at'] = (0, 0, 0, 1, 2, 2, 2)[i]
board_shot(EP, 'rate', ['c6', 'm3'], T, RATE, [('c6', 'Count'), ('c6', 'Ninety'), ('c6', 'Ten dollars')],
           title='Changing money', chav=dict(arms='hips'))

# ================================================================ 5. back at the haat
EP.shot('oranges', lines=['nr6', 'g2', 'i5', 'm4'], pre=0.3, post=0.6, **H, sky_tod='sunset', music='finale',
        cam=move((420, 1240, 1.0), (420, 1260, 1.05)), sfx=[(at('g2', 0.5), 'ting')],
        actors=[gopal(at=(240, 1880), scale=0.95, arms=pick('g2', 'down', 'give'), expr='joy', look=(0.6, -0.1), turn=0.3),
                ira(at=(540, 1880), arms=pick('i5', 'give', 'hips'), hold=pick('i5', 'note100', None), expr='joy',
                    look=(-0.6, -0.2), turn=-0.3),
                monty(at=(780, 1880), arms=pick('m4', 'down', 'wave'), wave=0.3, expr=pick('m4', 'curious', 'kind'),
                      look=(-0.6, -0.2), turn=-0.3)])

# ================================================================ 6. heart to heart
EP.shot('heart', lines=['nr7'], pre=0.4, post=0.8, **R, music='wise', balcony_tod='sunset',
        cam=move((520, 1260, 1.0), (520, 1220, 1.05)),
        actors=[chavanni(arms='hips', smile=0.9),
                ira(hold='letter', arms='give', expr='kind', look=(0.4, -0.7), turn=0.2),
                monty(arms='down', expr='kind', look=(0.3, -0.8), turn=0.1)])

# ================================================================ 7. money words, 8. try it at home, 9. end
words_shot(EP, 'c7', [('CURRENCY', 'the money of a country'), ('DOLLAR', 'the money of America: $'),
                      ('CHANGING MONEY', "swapping one country's money for another's")], T, at)
EP.shot('try', lines=['i6'], pre=0.4, post=0.8, **R, fade=True, cam=move((400, 1340, 1.08), (420, 1300, 1.14)),
        actors=[chavanni(arms='hips', smile=0.9),
                ira(arms=lambda tl, d: 'up' if tl < F('i6', 0.2) else 'give', hold='dollar', expr='joy', look=(0.6, -0.3), turn=0.3),
                monty(arms='coin_up', hold='coin10', expr='joy', look=(-0.7, -0.3), turn=-0.2, jump=bounce(0.5, 0.15, 5))])
end_shot(EP, ['c8', 'cs'])

# The 2:59 Reel copy (MON_REEL=1) keeps the hook, the riddle, the world's money, the bank and the oranges.
REEL_CUT = ('rattle', 'rollout', 'uchhalo', 'heart', 'words', 'try')
REEL_LINES = dict(world=['c3', 'c4'], oranges=['g2', 'i5', 'm4'])
for _s in EP.shots:
    if _s.name in REEL_CUT:
        _s.reel = False
    if _s.name in REEL_LINES:
        _s.reel_lines = REEL_LINES[_s.name]
