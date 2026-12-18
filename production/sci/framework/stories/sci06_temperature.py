"""The Ways of Science, Season 1, Episode 6: Hot Hand, Cold Hand (temperature and thermometers).
Script: production/sci/SEASON1.md (2026-12-18)."""
import math
from sci.engine import *
from sci.kit import *

EP = Episode(
    id='sci06', title='Hot Hand, Cold Hand', subtitle='The Ways of Science · Episode 6',
    nugget="Your skin can be fooled. A thermometer can't.",
    nugget_sub='Temperature tells how hot or cold something is. We measure it in degrees Celsius.',
    source='', tod='morning', rain=False, seed=16)
bind(EP)
school(EP, ("Class 6 Science · Curiosity", "Chapter 7: Temperature and its Measurement"))
EP.poster_t = 5.0

EP.lines([
    # 1 cold open
    ('g1', 'gappu', "[shock]Aai! The bath water is freezing!"),
    ('m1', 'mili', "[surprised]It's not, Gappu! I just felt it. It's warm."),
    ('g2', 'gappu', "[upset]It's freezing! My hand says so!"),
    ('a1', 'aai', "[kind]Gappu... were you playing with the ice tray again?"),
    # 2 kyun
    ('m2', 'mili', "[curious]Question number six. Kyun does the same water feel cold to Gappu, and warm to me?"),
    # 3 wall's-eye view
    ('c1', 'chipku', "[joy]Arre! The great bath water fight. Let's settle it like scientists. Three bowls, please."),
    ('c2', 'chipku', "[sure]One bowl of warm water. Warm, not hot. One of tap water. One with ice. Gappu: one hand in warm, one hand in ice water. Count to thirty."),
    ('g3', 'gappu', "[scared]One... two... my hand is turning into kulfi..."),
    ('c3', 'chipku', "Now put both hands in the middle bowl. Together."),
    ('g4', 'gappu', "[shock]Whoa! This hand says hot! This hand says cold! It's the same water!"),
    ('d1', 'dabba', "Fact loaded. Skin feels change, not the real temperature. Skin can be fooled."),
    ('m3', 'mili', "[thinking]So to really know how hot something is, we need something that can't be fooled."),
    ('d2', 'dabba', "A thermometer. It measures temperature in degrees Celsius."),
    ('c4', 'chipku', "[sure]Pure water freezes at zero degrees Celsius. And it boils at one hundred."),
    ('a2', 'aai', "[kind]And this thermometer is for people. Open your mouth, Gappu."),
    ('d3', 'dabba', "Reading: thirty-seven degrees. Gappu is normal."),
    ('g5', 'gappu', "[proud]I'm normal!"),
    ('m4', 'mili', "[smug]First time ever."),
    ('a3', 'aai', "[kind]Mili. [sure]Remember: this one is only for checking a person's temperature. For hot water, we use a lab thermometer."),
    # 4 the twist
    ('g6', 'gappu', "[question]Chipku, what's your temperature?"),
    ('c5', 'chipku', "[sarcastic]Depends on the weather, beta."),
    ('m5', 'mili', "[surprised]What? Ours stays about the same, even in winter!"),
    ('c6', 'chipku', "[sure]Your body makes its own heat. Mine doesn't. When the room is cold, I'm cold. So I sit near the tube light, and I warm up."),
    ('d4', 'dabba', "Fact loaded. Lizards, snakes and fish take their warmth from around them. That is why Chipku loves the tube light."),
    ('c7', 'chipku', "[proud]My personal sun."),
    ('g7', 'gappu', "[question]And in winter?"),
    ('c8', 'chipku', "[disappointed]In winter I hide in a warm crack, and move very, very slowly. Don't judge."),
    # 5 wonder words
    ('d5', 'dabba', "Wonder Words! Temperature: how hot or cold something is. Thermometer: the tool that measures it. Degree Celsius: the unit we use, written with a small circle and a C."),
    # 6 try it at home
    ('m6', 'mili', "[excited]Try it at home! Do the three-bowl test with a grown-up. Warm water, never hot. Then write in your Kyun Diary which hand got fooled!"),
    ('a4', 'aai', "[kind]And then, Gappu: bath."),
    ('g8', 'gappu', "[upset]Noooo!"),
    # 7 end
    ('c9', 'chipku', "[sure]Your skin can be fooled. A thermometer can't. [kind]Stay curious. This was The Ways of Science."),
])

T_ = dict(set='table')
BOWLS = [('bowls3', 540, 1200, 1.0)]

