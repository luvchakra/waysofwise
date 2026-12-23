"""The Ways of Science, Advanced, Episode 4 (sci24): Why Can't Gappu Stop Sliding? (forces, friction, gravity)."""
from sci.engine import *
from sci.kit2 import *

EP = Episode(
    id='sci24', title="Why Can't Gappu Stop Sliding?", subtitle='The Ways of Science · Advanced 4',
    nugget='Wheeee! Thank you, floor.',
    nugget_sub='A force is a push or a pull. Friction is the force that slows things that rub.',
    source='', tod='morning', rain=False, seed=54, title_hold=2.4)
bind(EP)
school(EP, ('Class 8 Science · Curiosity', 'Chapter 5: Exploring Forces'))
EP.poster_t = 8.6

EP.lines([
    ('n1', 'narrator', "Aai had just mopped the floor. And Gappu had just put on his new socks."),
    ('g1', 'gappu', "[joy]Wheeeeee! [scared]Didi! Where are the brakes?"),
    ('m1', 'mili', "[shock]Gappu! The laddoos!"),
    ('n2', 'narrator', "He stopped. One finger away from the plate."),
    ('c0', 'chipku', "[curious]He ran on this floor yesterday, and he stopped just fine. Hmm... somebody was holding his feet. And today, they let go."),
    ('m2', 'mili', "[curious]New question! What makes things stop?"),
    ('c1', 'chipku', "Start with this. A push or a pull is called a force. Nothing starts, stops or turns without one."),
    ('g2', 'gappu', "But nobody pushed me to stop!"),
    ('d1', 'dabba', "Zooming in on sock and floor."),
    ('m3', 'mili', "[surprised]They look smooth, but they're full of bumps!"),
    ('c2', 'chipku', "[joy]The bumps catch on each other, and hold you back. That force is friction."),
    ('c3', 'chipku', "Now add soapy water. The bumps can't reach each other. So, wheeee."),
    ('x1', 'mili', "Look under my school shoe. Deep lines, everywhere!"),
    ('x2', 'chipku', "[sure]Those lines grip the ground, like tyres do. When they wear flat, you slip. That's why old tyres are changed."),
    ('x3', 'gappu', "Then how do you walk on the ceiling, Chipku? Do you have shoes?"),
    ('x4', 'chipku', "[proud]Better. Millions of tiny hairs under my toes. But that's a story for another day."),
    ('n3', 'narrator', "Time for a test. One little car, one ramp, two floors. Where will it go farther?"),
    ('m4', 'mili', "On the smooth tile... far, far away!"),
    ('g3', 'gappu', "On the towel... [surprised]It stopped already!"),
    ('d2', 'dabba', "More bumps, more friction. Less distance."),
    ('g4', 'gappu', "[sure]Then friction is bad. Let's remove all of it!"),
    ('c4', 'chipku', "[smug]All of it? Then you couldn't walk. Your pencil couldn't write. And your shorts would fall down."),
    ('g5', 'gappu', "[shock]Keep the friction! Keep the friction!"),
    ('y1', 'mili', "So where do we want LESS of it?"),
    ('y2', 'dabba', "In my wheels. One drop of oil, and no more squeaking."),
    ('y3', 'gappu', "[joy]And on a slide!"),
    ('y4', 'narrator', "And where do we want more? Think of brakes, and shoes, and a wet bathroom floor."),
    ('x5', 'dabba', "Air has friction too. So does water. That is why fish, birds and aeroplanes all have smooth, pointed shapes."),
    ('x6', 'mili', "And when it's cold, we rub our hands together. [joy]Friction makes them warm!"),
    ('m5', 'mili', "What about when I drop a ball? Nobody's touching it!"),
    ('c5', 'chipku', "[sure]Some forces don't need to touch. The Earth pulls everything towards itself. That's gravity."),
    ('x7', 'gappu', "So the Earth is pulling me, right now?"),
    ('x8', 'dabba', "Yes. That pull is your weight. On the Moon, the pull is six times smaller. Gappu could jump over the fridge."),
    ('x9', 'gappu', "[wonder]I want to go to the Moon!"),
    ('x10', 'mili', "And a magnet pulls a pin without touching. And a comb, rubbed on dry hair, pulls bits of paper!"),
    ('x11', 'chipku', "That one is called electrostatic force. Try it on a dry winter day."),
    ('x12', 'narrator', "Pushes and pulls, everywhere. Even now, little one, the Earth is holding you gently, so that you don't float away."),
    ('a1', 'aai', "And I'm pulling everybody towards the mop. That's called helping."),
    ('d3', 'dabba', "Force: a push or a pull. Friction: the force between two things that rub. Gravity: the Earth's pull."),
    ('m6', 'mili', "Make a ramp with a book. Roll a toy car onto the floor, then onto a towel. Measure how far it goes each time."),
    ('n4', 'narrator', "[kind]Sometimes things slow you down, and you feel cross. But a little friction, my friend, is what lets you stand up, and walk."),
    ('c6', 'chipku', "[sure]Bumps hold on. Smooth lets go."),
] + COMMON)

kt('slide', ['n1', 'g1', 'm1', 'n2'], [Actor('gappu', 'stand', at=(230, 1890), to=(640, 1890), move=(lambda: T('g1'), lambda: T('n2', 0.4)), scale=1.12, arms=pick('g1', 'down', 'up'), expr=lambda tl, d: 'joy' if tl < T('g1', 1.5) else 'shock', look=(0.5, -0.2)),
                                       mili(pick('m1', 'down', 'up'), pick('m1', 'happy', 'shock'), at=(870, 1872), look=(-0.6, 0.1))],
   music='playful', sfx=[(at('g1'), 'whoosh'), (at('n2', 0.3), 'boing')])
