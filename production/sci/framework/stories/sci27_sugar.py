"""The Ways of Science, Advanced, Episode 7 (sci27): Where Did the Sugar Hide? (solutes, solvents, solutions, mixtures)."""
from sci.engine import *
from sci.kit2 import *

EP = Episode(
    id='sci27', title='Where Did the Sugar Hide?', subtitle='The Ways of Science · Advanced 7',
    nugget='Gone? No. Just very good at hiding.',
    nugget_sub='A solution is a solute, like sugar, spread evenly in a solvent, like water.',
    source='', tod='morning', rain=False, seed=57, title_hold=2.4)
bind(EP)
school(EP, ('Class 8 Science · Curiosity', 'Chapters 8 and 9: Mixtures, Solutes, Solvents, Solutions'))
EP.poster_t = 4.0

EP.lines([
    ('n1', 'narrator', "Guests were coming. Gappu had one job. Put sugar in the water, for the sharbat."),
    ('g1', 'gappu', "One spoon. Stir, stir, stir. [shock]It's GONE!"),
    ('m1', 'mili', "Did you eat it?"),
    ('g2', 'gappu', "[upset]No! This time I really didn't!"),
    ('c0', 'chipku', "[smug]I watched him. He's telling the truth. [curious]The sugar's still in there. Every single bit. So why can't we see it?"),
    ('m2', 'mili', "[curious]New question! Where does sugar go in water?"),
    ('d1', 'dabba', "Zooming in. Suspect found. Suspect is everywhere."),
    ('c1', 'chipku', "[joy]The water pulled the sugar apart, into bits too tiny to see. And they spread out evenly, top to bottom."),
    ('m3', 'mili', "So the first sip and the last sip are just as sweet!"),
    ('c2', 'chipku', "[sure]That's a solution. Sugar is the solute. Water is the solvent."),
    ('x1', 'gappu', "Does everything hide in water?"),
    ('x2', 'mili', "Let's try! Salt... hides. Sand... sits at the bottom. Oil... [surprised]floats on top!"),
    ('x3', 'chipku', "Sand and oil don't dissolve. They're in the water, but they never really mix. Sand in water isn't a solution."),
    ('x4', 'dabba', "Air is a solution too. Mostly nitrogen, with oxygen spread evenly in it."),
    ('x5', 'gappu', "[wonder]I'm breathing a solution?"),
    ('x6', 'chipku', "[smug]And fish breathe the oxygen that hides in water."),
    ('g3', 'gappu', "[joy]Then let's hide ALL the sugar! Ten spoons! Twenty!"),
    ('n2', 'narrator', "In it went. Spoon after spoon. And then, something stopped."),
    ('g4', 'gappu', "[surprised]It's sitting at the bottom. It won't hide any more."),
    ('c3', 'chipku', "The water's full. We say it's saturated. Like a bus with no seats left."),
    ('m4', 'mili', "What if we make the bus bigger? [thinking]Warm water!"),
    ('n3', 'narrator', "They warmed it, just a little. And look. What's happening to the pile?"),
    ('g5', 'gappu', "[wonder]It's hiding again!"),
    ('d2', 'dabba', "Warm water holds more sugar than cold water."),
    ('y1', 'mili', "And if we stir it, or crush the sugar first, it hides even faster!"),
    ('y2', 'chipku', "[sure]Smaller bits, more sides for the water to hold on to."),
    ('x7', 'mili', "So in summer, when the lake gets warm, does it hold more oxygen?"),
    ('x8', 'chipku', "[sure]Clever! But no. Gases are the other way round. Warm water holds LESS gas. That's why warm soda goes flat so quickly."),
    ('x9', 'gappu', "Poor soda."),
    ('m5', 'mili', "[curious]Can we ever get it back?"),
    ('c4', 'chipku', "Leave it on a plate, in the sun. The water flies away. The sugar can't."),
    ('n4', 'narrator', "One day. Two days. Three."),
    ('g6', 'gappu', "[joy]Crystals! It came home!"),
    ('x10', 'chipku', "And now look at one crystal. Is it a mixture?"),
    ('x11', 'mili', "No. It's only sugar, all the way through."),
    ('x12', 'dabba', "Correct. Sugar is a compound. Carbon, hydrogen and oxygen, joined so tightly that you cannot pick them apart by hand."),
    ('y3', 'narrator', "The sea is one enormous solution too. In Gujarat, people let sea water into wide, flat fields, and the Sun leaves the salt behind."),
    ('y4', 'gappu', "[surprised]So the salt in our dal was once in the SEA?"),
    ('y5', 'chipku', "[joy]And now, it's in you."),
    ('x13', 'narrator', "So here's a little riddle for you. Is your glass of lemonade one thing, or many things pretending to be one?"),
    ('a1', 'aai', "[thinking]The guests came home too. Why is this sharbat so thick?"),
    ('g7', 'gappu', "[small]Twenty spoons, Aai."),
    ('d3', 'dabba', "Solute: the thing that dissolves. Solvent: the thing it dissolves in. Saturated: full, with no room for more."),
    ('m6', 'mili', "Stir salt into warm water, till no more will hide. Pour a little on a black plate, and leave it in the sun."),
    ('n5', 'narrator', "[kind]Some of the sweetest things can't be seen at all. Like all the little things somebody did for you today."),
    ('c5', 'chipku', "[sure]It didn't vanish. It just mixed in."),
] + COMMON)

