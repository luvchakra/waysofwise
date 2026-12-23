"""The Ways of Science, Intermediate, Episode 9 (sci19): Who's the Monster on the Wall? (light, shadows, reflection)."""
from sci.engine import *
from sci.kit2 import *

EP = Episode(
    id='sci19', title="Who's the Monster on the Wall?", subtitle='The Ways of Science · Intermediate 9',
    nugget='Big shadow, tiny lizard. Boo!',
    nugget_sub='Light goes straight. Block it, and you get a shadow. Bounce it, and you get a reflection.',
    source='', tod='night', rain=False, seed=39, title_hold=2.4)
bind(EP)
school(EP, ('Class 7 Science · Curiosity', 'Chapter 11: Light: Shadows and Reflections'))
EP.poster_t = 8.0

EP.lines([
    ('n1', 'narrator', "Click. The lights went out. And in the dark kitchen, somebody switched on a torch."),
    ('d1', 'dabba', "Torch mode. Do not worry."),
    ('g1', 'gappu', "[scared]Didi... what is THAT?"),
    ('n2', 'narrator', "On the wall stood a giant. Huge eyes. Huge claws. And a long, long tail."),
    ('m1', 'mili', "[scared]Don't move, Gappu. Maybe it can't see us."),
    ('c0', 'chipku', "[small]A monster? In MY kitchen? [scared]Where? Where? ...Why does it copy everything I do?"),
    ('m2', 'mili', "[curious]New question! Where do shadows come from, and why do they get so big?"),
    ('g2', 'gappu', "[joy]Chipku! The monster was YOU!"),
    ('c1', 'chipku', "[proud]I always knew I was big inside."),
    ('c2', 'chipku', "Here's the secret. Light can't turn corners. It travels in straight lines."),
    ('m3', 'mili', "Torch through a straight pipe. Light comes out! Now I bend the pipe. [surprised]Nothing!"),
    ('c3', 'chipku', "So when light meets me, it can't go around me. Behind me, there's a dark patch, in my shape. A shadow."),
    ('n3', 'narrator', "Chipku walked closer to the torch. And the monster grew."),
    ('g3', 'gappu', "Closer is bigger! Farther is smaller!"),
    ('x1', 'mili', "Does everything make a shadow? Let's test. Window glass... hardly any! The light goes straight through."),
    ('x2', 'gappu', "Aai's butter paper... [surprised]a very faint, fuzzy one."),
    ('x3', 'dabba', "Transparent: light passes. Translucent: a little light passes. Opaque: no light passes. I am opaque."),
    ('x4', 'gappu', "[smug]I'm opaque too. That's why nobody can see the laddoo in my tummy."),
    ('m4', 'mili', "[joy]Then we can make our own monsters. Look, a bird!"),
    ('n4', 'narrator', "Can you make a bird with your hands too? Hook your thumbs, and flap."),
    ('g4', 'gappu', "What if light hits something shiny? Like a mirror?"),
    ('c4', 'chipku', "[sure]Then it bounces, like a ball on the floor. It leaves at the same slant it came in. That's reflection."),
    ('n5', 'narrator', "Just then, an ambulance went by. And Gappu saw something very odd."),
    ('g5', 'gappu', "They spelled it wrong! It's all backwards!"),
    ('m5', 'mili', "[thinking]Look at it in a mirror. [surprised]Now it's right!"),
    ('c5', 'chipku', "Mirrors swap left and right. The driver in front sees it in his mirror, reads it quickly, and moves aside."),
    ('x5', 'chipku', "Want to see one more trick? Light goes straight, so it can draw a picture all by itself. You need a dark box, with one tiny hole."),
    ('x6', 'mili', "The candle's picture is on the screen! [surprised]But it's upside down!"),
    ('x7', 'chipku', "[sure]Light from the top goes straight down through the hole, and light from the bottom goes straight up. They cross. That's a pinhole camera."),
    ('x8', 'gappu', "[wonder]So a camera is just a dark box with a hole?"),
    ('x9', 'dabba', "With a few improvements. But yes."),
    ('x10', 'narrator', "Tonight, when somebody switches off the light, look at the wall, little one. What shapes can you find? Give each one a funny name."),
    ('g6', 'gappu', "[wonder]Backwards writing can save somebody's life?"),
    ('a1', 'aai', "[kind]Lights are back. No more monsters?"),
    ('g7', 'gappu', "Only small, green ones."),
    ('d2', 'dabba', "Shadow: the dark patch where light is blocked. Reflection: light bouncing back from a surface."),
    ('m6', 'mili', "In a dark room, shine a torch on the wall. Move a toy close to the torch, then far. When is its shadow biggest?"),
    ('n6', 'narrator', "[kind]In the dark, small things can look very big. Worries do that too, little one. Bring a light, or call someone you love, and see how small they really are."),
    ('c6', 'chipku', "[sure]Light goes straight. Block it, or bounce it."),
] + COMMON)

POOL = (560, 720)
def wall(k=1.0, size=0.72, **m):
    return [('light_pool', *POOL, 1.0, dict(k=k)), ('monster', POOL[0], POOL[1] - 10, size, dict(m))]

WALL = dict(set='table', light=0.25)
kt('dark', ['n1', 'd1'], [dabba(eyes=pick('n1', 'normal', 'wide', end=True)), gappu('fist', 'worried', at=(560, 1885)), mili('down', 'worried', at=(290, 1872))], base=DARK, music='none',
   sfx=[(at('n1', 0.1), 'click'), (at('n1', end=True), 'blip')])
