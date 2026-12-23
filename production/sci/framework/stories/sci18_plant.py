"""The Ways of Science, Intermediate, Episode 8 (sci18): Do Plants Eat Laddoos? (photosynthesis, water in stems, plant breathing)."""
from sci.engine import *
from sci.kit2 import *

EP = Episode(
    id='sci18', title='Do Plants Eat Laddoos?', subtitle='The Ways of Science · Intermediate 8',
    nugget='Shhh! Every leaf is a tiny kitchen.',
    nugget_sub='Leaves make food from sunlight, water and carbon dioxide. This is photosynthesis.',
    source='', tod='morning', rain=False, seed=38, title_hold=2.4)
bind(EP)
school(EP, ('Class 7 Science · Curiosity', 'Chapter 10: Life Processes in Plants'))
EP.poster_t = 4.0

EP.lines([
    ('n1', 'narrator', "Mili's money plant looked sad. So Gappu shared the best thing he had."),
    ('g1', 'gappu', "[kind]Eat, plant. It has extra ghee."),
    ('m1', 'mili', "[shock]Gappu! Why is there a laddoo in my plant?"),
    ('g2', 'gappu', "It looked hungry! Nobody ever gives it lunch!"),
    ('c0', 'chipku', "[curious]No mouth. No tummy. No tiffin. And still it grows taller every week. Hmm... who is cooking for this plant?"),
    ('m2', 'mili', "[curious]New question! What do plants eat, and who cooks it?"),
    ('c1', 'chipku', "[joy]Look closely at a leaf. It's not just a leaf. It's a kitchen!"),
    ('d1', 'dabba', "Zooming in."),
    ('c2', 'chipku', "Every kitchen needs a stove. The leaf uses sunlight."),
    ('m3', 'mili', "And water! It comes up from the roots."),
    ('c3', 'chipku', "And air. The leaf has tiny doors, too small to see. In goes carbon dioxide."),
    ('d2', 'dabba', "Cooking complete. Today's menu: sugar. And one extra thing. Oxygen."),
    ('g3', 'gappu', "[wonder]Plants make the air that we breathe?"),
    ('c4', 'chipku', "[sure]A lot of it, yes. This green cooking is called photosynthesis."),
    ('x1', 'gappu', "But how do we KNOW it cooked something? I can't see any food in a leaf."),
    ('x2', 'chipku', "[smug]Spoken like a scientist! The leaf stores its extra food as starch. And starch has a secret. A drop of iodine turns it blue-black."),
    ('x3', 'mili', "Let's try it on a potato. One drop, and... [surprised]it's nearly black!"),
    ('x4', 'chipku', "So a potato is full of food that the leaves made, and sent underground, to save for later."),
    ('x5', 'gappu', "[wonder]Then every potato, every roti and every laddoo... started as sunshine?"),
    ('x6', 'chipku', "[kind]Every single one, beta."),
    ('n2', 'narrator', "But Gappu had a question. How does water climb UP a plant, with no pump?"),
    ('m4', 'mili', "Let's ask a white flower. One flower, one glass of blue water."),
    ('n3', 'narrator', "They waited all night long. What do you think happened?"),
    ('g4', 'gappu', "[shock]The flower drank the colour! It's turning blue!"),
    ('c5', 'chipku', "The stem is full of thin pipes. Water climbs up them, to every leaf and petal."),
    ('x7', 'dabba', "There are two sets of pipes. Xylem carries the water up. Phloem carries the food to the rest of the plant."),
    ('x8', 'mili', "Like two lifts in one building!"),
    ('g5', 'gappu', "So the leaf cooks, the stem carries, and the roots drink. It's a team!"),
    ('n4', 'narrator', "That night, Gappu pushed the plant under his bed, to keep it safe. Was that a good idea?"),
    ('m5', 'mili', "[worried]Three days in the dark! Look, it's turning yellow!"),
    ('c6', 'chipku', "No light, no cooking. And it breathes day and night, just like you. So it was using up its food, and making none."),
    ('g6', 'gappu', "[small]Sorry, plant. I thought you were scared."),
    ('n5', 'narrator', "They put it back in the window. And slowly, slowly, new green leaves came."),
    ('x9', 'gappu', "[joy]I'll give it a present. TEN glasses of water!"),
    ('x10', 'mili', "[worried]No! The roots breathe the air inside the soil. If the soil is full of water, they can't."),
    ('x11', 'gappu', "[thinking]No laddoo. No bed. No swimming. [kind]Then I'll just sit with it, in the sun."),
    ('x12', 'narrator', "And do you know, that was the best present of all."),
    ('d3', 'dabba', "Photosynthesis: making food with sunlight. Carbon dioxide: a gas that leaves take in. Oxygen: a gas that leaves give out."),
    ('m6', 'mili', "Put a white flower in water with food colour. Look at it after two hours, and again the next morning."),
    ('a1', 'aai', "And take that laddoo out, before the ants find it!"),
    ('n6', 'narrator', "[kind]Gappu loved the plant, in the way HE likes to be loved. But it needed light, not laddoos. Ask the ones you love, what do you need?"),
    ('c7', 'chipku', "[sure]Sun, water, air. That's lunch, for a leaf."),
] + COMMON)

