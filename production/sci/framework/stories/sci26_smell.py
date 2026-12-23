"""The Ways of Science, Advanced, Episode 6 (sci26): How Did the Smell Get Here? (particles; solids, liquids, gases)."""
from sci.engine import *
from sci.kit2 import *

EP = Episode(
    id='sci26', title='How Did the Smell Get Here?', subtitle='The Ways of Science · Advanced 6',
    nugget='Sniff! That jalebi came to say hello.',
    nugget_sub='Everything is made of tiny particles, and they never stop moving.',
    source='', tod='morning', rain=False, seed=56, title_hold=2.4)
bind(EP)
school(EP, ('Class 8 Science · Curiosity', 'Chapter 7: Particulate Nature of Matter'))
EP.poster_t = 5.0

EP.lines([
    ('n1', 'narrator', "Gappu was fast asleep, two rooms away. And then, his nose woke up."),
    ('g1', 'gappu', "[happy]Sniff. Sniff sniff. [joy]JALEBI!"),
    ('m1', 'mili', "[surprised]Aai only just put them on the plate! Who told you?"),
    ('g2', 'gappu', "My nose told me!"),
    ('c0', 'chipku', "[smug]And who told his nose? [curious]Hmm... a tiny bit of that jalebi got up, walked through two rooms, and went right in."),
    ('m2', 'mili', "[curious]New question! How does a smell travel?"),
    ('c1', 'chipku', "Break a jalebi in half. Then again. And again. In the end you get bits so tiny that nobody can see them. Particles."),
    ('d1', 'dabba', "Everything is made of particles. The plate. The water. The air. Also me."),
    ('n2', 'narrator', "Dabba zoomed in on an ice cube. Look at them, all standing in line."),
    ('c2', 'chipku', "In a solid, they hold on tight, and only shiver. So a solid keeps its shape."),
    ('x1', 'mili', "Then what happens when we heat it?"),
    ('x2', 'dabba', "The particles shiver harder, and harder, until they cannot hold on. That is melting."),
    ('m3', 'mili', "Now it's melting. They're sliding past each other!"),
    ('c3', 'chipku', "A liquid. They stay close, but they won't stand still. That's why water takes the shape of any glass."),
    ('g3', 'gappu', "And the steam?"),
    ('c4', 'chipku', "[joy]A gas! They've let go. They fly everywhere, and fill the whole room."),
    ('g4', 'gappu', "[joy]Like us at school. Class time, lunch time, home time!"),
    ('x3', 'narrator', "Then Gappu found an old syringe, with no needle. He pulled it full of air, put his finger on the hole, and pushed."),
    ('x4', 'gappu', "[surprised]It goes in! It's squishy!"),
    ('x5', 'mili', "Now fill it with water. [thinking]It won't move at all!"),
    ('x6', 'chipku', "[sure]In a gas, there's lots of empty space between the particles. You can squeeze them closer. In a liquid, they're already side by side."),
    ('x7', 'dabba', "That is how a lot of cooking gas fits into one small, red cylinder."),
    ('d2', 'dabba', "That is the best example I have ever stored."),
    ('m4', 'mili', "So the hot jalebi sends out particles, and they fly about until..."),
    ('g5', 'gappu', "Until they find ME!"),
    ('c5', 'chipku', "[sure]And heat makes them move faster. So a hot jalebi calls you much sooner than a cold one."),
    ('x8', 'mili', "Is that how you know there's a gas leak too? By the smell?"),
    ('x9', 'aai', "[sure]Yes. If you ever smell gas, don't touch any switch. Open the windows, go outside, and call a grown-up."),
    ('x10', 'dabba', "Cooking gas has no smell of its own. A smelly thing is added, so that your nose can warn you."),
    ('x11', 'gappu', "[proud]My nose is a superhero. It needs a tiny cape."),
    ('x12', 'narrator', "Close your eyes for a moment, little one. What can you smell right now? Whatever it is, a tiny bit of it came all the way to meet you."),
    ('n3', 'narrator', "Shall we see it with our own eyes? One glass of cold water. One glass of hot. One drop of ink in each. Which one will win the race?"),
    ('m5', 'mili', "[surprised]The hot one's blue already! The cold one's still thinking about it."),
    ('a1', 'aai', "Every particle of this jalebi is for people with clean hands."),
    ('d3', 'dabba', "Particle: a tiny bit that everything is made of. Solid: they hold tight. Liquid: they slide. Gas: they fly free."),
    ('m6', 'mili', "Put one drop of ink in cold water, and one in warm water. Don't stir. Which one spreads first?"),
    ('n4', 'narrator', "[kind]A good smell goes through every door, without knocking. So does a kind word, little one. Send one out today, and see how far it goes."),
    ('c6', 'chipku', "[sure]Hold tight, slide by, or fly."),
] + COMMON)