kt('cliffhanger', ['c0'], [], music='none', post=0.9, cam=move((700, 700, 1.4), (780, 470, 1.9)), sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_down')])
series_intro()
title(kids(('up', 'shock'), ('book', 'curious')))
diary('diary', 'm2', ('What makes', 'things stop?'), 'slide', sfx_n=2)
kt('force', ['c1', 'g2'], kids((pick('g2', 'down', 'shrug'), 'curious'), ('chin', 'curious'), chip=True), chip=True, music='calm')
xr('bumps', ['d1', 'm3', 'c2'], [('friction_zoom', 490, 930, 0.92, dict(slide=lambda tl, d: 0.25 * math.sin(tl * 1.2)))], music='reveal', cam=fixed(540, 960, 1.0), sfx=[(at('d1', 0.1), 'whir')])
xr('soap', ['c3'], [('friction_zoom', 490, 930, 0.92, dict(soap=rise('c3', 0.8, 1.2), slide=lambda tl, d: 1.6 * smooth((tl - T('c3', -1.6, end=True)) / 1.6)))], cam=fixed(540, 960, 1.0), sfx=[(at('c3', -1.0, end=True), 'whoosh')])
kt('shoe', ['x1', 'x2', 'x3', 'x4'], kids((pick('x3', 'down', 'chin'), 'curious'), ('point_up', 'happy'), chip=True), chip=True, music='playful', sfx=[(at('x4', end=True), 'slide_up')])
tb('tile', ['n3', 'm4'], [('toy_car', 530, 1190, 0.8, dict(floor='tile', k=rise('m4', 0.1, 2.6)))], [mili_t('chin', pick('m4', 'curious', 'joy'))], chip=False, music='teamwork', post=0.8, sfx=[(at('m4', 0.2), 'whoosh')])
tb('towel', ['g3', 'd2'], [('toy_car', 530, 1190, 0.8, dict(floor='towel', k=rise('g3', 0.1, 1.6)))], [gappu_t(pick('g3', 'chin', 'shrug', 1.4), pick('g3', 'curious', 'shock', 1.4))], chip=False, sfx=[(at('g3', 0.2), 'whoosh'), (at('d2'), 'ding')])
kt('none', ['g4', 'c4', 'g5'], kids((pick('g5', 'fist', 'hips'), pick('g5', 'smug', 'shock')), ('down', 'curious'), chip=True), chip=True, music='none', sfx=[(at('c4', end=True), 'slide_down'), (at('g5', -0.1), 'boing')])
kt('less', ['y1', 'y2', 'y3', 'y4'], kids((pick('y3', 'chin', 'cheer'), pick('y3', 'curious', 'joy')), ('down', 'curious'), 'happy'), music='playful', sfx=[(at('y2', end=True), 'ding')])
kt('smooth', ['zf', 'x5', 'x6'], kids(('hug', 'happy'), (pick('x6', 'down', 'clap'), pick('x6', 'curious', 'joy')), 'happy'), music='calm')
kt('gravity', ['m5', 'c5'], [chipku(smile=0.7), gappu('down', 'curious', at=(620, 1885), look=(-0.3, -0.6)), mili('chin', 'curious', at=(330, 1872), look=(0.4, -0.7))], chip=True, music='discovery')
kt('moon_jump', ['x7', 'x8', 'x9'], [dabba(eyes='happy', look=(-0.4, -0.2)), gappu(pick('x9', 'chin', 'cheer'), pick('x9', 'curious', 'joy'), at=(545, 1885), jump=lambda tl, d: 0.5 * abs(math.sin(tl * 2.6)) if tl > T('x9') else 0), mili('down', 'happy', at=(270, 1872))], music='none', sfx=[(at('x9', 0.1), 'slide_up')])
screen('no_touch', ['x10', 'x11'], mode='checks', music='playful', checks=lambda tl, d: checks('FORCES THAT DO NOT TOUCH', [('The Earth', 'gravity'), ('A magnet', 'magnetic'), ('A rubbed comb', 'electrostatic')], k=(tl > 0.2) + (tl > 0.9) + (tl > T('x10', 3.4))), sfx=[(at('x10', 0.9), 'ding'), (at('x10', 3.4), 'ding')])
kt('hold', ['x12'], [gappu('down', 'happy', at=(620, 1885)), mili('down', 'happy', at=(330, 1872))], music='wise')
kt('mop', ['a1'], [aai(at=(825, 1872), arms='hips', expr='kind', look=(-0.6, 0.0)), gappu('cover_eyes', 'worried', at=(545, 1885)), mili('down', 'smug', at=(280, 1872))], music='none', sfx=[(at('a1', end=True), 'wahwah')])
wonder('d3', [('FORCE', 'a push or a pull'), ('FRICTION', 'the force between two things that rub'), ('GRAVITY', "the Earth's pull")])
kt('try', ['zt', 'm6'], board=True, actors=kids(('cheer', 'joy'), ('book', 'happy'), 'happy'), music='home', fade=True, post=0.8)
bye('n4', 'c6')
EP.board(['try'], 'Try it at home!', [('m6', 'ramp', 'Make a ramp with a book'), ('m6', 'floor', 'Car on the floor'), ('m6', 'towel', 'Car on a towel'), ('m6', 'Measure', 'Measure how far')])
