"""The Ways of Science, Intermediate, Episode 4 (sci14): Can You Un-Burn a Roti? (physical and chemical changes)."""
from sci.engine import *
from sci.kit2 import *

EP = Episode(
    id='sci14', title='Can You Un-Burn a Roti?', subtitle='The Ways of Science · Intermediate 4',
    nugget='Ice can come back. Burnt roti? Uh-oh!',
    nugget_sub='A physical change makes nothing new. A chemical change makes a new substance.',
    source='', tod='morning', rain=False, seed=34, title_hold=2.4)
bind(EP)
school(EP, ('Class 7 Science · Curiosity', 'Chapter 5: Changes Around Us: Physical and Chemical'))
EP.poster_t = 6.0

EP.lines([
    ('n1', 'narrator', "Aai had one rule. Gappu, watch the roti. Just for one minute."),
    ('g1', 'gappu', "[joy]Easy! I'm watching. I'm watching. Ooh, a butterfly!"),
    ('n2', 'narrator', "Sniff, sniff. Do you smell that?"),
    ('g2', 'gappu', "[shock]It's black! Quick, put it in the fridge! It will un-burn!"),
    ('c0', 'chipku', "[curious]Ice melts, and freezes back. But can a burnt roti go back? [smug]Hmm... ask the fridge."),
    ('m1', 'mili', "[curious]New question! Why can some things change back, and some things can't?"),
    ('n3', 'narrator', "One hour later, the roti was cold. And still very, very black."),
    ('g3', 'gappu', "[disappointed]The fridge is broken."),
    ('c1', 'chipku', "[joy]The fridge is fine, beta. There are two kinds of change. Watch."),
    ('m2', 'mili', "Ice melts into water. Put it back in the freezer, and it's ice again."),
    ('c2', 'chipku', "It looked different, but it was water all along. Nothing new was made. That's a physical change."),
    ('g4', 'gappu', "Tearing paper?"),
    ('m3', 'mili', "Small paper is still paper. Physical!"),
    ('c3', 'chipku', "But burning made something new. Black carbon, and smoke. New stuff means a chemical change."),
    ('n4', 'narrator', "How do you catch a chemical change? You look for clues, like a detective."),
    ('d1', 'dabba', "Clue one: bubbles of a new gas. Clue two: a new colour. Clue three: a new smell. Clue four: heat or light."),
    ('m4', 'mili', "[excited]Let's catch one! Vinegar in the bottle. Baking soda in the balloon. Tip it in!"),
    ('g5', 'gappu', "[wonder]Whoa! The balloon is growing by itself!"),
    ('c4', 'chipku', "Nobody blew into it. Vinegar and baking soda made a brand new gas. Carbon dioxide."),
    ('x1', 'narrator', "Now for a puzzle. Aai lit a candle. Look closely, because two changes are happening at the same time."),
    ('x2', 'mili', "The wax melts, and drips, and then it goes hard again. That's physical!"),
    ('x3', 'chipku', "[sure]And up at the flame, some of the wax is burning away. You get light, and heat, and new gases. That's chemical."),
    ('x4', 'gappu', "[wonder]Two changes, in one candle!"),
    ('x5', 'chipku', "A fire is always hungry for three things. Something to burn, enough heat, and oxygen from the air."),
    ('x6', 'aai', "[sure]Watch what happens if I take one away. And only grown-ups do this."),
    ('x7', 'mili', "The flame's getting smaller... and smaller... [surprised]It's gone out!"),
    ('x8', 'dabba', "No oxygen, no fire. That is why we cover a small fire, to put it out."),
    ('g6', 'gappu', "[small]So chemical changes are the bad ones? They burn things."),
    ('a1', 'aai', "[kind]Come here. Raw dough. Would you eat this?"),
    ('g7', 'gappu', "[disgusted]Chhee, no."),
    ('n5', 'narrator', "On the hot tawa, the dough turned golden, and puffed up like a little moon."),
    ('a2', 'aai', "Cooking is a chemical change too. So is milk turning into dahi."),
    ('g8', 'gappu', "[joy]Then I love chemistry! Two more, please!"),
    ('x9', 'chipku', "Some chemical changes are slow. A gate rusts. A cut apple turns brown."),
    ('x10', 'gappu', "[surprised]My apple does chemistry in my tiffin box?"),
    ('x11', 'aai', "[smug]Every day. A few drops of lemon will slow it down."),
    ('x12', 'narrator', "So, my friend, look around your kitchen tonight. How many changes can you count? And which ones can go back?"),
    ('d2', 'dabba', "Physical change: nothing new is made. Chemical change: something new is made."),
    ('m5', 'mili', "With a grown-up, put two spoons of vinegar in a bottle, and one spoon of baking soda in a balloon. Fit it on top, and lift!"),
    ('n6', 'narrator', "[kind]We can't un-burn a roti, little one. But we can say sorry, and make the next one together. And that one often tastes the best."),
    ('c5', 'chipku', "[sure]Did something new appear? Then it's chemistry."),
] + COMMON)