POT = (440, 1190, 0.88)
tb('feed', ['n1', 'g1'], [('pot_plant', *POT, dict(droop=0.7, laddoo=lambda tl, d: 1.0 if tl > T('g1', -0.3) else 0.0))], [gappu_t(pick('g1', 'down', 'give'), 'kind', look=(-0.4, -0.6))],
   chip=False, music='morning', sfx=[(at('g1', -0.3), 'pop')])
kt('why_laddoo', ['m1', 'g2'], [gappu(pick('g2', 'down', 'shrug'), 'worried', at=(620, 1885), look=(-0.6, -0.4)), mili(pick('m1', 'down', 'hips', 1.2), pick('g2', 'shock', 'curious'), at=(330, 1872), look=(0.6, 0.1))],
   sfx=[(at('m1', -0.1), 'boing')])
tb('cliffhanger', ['c0'], [('pot_plant', 540, 1190, 0.95, dict(droop=0.6, laddoo=1.0))], chip=False, music='none', post=0.9, cam=move((540, 1020, 1.25), (540, 900, 1.7)), sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_down')])
series_intro()
title(kids(('shrug', 'curious'), ('book', 'curious')))
diary('diary', 'm2', ('What do plants eat,', 'and who cooks it?'), 'plant', sfx_n=2)
tb('kitchen', ['c1', 'd1'], [('pot_plant', *POT, dict(droop=0.3))], [mili_t('chin', 'curious')], music='reveal', cam=move(TABLE, (470, 1000, 1.45), at('d1')), sfx=[(at('d1'), 'blip')])
_kk = lambda tl, d: smooth((tl - T('c2', 1.6)) / 0.6) + smooth((tl - T('m3')) / 0.6) + smooth((tl - T('c3', -1.4, end=True)) / 0.6)
xr('cook', ['c2', 'm3', 'c3'], [('leaf_kitchen', 490, 1010, 0.76, dict(k=_kk))], music='teamwork', cam=fixed(540, 960, 1.0), sfx=[(at('c2', 1.6), 'pop'), (at('m3'), 'pop'), (at('c3', -1.4, end=True), 'pop')])
xr('ready', ['d2', 'g3', 'c4'], [('leaf_kitchen', 490, 1010, 0.76, dict(k=lambda tl, d: 3 + smooth((tl - T('d2', 1.0)) / 0.6)))], music='discovery', cam=fixed(540, 960, 1.0), sfx=[(at('d2', 1.0), 'tada')])
kt('proof', ['x1', 'x2'], kids(('shrug', 'curious'), ('down', 'thinking'), chip=True), chip=True, music='none')
tb('potato', ['x3', 'x4'], [('potato', 440, 1190, 1.0, dict(k=rise('x3', 1.6, 2.2)))], [mili_t('chin', pick('x3', 'curious', 'surprised', 2.2))], music='twist', sfx=[(at('x3', 1.6), 'drips'), (at('x3', -0.9, end=True), 'sparkle')])
kt('sunshine', ['x5', 'x6'], kids(('up', 'joy'), ('clap', 'happy'), 'happy', chip=True), chip=True, music='wise', sfx=[(at('x5', end=True), 'sparkle')])
tb('flower', ['n2', 'm4'], [('ink_flower', 440, 1190, 0.72, dict(k=lambda tl, d: 0.06))], [mili_t('chin', 'thinking')], music='twist')
tb('night', ['n3', 'g4', 'c5'], [('ink_flower', 440, 1190, 0.72, dict(k=lambda tl, d: 0.06 + 0.94 * smooth(tl / max(T('g4', 0.3), 1))))], [gappu_t(pick('g4', 'chin', 'up'), pick('g4', 'curious', 'joy'))], fade=True,
   sfx=[(0.4, 'tap'), (at('g4', -0.1), 'sparkle')])
tb('pipes', ['x7', 'x8'], [('ink_flower', 440, 1190, 0.72, dict(k=1.0))], [mili_t(pick('x8', 'chin', 'point_up'), pick('x8', 'curious', 'joy'))], chip=False, music='none', sfx=[(at('x7', 1.6), 'ding'), (at('x7', -2.4, end=True), 'ding')])
kt('team', ['g5'], kids(('cheer', 'joy'), ('clap', 'happy'), 'happy'), music='triumph', sfx=[(at('g5', end=True), 'tada')])
tb('dark', ['n4', 'm5', 'c6'], [('pot_plant', *POT, dict(droop=lambda tl, d: 0.3 + 0.7 * smooth(tl / 4), pale=lambda tl, d: smooth(tl / 4)))], [mili_t(pick('m5', 'down', 'cover_eyes'), 'worried')], fade=True, music='none',
   light=lambda tl, d: 0.25 if tl < T('m5', -0.3) else 1.0, sfx=[(at('m5', -0.3), 'click')])
kt('sorry', ['g6'], [gappu('cover_eyes', 'worried', at=(560, 1885)), mili('down', 'kind', at=(290, 1872))])
tb('back', ['n5'], [('sun', 180, 620, 0.9), ('pot_plant', *POT, dict(droop=lambda tl, d: 1 - smooth(tl / d), pale=lambda tl, d: 1 - smooth(tl / d)))], [gappu_t('clap', 'joy')], chip=False, music='home', post=1.0, sfx=[(0.3, 'birds')])
kt('present', ['x9', 'x10', 'x11'], [gappu(lambda tl, d: 'cheer' if tl < T('x10') else 'chin', lambda tl, d: 'joy' if tl < T('x10') else 'curious', at=(620, 1885), look=(-0.5, -0.3)), mili(pick('x10', 'down', 'up'), pick('x10', 'curious', 'worried'), at=(320, 1872))], music='playful', sfx=[(at('x10', -0.1), 'boing')])
tb('sit', ['x12'], [('sun', 180, 620, 0.9), ('pot_plant', 440, 1190, 0.76)], [gappu_t('down', 'happy')], chip=False, music='home', post=0.8, sfx=[(0.3, 'birds')])
wonder('d3', [('PHOTOSYNTHESIS', 'making food with sunlight, in a leaf'), ('CARBON DIOXIDE', 'a gas that leaves take in'), ('OXYGEN', 'a gas that leaves give out')])
kt('try', ['zt', 'm6', 'a1'], board=True, actors=[aai(at=(850, 1872), arms=pick('a1', 'down', 'hips'), expr='kind', look=(-0.6, 0.0)), gappu('cheer', 'joy', at=(560, 1885)), mili('book', 'happy', at=(285, 1872), book=True)],
   fade=True, post=0.8, sfx=[(at('a1', end=True), 'wahwah')])
bye('n6', 'c7')
EP.board(['try'], 'Try it at home!', [('m6', 'white flower', 'One white flower'), ('m6', 'food colour', 'Water with food colour'), ('m6', 'two hours', 'Look after two hours'), ('m6', 'next morning', 'Look the next morning')])