G = (440, 1190, 1.0)
tb('stir', ['n1', 'g1'], [('sugar_glass', *G, dict(k=lambda tl, d: smooth((tl - T('g1', 0.8)) / 2.0)))], [gappu_t(lambda tl, d: 'down' if tl < T('g1', -0.9, end=True) else 'up', lambda tl, d: 'happy' if tl < T('g1', -0.9, end=True) else 'shock')],
   chip=False, music='morning', sfx=[(at('g1', 0.9), 'tap'), (at('g1', 1.4), 'tap'), (at('g1', -0.8, end=True), 'boing')])
kt('blame', ['m1', 'g2'], kids((pick('g2', 'down', 'fist'), 'worried'), ('hips', 'curious'), 'normal'))
tb('cliffhanger', ['c0'], [('sugar_glass', 540, 1190, 1.0, dict(k=1.0))], chip=False, music='none', post=0.9, cam=move((540, 1020, 1.2), (540, 980, 1.7)), sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_up')])
series_intro()
title(kids(('shrug', 'curious'), ('book', 'curious')))
diary('diary', 'm2', ('Where does sugar', 'go in water?'), 'sugar', sfx_n=2)
xr('zoom', ['d1', 'c1', 'm3'], [('sugar_glass', 490, 1330, 1.6, dict(k=lambda tl, d: 0.15 + 0.85 * smooth((tl - T('c1')) / 4.5)))], music='reveal', cam=fixed(540, 960, 1.0), sfx=[(at('d1', 0.1), 'whir'), (at('m3', end=True), 'sparkle')])
kt('solution', ['c2'], kids(('down', 'curious'), ('book', 'curious'), chip=True), chip=True, music='none')
tb('test', ['x1', 'x2'], [('color_glasses', 470, 1190, 0.95, dict(items=[('SALT', '#b9def1', '#b9def1'), ('SAND', '#b9def1', '#d9b36a', 'sinks'), ('OIL', '#b9def1', '#f2c93a', 'floats')], k=lambda tl, d: smooth((tl - T('x2', 1.0)) / 0.5) + smooth((tl - T('x2', 2.4)) / 0.6) + smooth((tl - T('x2', -1.4, end=True)) / 0.6)))],
   [gappu_t('chin', 'curious')], chip=False, music='playful', sfx=[(at('x2', 1.0), 'pop'), (at('x2', 2.4), 'pop'), (at('x2', -1.4, end=True), 'pop')])
screen('dissolves', ['x3'], mode='checks', music='none', checks=lambda tl, d: checks('DOES IT DISSOLVE IN WATER?', [('Sugar', 1), ('Salt', 1), ('Sand', 0), ('Oil', 0)], k=min(4, 0.4 + 4 * tl / d)), sfx=[(0.8, 'ding'), (at('x3', end=True), 'ding')])
kt('air', ['x4', 'x5', 'x6'], kids((pick('x5', 'down', 'up'), pick('x5', 'curious', 'joy')), ('down', 'happy'), 'happy', chip=True), chip=True, music='calm')
tb('too_much', ['g3', 'n2', 'g4', 'c3'], [('sugar_glass', *G, dict(k=1.0, extra=lambda tl, d: smooth((tl - T('n2')) / 3.5)))], [gappu_t(pick('g4', 'give', 'shrug'), pick('g4', 'joy', 'shock'))], music='playful', sfx=[(at('n2', 0.4), 'pop'), (at('n2', 1.2), 'pop'), (at('n2', 2.0), 'pop'), (at('g4', -0.1), 'slide_down')])
tb('warmer', ['m4', 'n3', 'g5', 'd2'], [('sugar_glass', *G, dict(k=1.0, extra=lambda tl, d: 1 - smooth((tl - T('n3', 0.8)) / 3.5))), ('vapour', 440, 770, 0.6, dict(k=rise('m4', -0.2, 0.8, end=True)))],
   [gappu_t(pick('g5', 'chin', 'up'), pick('g5', 'curious', 'joy'))], music='discovery', sfx=[(at('g5', -0.1), 'sparkle'), (at('d2'), 'ding')])
kt('faster', ['y1', 'y2'], kids(('chin', 'curious'), ('point_up', 'happy'), chip=True), chip=True, music='none')
kt('soda', ['x7', 'x8', 'x9'], kids((pick('x9', 'down', 'shrug'), pick('x9', 'curious', 'worried')), (pick('x8', 'point_up', 'down'), 'curious'), chip=True), chip=True, music='none', sfx=[(at('x9', end=True), 'wahwah')])
tb('sun', ['m5', 'c4', 'n4', 'g6'], [('sun', 180, 640, 0.9), ('crystal_plate', 480, 1190, 0.92, dict(k=lambda tl, d: smooth((tl - T('c4', 1.0)) / max(T('g6') - T('c4', 1.0), 1))))], [gappu_t(pick('g6', 'chin', 'cheer'), pick('g6', 'curious', 'joy'))],
   chip=False, music='none', sfx=[(at('g6', -0.1), 'tada')])
tb('crystal', ['x10', 'x11', 'x12'], [('crystal_plate', 480, 1190, 0.92, dict(k=1.0))], [mili_t('chin', pick('x11', 'thinking', 'happy'))], music='reveal', sfx=[(at('x11', end=True), 'ding')])
kt('sea', ['y3', 'y4', 'y5'], kids((pick('y4', 'chin', 'up'), pick('y4', 'curious', 'shock')), ('down', 'happy'), chip=True), chip=True, music='calm', sfx=[(at('y5', end=True), 'sparkle')])
kt('riddle', ['x13'], [gappu('chin', 'curious', at=(620, 1885)), mili('hips', 'smug', at=(330, 1872))], music='playful')
kt('thick', ['a1', 'g7'], [aai(at=(825, 1872), arms='hips', expr=pick('g7', 'curious', 'kind'), look=(-0.6, 0.0)), gappu(pick('g7', 'down', 'cover_eyes'), 'worried', at=(545, 1885)), mili('down', 'smug', at=(280, 1872))], sfx=[(at('g7', end=True), 'wahwah')])
wonder('d3', [('SOLUTE', 'the thing that dissolves'), ('SOLVENT', 'the thing it dissolves in'), ('SATURATED', 'full, with no room for more')])
kt('try', ['zt', 'm6'], board=True, actors=kids(('cheer', 'joy'), ('book', 'happy'), 'happy'), music='home', fade=True, post=0.8)
bye('n5', 'c5')
EP.board(['try'], 'Try it at home!', [('m6', 'salt', 'Salt in warm water'), ('m6', 'no more', 'Till no more will hide'), ('m6', 'black plate', 'A little on a black plate'), ('m6', 'sun', 'Leave it in the sun')])
