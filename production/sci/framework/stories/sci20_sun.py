"""The Ways of Science, Intermediate, Episode 10 (sci20): Who Switches Off the Sun? (day and night, seasons, eclipses).
The last episode of Intermediate."""
from sci.engine import *
from sci.kit2 import *
from sci.kit2 import _shot

EP = Episode(
    id='sci20', title='Who Switches Off the Sun?', subtitle='The Ways of Science · Intermediate 10',
    nugget="Nobody! We're on a giant merry-go-round.",
    nugget_sub='The Earth spins once a day, and goes around the Sun once a year.',
    source='', tod='sunset', rain=False, seed=40, title_hold=2.4)
bind(EP)
school(EP, ('Class 7 Science · Curiosity', 'Chapter 12: Earth, Moon, and the Sun'))
EP.season_thanks = 'Thank you for asking Why with Mili, Gappu, Chipku and Dabba.'
EP.season_next = 'Stay curious. See you in {n}.'
EP.poster_t = 5.0

EP.lines([
    ('n1', 'narrator', "It was the best game of cricket ever. Gappu needed just one more run. And then, it got dark."),
    ('g1', 'gappu', "[upset]Not fair! Who switched off the Sun?"),
    ('a1', 'aai', "[kind]Bedtime, champion. The Sun has gone."),
    ('g2', 'gappu', "Gone WHERE? Who took it?"),
    ('c0', 'chipku', "[smug]The Sun didn't go anywhere, beta. [curious]Somebody else moved. And it was you."),
    ('m1', 'mili', "[curious]The last question of this diary! Where does the Sun go at night?"),
    ('g3', 'gappu', "Me? I'm standing still!"),
    ('c1', 'chipku', "[joy]You're standing on a ball. And that ball is spinning! See the red pin? That's Gulmohar Society."),
    ('m2', 'mili', "Now we're facing the Sun. It's day. And now we're turning away... it's night!"),
    ('d1', 'dabba', "One full spin takes twenty-four hours. That is one day."),
    ('g4', 'gappu', "So when we go to sleep, somebody else is having breakfast!"),
    ('n2', 'narrator', "Isn't that a nice thought? Somewhere, right now, a child is just waking up."),
    ('x1', 'dabba', "The Earth turns from west to east. So in India, the Sun reaches Arunachal Pradesh first. In Gujarat, children are still asleep, for almost two more hours."),
    ('x2', 'gappu', "[joy]I want to live in Gujarat!"),
    ('g5', 'gappu', "[question]But why don't I feel dizzy?"),
    ('c2', 'chipku', "Because everything spins with you, smoothly. The house, the air, even your laddoo."),
    ('n3', 'narrator', "But the Earth has another trick. While it spins, it also travels."),
    ('d2', 'dabba', "Around the Sun. One trip takes three hundred and sixty-five days, and about six hours."),
    ('m3', 'mili', "[joy]So every birthday, I've gone around the Sun one more time!"),
    ('g6', 'gappu', "I've done six trips. [proud]I'm a space traveller!"),
    ('c3', 'chipku', "And the Earth leans a little to one side. When our side leans towards the Sun, we get summer. When it leans away, winter."),
    ('x3', 'mili', "So when it's winter here, it's summer in Australia! Children there go to the beach in December."),
    ('x4', 'gappu', "[surprised]And in June, they wear sweaters?"),
    ('x5', 'chipku', "[sure]Same Sun, same day, other side of the ball."),
    ('n4', 'narrator', "And sometimes, very rarely, the Sun really does go dark. In the middle of the day!"),
    ('g7', 'gappu', "[shock]Somebody took a bite out of it!"),
    ('c4', 'chipku', "[sure]That's the Moon, passing right in front. Its shadow falls on us. A solar eclipse."),
    ('m4', 'mili', "Just like Chipku's shadow on the kitchen wall. Only much, much bigger!"),
    ('x6', 'mili', "Can the Earth make a shadow on the Moon too?"),
    ('x7', 'chipku', "[joy]Oh yes! That's a lunar eclipse. The Earth comes in between, and the full Moon turns dark, and coppery red. That one is safe to watch with your own eyes."),
    ('x8', 'dabba', "India has a spacecraft that watches the Sun, day and night. Its name is Aditya L-One."),
    ('x9', 'gappu', "[proud]Tell it to say hello from Gappu."),
    ('a2', 'aai', "[worried]And never look at the Sun, eclipse or no eclipse. It can hurt your eyes forever. Use special eclipse glasses, with a grown-up."),
    ('d3', 'dabba', "Rotation: the Earth spinning on itself. Revolution: the Earth going around the Sun. Eclipse: when one of them blocks the light."),
    ('m5', 'mili', "Take a ball, and stick on a dot for your home. Shine a torch on it in a dark room, and turn it slowly. When is it morning?"),
    ('n5', 'narrator', "[kind]Some days feel dark. But the Sun is always there, little one, even when you can't see it. Your morning is already on its way."),
    ('c5', 'chipku', "[sure]The Sun never sleeps. We just turn around."),
] + COMMON)

