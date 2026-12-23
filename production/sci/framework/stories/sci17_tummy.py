"""The Ways of Science, Intermediate, Episode 7 (sci17): Where Did My Laddoo Go? (digestion and breathing)."""
from sci.engine import *
from sci.kit2 import *

EP = Episode(
    id='sci17', title='Where Did My Laddoo Go?', subtitle='The Ways of Science · Intermediate 7',
    nugget='Gulp! And the longest ride of the day begins.',
    nugget_sub='Mouth, food pipe, stomach, small intestine, large intestine. And every breath helps too.',
    source='', tod='morning', rain=False, seed=37, title_hold=2.4)
bind(EP)
school(EP, ('Class 7 Science · Curiosity', 'Chapter 9: Life Processes in Animals'))
EP.poster_t = 4.0

EP.lines([
    ('n1', 'narrator', "There was one laddoo left. And then, there wasn't."),
    ('g1', 'gappu', "[joy]Mmm! [worried]Wait. Where did it go?"),
    ('m1', 'mili', "Into your tummy, silly."),
    ('n2', 'narrator', "Grrrrrumble."),
    ('g2', 'gappu', "[shock]Didi! It's TALKING!"),
    ('c0', 'chipku', "[smug]It isn't talking, beta. It's travelling. [curious]And it has a very long way to go."),
    ('m2', 'mili', "[curious]New question! What happens to food, after we swallow it?"),
    ('d1', 'dabba', "X-ray board ready. Loading one pretend Gappu. And one laddoo."),
    ('c1', 'chipku', "[joy]All aboard! First stop, the mouth. Teeth crush the laddoo, and saliva starts to melt it."),
    ('g3', 'gappu', "So spit is useful? [joy]Yes!"),
    ('x1', 'aai', "[kind]Try this. Take a small bite of plain roti, and chew it for a long, long time."),
    ('x2', 'gappu', "Chew, chew, chew... [surprised]It's turning sweet! Who put sugar in it?"),
    ('x3', 'chipku', "[smug]You did! Roti is full of starch. Your saliva breaks the starch down into sugar."),
    ('c2', 'chipku', "Then, down the food pipe. It doesn't just fall. The pipe squeezes it along, like toothpaste."),
    ('m3', 'mili', "Next, the stomach!"),
    ('c3', 'chipku', "A stretchy bag, full of strong juices. It churns, and churns, until the laddoo is soup."),
    ('g4', 'gappu', "Laddoo soup. [disgusted]Chhee."),
    ('c4', 'chipku', "Now the small intestine. This is where the good things in food pass into your blood."),
    ('d2', 'dabba', "If you straighten a grown-up's small intestine, it is about six metres long."),
    ('g5', 'gappu', "[wonder]Six metres? Inside ME?"),
    ('m4', 'mili', "Folded up, like Aai's saree in the cupboard!"),
    ('x4', 'gappu', "Does a cow have the same tummy as me?"),
    ('x5', 'dabba', "No. A cow swallows her grass quickly. Later, she brings it back up, and chews it all over again."),
    ('x6', 'gappu', "[disgusted]She eats her lunch TWICE?"),
    ('x7', 'chipku', "And a bird has no teeth at all. So its tummy has a strong little grinder, called a gizzard."),
    ('c5', 'chipku', "Last stop, the large intestine. It takes back the water. And whatever is left..."),
    ('g6', 'gappu', "[joy]Potty!"),
    ('n3', 'narrator', "Then Gappu raced around the house, three times. Huff. Puff. Huff. Puff."),
    ('g7', 'gappu', "I ate a laddoo. So why do I need so much air?"),
    ('c6', 'chipku', "[sure]Good question! Food is the fuel. But to get energy out of it, your body needs oxygen. Breathe in."),
    ('m5', 'mili', "In comes the oxygen. The lungs fill up. Out goes the carbon dioxide."),
    ('d3', 'dabba', "Run fast, breathe fast. More work needs more oxygen."),
    ('g8', 'gappu', "So my laddoo turned into... running!"),
    ('c7', 'chipku', "[kind]And growing, and thinking, and laughing."),
    ('x8', 'mili', "But a fish lives under water. How does it breathe?"),
    ('x9', 'chipku', "With gills! They pick the oxygen out of the water. And an earthworm has no nose and no lungs. It breathes through its wet skin."),
    ('x10', 'gappu', "[wonder]Its whole body is a nose?"),
    ('x11', 'narrator', "Put your hand on your chest, little one. Breathe in, slowly. Feel it rise? And out again. It's been doing that since the day you were born."),
    ('d4', 'dabba', "Digestion: breaking food into tiny useful bits. Small intestine: where they enter the blood. Lungs: where oxygen gets in."),
    ('m6', 'mili', "Count your breaths for one minute, sitting still. Then jump for one minute, and count again."),
    ('a1', 'aai', "[kind]And chew slowly, all of you. Your stomach has no teeth."),
    ('n4', 'narrator', "[kind]All day long, your body is working for you, even when you're asleep. So be kind to it, little one. It's the best friend you'll ever have."),
    ('c8', 'chipku', "[sure]Chew it, churn it, soak it up."),
] + COMMON)

