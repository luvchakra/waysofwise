"""The Ways of Science, Season 1, Episode 3: Dabba and the Magnet (magnetic and non-magnetic things, poles, compass).
Script: production/sci/SEASON1.md (2026-12-18)."""
import math
from sci.engine import *
from sci.kit import *

EP = Episode(
    id='sci03', title='Dabba and the Magnet', subtitle='The Ways of Science · Episode 3',
    nugget='Magnets pull iron, not everything shiny.',
    nugget_sub='Every magnet has a north pole and a south pole. Hung freely, it points north and south.',
    source='', tod='morning', rain=False, seed=13)
bind(EP)
school(EP, ("Class 6 Science · Curiosity", "Chapter 4: Exploring Magnets"))
EP.poster_t = 4.0

EP.lines([
    # 1 cold open
    ('g1', 'gappu', "[excited]Look, Didi! The magnet sticks to the fridge. Let's stick one on Dabba!"),
    ('d1', 'dabba', "[surprised]Clunk. Magnet on the floor. I am not a fridge."),
    ('g2', 'gappu', "[question]But why not? He's shiny! His head is a steel tiffin!"),
    # 2 kyun
    ('m1', 'mili', "[curious]Question number three. Kyun does a magnet stick to some things, and not to others?"),
    # 3 wall's-eye view
    ('c1', 'chipku', "[joy]Arre wah, magnets! I stick to walls too, you know. No magnet. Just very clever toes."),
    ('c2', 'chipku', "[sure]Chalo, magnet hunt! Take the big magnet from Dabba's toolbox, and try everything on the counter."),
    ('d2', 'dabba', "Ding. Magnet test. Begin."),
    ('g3', 'gappu', "[excited]Safety pin!"),
    ('d3', 'dabba', "Sticks."),
    ('g4', 'gappu', "Eraser!"),
    ('d4', 'dabba', "No stick."),
    ('g5', 'gappu', "Paper clip. And Aai's key!"),
    ('d5', 'dabba', "Clip: sticks. Key: no stick."),
    ('g6', 'gappu', "[shock]But the key is metal!"),
    ('c3', 'chipku', "[smug]Metal, yes. Iron, no. Magnets pull iron, and a few metals like nickel and cobalt. Brass keys, aluminium foil, most steel spoons? Not interested."),
    ('m2', 'mili', "[thinking]And Dabba's head is a steel tiffin, the kind magnets ignore. So he's magnet-proof!"),
    ('d6', 'dabba', "[proud]Magnet-proof. Adding it to my skills."),
    ('c4', 'chipku', "[sure]Now the fun part. Every magnet has two ends, where it pulls the strongest. The poles. A north pole, and a south pole."),
    ('m3', 'mili', "[curious]What happens if I bring two magnets close?"),
    ('g7', 'gappu', "[surprised]It's running away! The magnet is scared!"),
    ('c5', 'chipku', "[sure]Same poles push each other away. North and north. South and south. Opposite poles pull together."),
    ('d7', 'dabba', "Fact loaded. Opposites attract. Same ones run away. Like Gappu at bath time."),
    ('g8', 'gappu', "[upset]Hey!"),
    # 4 the twist
    ('c6', 'chipku', "Now hang one magnet from a thread, and let it turn all by itself."),
    ('m4', 'mili', "[surprised]It stopped. Pointing at the window. I'll spin it again. [wonder]Same way. Every time!"),
    ('d8', 'dabba', "Direction check. North to south. Every time."),
    ('c7', 'chipku', "[wonder]The Earth itself behaves like a giant magnet. Sailors used this for hundreds of years to find their way across the sea. A compass."),
    ('g9', 'gappu', "[wonder]So a magnet is a map that can't talk."),
    ('c8', 'chipku', "[kind]Better than some maps that can."),
    # 5 wonder words
    ('d9', 'dabba', "Wonder Words! Magnetic: pulled by a magnet, like iron. Poles: the two ends, where a magnet is strongest. Compass: a magnet that shows north and south."),
    # 6 try it at home
    ('m5', 'mili', "[excited]Try it at home! With a grown-up, rub a needle on a magnet many times, always in one direction. Float it on a leaf in a bowl of water. Which way does it turn?"),
    ('a1', 'aai', "[kind]And keep the magnets far away from my phone."),
    # 7 end
    ('c9', 'chipku', "[sure]Magnets pull iron, not everything shiny. [kind]Stay curious. This was The Ways of Science."),
])