# ================================================================ 1. cold open
EP.shot('freezing', lines=['g1', 'm1', 'g2'], pre=0.8, post=0.3, music='playful', **K, cam=move((480, 1300, 1.1), (470, 1380, 1.25)),
        props_front=[('bucket', 470, 1890, 0.8, dict(steam=1.0))],
        actors=[gappu(at=(620, 1885), arms=pick('g2', 'up', 'fist'), expr=pick('g2', 'shock', 'angry'), look=(-0.7, 0.3), turn=-0.3,
                      shake=lambda tl, d: 0.3 if tl < 1.0 else 0),
                mili(at=(260, 1872), arms=pick('m1', 'down', 'hips'), expr=pick('m1', 'curious', 'smug'), look=(0.6, 0.2))])
EP.shot('ice_tray', lines=['a1'], pre=0.3, post=0.6, **K, cam=move((700, 1440, 1.3), (720, 1460, 1.4)),
        actors=[aai(at=(860, 1872), arms='hips', look=(-0.8, 0.1)),
                gappu(at=(620, 1885), hold='ice', arms='give', expr='worried', look=(0.8, -0.4), turn=0.3)])

# ================================================================ 2. kyun?
diary('diary', 'm2', ('Q6. Kyun does the same', 'water feel cold to Gappu', 'and warm to me?'), 'bowls')
EP.shot('title', dur=6.8, music='intro', **K, cam=move((540, 1120, 1.0), (540, 1220, 1.08)),
        props_front=[('bucket', 140, 1890, 0.7)],
        actors=[dabba(look=(-0.3, -0.4)), gappu(hold='ice', arms='give', expr='curious', look=(0.2, -0.8)),
                mili(arms='book', book=True, expr='curious', look=(0.2, -0.8))])

# ================================================================ 3. the three-bowl test
EP.shot('chipku_in', lines=['c1'], pre=1.2, post=0.4, music='reveal', **K, sfx=[(0.3, 'tap'), (0.6, 'tap')],
        cam=move((860, 420, 2.0), ON_CH, 0, 1.4),
        actors=[Actor('chipku', 'wall', at=(860, 300), to=CH, move=(0.2, 1.2), scale=0.62, walk=ease(1, 0, 1.0, 1.3),
                      look=(0, 0.5), smile=0.7, brows=0.4)])
EP.shot('bowls', lines=['c2'], pre=0.3, post=0.3, **T_, cam=fixed(*TABLE),
        props_back=BOWLS, actors=[chipku_t(smile=0.6)])
EP.shot('kulfi', lines=['g3'], pre=0.3, post=0.4, **T_, cam=fixed(470, 1110, 1.35), props_back=BOWLS,
        actors=[gappu_t(expr='worried', arms='grip', shake=0.25, look=(-0.6, 0.3))])
EP.shot('thirty', dur=1.8, **T_, card='...twenty-nine, thirty!', cam=fixed(*TABLE), props_back=BOWLS, sfx=[(0.3, 'whoosh')])
EP.shot('middle', lines=['c3', 'g4'], pre=0.2, post=0.5, **T_, cam=fixed(470, 1110, 1.35), props_back=BOWLS,
        sfx=[(at('g4', -0.2), 'splash')],
        actors=[gappu_t(expr=pick('g4', 'curious', 'shock'), arms=pick('g4', 'down', 'up'), look=(-0.6, 0.3),
                        jump=lambda tl, d: 0.2 if T('g4') < tl < T('g4', 0.5) else 0)])
screen('fooled', ['d1'], mode=pick('d1', 'eyes', 'big', 1.2), eyes='wide', big=('YOUR SKIN', 'FOOLED!', 'it feels change, not temperature'),
       sfx=[(at('d1', 1.2), 'boing')])
EP.shot('cant_fool', lines=['m3'], pre=0.2, post=0.3, **K, cam=move(KIDS, (400, 1440, 1.5)),
        actors=[dabba(look=(-0.6, -0.1)), gappu(at=(560, 1885), expr='curious', look=(-0.6, -0.3), turn=-0.2),
                mili(arms='chin', expr='thinking', look=(0.5, -0.4))])
EP.shot('celsius', lines=['d2', 'c4'], pre=0.3, post=0.5, **T_, cam=fixed(540, 960, 1.05), sfx=[(at('d2'), 'ding')],
        props_back=[('thermo', 540, 1140, 1.3,
                     dict(reading=lambda tl, d: 25 if tl < T('c4', 1.0) else (lerp(25, 0, smooth((tl - T('c4', 1.0)) / 1.0))
                                                                              if tl < T('c4', 3.0) else lerp(0, 100, smooth((tl - T('c4', 3.0)) / 1.6)))))],
        actors=[chipku_t(smile=0.6)])
