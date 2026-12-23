"""The Ways of Science, Advanced, Episode 8 (sci28): Why Is Gappu Upside Down? (curved mirrors and lenses)."""
from sci.engine import *
from sci.kit2 import *

EP = Episode(
    id='sci28', title='Why Is Gappu Upside Down?', subtitle='The Ways of Science · Advanced 8',
    nugget='One spoon. Two Gappus. No magic.',
    nugget_sub='A mirror that curves in can flip you over. One that curves out makes you small.',
    source='', tod='morning', rain=False, seed=58, title_hold=2.4)
bind(EP)
school(EP, ('Class 8 Science · Curiosity', 'Chapter 10: Light: Mirrors and Lenses'))
EP.poster_t = 5.0

EP.lines([
    ('n1', 'narrator', "Gappu was waiting for his kheer. He picked up a big, shiny spoon. And somebody looked back at him."),
    ('g1', 'gappu', "[scared]Didi! I'm stuck in the spoon! And I'm UPSIDE DOWN!"),
    ('n2', 'narrator', "He turned the spoon round."),
    ('g2', 'gappu', "[surprised]Now I'm the right way up. [worried]But I've shrunk!"),
    ('c0', 'chipku', "[smug]One boy. One spoon. Two different Gappus. [curious]Hmm... that spoon is bending something. And it isn't the boy."),
    ('m1', 'mili', "[curious]New question! Why does a spoon flip your face?"),
    ('c1', 'chipku', "[joy]Remember? Light travels straight, and bounces off a mirror. But this mirror's curved."),
    ('d1', 'dabba', "Inside of the spoon. It curves in, like a cave. Its name is concave."),
    ('m2', 'mili', "The rays bounce in, and they cross over! So top goes to the bottom, and bottom goes to the top."),
    ('g3', 'gappu', "So I'm not upside down. My LIGHT is!"),
    ('x1', 'mili', "And if I bring my finger really, really close to the inside... [surprised]it's big, and the right way up!"),
    ('x2', 'chipku', "[sure]Very close, a concave mirror makes things bigger. A dentist uses a tiny one, to see your back teeth."),
    ('x3', 'gappu', "[small]I hope my teeth are looking nice."),
    ('c2', 'chipku', "[sure]Now turn it round. The back of the spoon curves out. That's convex. The rays spread apart, so you look small, and it sees a lot more of the room."),
    ('n3', 'narrator', "Where have you seen a mirror that shows a lot, and makes things small?"),
    ('m3', 'mili', "[joy]The side mirror on Baba's scooter!"),
    ('d2', 'dabba', "Correct. So remember, the bus in that mirror is closer than it looks."),
    ('x4', 'dabba', "Torches and car headlights use concave mirrors. The bulb sits inside the curve, and the light goes out in one strong beam."),
    ('x5', 'mili', "So the same curve can bring light in, or send it far away!"),
    ('n4', 'narrator', "Then Mili opened her drawer, and took out her favourite thing."),
    ('g4', 'gappu', "[shock]That ant's a MONSTER!"),
    ('c3', 'chipku', "It's a lens. Light doesn't bounce off it. It goes through, and bends. A lens that's fat in the middle can make small things look big."),
    ('x6', 'mili', "And a lens that's thin in the middle makes the ant look tiny. That one's concave!"),
    ('x7', 'gappu', "Fat in the middle, convex. Thin in the middle, concave. [smug]I'm convex after lunch."),
    ('m4', 'mili', "Glasses, cameras, telescopes. They're all lenses!"),
    ('c4', 'chipku', "[kind]And there are two in your face, beta. One in each eye."),
    ('x8', 'chipku', "The lens in your eye draws a little picture at the back. And guess what? That picture is upside down."),
    ('x9', 'gappu', "[shock]I see everything UPSIDE DOWN?"),
    ('x10', 'chipku', "Your eye does. Then your clever brain turns it the right way up, every single second, and never says a word about it."),
    ('x11', 'dabba', "If the picture is blurry, a lens in your glasses fixes it. Glasses are tiny helpers for your eyes."),
    ('x12', 'narrator', "So if you wear glasses, little one, wear them proudly. You carry two pieces of science on your nose."),
    ('a1', 'aai', "[sure]One rule. Never look at the Sun through a lens. And never leave a lens lying in the sunshine. It can start a fire."),
    ('g5', 'gappu', "Can I look at the kheer through it? [joy]It's HUGE!"),
    ('d3', 'dabba', "Concave: curves in, like a cave. Convex: curves out. Lens: clear glass that bends light."),
    ('m5', 'mili', "Look at yourself in a shiny spoon. Front, then back. Then bring your finger very, very close to the front. What changes?"),
    ('n5', 'narrator', "[kind]Some mirrors make you look small, little one. Some turn you upside down. Don't believe every mirror. You're just the right size."),
    ('c5', 'chipku', "[sure]In flips you. Out shrinks you."),
] + COMMON)

S = (440, 850)
def spoon(side, k=1.0):
    return [('big_spoon', *S, 0.7, dict(side=side, k=k))]