kt('monster', ['g1', 'n2', 'm1'], [dabba(at=(850, 1880), eyes='wide', look=(-0.4, -0.7)), gappu('up', 'shock', at=(580, 1885), look=(0.2, -0.9), shake=0.3), mili('cover_eyes', 'worried', at=(310, 1872), look=(0.4, -0.8))],
   base=DARK, cam=fixed(540, 1130, 0.94), props_front=wall(), music='twist', sfx=[(at('g1', -0.1), 'slide_down')])
kt('cliffhanger', ['c0'], [], base=DARK, cam=move((560, 760, 1.0), (560, 700, 1.25)), props_front=wall(), music='none', post=1.0, sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'boing')])
series_intro()
title([dabba(eyes='wide'), gappu('chin', 'worried', at=(560, 1885)), mili('book', 'curious', at=(290, 1872), book=True)], base=DARK)
diary('diary', 'm2', ('Where do shadows come', 'from, so big?'), 'shadow', sfx_n=2)
tb('it_was_you', ['g2', 'c1'], [('light_pool', 480, 830, 0.72), ('monster', 420, 850, 0.45)], [gappu_t(pick('g2', 'down', 'cheer'), 'joy')], music='reveal', light=0.35, sfx=[(at('g2', -0.1), 'tada'), (at('c1', end=True), 'slide_up')])
xr('straight', ['c2', 'm3'], [('pipe_light', 480, 860, 0.86, dict(bent=lambda tl, d: smooth((tl - T('m3', -2.4, end=True)) / 0.5)))], music='calm', sfx=[(at('m3', -2.4, end=True), 'slide_down')])
xr('blocked', ['c3'], [('torch_beam', 130, 900, 1.0, dict(ang=0.0)), ('monster', 860, 900, 0.62, dict(a=0.75))], [chipku(at=(430, 900), scale=0.6, smile=0.7)], cam=fixed(540, 960, 1.0))
xr('grow', ['n3', 'g3'], [('light_pool', 480, 900, 1.05), ('monster', 480, 880, lambda tl, d: 0.4 + 0.42 * smooth((tl - 0.5) / 3) - 0.45 * smooth((tl - T('g3', 1.4)) / 1.0))], music='twist',
   sfx=[(0.6, 'slide_up'), (at('g3', 1.4), 'slide_down')], cam=fixed(540, 960, 1.0))
screen('through', ['x1', 'x2', 'x3'], mode='checks', music='none', checks=lambda tl, d: checks('HOW MUCH LIGHT GETS THROUGH?', [('Window glass', 'nearly all'), ('Butter paper', 'a little'), ('Dabba', 'none')], k=(tl > T('x1', 3.4)) + (tl > T('x2', 1.0)) + (tl > T('x3', -1.6, end=True))),
       sfx=[(at('x1', 3.4), 'ding'), (at('x2', 1.0), 'ding'), (at('x3', -1.6, end=True), 'ding')])
kt('opaque', ['x4'], [dabba(eyes='happy'), gappu('hips', 'smug', at=(560, 1885)), mili('down', 'happy', at=(290, 1872))], base=DARK, sfx=[(at('x4', end=True), 'wahwah')])
xr('bird', ['m4', 'n4'], [('light_pool', 480, 900, 1.05), ('hand_shadow', 480, 900, 1.05)], music='playful', cam=fixed(540, 960, 1.0), post=1.2, sfx=[(at('n4', end=True), 'birds')])
xr('bounce', ['g4', 'c4'], [('mirror_bounce', 480, 1200, 1.05, dict(k=rise('c4', 0.4, 2.4)))], music='none', cam=fixed(540, 960, 1.0), sfx=[(at('c4', 1.6), 'boing')])
xr('ambulance', ['n5', 'g5', 'm5', 'c5'], [('ambulance', 480, 1200, 1.25, dict(mirror=lambda tl, d: 1.0 if tl > T('m5', -1.4, end=True) else 0.0))], cam=fixed(540, 960, 1.0), music='twist',
   sfx=[(0.2, 'whoosh'), (at('m5', -1.4, end=True), 'sparkle')])
xr('pinhole', ['x5', 'x6', 'x7'], [('pinhole', 500, 960, 0.95, dict(k=rise('x5', -2.0, 3.0, end=True)))], music='reveal', cam=fixed(540, 960, 1.0), sfx=[(at('x6', -0.1), 'sparkle')])
kt('camera', ['x8', 'x9', 'x10'], kids((pick('x8', 'chin', 'up', 0.6), 'joy'), ('clap', 'happy'), 'happy'), base=DARK, music='calm')
kt('lights', ['g6', 'a1', 'g7'], [chipku(smile=0.8), aai(at=(850, 1872), arms='down', expr='kind', look=(-0.6, 0.1)), gappu(pick('g7', 'up', 'point_up'), pick('a1', 'shock', 'joy'), at=(540, 1885), look=(0.3, -0.7)),
                                  mili('down', 'happy', at=(280, 1872))], chip=True, music='home', sfx=[(at('a1', -0.2), 'click')])
wonder('d2', [('SHADOW', 'the dark patch where light is blocked'), ('REFLECTION', 'light bouncing back from a surface')])
kt('try', ['zt', 'm6'], board=True, actors=kids(('cheer', 'joy'), ('book', 'happy'), 'happy'), music='playful', fade=True, post=0.8)
bye('n6', 'c6')
EP.board(['try'], 'Try it at home!', [('m6', 'shine', 'Shine a torch on the wall'), ('m6', 'close', 'Move a toy close'), ('m6', 'far', 'Then far away'), ('m6', 'biggest', 'When is it biggest?')])
