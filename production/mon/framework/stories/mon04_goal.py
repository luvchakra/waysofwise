"""The Ways of Money, Season 1, Episode 4: The Gullak Goal (saving towards a goal week by week; save, spend and
share jars; sharing helps someone in need).
Plan: the Money channel's 01-series-plan.md, S1E4 (saving, setting goals, sharing), written in the series voice with the
storybook narrator, a cold open cliffhanger and the series intro (docs/rules/episodes.md). ElevenLabs voices.
Sums: Monty has ₹10 (episode 3); ₹30 pocket money a week = ₹20 save + ₹5 spend + ₹5 share; 10 + 20 x 7 = 150;
share tins after 7 weeks: 5 x 7 = 35 each; 35 + 35 + 30 = 100 for the new wheel."""
from mon.engine import *
from mon.staging import *
from mon.intro import series_intro

EP = Episode(
    id='mon04', title='The Gullak Goal', subtitle='The Ways of Money · Episode 4',
    nugget='Save a little, share a little, and watch your goal come true.',
    nugget_sub='Saving is keeping some money now for something later. A goal and a chart make it easier. Sharing helps others.',
    source='', tod='morning', rain=False, seed=34, tts='eleven',
    quotes=[("NFO Grades 1-2 handbook", "Savings · Setting Goals"),
            ("SCO International Finance Olympiad, Grade 3", "Saving, Sharing and Introduction to Value")])
EP.source_head = 'Find this in your Olympiad and school books'
EP.syllabus = True
T, F, pick, after, at = timers(EP)

EP.lines([
    # 1 cold open: night, the rolling pin
    ('nr1', 'narrator', "[curious]Late that night, when the whole house was asleep, Monty tiptoed into the kitchen... and came back with Mumma's rolling pin."),
    ('m1', 'monty', "[thinking]One water gun. A hundred and fifty rupees. And it's all inside Nani's gullak!"),
    ('i1', 'ira', "[shock]Monty! What are you doing with Mumma's belan?"),
    ('m2', 'monty', "[sure]Getting my money out. One bonk, and the water gun is mine!"),
    ('nr2', 'narrator', "[tense]Monty lifted the rolling pin high above Nani's old clay gullak. And inside, a small silver coin squeezed her eyes shut."),
    # 2 paise ki paheli
    ('i2', 'ira', "[curious]Today's riddle. The water gun costs a hundred and fifty rupees. Monty has ten. [question]How does he get the rest... without breaking anything?"),
    # 3 sikka uchhalo
    ('nr4', 'narrator', "[curious]Up on the shelf, Nani's old clay gullak began to rattle. Ting. Ting. Ting."),
    ('c1', 'chavanni', "[shock]Stop! Put that belan down! Nani filled this gullak one coin at a time, for thirty years. Nobody bonks my home!"),
    ('m3', 'monty', "[disappointed]But the water gun is a hundred and fifty rupees. And I want it now."),
    ('c2', 'chavanni', "[proud]Ab main chalti nahi... par sab jaanti hoon! Chalo, sikka uchhalo!"),
    ('c3', 'chavanni', "[kind]Saving means keeping some money aside today, for something you want later. And a goal makes saving fun. What's your goal, Monty?"),
    ('m4', 'monty', "[proud]The water gun! A hundred and fifty rupees!"),
    ('c4', 'chavanni', "[sure]Every Sunday, Papa gives you thirty rupees pocket money. So let's make three jars."),
    ('c5', 'chavanni', "[kind]Twenty rupees go in Save. Five rupees in Spend, for a little treat. And five rupees in Share, for someone who needs it."),
    ('m5', 'monty', "[question]Share? But that's MY money!"),
    ('c6', 'chavanni', "[smug]Wait and see."),
    ('i3', 'ira', "[thinking]Ten rupees now, and twenty more every week. Thirty, fifty, seventy... [joy]In seven weeks, a hundred and fifty!"),
    ('m6', 'monty', "[shock]SEVEN weeks? That's forever!"),
    ('d1', 'dheeru', "[kind]Seven... weeks... is... very... fast."),
    ('c7', 'chavanni', "[kind]Let's make a goal chart. Seven boxes. You colour one every Sunday."),
    ('nr5', 'narrator', "[kind]So every Sunday, Monty dropped twenty rupees into Save. Clink. He spent five on a toffee. And five went into his little Share tin."),
    ('m7', 'monty', "[worried]Week four. What if somebody else buys my water gun?"),
    ('i4', 'ira', "[kind]Then we'll find another one. Keep going, Monty."),
    # 4 the twist: Gopal Bhaiya's cart
    ('nr6', 'narrator', "[tense]Then, on the seventh Sunday... crack! Gopal Bhaiya's banana cart lost a wheel. Bananas rolled everywhere."),
    ('g1', 'gopal', "[worried]A new wheel costs a hundred rupees. Today I can't sell anything at all."),
    ('m8', 'monty', "[thinking]My Share tin! Five rupees every week, for seven weeks... [joy]thirty-five rupees!"),
    ('i5', 'ira', "[joy]Mine has thirty-five too!"),
    ('mu1', 'mumma', "[kind]And I'll add thirty. Thirty-five, thirty-five and thirty. That's a hundred rupees."),
    ('g2', 'gopal', "[joy]A new wheel! Monty, you saved my whole day!"),
    ('nr7', 'narrator', "[kind]And that evening, Monty coloured the seventh box on his chart. A hundred and fifty rupees, all saved by himself."),
    ('m9', 'monty', "[proud]My water gun! And it feels much better than breaking the gullak."),
    ('c8', 'chavanni', "[smug]The gullak feels better too."),
    # 5 heart to heart
    ('nr8', 'narrator', "[kind]Little one, saving is like planting a seed. You wait, a little every week, and one day it grows. And when you share, a little of it grows in somebody else's garden too."),
    # 6 money words
    ('c9', 'chavanni', "Money Words! Save: keeping money now, for later. Goal: the thing you are saving for. Share: giving some of your money to help someone."),
    # 7 try it at home
    ('i6', 'ira', "[excited]Make three jars at home: Save, Spend and Share. Draw a goal chart for something you want, and colour a box every time you save!"),
    # 8 end
    ('c10', 'chavanni', "[sure]Save a little, share a little, and watch your goal come true."),
    ('cs', 'chavanni', "[kind]Count it, save it, grow it. This was The Ways of Money."),
])

