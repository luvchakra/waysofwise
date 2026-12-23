"""The Ways of Science, Intermediate, Episode 1 (sci11): Who Painted My Kurta Red? (acids, bases and neutral things)."""
from sci.engine import *
from sci.kit2 import *

EP = Episode(
    id='sci11', title='Who Painted My Kurta Red?', subtitle='The Ways of Science · Intermediate 1',
    nugget='Soap says red! Lemon says yellow! Haldi tells all.',
    nugget_sub='Haldi turns red with a base, like soap, and stays yellow with an acid, like lemon.',
    source='', tod='morning', rain=False, seed=31, title_hold=2.4)
bind(EP)
school(EP, ('Class 7 Science · Curiosity', 'Chapter 2: Exploring Substances: Acidic, Basic, and Neutral'))
EP.poster_t = 9.0

EP.lines([
    ('n1', 'narrator', "It was a special lunch, and Mili wore her new white kurta. Then came the dal. Plop!"),
    ('m1', 'mili', "[shock]Oh no! Haldi, on my new kurta!"),
    ('a1', 'aai', "[kind]Don't worry. A little soap will fix it."),
    ('g1', 'gappu', "[shock]Didi! The yellow stain turned RED!"),
    ('c0', 'chipku', "[smug]Yellow goes in, red comes out. [curious]Hmm... that stain isn't dirty. It's a spy."),
    ('m2', 'mili', "[curious]New question! Why did yellow haldi turn red, just because of soap?"),
    ('n2', 'narrator', "Down the wall came four sticky feet, and one very big smile."),
    ('c1', 'chipku', "[joy]Arre! Haldi is a colour detective. Rub it on paper, and it tells you secrets."),
    ('n3', 'narrator', "So they made little strips of yellow haldi paper. What do you think lemon will do?"),
    ('g2', 'gappu', "Lemon... still yellow. Boring!"),
    ('m3', 'mili', "Now soapy water. [surprised]Red!"),
    ('g3', 'gappu', "Salt water... yellow. Baking soda... [joy]RED!"),
    ('c2', 'chipku', "Sour things, like lemon, imli and dahi, have acids in them. Haldi stays yellow for them."),
    ('c3', 'chipku', "Soap and baking soda are bases. Bases feel slippery, and they turn haldi red."),
    ('d1', 'dabba', "Salt water and sugar water are neither. They are neutral."),
    ('x1', 'narrator', "But one detective is never enough. So Aai went up to the terrace, and came back with a red hibiscus flower."),
    ('x2', 'aai', "[kind]Soak the petals in warm water, and you get pink water. Now try your lemon in that."),
    ('x3', 'mili', "Lemon makes it bright, bright pink! And soap makes it... [surprised]green?"),
    ('x4', 'gappu', "[wonder]A flower that tells tales!"),
    ('x5', 'chipku', "[smug]Haldi only catches bases. Hibiscus catches acids and bases, both. We call them indicators."),
    ('x6', 'dabba', "Scientists use one called litmus. It comes from lichen, which grows on trees and rocks. Acid turns blue litmus red. A base turns red litmus blue."),
    ('g4', 'gappu', "So I can taste everything, and find the acids!"),
    ('a2', 'aai', "[worried]No, Gappu! Some acids and bases burn. We never taste or touch things to test them."),
    ('c4', 'chipku', "That's why we send haldi. Haldi doesn't mind."),
    ('n4', 'narrator', "But Mili was looking at her poor red kurta. And then, she looked at the lemon."),
    ('m4', 'mili', "[thinking]If soap turned it red... could lemon turn it back?"),
    ('g5', 'gappu', "[wonder]It's yellow again! It's magic!"),
    ('c5', 'chipku', "[sure]Not magic. An acid and a base cancel each other out. That's called neutralisation."),
    ('n5', 'narrator', "And just then, a red ant walked over Gappu's foot. Ouch!"),
    ('d2', 'dabba', "An ant's bite pushes in a tiny bit of acid."),
    ('m5', 'mili', "[excited]Then we need a base! Aai, baking soda paste?"),
    ('g6', 'gappu', "Ahh. Better. [smug]Bad luck, ant."),
    ('x7', 'dabba', "Farmers do this too. If the soil is too acidic, they mix in a little lime. Lime is a base."),
    ('x8', 'mili', "So a farmer is a doctor for the soil!"),
    ('x9', 'chipku', "[sure]Exactly. And when a tummy makes too much acid, the doctor gives a medicine with a gentle base in it."),
    ('x10', 'gappu', "My tummy only needs one medicine. [joy]Laddoos!"),
    ('x11', 'aai', "[smug]Your tummy needs a rest from laddoos."),
    ('x12', 'narrator', "So, little one, if something spills on your clothes today, what will you do? Cry? Or turn into a detective?"),
    ('d3', 'dabba', "Acid: sour, found in lemon and dahi. Base: slippery, like soap. Neutral: neither one."),
    ('m6', 'mili', "Rub wet haldi on paper, and let it dry. With a grown-up, dab on lemon, soap and salt water."),
    ('a3', 'aai', "And wear an OLD kurta."),
    ('n6', 'narrator', "[kind]Mili thought her kurta was spoiled, but it taught her something new. Little one, some of our best days begin with an oops."),
    ('c6', 'chipku', "[sure]Red for soap, yellow for lemon."),
] + COMMON)