kt('watch', ['n1', 'g1'], [aai(at=(850, 1872), arms='hips', expr='kind', look=(-0.6, 0.1)), gappu(pick('g1', 'hips', 'point_up', 2.2), pick('g1', 'proud', 'joy'), at=(500, 1885),
                                                                                              look=(-0.5, -0.4))], music='morning', sfx=[(at('g1', 2.4), 'slide_up')])
tb('burnt', ['n2', 'g2'], [('roti_change', 440, 1190, 0.85, dict(burn=lambda tl, d: smooth(tl / 2.5), puff=0.0))], [gappu_t(pick('g2', 'down', 'up'), pick('g2', 'curious', 'shock'), at=(540, 2080))],
   chip=False, music='twist', sfx=[(at('g2', -0.1), 'boing')])
tb('cliffhanger', ['c0'], [('roti_change', 480, 1190, 0.95, dict(burn=1.0)), ], chip=False, music='none', post=0.9, cam=move((520, 1040, 1.3), (520, 1080, 1.8)),
   sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_down')])
series_intro()
title(kids(('chin', 'worried'), ('book', 'curious')))
diary('diary', 'm1', ('Why can some things', "change back, and some", "things can't?"), 'roti', sfx_n=2)
kt('fridge', ['n3', 'g3', 'c1'], kids((pick('g3', 'chin', 'shrug'), pick('g3', 'curious', 'worried')), ('hips', 'smug'), chip=True), chip=True, music='reveal', sfx=[(at('g3', end=True), 'wahwah')])
tb('ice', ['m2', 'c2'], [('ice_tray', 420, 1190, 1.3, dict(melt=lambda tl, d: smooth((tl - T('m2')) / 1.8) * (1 - smooth((tl - T('m2', -1.2, end=True)) / 1.6))))],
   [mili_t('point_r', 'happy', at=(330, 2260))], music='calm', sfx=[(at('m2', -0.4, end=True), 'sparkle')])
tb('tear', ['g4', 'm3', 'c3'], [('torn_paper', 290, 1190, 0.68, dict(k=rise('g4', 0.2, 0.6))), ('roti_change', 560, 1190, 0.5, dict(burn=1.0))],
   [gappu_t('chin', 'curious', at=(520, 2090))], music='none', sfx=[(at('g4', 0.2), 'chalk')])
screen('clues', ['n4', 'd1'], mode=pick('d1', 'eyes', 'checks', -0.2), eyes='happy', music='playful',
       checks=lambda tl, d: checks('CHEMICAL CHANGE CLUES', [('1. Bubbles of a new gas', None), ('2. A new colour', None), ('3. A new smell', None), ('4. Heat or light', None)],
                                   k=max(0.0, (tl - T('d1')) / max(EP.L['d1']['dur'], 1) * 4 + 0.3)))
_k = lambda tl, d: smooth((tl - T('m4', -0.1, end=True)) / 3.0)
tb('balloon', ['m4', 'g5', 'c4'], [('balloon_bottle', 460, 1190, 0.88, dict(k=_k, fizz=lambda tl, d: smooth((tl - T('m4', -0.3, end=True)) / 0.4)))],
   [gappu_t(pick('g5', 'chin', 'up'), pick('g5', 'curious', 'joy'), at=(760, 2090)), mili_t('point_r', 'joy', at=(210, 2280), scale=1.35)], chip=False, music='discovery',
   gap=0.8, sfx=[(at('m4', -0.3, end=True), 'drips'), (at('g5', -0.4), 'slide_up')])
tb('candle', ['x1', 'x2', 'x3', 'x4'], [('candle', 440, 1190, 1.0, dict(k=lambda tl, d: 0.8 * smooth(tl / d)))], [gappu_t(pick('x4', 'chin', 'up'), pick('x4', 'curious', 'joy'))], music='calm', sfx=[(at('x4', end=True), 'sparkle')])
screen('hungry', ['x5'], mode='checks', music='none', checks=lambda tl, d: checks('WHAT A FIRE NEEDS', [('Something to burn', 1), ('Enough heat', 1), ('Oxygen from the air', 1)], k=(tl > T('x5', 2.6)) + (tl > T('x5', 4.0)) + (tl > T('x5', -1.6, end=True))),
       sfx=[(at('x5', 2.6), 'ding'), (at('x5', 4.0), 'ding'), (at('x5', -1.6, end=True), 'ding')])
tb('cover', ['x6', 'x7', 'x8'], [('candle', 440, 1190, 0.9, dict(k=0.8, cover=rise('x6', -1.4, 1.2, end=True), lit=lambda tl, d: 1 - smooth((tl - T('x7', 0.2)) / max(EP.L['x7']['dur'] - 1.4, 1))))], [mili_t('chin', pick('x7', 'curious', 'surprised'))], music='twist',
   sfx=[(at('x6', -0.4, end=True), 'tap'), (at('x7', -0.9, end=True), 'whoosh')])
kt('dough', ['g6', 'a1', 'g7'], [aai(at=(830, 1872), arms=pick('a1', 'down', 'give'), expr='kind', look=(-0.6, 0.1)), gappu(pick('g7', 'down', 'cover_eyes'), 'worried', at=(500, 1885))], music='none')
tb('puff', ['n5', 'a2', 'g8'], [('roti_change', 440, 1190, 0.9, dict(dough=lambda tl, d: 1 - smooth(tl / 2.6), puff=lambda tl, d: smooth((tl - T('n5', 2.4)) / 1.6)))],
   [gappu_t(pick('g8', 'down', 'cheer'), pick('g8', 'curious', 'joy'), at=(540, 2080))], chip=False, music='triumph', sfx=[(at('n5', -1.0, end=True), 'slide_up'), (at('g8'), 'tada')])
kt('slow', ['x9', 'x10', 'x11'], [chipku(smile=0.7), aai(at=(825, 1872), arms='hips', expr=pick('x11', 'kind', 'smug'), look=(-0.6, 0.0)), gappu(pick('x10', 'down', 'up'), pick('x10', 'curious', 'shock'), at=(520, 1885)), mili('down', 'happy', at=(255, 1872))], chip=True, music='none', sfx=[(at('x11', end=True), 'wahwah')])
kt('count', ['x12'], [gappu('chin', 'curious', at=(620, 1885)), mili('book', 'happy', at=(330, 1872), book=True)], music='home')
wonder('d2', [('PHYSICAL CHANGE', 'nothing new is made: melting, tearing'), ('CHEMICAL CHANGE', 'something new is made: burning, cooking')])
tb('try', ['zt', 'm5'], [('balloon_bottle', 540, 1192, 0.55, dict(k=lambda tl, d: smooth((tl - T('m5', -1.0, end=True)) / 1.6), fizz=rise('m5', -1.0, 0.4, end=True)))], chip=False, music='home', fade=True, post=1.4,
   cam=fixed(540, 640, 1.0))
bye('n6', 'c5')
EP.board(['try'], 'Try it at home!', [('m5', 'With a grown', 'Ask a grown-up'), ('m5', 'two spoons', 'Bottle: 2 spoons vinegar'), ('m5', 'one spoon', 'Balloon: 1 spoon baking soda'), ('m5', 'lift', 'Fit it on, and lift!')])
