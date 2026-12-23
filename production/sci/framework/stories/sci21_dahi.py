"""The Ways of Science, Advanced, Episode 1 (sci21): Who Lives in the Dahi? (microbes, helpful and harmful)."""
from sci.engine import *
from sci.kit2 import *

EP = Episode(
    id='sci21', title='Who Lives in the Dahi?', subtitle='The Ways of Science · Advanced 1',
    nugget='Shhh! A million tiny cooks are at work.',
    nugget_sub='Microbes are living things too small to see. Some turn milk into dahi. A few can make us ill.',
    source='', tod='morning', rain=False, seed=51, title_hold=2.4)
bind(EP)
school(EP, ('Class 8 Science · Curiosity', 'Chapter 2: The Invisible Living World'))
EP.poster_t = 4.0

EP.lines([
    ('n1', 'narrator', "At night, Aai poured warm milk into a clay pot. She added one spoon of old dahi, and went to sleep."),
    ('g1', 'gappu', "[curious]Good morning, milk! [shock]Didi! Somebody changed it!"),
    ('m1', 'mili', "It's dahi! But nobody touched it all night."),
    ('c0', 'chipku', "[smug]Nobody you could SEE. [curious]Hmm... there were millions of them. And they're still in there."),
    ('m2', 'mili', "[curious]New question! Who turned the milk into dahi?"),
    ('d1', 'dabba', "Microscope on. Making it one thousand times bigger."),
    ('g2', 'gappu', "[shock]It's full of little sausages!"),
    ('c1', 'chipku', "[joy]Meet the bacteria. They're alive, and so tiny that thousands could sit on the dot of an i."),
    ('m3', 'mili', "So that one spoon of old dahi was a spoon full of cooks!"),
    ('c2', 'chipku', "They ate the sugar in the milk, and made it sour and thick. One became two. Two became four. All night long."),
    ('x1', 'gappu', "Wait. If one becomes two, and two becomes four, how many are there in the morning?"),
    ('x2', 'dabba', "Counting. Ten times, one thousand. Twenty times, one million. My screen is too small."),
    ('x3', 'gappu', "[shock]I'm having a MILLION for breakfast?"),
    ('x4', 'aai', "[kind]Good ones, beta. They help your tummy too."),
    ('g3', 'gappu', "Let's make it faster! Boiling hot milk!"),
    ('n2', 'narrator', "They waited. And waited. What do you think happened to the tiny cooks?"),
    ('m4', 'mili', "[worried]It's still milk. The boiling milk was too hot for them."),
    ('a1', 'aai', "Warm, like a bath. That's how they like it."),
    ('y1', 'gappu', "But what do you do in winter, Aai, when it's cold?"),
    ('y2', 'aai', "[kind]I wrap the pot in an old shawl, and keep it in a warm corner."),
    ('y3', 'gappu', "[joy]She tucks them into BED!"),
    ('y4', 'dabba', "Goodnight, all one million of you."),
    ('n3', 'narrator', "Aai had one more secret, under a cloth. Bhatura dough. And it was growing."),
    ('c3', 'chipku', "That's yeast, another microbe. It eats a little sugar, and burps out bubbles of gas."),
    ('g4', 'gappu', "[joy]Burps make bhaturas fluffy? I love science!"),
    ('y5', 'chipku', "The same yeast makes your bread soft. And in idli and dosa batter, tiny microbes work all night, too."),
    ('y6', 'gappu', "[wonder]So my breakfast, my lunch AND my dinner have tiny cooks?"),
    ('x5', 'narrator', "And tiny helpers aren't only in the kitchen. Look at Mili's flower pots."),
    ('x6', 'mili', "[surprised]The dry leaves I buried last month... they've gone! There's only soft, dark soil!"),
    ('x7', 'chipku', "Microbes ate them. They turn dead leaves and peels into food for new plants. We call it compost."),
    ('x8', 'gappu', "So nothing's really rubbish?"),
    ('x9', 'chipku', "[smug]Your plastic wrapper is. Microbes can't eat that. It sits there for hundreds of years."),
    ('m5', 'mili', "[thinking]So are germs good or bad?"),
    ('c4', 'chipku', "[sure]Most don't harm you. Many help you. But a few can make you ill, and they love dirty hands."),
    ('x10', 'dabba', "Useful fact. Food kept cold, dry, or very salty stays safe longer. Microbes slow down."),
    ('x11', 'mili', "So that's why pickle has so much salt, and why dahi goes into the fridge!"),
    ('d2', 'dabba', "Scanning Gappu's hands. Oh. Oh no."),
    ('g5', 'gappu', "[small]I'm going. I'm washing. With soap."),
    ('d3', 'dabba', "Microbe: a living thing too small to see. Bacteria: the ones that make dahi. Yeast: the one that makes dough rise."),
    ('m6', 'mili', "With a grown-up, stir one spoon of dahi into a bowl of warm milk. Cover it, and don't move it. Peek in the morning."),
    ('n4', 'narrator', "[kind]The smallest cooks in the world worked all night, and nobody clapped. Little one, who helps you quietly? Go and thank them today."),
    ('c5', 'chipku', "[sure]Too small to see. Too busy to stop."),
] + COMMON)

POT = (440, 1190, 1.0)
tb('night', ['n1', 'g1', 'm1'], [('dahi', *POT, dict(k=lambda tl, d: 0.0 if tl < T('g1', -0.2) else 1.0))], [gappu_t(lambda tl, d: 'down' if tl < T('g1', 1.4) else 'up', lambda tl, d: 'happy' if tl < T('g1', 1.4) else 'shock')],
   chip=False, music='morning', light=lambda tl, d: 0.3 if tl < T('g1', -0.2) else 1.0, sfx=[(at('g1', -0.2), 'birds'), (at('g1', 1.4), 'boing')])
