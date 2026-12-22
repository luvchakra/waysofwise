"""The Ways of Money, Season 1, Episode 3: Mujhe Chahiye! (needs and wants; choosing one want, because money spent
on one thing can't be spent again).
Script: the Money channel's s1e03-mujhe-chahiye.md (2026-12-15), with the storybook narrator, a cold open cliffhanger
and the series intro (docs/rules/episodes.md). ElevenLabs voices (mon/eleven.py)."""
from mon.engine import *
from mon.staging import *
from mon.intro import series_intro

EP = Episode(
    id='mon03', title='Mujhe Chahiye!', subtitle='The Ways of Money · Episode 3',
    nugget="I want this! And this! And THIS! Now pick one.",
    nugget_sub='Needs keep us alive and safe. Wants are nice to have. Money spent on one thing is gone, so choose.',
    source='', tod='morning', rain=False, seed=33, tts='eleven',
    quotes=[("NFO Grades 1-2 handbook", "Spending Money: Needs and Wants"),
            ("SCO International Finance Olympiad, Grade 1", "Introduction to Money and Value: needs and wants"),
            ("School: needs and wants in your EVS book", "Classes 2 to 4")])
EP.source_head = 'Find this in your Olympiad and school books'
EP.syllabus = True
T, F, pick, after, at = timers(EP)