NIGHT = dict(set='room', balcony_tod='night')
# ================================================================ 1. cold open: the rolling pin
EP.shot('tiptoe', lines=['nr1', 'm1'], pre=0.8, post=0.3, music='tension', **NIGHT,
        cam=move((540, 1260, 1.0), (460, 1240, 1.12)), sfx=[(0.4, 'footsteps')],
        actors=[Actor('monty', 'walk', at=(1100, 1880), to=(560, 1880), move=(0.3, lambda: F('nr1', 0.9)), scale=1.0,
                      arms='down', hold='pin', expr='smug', look=(-0.7, -0.6), turn=-0.3)])
EP.shot('caught', lines=['i1', 'm2'], pre=0.2, post=0.3, **NIGHT, cam=move((420, 1300, 1.05), (440, 1280, 1.1)),
        actors=[monty(at=(560, 1880), arms=pick('m2', 'down', 'hips'), hold='pin', expr=pick('m2', 'shock', 'smug'),
                      look=(-0.7, -0.6), turn=-0.3),
                ira(at=(220, 1880), arms='point_r', hold='diary', expr='shock', look=(0.6, -0.3), turn=0.3)])
EP.shot('cliffhanger', lines=['nr2'], pre=0.3, post=1.2, **NIGHT, cam=move((460, 1200, 1.15), (440, 1040, 1.7)),
        sfx=[(at('nr2', -0.3, end=True), 'gulp')], rattle=lambda tl, d: 0.6 if tl > F('nr2', 0.7) else 0.0,
        actors=[monty(at=(560, 1880), arms='up', hold='pin', expr='smug', look=(-0.6, -0.9), turn=-0.3)])
series_intro(EP)

# ================================================================ 2. paise ki paheli
paheli_shot(EP, 'i2', ['Water gun ₹150.', 'Monty has ₹10.', 'How to get the rest,', 'without breaking anything?'], T)

# ================================================================ 3. sikka uchhalo
gullak_wakes(EP, 'nr4', 'c1', T, F)
EP.shot('now', lines=['m3'], pre=0.1, post=0.3, **R, cam=move((420, 1300, 1.05), (440, 1320, 1.12)),
        actors=[chavanni(arms='hips', smile=0.2, brows=-0.4, look=(0.3, 0.6)),
                monty(arms='shrug', hold='pin', expr='worried', look=(-0.6, -0.8), turn=-0.2),
                ira(expr='curious', hold='diary', look=(0.6, -0.7), turn=0.3)])
uchhalo_shot(EP, 'c2', T, F, at)
EP.shot('goal', lines=['c3', 'm4'], pre=0.2, post=0.3, **R, cam=move((440, 1300, 1.05), (460, 1280, 1.12)),
        actors=[chavanni(arms=pick('m4', 'present', 'hips'), smile=0.8),
                monty(arms=pick('m4', 'down', 'cheer'), expr=pick('m4', 'curious', 'joy'), look=(-0.6, -0.8), turn=-0.2,
                      jump=lambda tl, d: hop(tl, d) if tl > T('m4') else 0),
                ira(expr='happy', hold='diary', look=(0.6, -0.7), turn=0.3)])