EP.shot('clinical', lines=['a2'], pre=0.3, post=1.6, **K, cam=move((700, 1440, 1.3), (720, 1420, 1.45)),
        sfx=[(at('a2', 1.0, end=True), 'blip')],
        actors=[aai(at=(860, 1872), hold='thermo', arms='give', look=(-0.8, 0.1)),
                gappu(at=(640, 1885), expr=pick('a2', 'curious', 'shock', 2.6), look=(0.8, -0.4), turn=0.3)])
screen('normal', ['d3', 'g5', 'm4'], mode=pick('d3', 'eyes', 'big', 0.6), eyes='happy', big=('GAPPU', '37.0 °C', 'normal'),
       sfx=[(at('d3', 0.6), 'ding')])
EP.shot('lab_one', lines=['a3'], pre=0.3, post=0.5, **K, cam=move((540, 1300, 1.1), (580, 1340, 1.18)),
        actors=[aai(at=(860, 1872), hold='thermo', arms='give', look=(-0.8, 0.1), expr='kind'),
                dabba(at=(660, 1885), eyes='happy', look=(0.4, -0.4)),
                gappu(at=(470, 1890), arms='cheer', expr='proud', look=(0.6, -0.3)),
                mili(at=(230, 1880), arms='cover_eyes', expr='joy', look=(0.6, 0.2))])

# ================================================================ 4. the twist: a cold-blooded gecko
EP.shot('your_temp', lines=['g6', 'c5', 'm5'], pre=0.3, post=0.3, **K, cam=move((480, 1200, 1.0), (560, 1040, 1.2)),
        actors=[chipku(smile=pick('c5', 0.4, 0.7)), dabba(look=(-0.4, -0.6)),
                gappu(at=(480, 1885), expr='curious', arms='point_up', look=(0.4, -0.9)),
                mili(at=(220, 1872), expr=pick('m5', 'curious', 'shock'), look=(0.6, -0.6))])
EP.shot('tube', lines=['c6'], pre=0.3, post=0.4, **K, music='calm',
        cam=move(ON_CH, (CH[0] - 60, CH[1] - 40, 2.4), 0, 4.0),
        actors=[Actor('chipku', 'wall', at=CH, to=(CH[0] - 120, CH[1] - 80), move=(lambda: T('c6', 3.6), lambda: T('c6', 5.4)),
                      scale=0.62, walk=lambda tl, d: 1.0 if T('c6', 3.6) < tl < T('c6', 5.4) else 0.0,
                      smile=lambda tl, d: 0.4 if tl < T('c6', 5.4) else 0.9, look=(0, 0.5))])
screen('cold_blood', ['d4'], mode='checks', music='playful',
       checks=lambda tl, d: checks('WARM FROM INSIDE?', [('People', 1), ('Cats, dogs, birds', 1), ('Lizards, snakes', 0), ('Fish', 0)],
                                   k=max(0, (tl - T('d4', 0.6)) / 1.0)))
EP.shot('sun', lines=['c7', 'g7', 'c8'], pre=0.3, post=0.6, **K,
        cam=move((CH[0] - 120, CH[1] - 40, 2.4), (700, 1000, 1.3), lambda: T('g7') - 0.6, lambda: T('g7') + 0.4),
        actors=[chipku(at=(CH[0] - 120, CH[1] - 80), smile=pick('c8', 0.9, 0.2), brows=pick('c8', 0.2, 0.7)),
                gappu(at=(560, 1885), expr='curious', look=(0.6, -0.9)),
                dabba(look=(-0.3, -0.7))])

# ================================================================ 5-7
words('d5', [('TEMPERATURE', 'how hot or cold something is'), ('THERMOMETER', 'the tool that measures temperature'),
             ('DEGREE CELSIUS', 'the unit we use, written °C')])
EP.shot('try', lines=['m6', 'a4', 'g8'], pre=0.4, post=0.8, **K, fade=True, cam=move((540, 1240, 1.05), (560, 1300, 1.12)),
        props_front=[('bucket', 760, 1900, 0.7)],
        actors=[aai(arms=pick('a4', 'down', 'point_r'), look=(-0.7, -0.1)),
                dabba(at=(640, 1885), eyes='happy', look=(-0.5, -0.4)),
                gappu(at=(470, 1890), arms=pick('g8', 'down', 'up'), expr=pick('g8', 'happy', 'worried'), look=(0.6, -0.3),
                      shake=lambda tl, d: 0.3 if tl > T('g8') else 0),
                mili(at=(230, 1880), arms='book', book=True, expr='happy', look=(0.6, 0.2))])
end('c9')