EP.lines([
    # 1 cold open: the Sunday haat
    ('nr1', 'narrator', "[kind]The next Sunday, the haat came to the colony ground. Monty marched in front, waving his wallet like a flag."),
    ('m1', 'monty', "[proud]I'm RICH! Ten rupees I earned, and fifty from Mama-ji. Sixty rupees!"),
    ('m2', 'monty', "[excited]A water gun! A balloon! Candy floss! A cricket ball! Mujhe chahiye! Abhi!"),
    ('i1', 'ira', "[thinking]Water gun, a hundred and fifty. Balloon, twenty. Candy floss, thirty. Ball, fifty. [shock]Monty, that's two hundred and fifty rupees!"),
    ('m3', 'monty', "[question]And I have..."),
    ('i2', 'ira', "[sure]Sixty."),
    ('m4', 'monty', "[thinking]Mumma! You have more money. Buy the water gun instead of the dal!"),
    ('mu1', 'mumma', "[sarcastic]And for dinner, we'll eat the water gun?"),
    # cliffhanger
    ('nr2', 'narrator', "[tense]Monty didn't know it yet. But far away, big grey clouds were rolling in. And by evening, Monty would need something much more than a water gun."),
    # 2 paise ki paheli
    ('i3', 'ira', "[curious]Today's riddle. We can't buy everything. [question]So what do we buy first?"),
    # 3 sikka uchhalo
    ('nr4', 'narrator', "[curious]Up on the shelf, Nani's old clay gullak began to rattle. Ting. Ting. Ting."),
    ('c1', 'chavanni', "[smug]Two hundred and fifty rupees of wishes, and sixty rupees of money! In nineteen ninety-two, I lived in a young man's pocket. He wanted a scooter, a radio and a gold watch. And he had money for just one."),
    ('m5', 'monty', "[question]Which one did he buy?"),
    ('c3', 'chavanni', "[kind]Rice."),
    ('c2', 'chavanni', "[proud]Ab main chalti nahi... par sab jaanti hoon! Chalo, sikka uchhalo!"),
    ('c4', 'chavanni', "[kind]Needs are things we must have, to live and be safe. Wants are nice to have, but we can live without them. Let's sort Mumma's shopping bag."),
    ('i4', 'ira', "[sure]Rice."),
    ('m6', 'monty', "[sure]Need! Or my tummy makes noises."),
    ('i5', 'ira', "[sure]Drinking water."),
    ('m7', 'monty', "[sure]Need!"),
    ('i6', 'ira', "[sure]A box of toffees."),
    ('m8', 'monty', "[disappointed]Toffees are... [thinking]a want. But a very important want."),
    ('i7', 'ira', "[sure]Fever medicine."),
    ('m9', 'monty', "[kind]Need. When you're ill, you really need it."),
    ('i8', 'ira', "[smug]And a video game."),
    ('m10', 'monty', "[worried]Want. [thinking]But it FEELS like a need."),
    ('c5', 'chavanni', "[kind]Wants often feel like needs. That's why we sort them slowly."),
    ('c6', 'chavanni', "[curious]Now a tricky one. School shoes."),
    ('m11', 'monty', "[sure]Need! You can't go to school barefoot."),
    ('c7', 'chavanni', "[curious]And school shoes with flashing lights?"),
    ('m12', 'monty', "[thinking]The shoes are a need... [surprised]but the lights are a want!"),
    ('c8', 'chavanni', "[joy]Wah! Sometimes a need and a want come in the same box."),
    ('i10', 'ira', "[curious]So the rule is: needs first."),
    ('c9', 'chavanni', "[sure]Needs first. Then, with the money left over, choose a want. Not every want. One. Because money you spend on one thing is gone. You can't spend it again."),
    ('m13', 'monty', "[disappointed]So wants are bad?"),
    ('c10', 'chavanni', "[kind]Not at all! Wants make life fun. Just choose the one you want most."),
    ('m14', 'monty', "[thinking]The water gun is a hundred and fifty. Can't buy it. Candy floss and a balloon make fifty. [question]Or the ball, for fifty."),
    ('m15', 'monty', "[sure]The ball! And ten rupees left. Into the gullak, for the water gun one day."),
    ('i11', 'ira', "[joy]Pehle hisaab, phir kharcha! First the sums, then the spending!"),
    # 4 the twist: the monsoon
    ('nr5', 'narrator', "[curious]That evening, the sky went dark. Thunder rumbled, and the rain came pouring down."),
    ('m16', 'monty', "[excited]Rain! I'm going down to play!"),
    ('nr6', 'narrator', "[tense]Monty pulled on his old raincoat... and rrrip! The sleeve came right off."),
    ('m17', 'monty', "[shock]My raincoat!"),
    ('mu2', 'mumma', "[sure]It's the monsoon. A raincoat is a need. Next Sunday, we'll buy a new one at the haat."),
    ('m18', 'monty', "[excited]One with superheroes on it!"),
    ('mu3', 'mumma', "[smug]The raincoat is the need. The superheroes are the want."),
    ('m19', 'monty', "[joy]And I don't even need a water gun. The sky has the biggest one!"),
    ('d3', 'dheeru', "[joy]Best... day... ever."),
    # 5 heart to heart
    ('nr7', 'narrator', "[kind]Little one, wanting things is normal. Everybody does. Just stop for a moment and ask: do I need it, or do I want it? Then choose the one you love most."),
    # 6 money words
    ('c12', 'chavanni', "Money Words! Need: something we must have, to live and be safe. Want: something nice to have, that we can live without. Choice: picking one thing, because money spent on it can't be spent again."),
    # 7 try it at home
    ('i13', 'ira', "[excited]Draw two baskets on a paper: Needs and Wants. Then sort the things in your kitchen and your room. Watch out for a need with a want stuck on it!"),
    # 8 end
    ('c13', 'chavanni', "[sure]Needs first, then the want you love most."),
    ('cs', 'chavanni', "[kind]Count it, save it, grow it. This was The Ways of Money."),
])

# ================================================================ 1. cold open: the Sunday haat
EP.shot('haat', lines=['nr1', 'm1'], pre=0.8, post=0.3, music='playful', **H, sfx=[(0.3, 'footsteps')],
        cam=move((540, 1180, 1.0), (500, 1260, 1.12)),
        actors=[Actor('monty', 'walk', at=(180, 1880), to=(460, 1880), move=(0.2, lambda: T('m1')), scale=1.0,
                      arms=pick('m1', 'down', 'both_up'), hold='notes', expr='joy', look=(0.6, -0.3), turn=0.3,
                      jump=lambda tl, d: hop(tl, d) if tl > T('m1') else 0),
                ira(at=(640, 1880), hold='diary', expr='happy', look=(-0.6, -0.3), turn=-0.3),
                mumma(at=(860, 1880), expr='kind', look=(-0.7, -0.2))])