JARS = [dict(kind='coin', x=540, y=780, s=2.4, val='30', cap='₹30 every Sunday', cap_dy=110),
        dict(kind='jar', x=230, y=1400, s=1.6, label='SAVE', fill=0.6, cap='₹20', cap_dy=50),
        dict(kind='jar', x=540, y=1400, s=1.6, label='SPEND', fill=0.25, col='#f6c625', cap='₹5', cap_dy=50),
        dict(kind='jar', x=850, y=1400, s=1.6, label='SHARE', fill=0.25, col='#ffa8d0', cap='₹5', cap_dy=50)]
board_shot(EP, 'jars', ['c4', 'c5', 'm5', 'c6'], T, JARS,
           [('c4', 'thirty'), ('c5', 'Save'), ('c5', 'Spend'), ('c5', 'Share')], title='Three jars', music='wise',
           chav=dict(arms='present'))
SUMS = [dict(kind='chart', x=540, y=820, s=1.7, done=lambda k: max(0.0, min(7.0, (k - 1) * 7.0))),
        dict(kind='text', x=540, y=1260, s=0.8, txt='₹10 + ₹20 x 7'),
        dict(kind='text', x=540, y=1420, s=1.0, txt='= ₹150', at=2)]
board_shot(EP, 'sums', ['i3', 'm6'], T, SUMS, [('i3', 'Ten'), ('i3', 'Thirty'), ('i3', 'hundred')],
           title='Seven Sundays', chav=dict(arms='hips'))
EP.shot('fast', lines=['d1'], pre=0.3, post=0.4, **R, cam=move(DHEERU_CAM, (820, 1400, 2.4)),
        actors=[dheeru(smile=0.7, lids=0.5)])
EP.shot('chart', lines=['c7'], pre=0.2, post=0.4, **R, cam=move((440, 1300, 1.05), (460, 1280, 1.1)),
        actors=[chavanni(arms='point_up', smile=0.8),
                monty(arms='shrug', expr='worried', look=(-0.6, -0.8), turn=-0.2),
                ira(expr='happy', hold='diary', look=(0.6, -0.7), turn=0.3)])
EP.shot('sundays', lines=['nr5'], pre=0.3, post=0.3, **R, music='playful', fade=True,
        cam=move((520, 1200, 1.05), (540, 1240, 1.1)),
        sfx=[(at('nr5', 2.2), 'ting'), (lambda: F('nr5', 0.5), 'pop'), (lambda: F('nr5', 0.85), 'ting')],
        props_back=[('goalchart', 300, 1350, 0.9), ('jar_save', 640, 1570, 0.8), ('tin_share', 860, 1560, 0.9)],
        actors=[monty(at=(500, 1880), arms='give', hold='coin10', expr='joy', look=(0.6, 0.2), turn=0.3)])
EP.shot('week4', lines=['m7', 'i4'], pre=0.2, post=0.4, **R, cam=move((420, 1300, 1.05), (440, 1280, 1.1)),
        props_back=[('goalchart', 300, 1350, 0.9)],
        actors=[monty(at=(520, 1880), arms=pick('i4', 'chin', 'down'), expr=pick('i4', 'worried', 'kind'),
                      look=(-0.6, -0.3), turn=-0.2),
                ira(at=(780, 1880), arms=pick('i4', 'down', 'offer'), hold='diary', expr='kind', look=(-0.6, -0.3), turn=-0.3)])

# ================================================================ 4. the twist: Gopal Bhaiya's cart
CRACK = lambda tl, d: smooth((tl - F('nr6', 0.3)) / 0.5)
EP.shot('crack', lines=['nr6', 'g1'], pre=0.4, post=0.3, **H, music='tension', fade=True, cart_broken=CRACK,
        cam=move((420, 1280, 1.1), (380, 1340, 1.2)), sfx=[(lambda: F('nr6', 0.3), 'thud'), (lambda: F('nr6', 0.5), 'boing')],
        actors=[gopal(at=(560, 1880), scale=0.95, arms=pick('g1', 'down', 'shrug'), expr='worried', look=(-0.6, 0.1), turn=-0.2)])
