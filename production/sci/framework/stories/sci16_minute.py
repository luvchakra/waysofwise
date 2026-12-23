"""The Ways of Science, Intermediate, Episode 6 (sci16): How Long Is Gappu's One Minute? (measuring time, pendulum, speed)."""
from sci.engine import *
from sci.kit2 import *

EP = Episode(
    id='sci16', title="How Long Is Gappu's One Minute?", subtitle='The Ways of Science · Intermediate 6',
    nugget="Tick, tock, laddoo! Time loves a steady swing.",
    nugget_sub='A pendulum takes the same time for every swing. Speed is distance divided by time.',
    source='', tod='morning', rain=False, seed=36, title_hold=2.4)
bind(EP)
school(EP, ('Class 7 Science · Curiosity', 'Chapter 8: Measurement of Time and Motion'))
EP.poster_t = 5.0

EP.lines([
    ('a1', 'aai', "Gappu! Come and eat!"),
    ('g1', 'gappu', "[joy]One minute, Aai!"),
    ('n1', 'narrator', "The dal went cold. The roti went hard. A pigeon grew old."),
    ('g2', 'gappu', "One... more... minute!"),
    ('c0', 'chipku', "[curious]That boy's minute is forty minutes long. Hmm... shall we catch a real one?"),
    ('m1', 'mili', "[curious]New question! How do we know how long a minute really is?"),
    ('c1', 'chipku', "[sure]Count your breaths, and your minute changes when you run. To measure time, we need something that repeats, exactly the same, again and again."),
    ('m2', 'mili', "Like the Sun! It comes back every single day."),
    ('x1', 'dabba', "In Jaipur there is a sundial as tall as an eight-storey building. Its shadow moves one millimetre every second."),
    ('x2', 'gappu', "[wonder]You can SEE time walking?"),
    ('x3', 'chipku', "[smug]You can. But there's one small problem with a sundial. What happens at night?"),
    ('n2', 'narrator', "Long ago in India, people floated a small bowl with a tiny hole in it. Drip, drip, drip. It filled up, and it sank."),
    ('d1', 'dabba', "That bowl took twenty-four minutes to sink. One ghati."),
    ('g3', 'gappu', "Glug. I like that clock."),
    ('n3', 'narrator', "Then Mili tied a laddoo to a string. For science, of course."),
    ('m3', 'mili', "It swings. Left, right, left, right. Is every swing the same?"),
    ('d2', 'dabba', "Swing one: two seconds. Swing two: two seconds. Swing ten: two seconds."),
    ('c2', 'chipku', "[joy]Arre wah! You've made a pendulum. This is how the old clocks kept time."),
    ('g4', 'gappu', "What if the laddoo is bigger?"),
    ('d3', 'dabba', "Still two seconds."),
    ('m4', 'mili', "And a shorter string? [surprised]It's quicker!"),
    ('c3', 'chipku', "The weight doesn't matter. The length does. Isn't that strange?"),
    ('x4', 'mili', "Then what's swinging inside Dabba's clock?"),
    ('x5', 'dabba', "A tiny crystal of quartz. It shivers thirty-two thousand times, every second. It tickles."),
    ('x6', 'chipku', "[sure]Same idea, beta. Find something that repeats, and count it. A swing, a drip, or a shiver."),
    ('x7', 'gappu', "Can I be a clock? [joy]Tick. Tock. Tick... [question]Where was I?"),
    ('n4', 'narrator', "Now they had a clock. So there was only one thing left to do. A race!"),
    ('g5', 'gappu', "[joy]Six metres! Dabba against Chipku! Ready, steady, go!"),
    ('d4', 'dabba', "I am... coming."),
    ('m5', 'mili', "Chipku, six seconds. Dabba, twelve seconds!"),
    ('c4', 'chipku', "[smug]Speed is how far you go, divided by the time you take. I ran one metre every second."),
    ('d5', 'dabba', "I ran half a metre every second. I also enjoyed the view."),
    ('x8', 'mili', "Let's try a train! It goes sixty kilometres in one hour. So its speed is sixty kilometres per hour."),
    ('x9', 'gappu', "Nani's house is three hours away, so... sixty, and sixty, and sixty. [joy]One hundred and eighty kilometres!"),
    ('x10', 'chipku', "[proud]Arre wah! But a real train slows down at every station. So sixty is only its average speed."),
    ('x11', 'narrator', "So if you know the speed, and you know the time, you can find out how far you'll go. Even before you leave home!"),
    ('a2', 'aai', "And how long was Gappu's one minute?"),
    ('d6', 'dabba', "Forty-one minutes."),
    ('g6', 'gappu', "[small]Sorry, Aai. Your minutes are real minutes. I'm coming now."),
    ('d7', 'dabba', "Pendulum: a weight that swings on a string. Second: the unit we measure time in. Speed: distance divided by time."),
    ('m6', 'mili', "Hang a key on a string. Time ten full swings. Then make the string shorter, and time ten more."),
    ('n5', 'narrator', "[kind]When someone who loves you calls, little one, that minute is precious. The dal can wait. But hugs are best when they're warm."),
    ('c5', 'chipku', "[sure]Same swing, same time. Shorter string, quicker swing."),
] + COMMON)