BX, BY, BS = 480, 1080, 0.84
def body(k, label=None, organs=1.0):
    return [('body_map', BX, BY, BS, dict(k=k, label=label, organs=organs))]

tb('eat', ['n1'], [('thali', 440, 1190, 1.0, dict(items=('laddoo',), k=lambda tl, d: 1.0 if tl < T('n1', -1.6, end=True) else 0.0))],
   [gappu_t('down', pick('n1', 'joy', 'smug', -1.6, end=True), look=(-0.4, -0.7))], chip=False, music='morning', sfx=[(at('n1', -1.6, end=True), 'pop'), (at('n1', -0.3, end=True), 'gulp')])
kt('rumble', ['g1', 'm1', 'n2', 'g2'], [gappu(lambda tl, d: 'down' if tl < T('g1', 1.2) else 'shrug' if tl < T('n2') else 'up', lambda tl, d: 'joy' if tl < T('g1', 1.0) else 'worried' if tl < T('g2') else 'shock',
                                        at=(620, 1885), look=(-0.3, 0.3), shake=lambda tl, d: 0.4 if T('n2') < tl < T('g2') else 0), mili('hips', pick('n2', 'smug', 'curious'), at=(330, 1872))],
   sfx=[(at('n2', 0.1), 'gulp'), (at('g2', -0.1), 'boing')])
