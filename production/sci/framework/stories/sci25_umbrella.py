"""The Ways of Science, Advanced, Episode 5 (sci25): Who Pushed the Umbrella? (air pressure, wind, storms and cyclones)."""
from sci.engine import *
from sci.kit2 import *
from sci.kit2 import _shot

EP = Episode(
    id='sci25', title='Who Pushed the Umbrella?', subtitle='The Ways of Science · Advanced 5',
    nugget='Whoosh! The air is stronger than it looks.',
    nugget_sub='Air pushes on everything. Where it moves fast, it pushes less.',
    source='', tod='morning', rain=False, seed=55, title_hold=2.4)
bind(EP)
school(EP, ('Class 8 Science · Curiosity', 'Chapter 6: Pressure, Winds, Storms, and Cyclones'))
EP.poster_t = 6.0

EP.lines([
    ('n1', 'narrator', "The wind was howling, and Gappu had a brand new red umbrella."),
    ('g1', 'gappu', "[proud]I'm ready for anything."),
    ('n2', 'narrator', "Whoosh. Pop!"),
    ('g2', 'gappu', "[shock]It's a bowl! Didi, my umbrella's a BOWL!"),
    ('c0', 'chipku', "[curious]The wind blew from the side. But the umbrella went UP. Hmm... so who was pushing from below?"),
    ('m1', 'mili', "[curious]New question! How strong is air?"),
    ('c1', 'chipku', "Air pushes on you, all the time, from every side. We call it air pressure."),
    ('g3', 'gappu', "I don't feel anything!"),
    ('c2', 'chipku', "[smug]Because the inside of you pushes back, just as hard."),
    ('y1', 'gappu', "Is air heavy, then?"),
    ('y2', 'dabba', "The air above your head weighs more than two hundred kilograms."),
    ('y3', 'gappu', "[shock]No wonder I'm short!"),
    ('y4', 'mili', "[smug]You're short because you're still growing, Gappu. And because you don't finish your dal."),
    ('x1', 'mili', "Watch this. A full glass of water, a card on top, and I turn it upside down... over the sink!"),
    ('x2', 'gappu', "[shock]It's not falling! Why isn't it falling?"),
    ('x3', 'chipku', "[joy]The air is pushing the card up, harder than the water is pushing it down."),
    ('x4', 'dabba', "And when you drink with a straw, you do not pull the juice. You take air out of the straw, and the air outside pushes the juice up."),
    ('x5', 'gappu', "[proud]I've been doing science with mango juice!"),
    ('m2', 'mili', "Test time! Two strips of paper. I'll blow right between them."),
    ('n3', 'narrator', "Will they fly apart? Or come together? Quick, guess!"),
    ('g4', 'gappu', "[surprised]Together? But you were blowing them apart!"),
    ('c3', 'chipku', "[joy]That's the secret! Where air moves fast, it pushes less. So the still air outside pushed the papers in."),
    ('m3', 'mili', "So the fast wind went over the umbrella... and the air under it pushed it up. Pop!"),
    ('d1', 'dabba', "Case closed. The air did it."),
    ('x6', 'narrator', "Have you ever carried a heavy school bag with very thin straps? Ouch. Why do wide straps hurt less?"),
    ('x7', 'chipku', "Pressure is a push, shared over a space. Thin strap, small space, big pressure. Wide strap, the push is shared, and your shoulder says thank you."),
    ('x8', 'mili', "So that's why a nail has a sharp point, and an elephant has big, flat feet!"),
    ('n4', 'narrator', "Now, let's go higher. Much, much higher."),
    ('c4', 'chipku', "Warm air rises over the sea, and leaves low pressure behind. More air rushes in to fill it. That rushing is wind."),
    ('m4', 'mili', "And when it spins, faster and faster?"),
    ('c5', 'chipku', "[sure]A cyclone. It can be bigger than a whole city, with a calm little eye in the middle."),
    ('x9', 'gappu', "[scared]What about thunder?"),
    ('x10', 'chipku', "[kind]Inside a storm cloud, bits of ice rub together, and electric charge builds up. Lightning is a giant spark. Thunder is only its sound."),
    ('x11', 'mili', "Light comes faster than sound. So first we see it, and then we hear it!"),
    ('d2', 'dabba', "Satellites watch cyclones from space, and warn people days before."),
    ('a1', 'aai', "[sure]So when there's a storm warning, we stay in. Away from windows, and never under a tree."),
    ('g5', 'gappu', "Can I at least keep my bowl?"),
    ('d3', 'dabba', "Air pressure: the push of air on everything. Wind: air moving from high to low pressure. Cyclone: a giant, spinning storm."),
    ('m5', 'mili', "Hang two strips of paper, a little apart. Blow between them. Then try two balloons on strings!"),
    ('n5', 'narrator', "[kind]You can't see air, little one, and still it holds up birds and planes. Love's a bit like that. You can't see it. But it holds you up."),
    ('c6', 'chipku', "[sure]Fast air pushes less. Still air pushes more."),
] + COMMON)

WINDY = dict(set='terrace', tod='evening', board=0.0)
def brolly(flip):
    return [('wind', 540, 900, 1.0, dict(k=0.8)), ('umbrella', 640, 1310, 0.86, dict(flip=flip, wind=1.0))]