EP.shot('wishes', lines=['m2'], pre=0.2, post=0.3, **H, cam=move((420, 1200, 1.1), (640, 1220, 1.12)),
        sfx=[(at('m2', 0.4), 'pop'), (at('m2', 1.3), 'pop'), (at('m2', 2.2), 'pop')],
        actors=[monty(at=(420, 1880), arms=lambda tl, d: ('point_l', 'point_r', 'point_up', 'both_up')[min(3, int(max(0, tl - T('m2')) / 0.9))],
                      expr='joy', look=(0.7, -0.5), turn=0.2, jump=bounce(0.4, 0.18, 7))])
PRICES = [dict(kind='watergun', x=290, y=760, s=1.5, cap='₹150', cap_dy=95),
          dict(kind='balloon', x=780, y=780, s=1.6, cap='₹20', cap_dy=60),
          dict(kind='candy', x=290, y=1160, s=1.8, cap='₹30', cap_dy=70),
          dict(kind='ball', x=780, y=1160, s=1.8, cap='₹50', cap_dy=70),
          dict(kind='text', x=540, y=1400, s=1.0, txt='₹250'),
          dict(kind='label', x=540, y=1560, s=1.0, txt='Monty has ₹60', col='#ffe2d6', fg='#b03a2e')]
board_shot(EP, 'prices', ['i1', 'm3', 'i2'], T, PRICES,
           [('i1', 'Water'), ('i1', 'Balloon'), ('i1', 'Candy'), ('i1', 'Ball'), ('i1', 'two hundred'), ('i2', 'Sixty')],
           title="Monty's list", music='playful', chav=dict(alpha=0.0))
EP.shot('dal', lines=['m4', 'mu1'], pre=0.2, post=0.6, **H, cam=move((620, 1260, 1.12), (660, 1280, 1.18)),
        actors=[monty(at=(440, 1880), arms=pick('mu1', 'point_r', 'shrug'), expr=pick('mu1', 'thinking', 'worried'),
                      look=(0.7, -0.3), turn=0.3),
                mumma(at=(820, 1880), arms=pick('mu1', 'down', 'hips'), hold='bag', expr=pick('mu1', 'kind', 'smug'), look=(-0.7, -0.2)),
                ira(at=(200, 1880), arms='down', hold='diary', expr='happy', look=(0.6, -0.3), turn=0.3)])
EP.shot('cliffhanger', lines=['nr2'], pre=0.4, post=1.2, music='tension', **H, sky_tod='dusk',
        cam=move((540, 1180, 1.0), (540, 700, 1.25)), sfx=[(at('nr2', -0.6, end=True), 'thud')],
        actors=[monty(at=(460, 1880), arms='both_up', hold='notes', expr='joy', look=(0.3, -0.6)),
                ira(at=(220, 1880), hold='diary', expr='curious', look=(0.4, -0.8))])
series_intro(EP)

# ================================================================ 2. paise ki paheli
paheli_shot(EP, 'i3', ["We can't buy", 'everything.', 'So what do we', 'buy first?'], T)

# ================================================================ 3. sikka uchhalo
gullak_wakes(EP, 'nr4', 'c1', T, F)
EP.shot('rice', lines=['m5', 'c3'], pre=0.1, post=0.6, **R, cam=move((420, 1300, 1.05), (440, 1240, 1.15)),
        actors=[chavanni(arms=pick('c3', 'hips', 'present'), smile=0.8, look=(0.3, 0.6)),
                monty(arms=pick('c3', 'shrug', 'down'), expr=pick('c3', 'curious', 'shock'), look=(-0.6, -0.8), turn=-0.2),
                ira(expr='curious', hold='diary', look=(0.6, -0.7), turn=0.3)])
uchhalo_shot(EP, 'c2', T, F, at)

NB, WB = (290, 1330), (790, 1330)   # the two baskets
SORT = [dict(kind='basket', x=NB[0], y=NB[1], s=1.6, label='NEEDS', col='#3aa26b'),
        dict(kind='basket', x=WB[0], y=WB[1], s=1.6, label='WANTS', col='#e0793e'),
        dict(kind='rice', x=540, y=930, s=1.4, to=(NB[0] - 70, NB[1] - 130, 3)),
        dict(kind='water', x=540, y=930, s=1.4, to=(NB[0] + 20, NB[1] - 150, 5)),
        dict(kind='toffee', x=540, y=930, s=1.5, to=(WB[0] - 50, WB[1] - 130, 7)),
        dict(kind='medicine', x=540, y=930, s=1.5, to=(NB[0] + 90, NB[1] - 130, 9)),
        dict(kind='game', x=540, y=930, s=1.5, to=(WB[0] + 60, WB[1] - 140, 11))]
