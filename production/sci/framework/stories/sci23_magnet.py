"""The Ways of Science, Advanced, Episode 3 (sci23): Can a Nail Become a Magnet? (magnetic and heating effects of current)."""
from sci.engine import *
from sci.kit2 import *

EP = Episode(
    id='sci23', title='Can a Nail Become a Magnet?', subtitle='The Ways of Science · Advanced 3',
    nugget='Magnet on! Magnet off! Magnet on!',
    nugget_sub='When current flows in a wire, it makes a magnet. It can also make heat.',
    source='', tod='morning', rain=False, seed=53, title_hold=2.4)
bind(EP)
school(EP, ('Class 8 Science · Curiosity', 'Chapter 4: Electricity: Magnetic and Heating Effects'))
EP.poster_t = 97.7

EP.lines([
    ('n1', 'narrator', "Crash! A whole box of paper clips, all over the kitchen."),
    ('g1', 'gappu', "[worried]It fell by itself. Mostly."),
    ('m1', 'mili', "We need a magnet! And we've lost ours."),
    ('d1', 'dabba', "Available items: one nail, one wire, one cell. No magnet."),
    ('c0', 'chipku', "[smug]No magnet, he says. [curious]Hmm... he's looking straight at one. It's only asleep."),
    ('m2', 'mili', "[curious]New question! Can electricity make a magnet?"),
    ('c1', 'chipku', "[joy]Start with a compass. Its needle is a tiny magnet, and it points north. Now, a wire above it."),
    ('m3', 'mili', "Cell on... [surprised]The needle moved! Nobody touched it!"),
    ('c2', 'chipku', "A scientist called Oersted saw this two hundred years ago. When electricity flows in a wire, the wire acts like a magnet."),
    ('n2', 'narrator', "But one wire is only a little bit strong. How would you make it stronger?"),
    ('g2', 'gappu', "More wire! Lots and lots of wire!"),
    ('m4', 'mili', "Round and round the nail. Now join the cell."),
    ('g3', 'gappu', "[shock]The clips are JUMPING! The nail's awake!"),
    ('c3', 'chipku', "[proud]A coil, with iron inside. You've made an electromagnet."),
    ('m5', 'mili', "And when I take the wire off..."),
    ('g4', 'gappu', "They all fall down. [joy]Again! Again!"),
    ('x1', 'mili', "Can we make it even stronger? Fifty turns: five clips. Now a hundred turns..."),
    ('x2', 'gappu', "Eight, nine, TEN clips!"),
    ('x3', 'dabba', "More turns, stronger magnet. More current, stronger magnet. Remove the iron nail, and it becomes weak."),
    ('x4', 'chipku', "And if you turn the cell around, the magnet's north and south swap places."),
    ('d2', 'dabba', "Big cranes use this to lift old cars. Magnet on, lift. Magnet off, drop."),
    ('y1', 'narrator', "Think about that crane for a moment. What if its magnet could never switch off?"),
    ('y2', 'gappu', "[worried]It'd carry the same old car FOREVER!"),
    ('y3', 'chipku', "[joy]That's the best part of an electromagnet. An ordinary magnet can't let go. This one does as it's told."),
    ('y4', 'mili', "[smug]Unlike some little brothers."),
    ('x5', 'gappu', "Is there an electromagnet in our house?"),
    ('x6', 'chipku', "[smug]Many! There's one in the doorbell, in the fan, in the mixer, and in every loudspeaker."),
    ('x7', 'mili', "[surprised]So Dabba's voice comes from a magnet!"),
    ('x8', 'dabba', "Correct. I have a magnetic personality."),
    ('n3', 'narrator', "Then Mili touched the wire. And she pulled her finger back."),
    ('m6', 'mili', "[surprised]It's warm!"),
    ('c4', 'chipku', "Electricity has to push its way through a wire, and that makes heat. An iron, a geyser and a toaster all use it."),
    ('x9', 'mili', "And where does the electricity come from? What's inside the cell?"),
    ('x10', 'chipku', "Two different metals, and something sour between them. You can even make a cell with lemons, a copper strip and an iron nail."),
    ('x11', 'gappu', "[joy]Lemons can light a bulb? What CAN'T a lemon do?"),
    ('x12', 'dabba', "A very small light. You need four or five lemons, all joined in a line."),
    ('a1', 'aai', "[sure]So, small cells only, for a few seconds. And never, ever the wall socket."),
    ('g5', 'gappu', "Aai, look! I picked up all the clips!"),
    ('d3', 'dabba', "Electromagnet: a magnet you can switch off. Coil: wire wound round and round. Heating effect: a wire getting warm as current flows."),
    ('m7', 'mili', "With a grown-up, wind thin covered wire round an iron nail, fifty times. Touch the ends to one small cell, and count the clips."),
    ('n4', 'narrator', "[kind]The nail had it inside, all along. It only needed a little spark. And you, little one? What's asleep in you, waiting to wake up?"),
    ('c5', 'chipku', "[sure]Current on, magnet on. Current off, goodnight."),
] + COMMON)