EP.shot('sharetin', lines=['m8', 'i5', 'mu1'], pre=0.2, post=0.3, **H, cart_broken=1.0,
        cam=move((560, 1300, 1.05), (580, 1300, 1.1)),
        actors=[gopal(at=(230, 1880), scale=0.95, arms='down', expr='worried', look=(0.6, 0.1), turn=0.3),
                monty(at=(470, 1880), arms=pick('m8', 'chin', 'give'), hold='tin', expr=pick('m8', 'thinking', 'joy'),
                      look=(-0.6, -0.2), turn=-0.2),
                ira(at=(680, 1880), arms=pick('i5', 'down', 'give'), hold='tin', expr='joy', look=(-0.6, -0.2), turn=-0.2),
                mumma(at=(880, 1880), arms=pick('mu1', 'down', 'give'), hold='note20', expr='kind', look=(-0.7, -0.2))])
EP.shot('fixed', lines=['g2'], pre=0.3, post=0.6, **H, music='triumph', cam=move((420, 1280, 1.05), (440, 1260, 1.12)),
        sfx=[(0.3, 'tada')],
        actors=[gopal(at=(300, 1880), scale=0.95, arms='cheer', expr='joy', look=(0.6, -0.1), turn=0.3,
                      jump=bounce(0.4, 0.15, 6)),
                monty(at=(560, 1880), arms='hips', expr='proud', look=(-0.6, -0.2), turn=-0.2),
                ira(at=(780, 1880), hold='diary', arms='clap', expr='joy', look=(-0.6, -0.2), turn=-0.2)])
EP.shot('seventh', lines=['nr7', 'm9', 'c8'], pre=0.4, post=0.6, **R, sky_tod='sunset', balcony_tod='sunset',
        cam=move((480, 1280, 1.05), (460, 1240, 1.12)), sfx=[(at('m9', 0.2), 'tada')],
        props_back=[('goalchart', 280, 1350, 0.9)],
        actors=[chavanni(arms='hips', smile=0.9),
                monty(at=(560, 1880), arms=pick('m9', 'write', 'hold_up'), hold=pick('m9', 'marker', 'watergun'),
                      expr='joy', look=(-0.6, -0.6), turn=-0.2, jump=lambda tl, d: hop(tl, d) if tl > T('m9') else 0),
                ira(at=(820, 1880), hold='diary', arms='clap', expr='joy', look=(-0.6, -0.4), turn=-0.3)])

# ================================================================ 5. heart to heart
EP.shot('heart', lines=['nr8'], pre=0.4, post=0.8, **H, music='wise', sky_tod='sunset',
        cam=move((540, 1200, 1.0), (540, 1150, 1.05)),
        actors=[gopal(at=(250, 1880), scale=0.95, arms='wave', wave=0.3, expr='happy', look=(0.5, -0.1), turn=0.2),
                monty(at=(520, 1880), arms='hold_up', hold='watergun', expr='kind', look=(0.2, 0.2), turn=0.1),
                ira(at=(800, 1880), hold='diary', expr='kind', look=(-0.2, 0.2), turn=-0.1)])

# ================================================================ 6. money words, 7. try it at home, 8. end
words_shot(EP, 'c9', [('SAVE', 'keeping money now, for later'), ('GOAL', 'the thing you are saving for'),
                      ('SHARE', 'giving some money to help someone')], T, at)
EP.shot('try', lines=['i6'], pre=0.4, post=0.8, **R, fade=True, cam=move((400, 1340, 1.08), (420, 1300, 1.14)),
        props_back=[('jar_save', 680, 1600, 0.6), ('jar_spend', 780, 1600, 0.6), ('jar_share', 880, 1600, 0.6)],
        actors=[chavanni(arms='hips', smile=0.9),
                ira(at=(220, 1880), arms=lambda tl, d: 'up' if tl < F('i6', 0.2) else 'give', hold='diary', expr='joy',
                    look=(0.6, -0.3), turn=0.3),
                monty(at=(420, 1880), arms='hold_up', hold='watergun', expr='joy', look=(-0.7, -0.3), turn=-0.2,
                      jump=bounce(0.5, 0.15, 5))])
end_shot(EP, ['c10', 'cs'])

# The 2:59 Reel copy (MON_REEL=1) keeps the hook, the riddle, the jars and the sum, and the sharing twist.
REEL_CUT = ('rattle', 'now', 'goal', 'fast', 'chart', 'week4', 'fixed', 'heart', 'words', 'try')
REEL_LINES = dict(tiptoe=['nr1'], caught=['i1'], jars=['c4', 'c5'], sharetin=['m8', 'mu1'], seventh=['nr7', 'm9'])
for _s in EP.shots:
    if _s.name in REEL_CUT:
        _s.reel = False
    if _s.name in REEL_LINES:
        _s.reel_lines = REEL_LINES[_s.name]