board_shot(EP, 'sort', ['c4', 'i4', 'm6', 'i5', 'm7', 'i6', 'm8', 'i7', 'm9', 'i8', 'm10', 'c5'], T, SORT,
           [('c4', 'Needs'), ('c4', 'Wants'), ('i4', 'Rice'), ('m6', 'Need'), ('i5', 'water'), ('m7', 'Need'),
            ('i6', 'toffees'), ('m8', 'want'), ('i7', 'medicine'), ('m9', 'Need'), ('i8', 'game'), ('m10', 'Want')],
           title='Needs or wants?', music='wise', chav=dict(arms='present'))
SHOES = [dict(kind='shoe', x=540, y=930, s=3.6),
         dict(kind='sparkle', x=540, y=900, s=2.2, at=1),
         dict(kind='label', x=300, y=1230, s=1.3, txt='shoes: NEED', col='#dff5e6', fg='#1f6b3a', at=2),
         dict(kind='label', x=780, y=1230, s=1.3, txt='lights: WANT', col='#ffe9d6', fg='#b0561f', at=3)]
board_shot(EP, 'shoes', ['c6', 'm11', 'c7', 'm12', 'c8'], T, SHOES,
           [('c6', 'shoes'), ('c7', 'lights'), ('m12', 'shoes'), ('m12', 'lights')],
           title='A tricky one', chav=dict(arms='point_up'))
EP.shot('rule', lines=['i10', 'c9', 'm13', 'c10'], pre=0.2, post=0.4, **R, cam=move((440, 1300, 1.05), (460, 1260, 1.12)),
        actors=[chavanni(arms=pick('c9', 'point_up', 'hips'), smile=0.8),
                monty(arms=pick('m13', 'down', 'shrug'), expr=pick('m13', 'curious', 'worried'), look=(-0.6, -0.8), turn=-0.2),
                ira(expr='thinking', hold='diary', arms=pick('i10', 'write', 'down'), look=(0.6, -0.7), turn=0.3)])
CHOOSE = [dict(kind='watergun', x=290, y=900, s=1.4, cap='₹150', cap_dy=90),
          dict(kind='candy', x=680, y=900, s=1.4, cap='₹30', cap_dy=60),
          dict(kind='balloon', x=850, y=920, s=1.3, cap='₹20', cap_dy=55),
          dict(kind='ball', x=540, y=1300, s=2.0, cap='₹50', cap_dy=80)]
board_shot(EP, 'choose', ['m14'], T, CHOOSE,
           [('m14', 'water'), ('m14', 'Candy'), ('m14', 'balloon'), ('m14', 'ball')], title='₹60: choose one',
           cross=[(0, 1.2)], circle=[(3, 3.6)], chav=dict(arms='hips'))
EP.shot('theball', lines=['m15', 'i11'], pre=0.2, post=0.6, **R, music='triumph', sfx=[(at('m15', 1.4), 'ting')],
        cam=move((440, 1300, 1.05), (460, 1280, 1.12)),
        actors=[chavanni(arms='hips', smile=0.9),
                monty(arms=pick('i11', 'hold_up', 'cheer'), hold='ball', expr='joy', look=(-0.6, -0.8), turn=-0.2,
                      jump=bounce(0.3, 0.15, 6)),
                ira(arms=pick('i11', 'down', 'clap'), hold='diary', expr='joy', look=(0.6, -0.7), turn=0.3)])

# ================================================================ 4. the twist: the monsoon
RAIN = dict(set='room', balcony_tod='night', rain=1.0)
EP.shot('storm', lines=['nr5', 'm16'], pre=0.4, post=0.3, **RAIN, music='playful', fade=True,
        cam=move((760, 1100, 1.2), (560, 1300, 1.05)), sfx=[(0.5, 'thud'), (at('nr5', 2.0), 'splash')],
        actors=[monty(at=(420, 1880), arms=pick('m16', 'down', 'both_up'), hold='ball', expr=pick('m16', 'curious', 'joy'),
                      look=(0.8, -0.4), turn=0.4, jump=lambda tl, d: hop(tl, d) if tl > T('m16') else 0)])
