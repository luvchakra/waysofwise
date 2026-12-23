"""The Ways of Science, Intermediate, Episode 2 (sci12): Who Switched Off Dabba? (cells, bulbs, circuits, conductors)."""
from sci.engine import *
from sci.kit2 import *

EP = Episode(
    id='sci12', title='Who Switched Off Dabba?', subtitle='The Ways of Science · Intermediate 2',
    nugget='One tiny gap... and good night, Dabba!',
    nugget_sub='Electricity needs an unbroken path, from one end of the cell all the way to the other.',
    source='', tod='morning', rain=False, seed=32, title_hold=2.4)
bind(EP)
school(EP, ('Class 7 Science · Curiosity', 'Chapter 3: Electricity: Circuits and their Components'))
EP.poster_t = 5.0

EP.lines([
    ('n1', 'narrator', "Dabba was in the middle of his favourite song."),
    ('d1', 'dabba', "Beep boop, I am a box. Beep boop, I have no so..."),
    ('g1', 'gappu', "[scared]Dabba? Dabba! Didi, he stopped!"),
    ('m1', 'mili', "[worried]His battery is new. I put it in this morning!"),
    ('c0', 'chipku', "[curious]Hmm... a new battery, and no robot. Somebody broke his circle."),
    ('m2', 'mili', "[curious]New question! How does electricity get from a battery to a robot?"),
    ('n2', 'narrator', "Chipku hurried down. This was an emergency."),
    ('c1', 'chipku', "[sure]Don't cry, beta. Let's build the smallest Dabba in the world. One cell, one bulb, two wires."),
    ('m3', 'mili', "Plus end to the bulb. Bulb back to the minus end. And..."),
    ('g2', 'gappu', "[wonder]It's glowing!"),
    ('c2', 'chipku', "Electricity runs in a loop. Out of one end of the cell, through the bulb, and home again. That loop is a circuit."),
    ('g3', 'gappu', "[question]What if I open it, just a tiny bit?"),
    ('c3', 'chipku', "One gap, and everything stops. That's all a switch is. A gap you can open and close."),
    ('g4', 'gappu', "[joy]On! Off! On! Off!"),
    ('x1', 'narrator', "Then Gappu turned the cell around, just to see. What do you think happened?"),
    ('x2', 'gappu', "[surprised]It still glows! The bulb doesn't care which way!"),
    ('x3', 'chipku', "This bulb is easy-going. But there's another little light, called an LED, and it's very fussy."),
    ('x4', 'dabba', "My eyes are LEDs. Long leg to plus. Short leg to minus. The other way round, no light at all."),
    ('x5', 'mili', "Like a one-way street, for electricity!"),
    ('x6', 'chipku', "[sure]That's why a remote shows you a plus and a minus inside. Put the cells in backwards, and it just sulks."),
    ('n3', 'narrator', "Then Gappu had an idea. What if something else filled the gap? What would you try?"),
    ('m4', 'mili', "A steel spoon. [surprised]It glows!"),
    ('g5', 'gappu', "My eraser! [disappointed]Nothing."),
    ('c4', 'chipku', "Metals let electricity through. They are conductors. Rubber, plastic and dry wood don't. They are insulators."),
    ('m5', 'mili', "So that's why wires are copper inside, and plastic outside!"),
    ('x7', 'mili', "I want to draw our circuit. But drawing a cell and a bulb every time takes so long!"),
    ('x8', 'dabba', "Use signs. One long line and one short line: a cell. A circle with a cross: a lamp. A little open gate: a switch."),
    ('x9', 'gappu', "[joy]A secret code!"),
    ('x10', 'chipku', "Not a secret, beta. Children in Japan, in Kenya and in Brazil can all read it."),
    ('n4', 'narrator', "Mili's eyes grew big. She ran back to Dabba, and opened his little door."),
    ('m6', 'mili', "[joy]There's a gap! Something is stuck between the battery and the wire. It's... a laddoo crumb?"),
    ('g6', 'gappu', "[small]I was... feeding him."),
    ('m7', 'mili', "Crumb out. Loop closed!"),
    ('d2', 'dabba', "...cks! I have no socks. [surprised]Why is everyone hugging me?"),
    ('a1', 'aai', "[sure]One rule, children. Play with small cells only. Never, ever put anything in a wall socket. That electricity can kill."),
    ('x11', 'mili', "And dry your hands before you touch a switch! Water from the tap lets electricity through too."),
    ('x12', 'narrator', "So the next time a toy stops working, little one, don't say, it's broken. Ask, where is the gap?"),
    ('d3', 'dabba', "Circuit: an unbroken loop for electricity. Conductor: lets it pass. Insulator: stops it."),
    ('m8', 'mili', "Take one small torch cell, a torch bulb and two wires. Can you make it glow? Then test a key, a coin and a pencil box in the gap."),
    ('n5', 'narrator', "[kind]Friends are a little like a circuit. When a gap opens, somebody has to close it. A small sorry, or a hug, is often enough."),
    ('c5', 'chipku', "[sure]Close the loop, and the light comes home."),
] + COMMON)

