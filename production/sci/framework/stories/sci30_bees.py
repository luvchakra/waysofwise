"""The Ways of Science, Advanced, Episode 10 (sci30): What If the Bees Went on Holiday? (how nature works in harmony; our Earth).
The last episode of Advanced."""
from sci.engine import *
from sci.kit2 import *
from sci.kit2 import _shot

EP = Episode(
    id='sci30', title='What If the Bees Went on Holiday?', subtitle='The Ways of Science · Advanced 10',
    nugget='Bzzz! Everyone here has a job.',
    nugget_sub='Plants, animals, air and water all need one another. And we all share one Earth.',
    source='', tod='morning', rain=False, seed=60, title_hold=2.4)
bind(EP)
school(EP, ('Class 8 Science · Curiosity', 'Chapters 12 and 13: Harmony in Nature, and Our Home, Earth'))
EP.season_thanks = 'Thank you for asking Why with Mili, Gappu, Chipku and Dabba.'
EP.season_next = 'Thirty questions done. A million to go. Stay curious.'
EP.poster_t = 6.0

EP.lines([
    ('n1', 'narrator', "One sunny morning, a bee landed on Gappu's guava."),
    ('g1', 'gappu', "[scared]Go away! Shoo! Bees should all go on holiday. FOREVER!"),
    ('n2', 'narrator', "Bzzzz. Off she went."),
    ('g2', 'gappu', "[proud]There. Nobody needs bees."),
    ('c0', 'chipku', "[curious]Nobody? Hmm... [smug]Then say goodbye to that guava, beta. It was her idea."),
    ('m1', 'mili', "[curious]The last question of our Why Diary! What if the bees went away?"),
    ('c1', 'chipku', "Watch her work. She drinks from a flower, and yellow dust sticks to her legs. Pollen."),
    ('m2', 'mili', "She carries it to the next flower, and THAT flower can make a fruit!"),
    ('c2', 'chipku', "[sure]That's pollination. Then a bird eats the fruit, drops the seeds, and new flowers grow."),
    ('x1', 'gappu', "Does she do only one flower a day?"),
    ('x2', 'dabba', "One bee can visit hundreds of flowers in a day. And to make one spoon of honey, a whole team of bees must work together."),
    ('x3', 'gappu', "[small]I had three spoons this morning."),
    ('g3', 'gappu', "It goes round and round!"),
    ('n3', 'narrator', "Now, let's send the bee on holiday. Watch closely. Who goes next?"),
    ('g4', 'gappu', "[worried]The flowers... the fruit... [shock]even the BIRD?"),
    ('d1', 'dabba', "Everything is connected. Take away one, and the others fall too."),
    ('x4', 'mili', "It happened for real! In some places, there are so few bees that farmers carry pollen by hand, with little brushes. Flower by flower."),
    ('x5', 'gappu', "[surprised]That would take forever!"),
    ('x6', 'chipku', "A bee does it for free, and she sings while she works."),
    ('y1', 'mili', "And she has helpers! Butterflies, birds, and even bats carry pollen."),
    ('y2', 'gappu', "[surprised]BATS?"),
    ('y3', 'chipku', "[smug]At night, while you're snoring. So many workers, and nobody ever sends them a thank you card."),
    ('y4', 'gappu', "I'll make one. With glitter."),
    ('g5', 'gappu', "[upset]Come back, bee! I'm sorry! You can have my guava!"),
    ('c3', 'chipku', "[kind]And it's not only bees. Trees give shade. Worms make soil. Even fungus has a job, cleaning up."),
    ('x7', 'mili', "And who eats whom? Grass, then a grasshopper, then a frog, then a snake, then an eagle!"),
    ('x8', 'chipku', "[sure]That's a food chain. Join many chains together, and you get a food web. Pull one thread, and the whole web shakes."),
    ('x9', 'gappu', "Where am I in the web?"),
    ('x10', 'chipku', "[smug]Right next to the laddoos."),
    ('n4', 'narrator', "Dabba zoomed out. Past the terrace. Past the clouds. Until they could see everybody's home."),
    ('m3', 'mili', "[wonder]It's so blue."),
    ('d2', 'dabba', "Not too hot. Not too cold. Water, and a thin blanket of air. We know of no other planet with life."),
    ('g6', 'gappu', "In the WHOLE universe?"),
    ('c4', 'chipku', "Not one that we've found. So this one is worth looking after."),
    ('x11', 'dabba', "The air also keeps us warm, like a blanket. But smoke from cars and factories makes that blanket thicker. So the Earth is getting too warm."),
    ('x12', 'mili', "So we walk more, we plant trees, and we switch off the lights!"),
    ('a1', 'aai', "[kind]We can start with the terrace. Who wants to plant something for the bees?"),
    ('g7', 'gappu', "[joy]ME! And I'll make a sign. Bees welcome!"),
    ('d3', 'dabba', "Pollination: carrying pollen from flower to flower. Food web: who eats whom, all joined up. Habitat: the place where a living thing has its home."),
    ('m4', 'mili', "Plant marigold or tulsi in a pot. Put out a shallow plate of water. Then sit very still, and count your visitors."),
    ('n5', 'narrator', "[kind]You're a part of this too, little one. Not too small, and never extra. The world is a circle, and it has a place with your name on it."),
    ('c5', 'chipku', "[sure]Everybody has a job. Yours is to wonder."),
] + COMMON)