tb('front', ['n1', 'g1'], spoon('in', rise('n1', -1.4, 0.8, end=True)), [gappu_t(pick('g1', 'chin', 'up'), pick('g1', 'curious', 'shock'))], chip=False, music='morning', sfx=[(at('n1', -1.0, end=True), 'sparkle'), (at('g1', -0.1), 'boing')])
tb('back', ['n2', 'g2'], spoon('out'), [gappu_t(pick('g2', 'chin', 'shrug', 1.5), pick('g2', 'happy', 'worried', 1.5))], chip=False, sfx=[(at('n2', 0.4), 'whoosh'), (at('g2', end=True), 'slide_down')])
tb('cliffhanger', ['c0'], [('big_spoon', 300, 800, 0.72, dict(side='in')), ('big_spoon', 740, 800, 0.72, dict(side='out'))], chip=False, music='none', post=0.9, cam=move((540, 1000, 1.0), (520, 900, 1.15)), sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_up')])
series_intro()
title(kids(('up', 'shock'), ('book', 'curious')))
diary('diary', 'm1', ('Why does a spoon', 'flip your face?'), 'updown', sfx_n=2)
kt('remember', ['c1'], kids(('chin', 'curious'), ('down', 'curious'), chip=True), chip=True, music='reveal')
xr('concave', ['d1', 'm2', 'g3'], [('curved_rays', 500, 930, 1.0, dict(side='in', k=lambda tl, d: smooth((tl - T('m2')) / 3.2)))], music='calm', cam=fixed(540, 960, 1.0), sfx=[(at('m2', 1.4), 'ding'), (at('g3', end=True), 'boing')])
tb('close', ['x1', 'x2', 'x3'], [('big_spoon', *S, 0.7, dict(side='in', k=lambda tl, d: 1 - smooth((tl - T('x1', 0.6)) / 0.6), finger=lambda tl, d: (tl - T('x1', 1.2)) / 1.8))], [gappu_t(pick('x3', 'chin', 'cover_eyes'), pick('x3', 'curious', 'worried'))], music='none', sfx=[(at('x1', 3.0), 'slide_up')])
xr('convex', ['c2', 'n3'], [('curved_rays', 500, 930, 1.0, dict(side='out', k=rise('c2', 1.6, 3.2)))], music='none', cam=fixed(540, 960, 1.0))
kt('scooter', ['m3', 'd2'], kids(('down', 'happy'), ('cheer', 'joy'), 'happy'), music='discovery', sfx=[(at('m3', -0.1), 'sparkle'), (at('d2'), 'ding')])
kt('beam', ['zg', 'x4', 'x5'], kids(('chin', 'curious'), (pick('x5', 'down', 'clap'), pick('x5', 'curious', 'joy')), 'happy'), music='calm')
tb('ant', ['n4', 'g4', 'c3'], [('lens', 440, 860, 0.92, dict(k=rise('n4', -0.6, 0.8, end=True)))], [gappu_t(pick('g4', 'chin', 'up'), pick('g4', 'curious', 'shock'))], music='twist', sfx=[(at('n4', -0.6, end=True), 'slide_up'), (at('g4', -0.1), 'boing')])
kt('thin', ['x6', 'x7'], kids((pick('x7', 'chin', 'hips'), pick('x7', 'curious', 'smug')), ('point_up', 'happy'), 'happy'), music='playful', sfx=[(at('x7', end=True), 'boing')])
kt('eyes', ['m4', 'c4'], kids(('up', 'joy'), ('book', 'happy'), 'happy', chip=True), chip=True, music='none')
xr('eye', ['x8', 'x9'], [('pinhole', 500, 960, 0.95, dict(k=lambda tl, d: smooth(tl / max(T('x8', 0, end=True), 1))))], music='reveal', cam=fixed(540, 960, 1.0), sfx=[(at('x9', -0.1), 'boing')])
kt('brain', ['x10', 'x11', 'x12'], kids(('up', 'joy'), ('book', 'happy'), 'happy', chip=True), chip=True, music='home')
kt('rule', ['a1', 'g5'], [aai(at=(825, 1872), arms='hips', expr=pick('g5', 'tense', 'kind'), look=(-0.6, 0.0)), gappu(pick('g5', 'down', 'cheer', 1.8), pick('g5', 'curious', 'joy', 1.8), at=(545, 1885)), mili('down', 'happy', at=(280, 1872))],
   board=True, sfx=[(at('g5', end=True), 'tada')])
wonder('d3', [('CONCAVE', 'curves in, like a cave'), ('CONVEX', 'curves out'), ('LENS', 'clear glass that bends light')])
kt('try', ['zt', 'm5'], board=True, actors=kids(('cheer', 'joy'), ('book', 'happy'), 'happy'), music='home', fade=True, post=0.8)
bye('n5', 'c5')
EP.board(['rule'], 'Lens rules', [('a1', 'Never look', 'Never look at the Sun'), ('a1', 'lying', 'Never leave it in sunshine')])
EP.board(['try'], 'Try it at home!', [('m5', 'Front', 'Look in the front'), ('m5', 'back', 'Look in the back'), ('m5', 'finger', 'Finger very close'), ('m5', 'What changes', 'What changes?')])
