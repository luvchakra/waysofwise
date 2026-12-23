"""The Ways of Science, Intermediate, Episode 5 (sci15): Ouch! Who Heated My Spoon? (conduction, convection, radiation)."""
from sci.engine import *
from sci.kit2 import *

EP = Episode(
    id='sci15', title='Ouch! Who Heated My Spoon?', subtitle='The Ways of Science · Intermediate 5',
    nugget='Heat is a traveller. And it never sits still!',
    nugget_sub='Heat moves by conduction, convection and radiation, always from hot to cold.',
    source='', tod='morning', rain=False, seed=35, title_hold=2.4)
bind(EP)
school(EP, ('Class 7 Science · Curiosity', 'Chapter 7: Heat Transfer in Nature'))
EP.poster_t = 4.0

EP.lines([
    ('n1', 'narrator', "A cold morning. A hot cup of chai for Aai. And a steel spoon, standing in it, waiting."),
    ('g1', 'gappu', "I'll stir it for you, Aai. [shock]OUCH!"),
    ('a1', 'aai', "[worried]Quick, put your finger under cool water."),
    ('g2', 'gappu', "[upset]But I only touched the TOP! The top wasn't even in the chai!"),
    ('c0', 'chipku', "[curious]The top never touched the chai, and still it bit him. Hmm... something climbed that spoon."),
    ('m1', 'mili', "[curious]New question! How does heat travel, when nobody carries it?"),
    ('c1', 'chipku', "[joy]Heat is a great traveller. It goes from hot to cold, and it has three ways to go."),
    ('n2', 'narrator', "Mili put a steel spoon and a wooden spoon in hot water, with a dot of ghee on each. Which dot will slide first?"),
    ('g3', 'gappu', "[joy]The steel one is sliding! The wooden one is asleep!"),
    ('c2', 'chipku', "Everything is made of tiny bits. In steel, a hot bit shakes, and it shakes its neighbour, and that one shakes the next."),
    ('m2', 'mili', "Like passing a laddoo down a line. Nobody walks, but the laddoo travels!"),
    ('d1', 'dabba', "That is conduction. Metals do it fast. Wood does it slowly."),
    ('n3', 'narrator', "Now look inside Aai's pot. Can you see the water dancing?"),
    ('c3', 'chipku', "Way two! Warm water gets lighter and goes up. Cool water comes down. Round and round. That's convection."),
    ('g4', 'gappu', "[joy]It's a giant wheel for water!"),
    ('x1', 'narrator', "And the very same wheel turns beside the sea. Have you ever felt that lovely wind on a beach?"),
    ('x2', 'chipku', "In the day, land warms up faster than water. Warm air over the land rises, and cool air rushes in from the sea. That's a sea breeze."),
    ('x3', 'mili', "And at night?"),
    ('x4', 'chipku', "[smug]At night the land cools down faster. So the wheel turns the other way, and the wind blows from the land to the sea."),
    ('x5', 'gappu', "[joy]So the beach has a fan, and nobody pays the electricity bill!"),
    ('m3', 'mili', "[thinking]But the Sun is so far away. There's no spoon and no water in between."),
    ('c4', 'chipku', "Way three! Radiation. Heat that travels on its own, even through empty space. It's warming my tail right now."),
    ('x6', 'aai', "[kind]That's why I give you white clothes in summer. Dark colours drink up the Sun's heat. Light colours send most of it back."),
    ('x7', 'gappu', "So my black T-shirt is... a tiny oven?"),
    ('x8', 'dabba', "Correct. Boy, medium baked."),
    ('n4', 'narrator', "Gappu shivered. It was a sweater kind of morning."),
    ('g5', 'gappu', "Sweaters make heat. So if I put a sweater on ice, it will melt super fast!"),
    ('m4', 'mili', "[smug]Shall we test it?"),
    ('n5', 'narrator', "One ice cube in the open. One in a sweater. Which one do you think will melt first?"),
    ('g6', 'gappu', "[shock]The sweater ice is still there!"),
    ('c5', 'chipku', "[sure]A sweater doesn't make heat. It traps air, and air is a slow road for heat. It keeps your warmth in, and it kept the warmth out of the ice."),
    ('x9', 'mili', "In the cold hills, people build walls with two layers of wood, and fill the gap with mud. The heat can't sneak out!"),
    ('x10', 'chipku', "[sure]A sweater for the whole house. And birds know it too. When it's cold they puff up their feathers, to hold more warm air."),
    ('x11', 'narrator', "So on a cold night, little one, two thin blankets can be warmer than one thick one. Can you guess what's hiding in between?"),
    ('g7', 'gappu', "So I'm the heater?"),
    ('a2', 'aai', "[kind]Yes. A very small, very noisy heater."),
    ('d2', 'dabba', "Conduction: heat passed along, bit to bit. Convection: heat carried by moving water or air. Radiation: heat that needs nothing to travel."),
    ('m5', 'mili', "Take two ice cubes. Wrap one in a woolly cap, and leave one out. Guess first, then check."),
    ('n6', 'narrator', "[kind]Warmth always travels, from someone who has it, to someone who needs it. That's what a hug is, my friend."),
    ('c6', 'chipku', "[sure]Pass it, carry it, or beam it. Heat always finds a way."),
] + COMMON)