LAB = [('haldi_strips', 500, 1190, 0.78, dict(k=lambda tl, d: 0.999 * smooth((tl - T('g2', -0.8)) / 0.7) + smooth((tl - T('m3', 0.6)) / 0.7)
                                              + smooth((tl - T('g3', 0.0)) / 0.7) + smooth((tl - T('g3', 1.8)) / 0.7)))]

kt('plop', ['n1', 'm1', 'a1'], [aai(at=(825, 1872), arms=pick('a1', 'down', 'hips'), expr=pick('a1', 'worried', 'kind'), look=(-0.7, 0.0)),
                                gappu('cover_eyes', 'worried', look=(-0.5, -0.2), at=(570, 1885)),
                                mili(pick('m1', 'give', 'up'), pick('m1', 'happy', 'shock'), at=(300, 1872))],
   music='morning', sfx=[(at('n1', -0.1, end=True), 'boing')])
tb('red', ['g1'], [('kurta', 540, 1190, 1.0, dict(red=rise('g1', -0.5, 1.6), foam=rise('g1', -0.6, 0.8)))], [gappu_t('up', 'shock', at=(740, 2070))],
   chip=False, pre=0.8, sfx=[(0.2, 'drips'), (at('g1', end=True), 'slide_down')])
tb('cliffhanger', ['c0'], [('kurta', 540, 1190, 1.0, dict(red=1.0, foam=0.5))], chip=False, music='none', post=0.9,
   cam=move((540, 1040, 1.25), (560, 1000, 1.7)), sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_down')])
series_intro()

title(kids(('chin', 'curious'), ('book', 'curious')))
diary('diary', 'm2', ('Why did yellow haldi', 'turn RED with soap?'), 'haldi', sfx_n=2)
chipku_in(['n2', 'c1'])
tb('strips', ['n3', 'g2', 'm3', 'g3'], LAB, [gappu_t(pick('g3', 'chin', 'up', 1.8), pick('g3', 'curious', 'joy', 1.8))], chip=False, music='playful',
   sfx=[(at('g2', -0.8), 'pop'), (at('m3', 0.6), 'pop'), (at('m3', 1.0), 'sparkle'), (at('g3', 1.8), 'pop')])
screen('sorted', ['c2', 'c3', 'd1'], mode='checks', music='calm', gap=0.4,
       checks=lambda tl, d: checks('WHAT DID HALDI SAY?', [('Lemon, imli, dahi', 'ACID'), ('Soap, baking soda', 'BASE'), ('Salt water, sugar water', 'NEUTRAL')],
                                   k=(tl > T('c2', 0.6)) + (tl > T('c3', 0.4)) + (tl > T('d1', 0.3))), sfx=[(at('c2', 0.6), 'ding'), (at('c3', 0.4), 'ding'), (at('d1', 0.3), 'ding')])
kt('flower', ['x1', 'x2'], [aai(at=(825, 1872), arms='hips', expr='kind', look=(-0.6, 0.0)), gappu('chin', 'curious', at=(545, 1885)), mili('down', 'curious', at=(280, 1872))], music='discovery')
tb('hibiscus', ['x3', 'x4'], [('color_glasses', 500, 1190, 0.92, dict(items=[('LEMON', '#e58ab0', '#ff2f86'), ('PLAIN', '#e58ab0', '#e58ab0'), ('SOAP', '#e58ab0', '#5fae5a')],
                                                                         k=lambda tl, d: smooth((tl - T('x3', 0.3)) / 0.8) + (1 + smooth((tl - T('x3', -1.0, end=True)) / 0.7) if tl > T('x3', -1.0, end=True) else 0)))],
   [gappu_t(pick('x4', 'chin', 'up'), pick('x4', 'curious', 'joy'))], chip=False, music='none', sfx=[(at('x3', 0.3), 'drips'), (at('x3', -0.9, end=True), 'sparkle')])
screen('indicators', ['x5', 'x6'], mode='checks', gap=0.4,
       checks=lambda tl, d: checks('THE COLOUR DETECTIVES', [('Haldi + base', 'RED'), ('Hibiscus + acid', 'DARK PINK'), ('Hibiscus + base', 'GREEN'), ('Blue litmus + acid', 'RED'), ('Red litmus + base', 'BLUE')],
                                   k=(tl > T('x5', 0.6)) + (tl > T('x5', 2.6)) + (tl > T('x5', 3.6)) + (tl > T('x6', -4.2, end=True)) + (tl > T('x6', -2.0, end=True))), sfx=[(at('x5', 0.6), 'ding'), (at('x6', 0.2), 'ding')])
kt('no_taste', ['g4', 'a2', 'c4'], [chipku(smile=0.7), aai(at=(825, 1872), arms=pick('a2', 'down', 'hips'), expr=pick('a2', 'kind', 'worried'), look=(-0.6, 0.0)),
                                    gappu(pick('a2', 'cheer', 'cover_eyes', 0.6), pick('a2', 'joy', 'worried'), at=(500, 1885)), mili('hips', 'smug', at=(235, 1872))],
   chip=True, music='none', sfx=[(at('a2', -0.1), 'boing')])
tb('back', ['n4', 'm4', 'g5'], [('kurta', 540, 1190, 1.0, dict(red=1.0, lemon=rise('m4', 0.1, 1.5, end=True)))],
   [mili_t('chin', pick('g5', 'thinking', 'joy'), at=(320, 2260))], chip=False, music='twist', gap=1.0, sfx=[(at('m4', 0.2, end=True), 'drips'), (at('g5', -0.2), 'tada')])
kt('cancel', ['c5'], kids(('cheer', 'joy'), ('hips', 'proud'), 'happy', chip=True), chip=True)
_ant = [('ant', lambda tl, d: lerp(250, 520, smooth(tl / max(T('n5', -0.6, end=True), 0.5))), 1880, 1.0)]
kt('ant', ['n5', 'd2', 'm5', 'g6'], [dabba(look=(-0.5, 0.3)), gappu(pick('n5', 'down', 'shrug', -0.6, end=True), lambda tl, d: 'curious' if tl < T('n5', -0.6, end=True) else 'worried' if tl < T('g6') else 'smug',
                                      at=(570, 1885), jump=lambda tl, d: 0.4 if 0 < tl - T('n5', -0.6, end=True) < 0.35 else 0),
                                     mili(pick('m5', 'down', 'cheer'), pick('m5', 'worried', 'joy'), at=(290, 1872))],
   props_front=_ant, music='playful', sfx=[(at('n5', -0.6, end=True), 'boing'), (at('d2'), 'blip'), (at('g6'), 'sparkle')])
kt('farmer', ['x7', 'x8'], kids(('chin', 'curious'), (pick('x8', 'down', 'clap'), pick('x8', 'curious', 'joy')), 'happy'), music='calm', sfx=[(at('x7'), 'blip')])
kt('medicine', ['x9', 'x10', 'x11'], [chipku(smile=0.7), aai(at=(825, 1872), arms='hips', expr=pick('x11', 'kind', 'smug'), look=(-0.6, 0.0)), gappu(pick('x10', 'down', 'cheer', 1.6), pick('x10', 'curious', 'joy', 1.6), at=(520, 1885)), mili('down', 'happy', at=(255, 1872))],
   chip=True, music='none', sfx=[(at('x11', end=True), 'wahwah')])
kt('you', ['x12'], [gappu('down', 'happy', at=(620, 1885)), mili('hips', 'happy', at=(330, 1872))], music='home')
wonder('d3', [('ACID', 'sour things have it: lemon, imli, dahi'), ('BASE', 'slippery things like soap and baking soda'), ('NEUTRAL', 'neither one: salt water, sugar water')])
kt('try', ['zt', 'm6', 'a3'], board=True, actors=[aai(at=(850, 1872), expr='kind', look=(-0.6, 0.0)), gappu('cheer', 'joy', at=(560, 1885)), mili('book', 'happy', at=(285, 1872), book=True)],
   music='home', fade=True, post=0.8, sfx=[(at('a3', end=True), 'wahwah')])
bye('n6', 'c6')
EP.board(['try'], 'Try it at home!', [('m6', 'Rub', 'Haldi on paper, dry it'), ('m6', 'With a grown', 'Ask a grown-up'), ('m6', 'dab', 'Dab lemon, soap, salt water'), ('a3', 'OLD', 'Wear old clothes!')])