SUNSET = dict(set='terrace', tod='sunset', board=0.0)
SUNL = [('sun', 60, 700, 1.5)]
sp = lambda lid, a, b, span, dt=0.0: after(lid, a, b, dt, span)

tr('cricket', ['n1', 'g1'], [('sun_sink', 725, lambda tl, d: 440 + 330 * smooth(tl / max(T('n1', 0, end=True), 1)), 1.0)],
   [t_gappu(pick('g1', 'cheer', 'up'), pick('g1', 'joy', 'worried')), t_mili('clap', pick('g1', 'joy', 'curious')), t_dabba('happy')], base=SUNSET, music='playful', sfx=[(at('g1', -0.1), 'slide_down')])
tr('gone', ['a1', 'g2'], [('stars', 0, 0, 1.0)], [aai(at=(850, 1790), scale=1.0, arms='offer', expr='kind', look=(-0.6, 0)), t_gappu(pick('g2', 'down', 'shrug'), 'worried', x=560), t_mili('down', 'curious', x=300)], base=NIGHT)
_g = lambda spin, size=1.45, **k: [('sun', 40, 900, 1.6)] + [('globe', 560, 900, size, dict(spin=spin, **k))]
_shot('cliffhanger', ['c0'], **SPACE, cam=move((540, 960, 1.0), (560, 900, 1.35)), props_back=_g(lambda tl, d: -0.2 + 0.04 * tl), music='none', post=1.0, sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_up')])
series_intro()
title([t_dabba(), t_gappu('chin', 'curious'), t_mili('book', 'curious', book=True)], base=NIGHT, props=[('stars', 0, 0, 1.0)])
diary('diary', 'm1', ('Where does the Sun', 'go at night?'), 'globe', sfx_n=2)
tr('ball', ['g3', 'c1'], [('stars', 0, 0, 1.0)], [t_chipku(smile=0.8), t_gappu(pick('c1', 'hips', 'shrug'), pick('c1', 'smug', 'shock', 2.0), x=560), t_mili('down', 'curious', x=300)], base=NIGHT, music='reveal')
_shot('spin', ['m2', 'd1', 'g4', 'n2'], **SPACE, cam=fixed(540, 960, 1.0), props_back=_g(lambda tl, d: lerp(-0.2, 0.2, smooth((tl - T('m2', 1.8)) / 3.0)) if tl < T('d1', -0.1) else 0.2 + 1.0 * (tl - T('d1', -0.1)) / max(d - T('d1', -0.1), 1)),
      music='discovery', sfx=[(at('m2', 1.8), 'whir'), (at('d1', 0.2), 'ding')])
_shot('east', ['x1'], **SPACE, cam=fixed(540, 960, 1.0), props_back=_g(lambda tl, d: -0.3 + 0.3 * tl / d), music='none', sfx=[(at('x1', 0.2), 'ding')])
tr('sleepy', ['x2'], [('stars', 0, 0, 1.0)], [t_dabba('happy'), t_gappu('cheer', 'joy', x=560), t_mili('down', 'happy', x=290)], base=NIGHT, sfx=[(at('x2', end=True), 'boing')])
tr('dizzy', ['g5', 'c2'], [('stars', 0, 0, 1.0)], [t_chipku(smile=0.8), t_gappu('chin', 'curious', x=560), t_mili('down', 'curious', x=300)], base=NIGHT, music='none')
_shot('orbit', ['n3', 'zf', 'd2', 'm3', 'g6'], **SPACE, cam=fixed(540, 960, 1.0), props_back=[('orbit', 500, 900, 1.1, dict(k=lambda tl, d: 1.6 * tl / d))], music='teamwork', sfx=[(at('m3'), 'sparkle'), (at('g6', end=True), 'tada')])
_shot('lean', ['c3'], **SPACE, cam=fixed(540, 960, 1.0), music='none',
      props_back=[('sun', 40, 900, 1.6), ('globe', 600, 900, 1.45, dict(spin=0.0, pin=False, tilt=lambda tl, d: lerp(-0.41, 0.41, smooth((tl - T('c3', -2.6, end=True)) / 1.2))))])
screen('seasons', ['x3', 'x4', 'x5'], mode='checks', music='playful', checks=lambda tl, d: checks('INDIA AND AUSTRALIA', [('December, India', 'winter'), ('December, Australia', 'summer'), ('June, India', 'summer'), ('June, Australia', 'winter')], k=(tl > 0.6) + (tl > T('x3', 2.2)) + 2 * (tl > T('x4', 0.6))),
       sfx=[(at('x3', 2.2), 'ding'), (at('x4', 0.6), 'ding')])
_shot('bite', ['n4', 'g7'], **SPACE, cam=fixed(540, 960, 1.0), props_back=[('eclipse', 500, 880, 1.15, dict(k=lambda tl, d: 0.5 * smooth(tl / max(d - 0.8, 1))))], music='twist', sfx=[(at('g7', -0.1), 'boing')])
_shot('line_up', ['c4', 'm4'], **SPACE, cam=fixed(540, 960, 1.0), props_back=[('sun_moon_earth', 490, 860, 0.92, dict(k=rise('c4', 0.6, 2.6)))], music='calm', sfx=[(at('c4', 3.0), 'ding')])
tr('lunar', ['x6', 'x7'], [('stars', 0, 0, 1.0)], [t_chipku(smile=0.8), t_gappu('up', 'joy', x=560), t_mili(pick('x7', 'point_up', 'down'), 'curious', x=300)], base=NIGHT, music='discovery')
tr('aditya', ['zg', 'x8', 'x9'], [('stars', 0, 0, 1.0)], [t_dabba('happy'), t_gappu(pick('x9', 'down', 'wave'), pick('x9', 'curious', 'joy'), x=560), t_mili('down', 'happy', x=290)], base=NIGHT, music='none', sfx=[(at('x9', end=True), 'ting')])
kt('eyes', ['a2'], [aai(at=(850, 1872), arms='point_up', expr='worried', look=(-0.6, 0.0)), gappu('cover_eyes', 'worried', at=(560, 1885)), mili('down', 'curious', at=(290, 1872))], board=True, music='none')
wonder('d3', [('ROTATION', 'the Earth spinning on itself: one day'), ('REVOLUTION', 'the Earth going around the Sun: one year'), ('ECLIPSE', 'when one of them blocks the light')])
kt('try', ['zt', 'm5'], board=True, actors=kids(('cheer', 'joy'), ('book', 'happy'), 'happy'), music='home', fade=True, post=0.8)
bye('n5', 'c5')
EP.board(['eyes'], 'Safety rule', [('a2', 'never', 'NEVER look at the Sun'), ('a2', 'special', 'Special eclipse glasses'), ('a2', 'with a grown', 'And a grown-up')])
EP.board(['try'], 'Try it at home!', [('m5', 'Take a ball', 'A ball with a dot: home'), ('m5', 'torch', 'A torch is the Sun'), ('m5', 'turn it', 'Turn it slowly'), ('m5', 'morning', 'When is it morning?')])
