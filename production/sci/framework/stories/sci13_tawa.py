"""The Ways of Science, Intermediate, Episode 3 (sci13): Why Does the Tawa Go Ting? (metals and non-metals)."""
from sci.engine import *
from sci.kit2 import *

EP = Episode(
    id='sci13', title='Why Does the Tawa Go Ting?', subtitle='The Ways of Science · Intermediate 3',
    nugget='Knock, knock! Who says ting? Who says thud?',
    nugget_sub='Metals ring, shine, bend and stretch. Water and air make iron rust.',
    source='', tod='morning', rain=False, seed=33, title_hold=2.4)
bind(EP)
school(EP, ('Class 7 Science · Curiosity', 'Chapter 4: The World of Metals and Non-metals'))
EP.poster_t = 4.0

EP.lines([
    ('n1', 'narrator', "Gappu had started a band. He had one ladle, and no mercy."),
    ('g1', 'gappu', "[joy]Tawa: ting! Lid: ting! Dabba's head: ting!"),
    ('d1', 'dabba', "Ow. In C sharp."),
    ('g2', 'gappu', "Now the wooden rolling board. [surprised]Thud? Why doesn't it sing?"),
    ('c0', 'chipku', "[smug]The tawa sings, the wood only grunts. [curious]Hmm... half this kitchen belongs to a secret family."),
    ('m1', 'mili', "[curious]New question! Why do some things go ting, and some go thud?"),
    ('c1', 'chipku', "[joy]Ting is a family sound! Meet the metals. Iron, copper, aluminium, silver, gold."),
    ('n2', 'narrator', "And every family has its own habits. Shall we test them?"),
    ('c2', 'chipku', "Habit one. Hit a metal, and it rings. That's why bells are made of metal."),
    ('g3', 'gappu', "Nobody ever made a wooden school bell!"),
    ('a1', 'aai', "[kind]Habit two needs a hammer, so that's my job. First, a bit of aluminium wire."),
    ('m2', 'mili', "[surprised]It didn't break. It went flat!"),
    ('a2', 'aai', "Now a piece of coal."),
    ('g4', 'gappu', "[shock]It exploded into crumbs!"),
    ('c3', 'chipku', "Metals can be beaten into thin sheets. We call that malleable. Coal isn't a metal, so it just breaks."),
    ('d2', 'dabba', "One gram of gold can be pulled into a wire two kilometres long. That is called ductile."),
    ('g5', 'gappu', "[wonder]Two kilometres? That's all the way to school, and back for lunch!"),
    ('m3', 'mili', "Metals also let heat and electricity through. So the tawa is metal, but its handle is wood or plastic."),
    ('x1', 'mili', "[joy]Habit four! Look at this new steel plate. It shines like a mirror!"),
    ('x2', 'gappu', "[smug]Hello, handsome."),
    ('x3', 'chipku', "That shine has a name. Lustre. It's why people have made jewellery from gold and silver for thousands of years."),
    ('x4', 'dabba', "Two metals break the rules. Mercury is a liquid, even on a normal day. And sodium is so soft that a knife can cut it."),
    ('x5', 'gappu', "[shock]You can cut a metal like paneer?"),
    ('n3', 'narrator', "Now Gappu was in love with metals. He thought they were the strongest things in the world."),
    ('c4', 'chipku', "[smug]Strong? Leave an iron nail in water for a few days. Leave another one dry."),
    ('n4', 'narrator', "One day. Two days. Five days. What do you think happened?"),
    ('g6', 'gappu', "[shock]The wet nail is orange! It's sick!"),
    ('c5', 'chipku', "That's rust. Iron, water and air together make it. It eats the iron, slowly."),
    ('m4', 'mili', "So that's why Aai wipes the tawa dry, and rubs a little oil on it!"),
    ('a3', 'aai', "[proud]Finally. Somebody noticed."),
    ('x6', 'narrator', "But there's one piece of iron in India that nobody oils, and nobody wipes. And it has been standing in the rain for a very long time."),
    ('x7', 'dabba', "The Iron Pillar of Delhi. More than sixteen hundred years old. Almost no rust."),
    ('x8', 'gappu', "[wonder]Sixteen hundred years! Who takes care of it?"),
    ('x9', 'chipku', "[proud]The people who made it already did. The iron was made so cleverly, that a thin skin grew over it, and that skin keeps the rust away."),
    ('x10', 'mili', "Like the paint on our gate! If air and water can't touch the iron, it can't rust."),
    ('g7', 'gappu', "So metals win, and non-metals lose?"),
    ('c6', 'chipku', "[kind]Breathe in, beta. Oxygen is a non-metal. You need both teams."),
    ('x11', 'chipku', "The black tip of Mili's pencil is a non-metal too. And chlorine, another one, helps to keep our water clean."),
    ('x12', 'gappu', "Okay, okay. [kind]Sorry, non-metals. You can join the band."),
    ('d3', 'dabba', "Malleable: can be beaten into sheets. Ductile: can be pulled into wires. Rust: the orange coat on wet iron."),
    ('m5', 'mili', "Tap ten things with a spoon, gently. Which go ting? Which go thud? Make two lists in your Why Diary."),
    ('a4', 'aai', "[sure]Not the glasses. And not Dabba."),
    ('n5', 'narrator', "[kind]Even strong iron needs a little care every day. So do strong people. It's okay to say, I need some care today."),
    ('c7', 'chipku', "[sure]Metals ring, bend and shine. And they hate wet feet."),
] + COMMON)