EP.shot('rip', lines=['nr6', 'm17'], pre=0.2, post=0.4, **RAIN, cam=move((460, 1320, 1.2), (440, 1340, 1.32)),
        props_back=[('raincoat', lambda tl, d: 330 if tl < F('nr6', 0.75) else -900, 1700, 1.2),
                    ('raincoat_torn', lambda tl, d: 330 if tl >= F('nr6', 0.75) else -900, 1700, 1.2)],
        sfx=[(lambda: F('nr6', 0.72), 'screech')],
        actors=[monty(at=(560, 1880), arms=pick('m17', 'grip', 'cover_eyes'), expr=pick('m17', 'curious', 'shock'),
                      look=(-0.6, 0.2), turn=-0.3)])
EP.shot('newcoat', lines=['mu2', 'm18', 'mu3'], pre=0.2, post=0.4, **RAIN,
        cam=move((520, 1300, 1.05), (540, 1300, 1.1)), props_back=[('raincoat_torn', 330, 1720, 1.0)],
        actors=[mumma(at=(800, 1880), arms=pick('mu3', 'point_l', 'hips'), expr=pick('mu3', 'kind', 'smug'), look=(-0.7, -0.2)),
                monty(at=(580, 1880), arms=pick('m18', 'down', 'cheer'), expr=pick('m18', 'worried', 'joy'), look=(0.6, -0.3), turn=0.3),
                ira(at=(200, 1880), hold='diary', arms='down', expr='happy', look=(0.6, -0.3), turn=0.3)])
EP.shot('skygun', lines=['m19', 'd3'], pre=0.2, post=0.8, **RAIN, music='finale',
        cam=move((620, 1300, 1.05), (800, 1380, 1.5)), sfx=[(at('d3', 0.1), 'splash')],
        actors=[monty(at=(500, 1880), arms='point_r', expr='joy', look=(0.8, -0.4), turn=0.4),
                dheeru(smile=1.0, lids=0.3)])

# ================================================================ 5. heart to heart
EP.shot('heart', lines=['nr7'], pre=0.4, post=0.8, **H, music='wise', sky_tod='sunset',
        cam=move((540, 1200, 1.0), (540, 1150, 1.05)),
        actors=[mumma(at=(820, 1880), hold='bag', expr='kind', look=(-0.6, -0.2)),
                monty(at=(500, 1880), arms='hold_up', hold='ball', expr='kind', look=(0.2, 0.2), turn=0.1),
                ira(at=(220, 1880), hold='diary', expr='kind', look=(0.2, 0.2), turn=0.1)])

# ================================================================ 6. money words, 7. try it at home, 8. end
words_shot(EP, 'c12', [('NEED', 'we must have it, to live and be safe'), ('WANT', 'nice to have; we can live without it'),
                       ('CHOICE', 'money spent once is gone')], T, at)
EP.shot('try', lines=['i13'], pre=0.4, post=0.8, **R, fade=True, cam=move((400, 1340, 1.08), (420, 1300, 1.14)),
        actors=[chavanni(arms='hips', smile=0.9),
                ira(arms=lambda tl, d: 'up' if tl < F('i13', 0.2) else 'give', hold='diary', expr='joy', look=(0.6, -0.3), turn=0.3),
                monty(arms='hold_up', hold='ball', expr='joy', look=(-0.7, -0.3), turn=-0.2, jump=bounce(0.5, 0.15, 5))])
end_shot(EP, ['c13', 'cs'])

# The 2:59 Reel copy (MON_REEL=1) keeps the hook, the riddle and the main lesson: needs first, then one want.
REEL_CUT = ('rattle', 'rollout', 'rice', 'shoes', 'storm', 'rip', 'newcoat', 'skygun', 'heart', 'words', 'try')
REEL_LINES = dict(haat=['m1'], sort=['c4', 'i4', 'm6', 'i6', 'm8', 'i8', 'm10'], rule=['i10', 'c9'], prices=['i1', 'm3', 'i2'])
for _s in EP.shots:
    if _s.name in REEL_CUT:
        _s.reel = False
    if _s.name in REEL_LINES:
        _s.reel_lines = REEL_LINES[_s.name]