tb('chai', ['n1', 'g1'], [('spoon_cup', 420, 1190, 0.86, dict(heat=0.0, ghee=0.0))], [gappu_t(pick('g1', 'down', 'up', 1.7), pick('g1', 'happy', 'shock', 1.7), look=(-0.4, -0.5),
                                                                          jump=lambda tl, d: 0.3 if 0 < tl - T('g1', 1.7) < 0.35 else 0)], chip=False, music='morning', sfx=[(at('g1', 1.7), 'boing')])
kt('cool', ['a1', 'g2'], [aai(at=(850, 1872), arms='offer', expr='worried', look=(-0.7, 0.1)), gappu(pick('g2', 'give', 'shrug'), 'worried', at=(560, 1885), look=(0.5, -0.4))])
tb('cliffhanger', ['c0'], [('spoon_cup', 540, 1190, 0.9, dict(heat=lambda tl, d: smooth(tl / d), ghee=0.0))], chip=False, music='none', post=0.9, cam=move((540, 1000, 1.3), (450, 880, 1.8)),
   sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_up')])
series_intro()
title(kids(('chin', 'worried'), ('book', 'curious')))
diary('diary', 'm1', ('How does heat travel,', 'when nobody carries it?'), 'spoon', sfx_n=2)
chipku_in(['c1'])
tb('ghee', ['n2', 'g3'], [('spoon_cup', 470, 1190, 0.86, dict(heat=lambda tl, d: smooth((tl - T('n2', 1.5)) / max(T('g3', 0.3) - T('n2', 1.5), 1))))],
   [gappu_t(pick('g3', 'chin', 'cheer'), pick('g3', 'curious', 'joy'), at=(620, 2090))], chip=False, music='playful', sfx=[(at('g3', -0.1), 'slide_down')])
xr('shake', ['c2', 'm2', 'd1'], [('spoon_cup', 480, 1330, 1.35, dict(heat=lambda tl, d: 0.15 + 0.85 * smooth((tl - T('c2', 2.0)) / 7), dots=1.0))], music='calm')
xr('pot', ['n3', 'c3', 'g4'], [('pot_flow', 480, 1290, 1.25, dict(k=lambda tl, d: smooth(tl / 3)))], music='teamwork', sfx=[(at('n3', 0.5), 'drips'), (at('g4'), 'slide_up')])
xr('sea', ['x1', 'x2'], [('coast', 500, 960, 0.95, dict(day=1.0))], music='discovery', cam=fixed(540, 960, 1.0), sfx=[(0.3, 'whoosh')])
xr('land', ['x3', 'x4'], [('coast', 500, 960, 0.95, dict(day=lambda tl, d: 1 - smooth((tl - T('x3')) / 0.9)))], music='none', cam=fixed(540, 960, 1.0), sfx=[(at('x3'), 'whoosh')])
kt('fan', ['x5'], kids(('cheer', 'joy'), ('clap', 'joy'), 'happy'), sfx=[(at('x5', end=True), 'tada')])
tr('sun', ['m3', 'c4'], [('sun', 720, 660, 1.2)], [t_chipku(x=700, smile=0.7), t_mili('point_up', 'thinking', x=260), t_gappu('down', 'curious', x=500)], music='reveal')
kt('clothes', ['x6', 'x7', 'x8'], [dabba(at=(225, 1880), look=(0.5, 0), eyes='happy'), aai(at=(825, 1872), arms='hips', expr='kind', look=(-0.6, 0.0)), gappu(pick('x7', 'down', 'chin'), pick('x7', 'curious', 'worried'), at=(530, 1885))], music='playful', sfx=[(at('x8', end=True), 'ding')])
kt('sweater', ['n4', 'g5', 'm4'], kids((pick('g5', 'hug', 'cheer'), pick('g5', 'worried', 'smug')), (pick('m4', 'down', 'hips'), pick('m4', 'curious', 'smug'))), music='twist')
_m = lambda tl, d: 0.96 * smooth(tl / max(T('n5', 0.6, end=True), 1))
tb('ice', ['n5', 'g6', 'c5'], [('ice_race', 400, 1130, 0.82, dict(melt=_m))], [gappu_t(pick('g6', 'chin', 'up'), pick('g6', 'curious', 'shock'), at=(520, 2090))], gap=0.9,
   music='none', sfx=[(0.6, 'tap'), (at('n5', 0.3, end=True), 'drips'), (at('g6', -0.1), 'tada')])
kt('hills', ['x9', 'x10', 'x11'], kids(('hug', 'happy'), ('point_up', 'happy'), chip=True), chip=True, music='home')
kt('heater', ['g7', 'a2'], [aai(at=(825, 1872), arms='hips', expr='kind', look=(-0.6, 0.0)), gappu(pick('a2', 'chin', 'cheer'), pick('a2', 'thinking', 'joy'), at=(540, 1885)), mili('clap', 'joy', at=(280, 1872))],
   music='playful', sfx=[(at('a2', end=True), 'wahwah')])
wonder('d2', [('CONDUCTION', 'heat passed along, bit to bit'), ('CONVECTION', 'heat carried by moving water or air'), ('RADIATION', 'heat that needs nothing to travel')])
kt('try', ['zt', 'm5'], board=True, actors=kids(('cheer', 'joy'), ('book', 'happy'), 'happy'), music='home', fade=True, post=0.8)
bye('n6', 'c6')
EP.board(['try'], 'Try it at home!', [('m5', 'two ice', 'Take two ice cubes'), ('m5', 'Wrap', 'Wrap one in a woolly cap'), ('m5', 'Guess', 'Guess first!'), ('m5', 'check', 'Then check')])
