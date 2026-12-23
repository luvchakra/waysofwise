"""The Ways of Money, Season 1, Episode 10: Dheeru's Slow Fortune (season finale: small savings grow over time;
ten rupees a week for a year; a first taste of interest; money that "doubles fast" is a story, not saving).
Plan: the Money channel's 01-series-plan.md, S1E10, with the storybook narrator, a cold open cliffhanger and the
series intro (docs/rules/episodes.md). ElevenLabs voices.
Sums: 10 x 52 = 520 rupees in a year; the bat costs 500, so 20 is left; a year in the bank at about 3 percent
adds about 15 to 520 (said as "about")."""
from mon.engine import *
from mon.staging import *
from mon.intro import series_intro

EP = Episode(
    id='mon10', title="The Snail Who Grew a Fortune", subtitle='The Ways of Money · Episode 10',
    nugget="Slow, slow, slow... whoa, look how much!",
    nugget_sub='Ten rupees a week becomes five hundred and twenty in a year. Real saving grows slowly, and that is fine.',
    source='', tod='morning', rain=False, seed=40, tts='eleven',
    quotes=[("NFO Grade 5, Unit 4", "Building Blocks: saving over time"),
            ("SCO International Finance Olympiad, Grade 4", "Banking Basics and Introduction to Interest")])
EP.source_head = 'Find this in your Olympiad and school books'
EP.syllabus = True
EP.season_thanks = 'Thank you for saving with Chavanni, Ira and Monty.'
T, F, pick, after, at = timers(EP)

EP.lines([
    # 1 cold open: saving doesn't work!
    ('nr1', 'narrator', "[kind]Monty wanted a cricket bat from the Sunday haat. It cost five hundred rupees. Monty had... ten."),
    ('m1', 'monty', "[proud]I'll save! Ten rupees in the gullak. There!"),
    ('nr2', 'narrator', "[curious]One hour later, Monty checked the gullak."),
    ('m2', 'monty', "[shock]Still ten rupees? Saving doesn't work! I'm spending it all on toffees!"),
    ('d1', 'dheeru', "[kind]Wait... a... year."),
    ('nr3', 'narrator', "[tense]Was Monty right? Is saving too slow to matter? Or did slow little Dheeru know a secret?"),
    # 2 paise ki paheli
    ('i1', 'ira', "[curious]Today's riddle. Monty saves ten rupees every week. [question]How much will he have after one whole year?"),
    # 3 sikka uchhalo
    ('nr4', 'narrator', "[curious]Up on the shelf, Nani's old clay gullak began to rattle. Ting. Ting. Ting."),
    ('c1', 'chavanni', "[curious]Too slow? In nineteen ninety-one, I sat in a gullak for three whole years. When they opened it, I had hundreds of new friends! Let's find out."),
    ('c2', 'chavanni', "[proud]Ab main chalti nahi... par sab jaanti hoon! Chalo, sikka uchhalo!"),
    ('c3', 'chavanni', "[kind]A year has fifty-two weeks. Ten rupees every week is ten, fifty-two times."),
    ('i2', 'ira', "[thinking]Ten times fifty-two... is five hundred and twenty rupees!"),
    ('m3', 'monty', "[shock]Five hundred and twenty? That's more than the bat!"),
    ('c4', 'chavanni', "[sure]And if it sits in the bank for a year, the bank adds a little extra, called interest. On five hundred and twenty rupees, about fifteen rupees more."),
    ('m4', 'monty', "[question]Can't we make it double by tomorrow?"),
    ('c5', 'chavanni', "[smug]If anyone promises your money will double fast, that's a story, not saving. Real money grows slowly. Like Dheeru."),
    ('d2', 'dheeru', "[kind]Slowly... is... still... growing."),
    # 4 the twist: one year later
    ('nr5', 'narrator', "[kind]So every Sunday, Monty put ten rupees in the gullak. Some weeks he wanted toffees. He saved anyway. And a whole year went by."),
    ('m5', 'monty', "[excited]Five hundred and twenty rupees! The bat is five hundred, and I still have twenty left!"),
    ('i3', 'ira', "[joy]Monty, you did it!"),
    ('d3', 'dheeru', "[proud]Told... you. My... house... is... fully... paid... too."),
    # 5 heart to heart
    ('nr7', 'narrator', "[kind]Little one, a small coin saved every week grows into something big. It feels slow, but slow is how saving works. And if someone ever promises to make your money grow very fast, ask a grown-up first."),
    # 6 money words
    ('c6', 'chavanni', "Money Words! Saving: keeping some money now, for later. Interest: the little extra a bank adds to your savings. Patience: waiting while something good grows."),
    # 7 try it at home
    ('i4', 'ira', "[excited]Draw a saving chart with fifty-two boxes. Colour one box every week you save. How many can you fill?"),
    # 8 end
    ('c7', 'chavanni', "[sure]Save a little every week, and let it grow."),
    ('cs', 'chavanni', "[kind]Count it, save it, grow it. This was The Ways of Money."),
])