tr('storm', ['n1', 'g1', 'n2', 'g2'], brolly(lambda tl, d: smooth((tl - T('n2', 0.75)) / 0.2)), [t_gappu(pick('g2', 'point_up', 'up'), pick('n2', 'smug', 'shock', 0.7), x=500), t_mili('down', pick('n2', 'happy', 'shock', 0.7), x=230)],
   music='playful', sfx=[(0.2, 'whoosh'), (at('n2', 0.1), 'whoosh'), (at('n2', 0.75), 'pop')])
tr('cliffhanger', ['c0'], [('wind', 540, 1000, 1.0, dict(k=0.6)), ('umbrella', 540, 1300, 1.0, dict(flip=1.0, wind=0.6))], [], music='none', post=0.9, cam=move((540, 1100, 1.1), (540, 1000, 1.4)), sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_up')])
series_intro()
title(kids(('chin', 'curious'), ('book', 'curious')))
diary('diary', 'm1', ('How strong', 'is air?'), 'umbrella', sfx_n=2)
kt('push', ['c1', 'g3', 'c2'], kids((pick('g3', 'down', 'shrug'), 'curious'), ('chin', 'curious'), chip=True), chip=True, music='calm')
kt('heavy', ['y1', 'y2', 'y3', 'y4'], kids((pick('y3', 'chin', 'up'), pick('y3', 'curious', 'shock')), (pick('y4', 'down', 'hips'), pick('y4', 'curious', 'smug')), 'happy'), music='none', sfx=[(at('y3', -0.1), 'boing'), (at('y4', end=True), 'wahwah')])
tb('card', ['x1', 'x2', 'x3'], [('card_glass', 440, 1190, 1.0, dict(k=rise('x1', -1.4, 0.9, end=True)))], [gappu_t(pick('x2', 'chin', 'up'), pick('x2', 'curious', 'shock'))], music='twist', sfx=[(at('x1', -1.4, end=True), 'whoosh'), (at('x2', -0.1), 'boing')])
kt('straw', ['x4', 'x5'], kids((pick('x5', 'chin', 'cheer'), pick('x5', 'curious', 'joy')), ('down', 'happy'), 'happy'), music='none', sfx=[(at('x5', end=True), 'gulp')])
tb('blow', ['m2', 'n3', 'g4', 'c3'], [('paper_blow', 440, 1190, 0.92, dict(k=rise('n3', -0.2, 0.7, end=True)))], [mili_t(pick('g4', 'chin', 'up'), pick('g4', 'curious', 'shock'), at=(620, 2250))], music='reveal',
   sfx=[(at('n3', -0.2, end=True), 'whoosh'), (at('g4', -0.1), 'boing')])
tr('solved', ['m3', 'd1'], [('umbrella', 640, 1310, 0.86, dict(flip=lambda tl, d: smooth((tl - T('m3', -0.6, end=True)) / 0.2)))], [t_gappu('point_up', 'joy', x=500), t_mili('chin', 'joy', x=230)], music='triumph', sfx=[(at('m3', -0.6, end=True), 'pop'), (at('d1', end=True), 'tada')])
kt('straps', ['x6', 'x7', 'x8'], kids(('chin', 'curious'), (pick('x8', 'down', 'point_up'), pick('x8', 'curious', 'joy')), chip=True), chip=True, music='calm')
_shot('spin', ['n4', 'c4', 'm4', 'c5'], **SPACE, cam=fixed(540, 960, 1.0), props_back=[('cyclone', 490, 930, 0.95, dict(k=lambda tl, d: 0.15 + 0.85 * smooth((tl - 0.5) / max(d - 3, 1))))], music='twist', sfx=[(0.3, 'whoosh'), (at('m4', end=True), 'whir')])
kt('thunder', ['x9', 'x10', 'x11'], kids((pick('x10', 'cover_eyes', 'down'), pick('x10', 'worried', 'curious')), (pick('x11', 'down', 'point_up'), 'curious'), chip=True), chip=True, music='none', sfx=[(at('x9', -0.2), 'thud')])
kt('safe', ['d2', 'a1', 'g5'], [aai(at=(825, 1872), arms='hips', expr=pick('g5', 'tense', 'kind'), look=(-0.6, 0.0)), gappu(pick('g5', 'down', 'shrug'), pick('g5', 'curious', 'worried'), at=(545, 1885)), mili('down', 'curious', at=(280, 1872))],
   board=True, music='none', sfx=[(at('g5', end=True), 'boing')])
wonder('d3', [('AIR PRESSURE', 'the push of air on everything'), ('WIND', 'air moving from high to low pressure'), ('CYCLONE', 'a giant, spinning storm')])
kt('try', ['zt', 'm5'], board=True, actors=kids(('cheer', 'joy'), ('book', 'happy'), 'happy'), music='home', fade=True, post=0.8)
bye('n5', 'c6')
EP.board(['safe'], 'In a storm', [('a1', 'stay in', 'Stay indoors'), ('a1', 'windows', 'Away from windows'), ('a1', 'under a tree', 'Never under a tree')])
EP.board(['try'], 'Try it at home!', [('m5', 'Hang two', 'Hang two paper strips'), ('m5', 'Blow', 'Blow between them'), ('m5', 'balloons', 'Now try two balloons')])