T_ = dict(set='table')

# ================================================================ 1. cold open: the fridge magnet falls off Dabba
EP.shot('stick', lines=['g1'], pre=0.8, post=0.3, music='playful', **K,
        cam=move((640, 1260, 1.05), (700, 1380, 1.2)),
        actors=[dabba(look=(-0.6, -0.2)),
                Actor('gappu', 'walk', at=(480, 1885), to=(660, 1885), move=(0.8, 2.0), scale=1.12, hold='magnet',
                      arms='give', expr='joy', look=(0.8, -0.3), turn=0.4),
                mili(at=(220, 1872), expr='curious', look=(0.7, -0.2))])
EP.shot('clunk', lines=['d1'], pre=1.4, post=0.4, **K, cam=fixed(*DAB), sfx=[(0.5, 'tap'), (1.1, 'thud')],
        props_front=[('magnet', 790, lambda tl, d: lerp(1640, 1850, smooth((tl - 0.6) / 0.5)), 0.5,
                      dict(ang=lambda tl, d: lerp(0, 1.4, smooth((tl - 0.6) / 0.5))))],
        actors=[dabba(eyes=lambda tl, d: 'wide' if tl < 1.1 else 'droop', look=(-0.2, 0.6))])
EP.shot('shiny', lines=['g2'], pre=0.2, post=0.4, **K, cam=move((560, 1420, 1.3), (600, 1440, 1.35)),
        actors=[dabba(look=(-0.6, -0.2)), gappu(at=(600, 1885), arms='shrug', expr='worried', look=(0.6, -0.4)),
                mili(at=(330, 1872), arms='chin', expr='thinking', look=(0.7, -0.2))])

# ================================================================ 2. kyun?
diary('diary', 'm1', ('Q3. Kyun does a magnet', 'stick to some things', 'and not to others?'), 'magnet')
EP.shot('title', dur=6.8, music='intro', **K, cam=move((540, 1120, 1.0), (540, 1220, 1.08)),
        actors=[dabba(look=(-0.3, -0.4)), gappu(hold='magnet', arms='give', expr='curious', look=(0.2, -0.8)),
                mili(arms='book', book=True, expr='curious', look=(0.2, -0.8))])

# ================================================================ 3. the magnet hunt
EP.shot('chipku_in', lines=['c1'], pre=1.2, post=0.4, music='reveal', **K, sfx=[(0.3, 'tap'), (0.6, 'tap')],
        cam=move((860, 420, 2.0), ON_CH, 0, 1.4),
        actors=[Actor('chipku', 'wall', at=(860, 300), to=CH, move=(0.2, 1.2), scale=0.62, walk=ease(1, 0, 1.0, 1.3),
                      look=(0, 0.5), smile=0.7, brows=0.4)])
EP.shot('hunt_on', lines=['c2'], pre=0.2, post=0.3, **K, cam=move((560, 1200, 1.0), (620, 1060, 1.15)),
        actors=[chipku(smile=0.7, wave=pick('c2', 0.0, 1.0, 1.0)), dabba(look=(-0.4, -0.6)),
                gappu(at=(480, 1885), expr='joy', look=(0.4, -0.9), hold='magnet', arms='give'),
                mili(at=(220, 1872), expr='happy', look=(0.6, -0.9))])

# the counter: pin, eraser, clip, key. The magnet visits each; the pin and the clip jump up and stay on it.
ITEMS = dict(pin=300, eraser=470, clip=640, key=810)
MY_HI, MY_LO, MS = 960, 1030, 1.3


def mag_x(tl, d):
    stops = [(0, 260), (T('g3'), ITEMS['pin']), (T('g4'), ITEMS['eraser']), (T('g5'), ITEMS['clip']),
             (T('g5', 1.2), ITEMS['key'])]
    x = stops[0][1]
    for (t0, xa), (t1, xb) in zip(stops, stops[1:]):
        x = lerp(x, xb, smooth((tl - t1) / 0.45))
    return x