tb('cliffhanger', ['c0'], [('dahi', 540, 1190, 1.0, dict(k=1.0))], chip=False, music='none', post=0.9, cam=move((540, 1050, 1.3), (540, 1010, 1.9)), sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_up')])
series_intro()
title(kids(('chin', 'curious'), ('book', 'curious')))
diary('diary', 'm2', ('Who turned the milk', 'into dahi?'), 'dahi', sfx_n=2)
xr('zoom', ['d1', 'g2', 'c1'], [('microscope', 490, 930, 1.0, dict(k=0.25))], music='reveal', sfx=[(at('d1', 0.1), 'whir'), (at('g2', -0.1), 'boing')])
xr('grow', ['m3', 'c2'], [('microscope', 490, 930, 1.0, dict(k=lambda tl, d: 0.08 + 0.92 * smooth((tl - T('c2', 1.0)) / 5.0)))], music='playful', sfx=[(at('c2', 3.2), 'pop'), (at('c2', 4.0), 'pop'), (at('c2', 4.8), 'pop')])
kt('count', ['x1', 'x2', 'x3', 'x4'], [dabba(at=(225, 1880), look=(0.5, 0), eyes=pick('x2', 'normal', 'wide')), aai(at=(825, 1872), arms='hips', expr='kind', look=(-0.6, 0.0)), gappu(pick('x3', 'chin', 'up'), pick('x3', 'curious', 'shock'), at=(530, 1885))], music='none', sfx=[(at('x2', 0.1), 'whir'), (at('x3', -0.1), 'boing')])
tb('hot', ['g3', 'n2', 'm4'], [('dahi', *POT, dict(k=0.0)), ('vapour', 440, 960, 0.8, dict(k=lambda tl, d: 1.0 if tl < T('m4') else 0.2))], [gappu_t(pick('m4', 'cheer', 'shrug'), pick('m4', 'joy', 'worried'))],
   music='twist', sfx=[(at('m4', end=True), 'wahwah')])
kt('warm', ['a1'], [aai(at=(825, 1872), arms='hips', expr='kind', look=(-0.6, 0.0)), gappu('chin', 'curious', at=(540, 1885), look=(0.5, -0.4)), mili('down', 'happy', at=(280, 1872))], music='none')
kt('shawl', ['y1', 'y2', 'y3', 'y4'], [dabba(at=(225, 1880), look=(0.5, 0), eyes='happy'), aai(at=(825, 1872), arms='hips', expr='kind', look=(-0.6, 0.0)), gappu(pick('y3', 'chin', 'cheer'), pick('y3', 'curious', 'joy'), at=(530, 1885))], music='calm', sfx=[(at('y4', end=True), 'ting')])
tb('dough', ['n3', 'c3', 'g4'], [('dough_bowl', 430, 1190, 1.0, dict(k=rise('c3', 0.2, 4.0)))], [gappu_t(pick('g4', 'chin', 'cheer'), pick('g4', 'curious', 'joy'))], music='discovery',
   sfx=[(at('c3', end=True), 'pop'), (at('g4', end=True), 'boing')])
kt('batter', ['y5', 'y6'], kids((pick('y6', 'chin', 'up'), pick('y6', 'curious', 'joy')), ('down', 'happy'), chip=True), chip=True, music='none', sfx=[(at('y6', end=True), 'pop')])
tr('compost', ['x5', 'x6', 'x7'], [], [t_chipku(smile=0.8), t_gappu('chin', 'curious', x=560), t_mili(pick('x6', 'down', 'up'), pick('x6', 'curious', 'joy'), x=290)], music='calm', sfx=[(at('x6', 2.6), 'sparkle')])
screen('rubbish', ['x8', 'x9'], mode='checks', music='none', checks=lambda tl, d: checks('CAN MICROBES EAT IT?', [('Dry leaves', 1), ('Banana peel', 1), ('Plastic wrapper', 0)], k=(tl > 0.4) + (tl > 1.0) + (tl > T('x9', 0.4))), sfx=[(at('x9', 0.4), 'wahwah')])
kt('good_bad', ['m5', 'c4'], kids(('down', 'curious'), ('chin', 'curious'), chip=True), chip=True, music='none')
kt('fridge', ['zf', 'x10', 'x11'], kids(('chin', 'curious'), (pick('x11', 'down', 'point_up'), pick('x11', 'curious', 'joy')), 'happy'), sfx=[(at('x11', end=True), 'ding')])
xr('hands', ['d2'], [('microscope', 490, 930, 1.0, dict(k=0.9, kind='germ', smile=0))], music='twist', sfx=[(at('d2', 0.1), 'whir'), (at('d2', end=True), 'wahwah')])
kt('wash', ['g5'], kids(('cover_eyes', 'worried'), ('hips', 'smug'), 'happy'), sfx=[(at('g5', end=True), 'footsteps')])
wonder('d3', [('MICROBE', 'a living thing too small to see'), ('BACTERIA', 'the ones that make dahi'), ('YEAST', 'the one that makes dough rise')])
kt('try', ['zt', 'm6'], board=True, actors=kids(('cheer', 'joy'), ('book', 'happy'), 'happy'), music='home', fade=True, post=0.8)
bye('n4', 'c5')
EP.board(['try'], 'Try it at home!', [('m6', 'one spoon', 'One spoon of dahi'), ('m6', 'warm milk', 'In warm milk, not hot'), ('m6', 'Cover', "Cover it. Don't move it"), ('m6', 'morning', 'Peek in the morning')])