BED = ('flower_bed', 540, 1560, 1.0)
tr('landing', ['n1', 'g1', 'n2', 'g2'], [('guava', 700, 1165, 1.9), ('bee', lambda tl, d: 700 + 500 * smooth((tl - T('n2')) / 1.4), lambda tl, d: 1080 - 500 * smooth((tl - T('n2')) / 1.4), 0.9)],
   [t_gappu(lambda tl, d: 'give' if tl < T('g1') else 'up' if tl < T('g2') else 'hips', lambda tl, d: 'happy' if tl < T('g1') else 'shock' if tl < T('g2') else 'smug', x=520), t_mili('down', pick('g2', 'happy', 'curious'), x=230)],
   music='playful', sfx=[(at('g1', -0.1), 'boing'), (at('n2', 0.2), 'whoosh')])
tr('cliffhanger', ['c0'], [('guava', 540, 1050, 5.0)], [], music='none', post=0.9, cam=move((540, 1100, 1.1), (540, 1060, 1.6)), sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_down')])
series_intro()
title([t_dabba('happy'), t_gappu('chin', 'curious'), t_mili('book', 'curious', book=True)], base=TR)
diary('diary', 'm1', ('What if the bees', 'went away?'), 'bees', sfx_n=2)
tr('work', ['c1', 'm2'], [BED, ('bee', lambda tl, d: lerp(330, 560, smooth((tl - T('m2', 0.4)) / 1.8)), lambda tl, d: 1290 - 130 * math.sin(math.pi * smooth((tl - T('m2', 0.4)) / 1.8)), 0.85)], [], music='calm', cam=fixed(540, 1180, 1.1), sfx=[(at('m2', 2.2), 'sparkle')])
xr('ring', ['c2', 'g3'], [('life_ring', 490, 930, 0.92, dict(k=lambda tl, d: 1.0 + 3.5 * smooth((tl - T('c2', 0.4)) / max(T('c2', 0, end=True) - 0.8, 1))))], music='discovery', cam=fixed(540, 960, 1.0), sfx=[(at('g3', end=True), 'ding')])
tr('honey', ['x1', 'x2', 'x3'], [], [t_dabba('happy'), t_gappu(pick('x3', 'chin', 'cover_eyes'), pick('x3', 'curious', 'worried'), x=520), t_mili('down', 'happy', x=250)], music='none', sfx=[(at('x3', end=True), 'wahwah')])
xr('holiday', ['n3', 'g4', 'd1'], [('life_ring', 490, 930, 0.92, dict(k=5.0, gone=lambda tl, d: min(1.0, smooth((tl - T('n3', 1.2)) / 1.0) * 0.25 + 0.75 * smooth((tl - T('g4')) / 4.0))))], music='twist', cam=fixed(540, 960, 1.0), sfx=[(at('n3', 1.4), 'whoosh'), (at('g4', 0.6), 'slide_down')])
tr('brushes', ['x4', 'x5', 'x6'], [], [t_chipku(smile=0.8), t_gappu(pick('x5', 'chin', 'up'), pick('x5', 'curious', 'shock'), x=560), t_mili('point_up', 'curious', x=280)], music='none', sfx=[(at('x5', -0.1), 'boing')])
tr('bats', ['y1', 'y2', 'y3', 'y4'], [], [t_chipku(smile=0.8), t_gappu(pick('y2', 'chin', 'up'), pick('y2', 'curious', 'shock'), x=560), t_mili('down', 'happy', x=280)], music='none', sfx=[(at('y2', -0.1), 'boing'), (at('y4', end=True), 'sparkle')])
tr('sorry', ['g5', 'c3'], [('bee', lambda tl, d: lerp(1150, 720, smooth((tl - T('g5', 1.0)) / 1.6)), lambda tl, d: lerp(700, 1040, smooth((tl - T('g5', 1.0)) / 1.6)), 0.9)], [t_chipku(smile=0.8), t_gappu(pick('c3', 'give', 'clap'), pick('c3', 'worried', 'joy'), x=540), t_mili('down', 'kind', x=250)],
   music='home', sfx=[(at('g5', 1.0), 'whoosh')])
screen('chain', ['x7', 'x8'], mode='checks', music='discovery', checks=lambda tl, d: checks('A FOOD CHAIN', [('Grass', 'makes food'), ('Grasshopper', 'eats grass'), ('Frog', 'eats grasshopper'), ('Snake', 'eats frog'), ('Eagle', 'eats snake')], k=max(0, (tl - 1.2) / max(T('x7', -1.2, end=True), 1) * 5 + 0.3)), sfx=[(at('x7', 1.4), 'ding'), (at('x7', end=True), 'ding')])
tr('where', ['x9', 'x10'], [], [t_chipku(smile=0.8), t_gappu(pick('x10', 'chin', 'cheer'), pick('x10', 'curious', 'joy'), x=560), t_mili('clap', 'joy', x=280)], music='none', sfx=[(at('x10', end=True), 'boing')])
_shot('home', ['n4', 'm3', 'd2', 'g6', 'c4', 'x11', 'x12'], **SPACE, cam=move((540, 960, 1.25), (540, 960, 0.98)), props_back=[('blanket', 500, 930, 1.0)], music='wise', sfx=[(0.3, 'whir')])
tr('plant', ['a1', 'g7'], [], [aai(at=(850, 1790), scale=1.0, arms='down', expr='kind', look=(-0.6, 0)), t_gappu(pick('g7', 'down', 'cheer'), pick('g7', 'happy', 'joy'), x=560), t_mili('clap', 'joy', x=290)], music='triumph', sfx=[(at('g7', -0.1), 'tada')])
wonder('d3', [('POLLINATION', 'carrying pollen from flower to flower'), ('FOOD WEB', 'who eats whom, all joined up'), ('HABITAT', 'where a living thing has its home')])
kt('try', ['zt', 'm4'], board=True, actors=kids(('cheer', 'joy'), ('book', 'happy'), 'happy'), music='playful', fade=True, post=0.8)
bye('n5', 'c5')
EP.board(['try'], 'Try it at home!', [('m4', 'Plant', 'Plant marigold or tulsi'), ('m4', 'plate', 'A shallow plate of water'), ('m4', 'still', 'Sit very still'), ('m4', 'count', 'Count your visitors')])