def mag_y(tl, d):
    near = any(0.45 < tl - T(l, dt) < 1.6 for l, dt in (('g3', 0), ('g4', 0), ('g5', 0), ('g5', 1.2)))
    return MY_LO if near else MY_HI


def item(name, x0, when, sticks):
    """x, y of a thing on the counter: once the magnet comes down on a magnetic one, it rides along under it."""
    def stuck(tl):
        return sticks and tl > T(*when) + 0.6
    return (lambda tl, d: mag_x(tl, d) + (12 if name == 'clip' else 0) if stuck(tl) else x0,
            lambda tl, d: lerp(1190, MY_HI + 160 + (24 if name == 'clip' else 0), smooth((tl - T(*when) - 0.6) / 0.25)) if sticks and tl > T(*when) + 0.6 else 1190)


_pin, _clip = item('pin', ITEMS['pin'], ('g3',), True), item('clip', ITEMS['clip'], ('g5',), True)
EP.shot('hunt', lines=['d2', 'g3', 'd3', 'g4', 'd4', 'g5', 'd5'], pre=0.3, post=0.4, gap=0.3, **T_, cam=fixed(*TABLE),
        sfx=[(at('d2'), 'ding'), (at('g3', 0.7), 'click'), (at('g5', 0.7), 'click'), (at('d3'), 'ding'), (at('d4'), 'blip'), (at('d5'), 'ding')],
        props_back=[('pin', _pin[0], _pin[1], 1.4), ('eraser', ITEMS['eraser'], 1180, 1.4),
                    ('clip', _clip[0], _clip[1], 1.4), ('key', ITEMS['key'], 1185, 1.3)],
        props_front=[('magnet', mag_x, mag_y, MS)],
        actors=[chipku_t(smile=0.7),
                gappu_t(expr=lambda tl, d: 'joy' if tl < T('d5') else 'shock', arms='down')])
EP.shot('not_iron', lines=['g6', 'c3'], pre=0.2, post=0.4, set='screen', mode='checks',
        checks=lambda tl, d: checks('MAGNET TEST', [('Safety pin (iron)', 1), ('Eraser (rubber)', 0), ('Paper clip (iron)', 1),
                                                    ('Key (brass)', 0), ('Dabba\'s tiffin (steel)', 0)],
                                    k=2 + max(0, (tl - T('c3', 2.0)) * 1.2), focus=3 if tl < T('c3', 6.0) else 4),
        cam=fixed(540, 960, 1.0), music='playful')
EP.shot('proof', lines=['m2', 'd6'], pre=0.2, post=0.5, **K, cam=move((560, 1400, 1.25), (680, 1460, 1.35)),
        sfx=[(at('d6', 0.2), 'ding')],
        actors=[dabba(eyes=pick('d6', 'normal', 'happy'), look=(-0.6, -0.2), arms=pick('d6', 'down', 'up')),
                gappu(at=(600, 1885), expr='happy', look=(0.7, -0.3)),
                mili(at=(330, 1872), arms='hips', expr='joy', look=(0.7, -0.2))])

# ---- poles: two bar magnets
EP.shot('poles', lines=['c4', 'm3'], pre=0.2, post=0.3, **T_, cam=fixed(*TABLE),
        props_back=[('barmagnets', 540, 1140, 1.2, dict(gap=0.6, flip=0.0))],
        actors=[chipku_t(smile=0.6), mili_t(expr=pick('m3', 'happy', 'curious'), arms=pick('m3', 'down', 'give'))])
EP.shot('push', lines=['g7', 'c5'], pre=1.6, post=0.4, **T_, cam=fixed(*TABLE), sfx=[(0.6, 'whoosh'), (at('c5', 3.4), 'click')],
        props_back=[('barmagnets', 540, 1140, 1.2,
                     dict(flip=lambda tl, d: 1.0 if tl < T('c5', 2.8) else 0.0, gap=lambda tl, d: 0.6 - 0.5 * smooth(tl / 0.5) + 0.8 * smooth((tl - 0.6) / 0.4) if tl < T('c5', 3.0)
                          else lerp(0.9, 0.0, smooth((tl - T('c5', 3.0)) / 0.4))))],
        actors=[gappu_t(expr=pick('c5', 'shock', 'curious'), arms=pick('c5', 'up', 'down'), look=(-0.6, -0.2))])