kt('cliffhanger', ['c0'], [], music='none', post=0.9, cam=move((700, 700, 1.4), (780, 470, 1.9)), sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_down')])
series_intro()
title(kids(('chin', 'worried'), ('book', 'curious')))
diary('diary', 'm2', ('What happens to food,', 'after we swallow it?'), 'tummy', sfx_n=2)
screen('load', ['d1'], eyes='happy', music='reveal', sfx=[(at('d1', 1.6), 'blip'), (at('d1', end=True), 'ding')])
xr('mouth', ['c1', 'g3'], body(0.0, 'MOUTH'), music='playful', sfx=[(at('c1'), 'bell'), (at('g3', end=True), 'slide_up')])
kt('chew', ['x1', 'x2', 'x3'], [chipku(smile=0.7), aai(at=(825, 1872), arms='hips', expr='kind', look=(-0.6, 0.0)), gappu(pick('x2', 'down', 'up', 2.2), pick('x2', 'happy', 'joy', 2.2), at=(520, 1885)), mili('down', 'curious', at=(255, 1872))], chip=True, music='none', sfx=[(at('x2', 2.2), 'sparkle')])
xr('pipe', ['c2'], body(rise('c2', 0.6, 5.0, 0.0, 0.17), 'FOOD PIPE'), sfx=[(at('c2', 0.6), 'gulp')])
xr('stomach', ['m3', 'c3', 'g4'], body(lambda tl, d: 0.19 + 0.02 * math.sin(tl * 5), 'STOMACH'), music='twist', sfx=[(at('c3', 2.4), 'drips'), (at('g4', end=True), 'wahwah')])
xr('small', ['c4', 'd2'], body(lambda tl, d: lerp(0.27, 0.62, min(1, tl / d)), 'SMALL INTESTINE'), music='none', sfx=[(at('d2'), 'ding')])
kt('six', ['g5', 'm4'], kids(('up', 'shock'), (pick('m4', 'down', 'clap'), pick('m4', 'curious', 'joy')), 'happy'), sfx=[(at('g5', -0.1), 'boing')])
kt('cow', ['x4', 'x5', 'x6'], kids((pick('x6', 'chin', 'up'), pick('x6', 'curious', 'shock')), ('down', 'happy'), 'happy'), music='playful', sfx=[(at('x6', -0.1), 'boing')])
screen('eaters', ['x7'], mode='checks', music='none', checks=lambda tl, d: checks('HOW DO THEY CHEW?', [('Gappu', 'teeth'), ('Cow', 'chews twice'), ('Bird', 'gizzard')], k=(tl > 0.3) + (tl > 0.9) + (tl > T('x7', -1.6, end=True))), sfx=[(at('x7', -1.6, end=True), 'ding')])
xr('large', ['c5', 'g6'], body(lambda tl, d: lerp(0.66, 1.0, min(1, tl / max(T('g6', 0.3), 1))), 'LARGE INTESTINE'), music='triumph', sfx=[(at('g6'), 'tada')])
kt('huff', ['n3', 'g7', 'c6'], [chipku(smile=0.7), Actor('gappu', 'walk', at=(250, 1885), to=(620, 1885), move=(0.2, lambda: T('n3', -1.6, end=True)), scale=1.12, arms=pick('g7', 'down', 'hips'),
                                expr=pick('g7', 'worried', 'curious'), look=(0.4, -0.6), turn=0.2)], chip=True, music='teamwork', sfx=[(0.3, 'footsteps')])
xr('lungs', ['m5', 'd3'], [('lungs', 480, 940, 1.15, dict(air=lambda tl, d: 0.5 - 0.5 * math.cos(tl * (1.5 if tl < T('d3') else 4.5))))], music='calm')
kt('running', ['g8', 'c7'], kids(('cheer', 'joy'), ('clap', 'happy'), 'happy', chip=True), chip=True, music='discovery', sfx=[(at('g8', end=True), 'sparkle')])
screen('breathers', ['x8', 'x9', 'x10'], mode='checks', music='reveal', checks=lambda tl, d: checks('HOW DO THEY BREATHE?', [('Gappu', 'lungs'), ('Fish', 'gills'), ('Earthworm', 'wet skin')], k=(tl > 0.4) + (tl > T('x9', 0.5)) + (tl > T('x9', -1.6, end=True))),
       sfx=[(at('x9', 0.5), 'ding'), (at('x9', -1.6, end=True), 'ding')])
xr('breathe', ['x11'], [('lungs', 480, 940, 1.15, dict(air=lambda tl, d: 0.5 - 0.5 * math.cos(tl * 1.3)))], music='home')
wonder('d4', [('DIGESTION', 'breaking food into tiny useful bits'), ('SMALL INTESTINE', 'where the good bits enter the blood'), ('LUNGS', 'where oxygen gets into the body')])
kt('try', ['zt', 'm6', 'a1'], board=True, actors=[aai(at=(850, 1872), expr='kind', look=(-0.6, 0.0)), gappu('cheer', 'joy', at=(560, 1885), jump=bounce(0.15, 6, 1, 6)), mili('book', 'happy', at=(285, 1872), book=True)],
   music='home', fade=True, post=0.8)
bye('n4', 'c8')
EP.board(['try'], 'Try it at home!', [('m6', 'Count', 'Sit still. Count breaths'), ('m6', 'jump', 'Jump for one minute'), ('m6', 'again', 'Count again!'), ('a1', 'chew', 'And chew slowly')])