P = (490, 940)
kt('wake', ['n1', 'g1', 'm1', 'g2'], kids((pick('g1', 'down', 'cheer', 1.2), pick('g1', 'happy', 'joy', 1.2)), (pick('m1', 'down', 'hips'), pick('m1', 'happy', 'curious')), 'happy'), music='morning', sfx=[(at('g1', 1.2), 'slide_up'), (at('g2', end=True), 'sparkle')])
tb('cliffhanger', ['c0'], [('jalebi_plate', 440, 1190, 1.0), ('smell_trail', 440, 1110, 1.0, dict(k=rise('c0', 1.0, 5.0)))], chip=False, music='none', post=0.9, cam=move((540, 1020, 1.1), (500, 1000, 1.4)), sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_up')])
series_intro()
title(kids(('cheer', 'joy'), ('book', 'curious')))
diary('diary', 'm2', ('How does', 'a smell travel?'), 'smell', sfx_n=2)
kt('bits', ['c1', 'd1'], kids(('chin', 'curious'), ('down', 'curious'), 'happy', chip=True), chip=True, music='calm')
xr('solid', ['n2', 'c2'], [('particles', *P, 1.15, dict(state='solid'))], music='reveal', cam=fixed(540, 960, 1.0), sfx=[(0.3, 'whir')])
xr('melt', ['x1', 'x2'], [('particles', *P, 1.15, dict(state='solid', heat=lambda tl, d: 0.2 + 0.8 * smooth(tl / d)))], cam=fixed(540, 960, 1.0), music='none')
xr('liquid', ['m3', 'c3'], [('particles', *P, 1.15, dict(state='liquid'))], cam=fixed(540, 960, 1.0), sfx=[(0.1, 'drips')])
xr('gas', ['g3', 'c4', 'g4'], [('particles', *P, 1.15, dict(state='gas'))], cam=fixed(540, 960, 1.0), music='playful', sfx=[(at('c4'), 'whoosh'), (at('g4', end=True), 'bell')])
kt('stored', ['zf', 'd2'], kids(('cheer', 'joy'), ('clap', 'happy'), 'happy'), music='none')
tb('squeeze', ['x3', 'x4'], [('squeeze', 395, 960, 0.78, dict(kind='air', k=lambda tl, d: 0.62 * smooth((tl - T('x3', -0.6, end=True)) / 0.7)))], [gappu_t(pick('x4', 'chin', 'up'), pick('x4', 'curious', 'joy'))], music='playful', sfx=[(at('x3', -0.6, end=True), 'slide_down')])
tb('squeeze2', ['x5'], [('squeeze', 395, 960, 0.78, dict(kind='water', k=lambda tl, d: 0.02 * math.sin(tl * 9) if tl < T('x5', end=True) else 0.0))], [mili_t('chin', 'thinking')], music='none', sfx=[(at('x5', end=True), 'thud')])
LIQ = lambda tl: T('x6', -2.6, end=True) < tl < T('x7', -0.1)   # "In a liquid, they're already side by side"
tb('squeeze3', ['x6', 'x7'], [('squeeze', 395, 960, 0.78, dict(kind=lambda tl, d: 'water' if LIQ(tl) else 'air', k=lambda tl, d: 0.0 if LIQ(tl) else 0.62 * smooth((tl - T('x6', 3.2)) / 0.9)))], [mili_t('chin', 'curious')], music='none')
tb('call', ['m4', 'g5', 'c5'], [('jalebi_plate', 440, 1190, 1.0), ('smell_trail', 440, 1110, 1.0, dict(k=lambda tl, d: 0.1 + 0.9 * smooth(tl / 5)))], [gappu_t(pick('g5', 'chin', 'cheer'), pick('g5', 'curious', 'joy'))], music='discovery', sfx=[(at('g5', end=True), 'tada')])
kt('leak', ['x8', 'x9', 'x10', 'x11'], board=True, actors=[aai(at=(825, 1872), arms='hips', expr=pick('x10', 'tense', 'kind'), look=(-0.6, 0.0)), gappu(pick('x11', 'down', 'hips'), pick('x11', 'curious', 'proud'), at=(545, 1885)), mili('down', 'curious', at=(280, 1872))], music='none', sfx=[(at('x11', end=True), 'tada')])
kt('smell_now', ['x12'], [gappu('chin', 'happy', at=(620, 1885)), mili('down', 'happy', at=(330, 1872))], music='home')
EP.board(['leak'], 'If you smell gas', [('x9', 'any switch', "Don't touch switches"), ('x9', 'windows', 'Open the windows'), ('x9', 'outside', 'Go outside'), ('x9', 'call', 'Call a grown-up')])
tb('ink', ['n3', 'm5'], [('ink_glasses', 480, 1190, 1.0, dict(k=lambda tl, d: smooth((tl - T('n3', -0.8, end=True)) / 3.5)))], [mili_t(pick('m5', 'chin', 'up'), pick('m5', 'curious', 'shock'))], chip=False, music='twist', sfx=[(at('n3', -0.8, end=True), 'drips'), (at('m5', -0.1), 'sparkle')])
kt('clean', ['a1'], [aai(at=(825, 1872), arms='hips', expr='kind', look=(-0.6, 0.0)), gappu('cover_eyes', 'worried', at=(545, 1885)), mili('down', 'smug', at=(280, 1872))], music='none', sfx=[(at('a1', end=True), 'wahwah')])
wonder('d3', [('PARTICLE', 'a tiny bit that everything is made of'), ('SOLID, LIQUID', 'they hold tight, or they slide'), ('GAS', 'they fly free')])
kt('try', ['zt', 'm6'], board=True, actors=kids(('cheer', 'joy'), ('book', 'happy'), 'happy'), music='home', fade=True, post=0.8)
bye('n4', 'c6')
EP.board(['try'], 'Try it at home!', [('m6', 'cold', 'A glass of cold water'), ('m6', 'warm', 'A glass of warm water'), ('m6', 'stir', "One ink drop. Don't stir"), ('m6', 'spreads', 'Which spreads first?')])