tap = lambda tl, d: 0.4 * abs(math.sin(tl * 5))
kt('band', ['n1', 'g1', 'd1'], [dabba(eyes=pick('d1', 'normal', 'wide', -0.6), look=(-0.6, -0.2)), gappu('cheer', 'joy', at=(560, 1885), jump=bounce(0.2, 6)),
                                mili('cover_eyes', 'worried', at=(290, 1872))], music='playful',
   sfx=[(at('g1', 0.7), 'bell'), (at('g1', 1.9), 'bell'), (at('g1', -0.2, end=True), 'bell'), (at('d1', end=True), 'boing')])
tb('thud', ['g2'], [('ring_item', 330, 1190, 1.0, dict(kind='steel')), ('ring_item', 700, 1190, 1.0, dict(kind='wood'))], [gappu_t(pick('g2', 'cheer', 'shrug', 1.8), pick('g2', 'joy', 'shock', 1.8), at=(520, 2070))],
   chip=False, sfx=[(at('g2', 1.6), 'thud')])
kt('cliffhanger', ['c0'], [], music='none', post=0.9, cam=move((400, 1050, 1.3), (640, 620, 1.5)), sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_down')])
series_intro()
title(kids(('chin', 'curious'), ('book', 'curious')))
diary('diary', 'm1', ('Why do some things', 'go TING, and some', 'go THUD?'), 'tawa', sfx_n=2)
chipku_in(['c1'])
tb('ring', ['n2', 'c2', 'g3'], [('ring_item', 300, 1190, 1.0, dict(kind='steel', ring=lambda tl, d: 1 - smooth((tl - T('c2', 3.6)) / 2.0) if tl > T('c2', 1.0) else 0)), ('ring_item', 610, 1190, 1.0, dict(kind='wood'))],
   [gappu_t('chin', 'joy', at=(520, 2070))], music='teamwork', sfx=[(at('c2', 1.0), 'bell'), (at('c2', 2.0), 'bell')])
tb('metal_hit', ['a1', 'm2'], [('hit_test', 430, 1190, 1.0, dict(kind='metal', k=rise('a1', 0.35, 0.25, end=True))),
                               ('hammer', 430, lambda tl, d: 1130, 0.9, dict(ang=lambda tl, d: 0.9 - 0.9 * smooth((tl - T('a1', 0.25, end=True)) / 0.15) + 0.6 * smooth((tl - T('a1', 0.7, end=True)) / 0.4)))],
   [mili_t('chin', pick('m2', 'curious', 'joy'), at=(330, 2260))], chip=False, gap=1.0, sfx=[(at('a1', 0.4, end=True), 'bell')])
tb('coal_hit', ['a2', 'g4'], [('hit_test', 430, 1190, 1.0, dict(kind='coal', k=rise('a2', 0.35, 0.35, end=True))),
                              ('hammer', 430, 1130, 0.9, dict(ang=lambda tl, d: 0.9 - 0.9 * smooth((tl - T('a2', 0.25, end=True)) / 0.15) + 0.6 * smooth((tl - T('a2', 0.7, end=True)) / 0.4)))],
   [gappu_t(pick('g4', 'chin', 'up'), pick('g4', 'curious', 'shock'), at=(560, 2070))], chip=False, gap=0.8, sfx=[(at('a2', 0.4, end=True), 'thud'), (at('g4', end=True), 'slide_down')])
kt('names', ['c3'], board=True, actors=kids(('chin', 'curious'), ('book', 'curious')), music='none')
kt('gold', ['zf', 'd2', 'g5', 'm3'], board=True, actors=kids((pick('g5', 'down', 'up'), pick('g5', 'curious', 'joy')), (pick('m3', 'down', 'chin'), 'curious'), 'happy'), music='discovery', sfx=[(at('g5', -0.1), 'slide_up')])
kt('shine', ['x1', 'x2', 'x3'], kids((pick('x2', 'down', 'hips'), pick('x2', 'curious', 'smug')), ('point_up', 'joy'), chip=True), chip=True, music='playful', sfx=[(at('x1', 0.6), 'sparkle')])
screen('rules', ['x4'], mode='checks', music='none', checks=lambda tl, d: checks('METALS THAT BREAK RULES', [('Mercury', 'a liquid'), ('Sodium', 'soft as paneer')], k=(tl > T('x4', 2.0)) + (tl > T('x4', -3.4, end=True))), sfx=[(at('x4', 2.0), 'ding')])
kt('paneer', ['x5'], kids(('up', 'shock'), ('down', 'happy'), 'happy'), sfx=[(at('x5', -0.1), 'boing')])
tb('strong', ['n3', 'c4'], [('nails', 400, 1130, 0.8, dict(rust=0.0))], [gappu_t('fist', 'smug', at=(520, 2090))], music='twist')
tb('rusting', ['n4', 'g6', 'c5'], [('nails', 400, 1130, 0.8, dict(rust=lambda tl, d: smooth(tl / max(T('n4', end=True), 1))))],
   [gappu_t(pick('g6', 'chin', 'up'), pick('g6', 'curious', 'shock'), at=(520, 2090))], fade=True, sfx=[(at('n4', 0.1), 'tap'), (at('g6', -0.1), 'boing')])
kt('oil', ['m4', 'a3'], [aai(at=(850, 1872), arms=pick('a3', 'down', 'hips'), expr=pick('a3', 'kind', 'proud'), look=(-0.6, 0.0)), gappu('down', 'happy', at=(560, 1885)),
                         mili('clap', 'joy', at=(290, 1872))], music='playful', sfx=[(at('a3', end=True), 'tada')])
xr('pillar', ['x6', 'zg', 'x7', 'x8'], [('pillar', 490, 1400, 1.0)], music='wise', cam=fixed(540, 960, 1.0), sfx=[(at('x7', 0.1), 'ding')])
kt('skin', ['x9', 'x10'], kids(('up', 'joy'), (pick('x10', 'down', 'clap'), pick('x10', 'curious', 'joy')), chip=True), chip=True, music='none')
kt('both', ['g7', 'c6'], kids(('fist', 'smug'), ('hips', 'curious'), chip=True), chip=True, music='none')
kt('join', ['x11', 'x12'], kids((pick('x12', 'down', 'cheer'), pick('x12', 'curious', 'joy')), ('book', 'happy'), chip=True), chip=True, music='home', sfx=[(at('x12', end=True), 'bell')])
wonder('d3', [('MALLEABLE', 'can be beaten into thin sheets'), ('DUCTILE', 'can be pulled into wires'), ('RUST', 'the orange coat that grows on wet iron')])
kt('try', ['zt', 'm5', 'a4'], board=True, actors=[aai(at=(850, 1872), arms=pick('a4', 'down', 'offer'), expr='kind', look=(-0.6, 0.0)), gappu('cheer', 'joy', at=(560, 1885)), mili('book', 'happy', at=(285, 1872), book=True)],
   music='home', fade=True, post=0.8)
bye('n5', 'c7')
EP.board(['names', 'gold'], 'The metal family', [('c3', 'beaten', 'Beaten into sheets'), ('d2', 'pulled', 'Pulled into wires'), ('m3', 'heat', 'Lets heat pass'), ('m3', 'electricity', 'Lets electricity pass')])
EP.board(['try'], 'Try it at home!', [('m5', 'Tap ten', 'Gently tap ten things'), ('m5', 'ting', 'Ting? Metal family'), ('m5', 'thud', 'Thud? Other team'), ('a4', 'glasses', 'Not the glasses!')])