# ================================================================ 1. cold open: saving doesn't work!
EP.shot('want', lines=['nr1'], pre=0.8, post=0.3, music='playful', **H, cam=move((540, 1240, 1.0), (520, 1300, 1.08)),
        sfx=[(0.3, 'footsteps')],
        actors=[monty(at=(520, 1880), arms='hips', hold='coin10', expr='curious', look=(0.2, -0.5), turn=0.1)])
EP.shot('save', lines=['m1', 'nr2', 'm2'], pre=0.2, post=0.3, **R, cam=move(ROOM_WIDE, (480, 1240, 1.12)),
        sfx=[(at('m1', 1.2), 'ting')],
        actors=[monty(arms=lambda tl, d: 'both_up' if tl > T('m2') else ('down' if tl > T('m1', 1.4) else 'coin_up'), hold=pick('m1', 'coin10', None, dt=1.4),
                      expr=pick('m2', 'proud', 'shock'), look=(-0.4, -0.7), turn=-0.1,
                      jump=lambda tl, d: hop(tl, d) if tl > T('m2') else 0)])
EP.shot('wait', lines=['d1'], pre=0.3, post=0.5, **R, cam=move(DHEERU_CAM, (820, 1400, 2.4)),
        actors=[dheeru(smile=0.7, lids=0.5)])
EP.shot('cliffhanger', lines=['nr3'], pre=0.3, post=1.2, music='tension', **R, balcony_tod='dusk',
        cam=move(ROOM_WIDE, (800, 1380, 1.9)), sfx=[(at('nr3', -0.4, end=True), 'gulp')],
        actors=[dheeru(smile=0.8, lids=0.6)])
series_intro(EP)

# ================================================================ 2. paise ki paheli
paheli_shot(EP, 'i1', ['₹10 every week.', 'One whole year.', 'How much will', 'Monty have?'], T)

# ================================================================ 3. sikka uchhalo
gullak_wakes(EP, 'nr4', 'c1', T, F)
uchhalo_shot(EP, 'c2', T, F, at)
YEAR = [dict(kind='coin', x=540, y=820, s=1.8, val='10'),
        dict(kind='text', x=540, y=1030, s=1.0, txt='× 52 weeks'),
        dict(kind='text', x=540, y=1240, s=1.3, txt='= ₹520', col='#a8f0b8')]
for i, it in enumerate(YEAR):
    it['at'] = i
board_shot(EP, 'year', ['c3', 'i2', 'm3'], T, YEAR, [('c3', 'Ten rupees'), ('c3', 'fifty-two'), ('i2', 'five hundred')],
           title='A year of saving', music='wise', chav=dict(arms='present'))
GROW = [dict(kind='bank', x=540, y=1000, s=0.9),
        dict(kind='text', x=540, y=1220, s=0.9, txt='₹520 + about ₹15', col='#ffe9a0'),
        dict(kind='text', x=470, y=1360, s=0.6, txt='Doubles fast? A story!', col='#ffb0a8')]