EP.shot('bath', lines=['d7', 'g8'], pre=0.2, post=0.6, **K, cam=move((620, 1420, 1.3), (700, 1460, 1.4)),
        actors=[dabba(eyes=pick('g8', 'happy', 'wide'), look=(-0.6, -0.2)),
                gappu(at=(600, 1885), arms=pick('g8', 'down', 'fist'), expr=pick('g8', 'curious', 'angry'), look=(0.7, -0.3),
                      jump=lambda tl, d: 0.2 if T('g8') < tl < T('g8', 0.4) else 0),
                mili(at=(330, 1872), expr='joy', arms='cover_eyes', look=(0.6, -0.2))])

# ================================================================ 4. the twist: a magnet on a thread
EP.shot('hang', lines=['c6'], pre=0.3, post=0.3, **T_, cam=fixed(*TABLE), music='reveal',
        props_back=[('hang_magnet', 540, 640, 1.6, dict(ang=0.0, swing=1.0))],
        actors=[chipku_t(smile=0.6)])
EP.shot('settles', lines=['m4'], pre=0.4, post=0.6, **T_, cam=fixed(540, 1000, 1.35),
        sfx=[(at('m4', 2.4), 'whoosh')],
        props_back=[('hang_magnet', 540, 640, 1.6,
                     dict(ang=0.35, swing=lambda tl, d: max(0.0, 1 - tl / 2.0) if tl < T('m4', 2.4) else max(0.0, 1 - (tl - T('m4', 2.4)) / 1.6)))],
        actors=[mili_t(expr=pick('m4', 'curious', 'shock', 1.4), arms=pick('m4', 'point_r', 'up', 3.6))])
screen('north', ['d8'], mode=pick('d8', 'eyes', 'big', 0.8), big=('DIRECTION CHECK', 'NORTH - SOUTH', 'the same, every time'),
       sfx=[(at('d8', 0.8), 'ding')])
EP.shot('compass', lines=['c7'], pre=0.3, post=0.6, **K, cam=move(ON_CH, (CH[0], CH[1] + 80, 2.2)), music='calm',
        actors=[chipku(smile=0.6, brows=0.3, look=(0.2, 0.7))])
EP.shot('map', lines=['g9', 'c8'], pre=0.2, post=0.6, **K, cam=move((480, 1200, 1.0), (560, 1060, 1.15)),
        actors=[chipku(smile=pick('c8', 0.5, 0.9)), dabba(eyes='happy'),
                gappu(at=(480, 1885), expr=pick('c8', 'curious', 'joy'), arms='chin', look=(0.4, -0.9)),
                mili(at=(220, 1872), expr='happy', look=(0.6, -0.6))])

# ================================================================ 5-7
words('d9', [('MAGNETIC', 'pulled by a magnet, like iron'), ('POLES', 'the two ends, where a magnet is strongest'),
             ('COMPASS', 'a magnet that shows north and south')])
EP.shot('try', lines=['m5'], pre=0.4, post=0.3, **T_, fade=True, cam=fixed(*TABLE),
        props_back=[('needle_bowl', 540, 1200, 1.3, dict(ang=lambda tl, d: 0.4, swing=lambda tl, d: max(0.0, 1 - tl / 4)))],
        actors=[mili_t(expr='happy', arms='point_r')])
EP.shot('phone', lines=['a1'], pre=0.2, post=0.8, **K, cam=move((560, 1260, 1.05), (600, 1300, 1.1)),
        actors=[aai(arms='point_up', look=(-0.7, -0.1)), dabba(at=(660, 1885), eyes='happy', look=(-0.5, -0.4)),
                gappu(at=(470, 1890), hold='magnet', arms='give', expr='worried', look=(0.7, -0.3)),
                mili(at=(230, 1880), expr='joy', look=(0.6, 0.2))])
end('c9')