PX, PY = 470, 640
def _pend(**k):
    k.setdefault('bob', 'laddoo')
    return ('pendulum', PX, PY, 1.0, dict(T=2.0, **k))

kt('call', ['a1', 'g1'], [aai(at=(850, 1872), arms='wave', expr='kind', look=(-0.7, 0.1)), gappu(pick('g1', 'down', 'point_up'), 'joy', at=(420, 1885), look=(-0.6, 0.1))], music='morning')
kt('wait', ['n1', 'g2'], [aai(at=(850, 1872), arms='hips', expr='tense', look=(-0.7, 0.1)), gappu(pick('g2', 'down', 'point_up'), 'joy', at=(420, 1885), look=(-0.6, 0.1))], fade=True, sfx=[(0.3, 'tap'), (at('g2', end=True), 'wahwah')])
kt('cliffhanger', ['c0'], [], music='none', post=0.9, cam=move((620, 760, 1.5), (610, 640, 2.0)), sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_up')])
series_intro()
title(kids(('point_up', 'joy'), ('book', 'curious')))
diary('diary', 'm1', ('How do we know how long', 'a minute really is?'), 'minute', sfx_n=2)
kt('repeat', ['c1', 'm2'], kids(('chin', 'curious'), (pick('m2', 'down', 'point_up'), pick('m2', 'curious', 'joy')), chip=True), chip=True, music='calm')
xr('sundial', ['x1', 'x2', 'x3'], [('sundial', 490, 1080, 1.0, dict(k=lambda tl, d: tl / d))], music='reveal', cam=fixed(540, 960, 1.0), sfx=[(at('x1', 0.1), 'ding'), (at('x3', end=True), 'slide_down')])
tb('drip', ['n2', 'd1', 'g3'], [('drip_clock', 430, 1190, 0.95, dict(k=lambda tl, d: min(1.0, 0.1 + 0.9 * smooth(tl / max(T('n2', 0, end=True), 1)))))],
   [gappu_t('chin', pick('g3', 'curious', 'joy'))], music='reveal', sfx=[(1.2, 'drips'), (3.4, 'drips'), (at('n2', -0.1, end=True), 'gulp')])
tb('swing', ['n3', 'm3', 'zf', 'd2', 'c2'], [_pend()], [mili_t('chin', 'curious')], music='playful', sfx=[(at('d2', 0.2), 'ding')])
tb('bigger', ['g4', 'd3'], [_pend(bob='big')], [gappu_t('hips', 'smug')], music='none')
tb('shorter', ['m4', 'c3'], [('pendulum', PX, PY, 1.0, dict(bob='laddoo', T=1.3, length=0.45, amp=0.45))], [mili_t(pick('c3', 'up', 'chin'), pick('c3', 'joy', 'curious'))], sfx=[(at('m4', 1.4), 'sparkle')])
kt('quartz', ['x4', 'x5', 'x6', 'x7'], [chipku(smile=0.7), dabba(look=(-0.5, -0.2), eyes='happy'), gappu(pick('x7', 'down', 'cheer'), pick('x7', 'curious', 'joy'), at=(500, 1885)), mili(pick('x4', 'down', 'chin'), 'curious', at=(235, 1872))], chip=True, music='calm', sfx=[(at('x7', 1.0), 'tap'), (at('x7', 1.8), 'tap'), (at('x7', end=True), 'wahwah')])
_go = lambda: T('g5', 0, end=True)
tr('race', ['n4', 'g5', 'd4'], [('race_track', 540, 1690, 0.86)],
   [Actor('chipku', 'wall', at=(200, 1560), to=(900, 1560), move=(_go, lambda: _go() + 2.0), scale=0.4, ang=math.pi / 2, walk=lambda tl, d: 1.0 if _go() < tl < _go() + 2.0 else 0.0, smile=0.8),
    Actor('dabba', 'stand', at=(210, 1790), to=(560, 1790), move=(_go, lambda: _go() + 4.0), scale=0.4, eyes='happy', look=(0.6, 0)),
    gappu(pick('g5', 'down', 'cheer'), 'joy', at=(700, 1440), scale=0.62, look=(-0.4, 0.4)), mili('clap', 'joy', at=(860, 1440), scale=0.62, look=(-0.5, 0.4))],
   cam=fixed(540, 1180, 1.0), music='teamwork', post=2.2, sfx=[(_go, 'whoosh'), (lambda: _go() + 0.2, 'whir')])
screen('result', ['m5', 'c4', 'd5'], mode='checks', music='triumph',
       checks=lambda tl, d: checks('SIX METRE RACE', [('Chipku: 6 seconds', None), ('Dabba: 12 seconds', None), ('Speed = distance ÷ time', None), ('Chipku', '1 metre a second'), ('Dabba', '½ metre a second')],
                                   k=(tl > T('m5', 0.2)) + (tl > T('m5', 1.6)) + (tl > T('c4', 0.4)) + (tl > T('c4', -1.6, end=True)) + (tl > T('d5', 0.4))), sfx=[(at('m5', 0.2), 'ding'), (at('d5', end=True), 'boing')])
screen('train', ['x8', 'x9'], mode='checks', music='playful', checks=lambda tl, d: checks('THE TRAIN TO NANI', [('1 hour', '60 km'), ('2 hours', '120 km'), ('3 hours', '180 km')], k=(tl > T('x8', 2.4)) + (tl > T('x9', 3.0)) + (tl > T('x9', -2.6, end=True))),
       sfx=[(at('x8', 2.4), 'ding'), (at('x9', 3.0), 'ding'), (at('x9', -2.6, end=True), 'tada')])
kt('average', ['x10', 'x11'], kids(('cheer', 'joy'), ('clap', 'happy'), 'happy', chip=True), chip=True, music='none')
kt('sorry', ['a2', 'd6', 'g6'], [aai(at=(850, 1872), arms=pick('g6', 'hips', 'hug', 1.5), expr=pick('g6', 'neutral', 'kind'), look=(-0.6, 0.1)), dabba(at=(250, 1880), look=(0.5, 0)),
                                 gappu(pick('d6', 'down', 'cover_eyes', end=True), pick('d6', 'curious', 'worried'), at=(545, 1885), look=(0.5, -0.5))], music='none', sfx=[(at('d6', end=True), 'wahwah')])
wonder('d7', [('PENDULUM', 'a weight that swings on a string'), ('SECOND', 'the unit we measure time in'), ('SPEED', 'distance divided by time')])
kt('try', ['zt', 'm6'], board=True, actors=kids(('cheer', 'joy'), ('book', 'happy'), 'happy'), music='home', fade=True, post=0.8)
bye('n5', 'c5')
EP.board(['try'], 'Try it at home!', [('m6', 'Hang', 'Hang a key on a string'), ('m6', 'Time ten', 'Time ten swings'), ('m6', 'shorter', 'Make the string shorter'), ('m6', 'ten more', 'Time ten more')])