for i, it in enumerate(GROW):
    it['at'] = i
board_shot(EP, 'grow', ['c4', 'm4', 'c5'], T, GROW, [('c4', 'bank'), ('c4', 'about fifteen'), ('c5', 'double')],
           title='Slow and steady', chav=dict(arms='hips'))
EP.shot('slowly', lines=['d2'], pre=0.3, post=0.5, **R, cam=move(DHEERU_CAM, (820, 1400, 2.4)),
        actors=[dheeru(smile=0.9, lids=0.4)])

# ================================================================ 4. the twist: one year later
EP.shot('sundays', lines=['nr5'], pre=0.3, post=0.3, **R, music='playful', cam=move(ROOM_WIDE, (420, 1100, 1.3)),
        sfx=[(lambda: F('nr5', 0.15), 'ting'), (lambda: F('nr5', 0.5), 'ting'), (lambda: F('nr5', 0.85), 'ting')],
        actors=[chavanni(arms='hips', smile=0.9),
                monty(arms=lambda tl, d: 'coin_up' if (tl * 0.8) % 2 < 1 else 'down', hold='coin10', expr='proud',
                      look=(-0.4, -0.7), turn=-0.1)])
EP.shot('bat', lines=['m5', 'i3'], pre=0.3, post=0.4, **H, music='finale', cam=move((520, 1240, 1.0), (520, 1270, 1.06)),
        sfx=[(at('m5', 0.2), 'tada')],
        actors=[monty(at=(640, 1880), arms='hold_up', hold='cricket_bat', expr='joy', look=(-0.5, -0.3), turn=-0.2,
                      jump=lambda tl, d: hop(tl, d) if tl < T('i3') else 0),
                ira(at=(280, 1880), hold='diary', arms=pick('i3', 'hips', 'cheer'), expr='joy', look=(0.6, -0.3), turn=0.3)])
EP.shot('toldyou', lines=['d3'], pre=0.3, post=0.6, **R, cam=move(DHEERU_CAM, (820, 1400, 2.4)),
        actors=[dheeru(smile=1.0, lids=0.3)])

# ================================================================ 5. heart to heart
EP.shot('heart', lines=['nr7'], pre=0.4, post=0.8, **R, music='wise', balcony_tod='sunset',
        cam=move((520, 1260, 1.0), (520, 1220, 1.05)),
        actors=[chavanni(arms='hips', smile=0.9),
                ira(hold='diary', expr='kind', look=(0.4, -0.7), turn=0.2),
                monty(arms='down', hold='cricket_bat', expr='kind', look=(0.3, -0.8), turn=0.1)])

# ================================================================ 6. money words, 7. try it at home, 8. end
words_shot(EP, 'c6', [('SAVING', 'keeping some money for later'), ('INTEREST', 'the little extra a bank adds'),
                      ('PATIENCE', 'waiting while something grows')], T, at)
EP.shot('try', lines=['i4'], pre=0.4, post=0.8, **R, fade=True, cam=move((400, 1340, 1.08), (420, 1300, 1.14)),
        actors=[chavanni(arms='hips', smile=0.9),
                ira(arms=lambda tl, d: 'up' if tl < F('i4', 0.2) else 'write', hold='marker', expr='joy', look=(0.6, -0.3), turn=0.3),
                monty(arms='coin_up', hold='coin10', expr='joy', look=(-0.7, -0.3), turn=-0.2, jump=bounce(0.5, 0.15, 5))])
end_shot(EP, ['c7', 'cs'])

# The 2:59 Reel copy (MON_REEL=1) keeps the hook, the riddle, the year of saving, Dheeru and the bat.
REEL_CUT = ('rattle', 'rollout', 'uchhalo', 'heart', 'words', 'try')
REEL_LINES = dict()
for _s in EP.shots:
    if _s.name in REEL_CUT:
        _s.reel = False
    if _s.name in REEL_LINES:
        _s.reel_lines = REEL_LINES[_s.name]