off = lambda tl, d: 1.0 if tl < T('d1', -0.05, end=True) else 0.0
kt('song', ['n1', 'd1', 'g1', 'm1'], [dabba(eyes='happy', look=(-0.2, 0), on=off, arms=pick('g1', 'up', 'down', -0.4), jump=lambda tl, d: 0.12 * abs(math.sin(tl * 6)) if off(tl, d) and tl > T('d1') else 0),
                                      gappu(pick('g1', 'cheer', 'up'), pick('g1', 'joy', 'shock'), at=(560, 1885), look=(0.7, 0)),
                                      mili(pick('m1', 'clap', 'cover_eyes'), pick('g1', 'joy', 'worried'), at=(290, 1872))],
   music='playful', sfx=[(at('d1', -0.05, end=True), 'click'), (at('d1', 0.2, end=True), 'slide_down')])
kt('cliffhanger', ['c0'], [dabba(eyes='droop', on=0.0, look=(0, 0.4))], music='none', post=0.9, cam=move((800, 1600, 1.6), (820, 1580, 2.0)),
   sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_down')])
series_intro()
title([dabba(on=0.0), gappu('chin', 'worried', at=(560, 1885), look=(0.7, 0)), mili('book', 'curious', at=(290, 1872), book=True)])
diary('diary', 'm2', ('How does electricity', 'get from a battery', 'to a robot?'), 'circuit', sfx_n=2)
chipku_in(['n2', 'c1'])
xr('build', ['m3', 'g2', 'c2'], [('circuit', 480, 960, 0.95, dict(on=rise('m3', 0.1, 0.2, end=True), closed=lambda tl, d: smooth((tl - T('m3', -0.1, end=True)) / 0.2)))],
   music='discovery', sfx=[(at('m3', 0.0, end=True), 'click'), (at('g2', -0.1), 'sparkle')])
_g4 = lambda tl, d: 1.0 if tl > T('g4') and int((tl - T('g4')) / 0.55) % 2 == 0 else (0.0 if tl > T('g3', 0.0, end=True) else 1.0)
xr('switch', ['g3', 'c3', 'g4'], [('circuit', 480, 960, 0.95, dict(on=_g4, closed=_g4))], music='none', sfx=[(at('g3', 0.0, end=True), 'click')] + [(at('g4', 0.55 * i), 'click') for i in range(3)])
xr('turned', ['x1', 'x2'], [('circuit', 480, 960, 0.95, dict(on=lambda tl, d: 0.0 if T('x1', 0.6) < tl < T('x2', -0.2) else 1.0, closed=lambda tl, d: 0.0 if T('x1', 0.6) < tl < T('x2', -0.2) else 1.0, flip=lambda tl, d: 1.0 if tl > T('x1', 1.2) else 0.0))],
   music='playful', sfx=[(at('x1', 0.6), 'click'), (at('x2', -0.2), 'sparkle')])
kt('led', ['x3', 'x4', 'x5'], [chipku(smile=0.7), dabba(on=0.0, look=(-0.3, 0)), gappu('chin', 'curious', at=(500, 1885)), mili(pick('x5', 'down', 'point_up'), pick('x5', 'curious', 'joy'), at=(235, 1872))], chip=True, music='none')
screen('remote', ['x6'], mode='checks', checks=lambda tl, d: checks('CELLS IN THE REMOTE', [('Plus to plus', 1), ('Minus to minus', 1), ('Backwards', 0)], k=lerp(0, 3, min(1, max(0, (tl - 1.0) / 4)))), sfx=[(at('x6', end=True), 'wahwah')])
xr('gap', ['n3', 'm4', 'g5'], [('circuit', 480, 960, 0.95, dict(gap=lambda tl, d: 'none' if tl < T('m4') else 'spoon' if tl < T('g5') else 'eraser',
                                                                  on=lambda tl, d: 1.0 if T('m4', 0.4) < tl < T('g5') else 0.0))],
   music='playful', sfx=[(at('m4', 0.3), 'sparkle'), (at('g5', 0.8), 'wahwah')])
screen('sorted', ['c4', 'm5'], mode='checks',
       checks=lambda tl, d: checks('LETS ELECTRICITY PASS?', [('Steel spoon', 1), ('Copper wire', 1), ('Eraser', 0), ('Plastic', 0), ('Dry wood', 0)],
                                   k=lerp(0, 5, min(1, max(0, (tl - 0.6) / 6)))))
kt('draw', ['x7'], kids(('down', 'curious'), ('book', 'thinking'), 'normal', chip=True), chip=True, music='calm', sfx=[(0.6, 'chalk')])
xr('signs', ['x8', 'x9', 'x10'], [('symbols', 510, 960, 1.05, dict(k=lambda tl, d: (tl > T('x8', 1.4)) + (tl > T('x8', 4.4)) + (tl > T('x8', -1.8, end=True))))], music='reveal', cam=fixed(540, 960, 1.0),
   sfx=[(at('x8', 1.4), 'chalk'), (at('x8', 4.4), 'chalk'), (at('x8', -1.8, end=True), 'chalk')])
kt('crumb', ['n4', 'm6', 'g6'], [dabba(on=0.0, look=(0, 0.3)), gappu(pick('g6', 'chin', 'cover_eyes'), pick('g6', 'curious', 'worried'), at=(380, 1885), look=(0.7, 0)),
                                 mili('point_r', pick('m6', 'curious', 'joy'), at=(590, 1872))], music='twist', sfx=[(at('g6', end=True), 'wahwah')],
   cam=move((600, 1440, 1.2), (620, 1480, 1.3)))
kt('alive', ['m7', 'd2'], [dabba(on=lambda tl, d: 1.0 if tl > T('m7', 0, end=True) else 0.0, eyes=pick('d2', 'happy', 'wide', 2.0), look=(-0.3, 0), arms=pick('d2', 'down', 'up')),
                           gappu(pick('d2', 'down', 'cheer'), pick('d2', 'worried', 'joy'), at=(560, 1885), jump=lambda tl, d: 0.25 * abs(math.sin(tl * 6)) if tl > T('d2') else 0),
                           mili(pick('d2', 'down', 'clap'), pick('d2', 'curious', 'joy'), at=(290, 1872))], music='triumph', sfx=[(at('m7', 0, end=True), 'click'), (at('d2', -0.1), 'tada')])
kt('rule', ['a1'], board=True, actors=[aai(at=(850, 1872), arms='point_up', expr='worried', look=(-0.6, 0.0)), gappu('down', 'worried', at=(560, 1885)), mili('down', 'curious', at=(290, 1872))], music='none')
kt('dry', ['x11', 'x12'], [aai(at=(825, 1872), arms='down', expr='kind', look=(-0.6, 0.0)), gappu('down', 'happy', at=(545, 1885)), mili(pick('x12', 'point_up', 'down'), 'happy', at=(280, 1872))], music='home')
wonder('d3', [('CIRCUIT', 'an unbroken loop for electricity'), ('CONDUCTOR', 'lets electricity pass, like metals'), ('INSULATOR', 'stops it, like plastic and rubber')])
kt('try', ['zt', 'm8'], board=True, actors=kids(('cheer', 'joy'), ('book', 'happy'), 'happy'), music='home', fade=True, post=0.8)
bye('n5', 'c5')
EP.board(['rule'], 'Safety rule', [('a1', 'small cells', 'Small cells only'), ('a1', 'Never', 'NEVER touch a wall socket')])
EP.board(['try'], 'Try it at home!', [('m8', 'one small', 'One torch cell'), ('m8', 'a torch bulb', 'One bulb, two wires'), ('m8', 'glow', 'Make it glow'), ('m8', 'test', 'Test a key, coin, pencil box')])