NM = (440, 1190, 0.92)
kt('crash', ['n1', 'g1', 'm1', 'd1'], kids((pick('g1', 'up', 'shrug'), 'worried'), (pick('m1', 'down', 'hips'), 'curious'), 'normal'), music='playful', sfx=[(at('n1'), 'thud'), (at('g1', end=True), 'boing')])
tb('cliffhanger', ['c0'], [('bare_nail', 540, 1140, 1.0, dict(glow=lambda tl, d: smooth((tl - T('c0', -1.2, end=True)) / 0.8)))], chip=False, music='none', post=0.9, cam=move((540, 1040, 1.2), (540, 1060, 1.7)), sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_up')])
series_intro()
title(kids(('chin', 'curious'), ('book', 'curious')))
diary('diary', 'm2', ('Can electricity', 'make a magnet?'), 'emagnet', sfx_n=2)
xr('compass', ['c1', 'm3', 'c2'], [('compass_wire', 490, 930, 1.05, dict(on=rise('m3', 0.7, 0.6)))], music='reveal', sfx=[(at('m3', 0.7), 'click'), (at('m3', 1.0), 'sparkle')])
kt('more', ['n2', 'g2'], kids((pick('g2', 'chin', 'cheer'), pick('g2', 'curious', 'joy')), ('down', 'curious')), music='none')
tb('coil', ['m4', 'g3', 'c3'], [('nail_magnet', *NM, dict(on=rise('m4', -0.2, 0.7, end=True)))], [gappu_t(pick('g3', 'chin', 'up'), pick('g3', 'curious', 'shock'))], music='triumph', sfx=[(at('m4', -0.2, end=True), 'click'), (at('g3', -0.1), 'tada')])
tb('off', ['m5', 'g4'], [('nail_magnet', *NM, dict(on=lambda tl, d: 1 - smooth((tl - T('m5', -0.1, end=True)) / 0.35) + smooth((tl - T('g4', -0.4, end=True)) / 0.4)))], [gappu_t(pick('g4', 'chin', 'cheer', 1.2), pick('g4', 'curious', 'joy', 1.2))],
   music='none', post=0.9, sfx=[(at('m5', -0.1, end=True), 'click'), (at('m5', 0.1, end=True), 'slide_down'), (at('g4', -0.4, end=True), 'slide_up')])
tb('stronger', ['x1', 'x2', 'x3'], [('nail_magnet', *NM, dict(on=lambda tl, d: 1 - smooth((tl - 0.1) / 0.3) + smooth((tl - T('x1', -0.4, end=True)) / 0.4)))], [gappu_t(pick('x2', 'chin', 'cheer'), pick('x2', 'curious', 'joy'))], music='playful', sfx=[(at('x1', -0.4, end=True), 'click'), (at('x2', end=True), 'tada')])
kt('swap', ['x4'], kids(('chin', 'curious'), ('down', 'curious'), chip=True), chip=True, music='none')
kt('crane', ['zf', 'd2'], kids(('up', 'joy'), ('clap', 'happy'), 'happy'), music='discovery')
kt('let_go', ['y1', 'y2', 'y3', 'y4'], kids((pick('y2', 'chin', 'up'), pick('y2', 'curious', 'shock')), (pick('y4', 'down', 'hips'), pick('y4', 'curious', 'smug')), chip=True), chip=True, music='none', sfx=[(at('y4', end=True), 'wahwah')])
screen('house', ['x5', 'x6'], mode='checks', music='none', checks=lambda tl, d: checks('MAGNETS AT HOME', [('Doorbell', 1), ('Fan', 1), ('Mixer', 1), ('Loudspeaker', 1)], k=max(0, (tl - T('x6', 1.4)) / max(EP.L['x6']['dur'] - 1.8, 1) * 4 + 0.3)), sfx=[(at('x6', 1.4), 'bell'), (at('x6', end=True), 'ding')])
kt('voice', ['x7', 'x8'], kids(('up', 'joy'), ('up', 'shock'), 'happy'), music='playful', sfx=[(at('x8', end=True), 'wahwah')])
tb('warm', ['n3', 'm6', 'c4'], [('nail_magnet', *NM, dict(on=1.0))], [mili_t(pick('m6', 'down', 'up'), pick('m6', 'curious', 'shock'), at=(620, 2250))], music='twist', sfx=[(at('m6', -0.1), 'boing')])
kt('lemons', ['x9', 'x10', 'x11', 'x12'], kids((pick('x11', 'chin', 'cheer'), pick('x11', 'curious', 'joy')), ('down', 'curious'), 'happy', chip=True), chip=True, music='discovery', sfx=[(at('x11', end=True), 'sparkle')])
kt('rule', ['a1', 'g5'], [aai(at=(825, 1872), arms='hips', expr=pick('g5', 'tense', 'kind'), look=(-0.6, 0.0)), gappu(pick('g5', 'down', 'cheer'), pick('g5', 'curious', 'joy'), at=(545, 1885)), mili('down', 'happy', at=(280, 1872))], music='none', sfx=[(at('g5', end=True), 'sparkle')])
wonder('d3', [('ELECTROMAGNET', 'a magnet you can switch off'), ('COIL', 'wire wound round and round'), ('HEATING EFFECT', 'a wire getting warm as current flows')])
kt('try', ['zt', 'm7'], board=True, actors=kids(('cheer', 'joy'), ('book', 'happy'), 'happy'), music='home', fade=True, post=0.8)
bye('n4', 'c5')
EP.board(['try'], 'Try it at home!', [('m7', 'grown-up', 'Ask a grown-up'), ('m7', 'wind', 'Wire round a nail, 50 times'), ('m7', 'one small', 'One small cell, not the wall'), ('m7', 'count', 'Count the clips')])
