"""The Ways of Science, Season 1, Episode 7: Kankar in the Dal (separating mixtures in the kitchen).
Script: production/sci/SEASON1.md (2026-12-18)."""
import math
from sci.engine import *
from sci.kit import *

EP = Episode(
    id='sci07', title='Kankar in the Dal', subtitle='The Ways of Science · Episode 7',
    nugget="Mixtures can be separated. Just find what's different.",
    nugget_sub='Picking, sieving, winnowing, settling, filtering and evaporating.',
    source='', tod='morning', rain=False, seed=17)
bind(EP)
school(EP, ("Class 6 Science · Curiosity", "Chapter 9: Methods of Separation in Everyday Life"))
EP.poster_t = 22.0

EP.lines([
    # 1 cold open
    ('g1', 'gappu', "[shock]Ow! Aai! The dal bit me!"),
    ('a1', 'aai', "[worried]Oh no, a little kankar. I must have missed one when I cleaned the dal."),
    # 2 kyun
    ('m1', 'mili', "[curious]Question number seven. Kyun do we have to clean dal? And how do you get tiny stones out of a big pile?"),
    # 3 wall's-eye view
    ('c1', 'chipku', "[joy]Arre! Separation! Kitchens are the best science labs. And every grandmother is a scientist."),
    ('c2', 'chipku', "[sure]First trick: look for what's different. The stone is darker, and a different shape. So you pick it out by hand."),
    ('d1', 'dabba', "Fact loaded. Handpicking. Good for big, easy-to-see things."),
    ('g2', 'gappu', "[proud]Got one! Got two! I'm a kankar hunter!"),
    ('c3', 'chipku', "Second trick: size. Aai, show them the chhalni."),
    ('a2', 'aai', "[kind]The fine atta falls through the little holes. The bigger bits of bran stay on top."),
    ('d2', 'dabba', "Sieving. It separates small pieces from big ones."),
    ('c4', 'chipku', "Third trick: weight. For that, we need the wind."),
    ('a3', 'aai', "[kind]Come up to the terrace. I'll show you how Nani cleaned rice."),
    ('m2', 'mili', "[surprised]The light husk blows away with the wind, and the heavy grains fall straight down!"),
    ('d3', 'dabba', "Winnowing. The wind carries away the lighter part."),
    ('g3', 'gappu', "[question]What if the dirt is in water? Like puddle water?"),
    ('c5', 'chipku', "[smug]Fill a glass with muddy water, and leave it alone. Patience, beta."),
    ('g4', 'gappu', "[wonder]The mud went down to the bottom!"),
    ('d4', 'dabba', "Sedimentation: the heavy bits settle down. Then pour the clearer water off the top, slowly. Decantation."),
    ('c6', 'chipku', "And for chai, Aai uses one more trick."),
    ('m3', 'mili', "[joy]The strainer! The tea leaves stay behind, and the chai goes into the cup."),
    ('d5', 'dabba', "Filtration. A filter lets the liquid through, and stops the solid bits."),
    # 4 the twist
    ('g5', 'gappu', "[smug]Okay, Chipku. Take the salt out of this salty water. Ha! You can't. It disappeared."),
    ('c7', 'chipku', "[sure]It didn't disappear. It dissolved. Pour it in a plate, and leave it in the sun."),
    ('g6', 'gappu', "[shock]Salt! The salt came back!"),
    ('m4', 'mili', "[thinking]The water evaporated into the air, and the salt couldn't go with it."),
    ('d6', 'dabba', "Fact loaded. This is how salt is made from sea water, in the big salt pans of Gujarat."),
    ('g7', 'gappu', "[question]Can I separate the laddoo from the plate?"),
    ('c8', 'chipku', "[sarcastic]That's called eating."),
    # 5 wonder words
    ('d7', 'dabba', "Wonder Words! Mixture: two or more things mixed together. Filtration: passing a liquid through a filter to stop the solids. Evaporation: drying away the water to leave the solid behind."),
    # 6 try it at home
    ('m5', 'mili', "[excited]Try it at home! Stir a spoon of soil into a glass of water. Leave it for an hour. Draw it before and after in your Kyun Diary!"),
    ('a4', 'aai', "[kind]But don't drink it, even when it looks clear. Settled water is not clean enough to drink."),
    # 7 end
    ('c9', 'chipku', "[sure]Mixtures can be separated. Just find what's different. [kind]Stay curious. This was The Ways of Science."),
])

T_ = dict(set='table')
TR = dict(set='terrace', tod='morning', board=0.0)


def aai_t(**kw):
    kw.setdefault('look', (-0.6, 0.2))
    return aai(at=kw.pop('at', (980, 2090)), scale=kw.pop('scale', 1.6), **kw)


# ================================================================ 1. cold open
EP.shot('bite', lines=['g1', 'a1'], pre=1.0, post=0.4, music='playful', **K, cam=move((620, 1340, 1.15), (680, 1420, 1.3)),
        sfx=[(0.6, 'boing')],
        actors=[aai(at=(860, 1872), arms=pick('a1', 'down', 'cover_eyes', 2.4), expr='worried', look=(-0.8, 0.0)),
                gappu(at=(600, 1885), arms=lambda tl, d: 'up' if tl > 0.6 else 'give', expr=lambda tl, d: 'shock' if tl > 0.6 else 'happy',
                      look=(0.7, -0.3), jump=lambda tl, d: 0.3 if 0.6 < tl < 1.0 else 0, shake=lambda tl, d: 0.4 if 0.6 < tl < 1.6 else 0)])

# ================================================================ 2. kyun?
diary('diary', 'm1', ('Q7. Kyun do we clean dal?', 'How do you get tiny', 'stones out?'), 'dal')
EP.shot('title', dur=6.8, music='intro', **K, cam=move((540, 1120, 1.0), (540, 1220, 1.08)),
        actors=[dabba(look=(-0.3, -0.4)), gappu(expr='worried', arms='chin', look=(0.2, -0.8)),
                mili(arms='book', book=True, expr='curious', look=(0.2, -0.8))])

# ================================================================ 3. the kitchen lab
EP.shot('chipku_in', lines=['c1'], pre=1.2, post=0.4, music='reveal', **K, sfx=[(0.3, 'tap'), (0.6, 'tap')],
        cam=move((860, 420, 2.0), ON_CH, 0, 1.4),
        actors=[Actor('chipku', 'wall', at=(860, 300), to=CH, move=(0.2, 1.2), scale=0.62, walk=ease(1, 0, 1.0, 1.3),
                      look=(0, 0.5), smile=0.7, brows=0.4)])
EP.shot('pick', lines=['c2', 'd1', 'g2'], pre=0.3, post=0.4, **T_, cam=fixed(*TABLE),
        sfx=[(at('d1'), 'ding'), (at('g2', 0.4), 'pop'), (at('g2', 1.2), 'pop')],
        props_back=[('dal_plate', 540, 1200, 1.3, dict(stones=4, picked=lambda tl, d: min(1.0, max(0.0, (tl - T('g2', 0.3)) / 1.6))))],
        actors=[chipku_t(smile=0.6), gappu_t(expr=pick('g2', 'curious', 'proud'), arms=pick('g2', 'down', 'cheer'))])
EP.shot('sieve', lines=['c3', 'a2', 'd2'], pre=0.3, post=0.4, **T_, cam=fixed(*TABLE), sfx=[(at('a2'), 'drips')],
        props_back=[('chhalni', 540, 860, 1.2, dict(k=lambda tl, d: smooth((tl - T('a2')) / 4.0),
                                                     shake=lambda tl, d: 1.0 if T('a2') < tl < T('a2', 4.0) else 0.0))],
        actors=[chipku_t(smile=0.6), aai_t(expr='kind')])
EP.shot('wind', lines=['c4', 'a3'], pre=0.2, post=0.4, **K, cam=move((540, 1200, 1.0), (600, 1260, 1.1)),
        actors=[chipku(smile=0.6), aai(arms=pick('a3', 'down', 'point_up'), look=(-0.7, -0.4)),
                dabba(at=(660, 1885), look=(-0.4, -0.6)), gappu(at=(470, 1890), expr='curious', look=(0.6, -0.6)),
                mili(at=(230, 1880), expr='curious', look=(0.6, -0.6))])
EP.shot('winnow', lines=['m2', 'd3'], pre=1.4, post=0.6, **TR, cam=move((560, 1350, 1.0), (580, 1380, 1.12)), sfx=[(0.2, 'whoosh'), (2.0, 'whoosh')],
        props_back=[('soop', 430, 1360, 1.1, dict(k=lambda tl, d: smooth(tl / d), toss=1.0))],
        actors=[aai(at=(260, 1800), scale=1.0, arms='grip', look=(0.6, 0.4), turn=0.3),
                mili(at=(720, 1800), scale=1.0, arms=pick('m2', 'down', 'point_l'), expr='joy', look=(-0.6, 0.0), turn=-0.3),
                gappu(at=(880, 1805), scale=1.0, expr='curious', look=(-0.6, 0.0), turn=-0.3)])
EP.shot('muddy', lines=['g3', 'c5', 'g4', 'd4'], pre=0.3, post=0.5, **T_, cam=fixed(*TABLE), music='calm',
        sfx=[(at('g4', -0.2), 'ding')],
        props_back=[('muddy', 540, 1200, 1.3, dict(settle=lambda tl, d: smooth((tl - T('c5', 1.0, end=True)) / 2.0),
                                                   pour=lambda tl, d: smooth((tl - T('d4', 3.4)) / 2.0)))],
        actors=[chipku_t(smile=pick('c5', 0.4, 0.8)), gappu_t(expr=pick('g4', 'curious', 'shock'), arms=pick('g4', 'chin', 'up'))])
EP.shot('chai', lines=['c6', 'm3', 'd5'], pre=0.3, post=0.5, **T_, cam=fixed(*TABLE), sfx=[(at('m3'), 'drips')],
        props_back=[('strainer', 520, 1200, 1.3, dict(k=lambda tl, d: smooth((tl - T('c6', end=True)) / 3.2)))],
        actors=[chipku_t(smile=0.6), mili_t(expr='joy', arms=pick('m3', 'down', 'point_r'))])

# ================================================================ 4. the twist: salt from salty water
EP.shot('salty', lines=['g5', 'c7'], pre=0.3, post=0.4, **T_, cam=fixed(*TABLE), music='playful',
        props_back=[('glass', 540, 1190, 1.3, dict(fill='#eef6fb', level=0.8))],
        actors=[chipku_t(smile=pick('c7', 0.3, 0.7), brows=-0.3), gappu_t(expr='smug', arms='hips')])
EP.shot('sunny', dur=4.6, **TR, card='Two sunny days later...', fade=True, music='reveal',
        cam=move((540, 1500, 1.3), (540, 1560, 1.6)), sfx=[(0.2, 'whoosh'), (3.8, 'birds')],
        props_back=[('sun', 860, 420, 1.2), ('salt_plate', 540, 1640, 1.3, dict(dry=lambda tl, d: smooth((tl - 1.0) / 3.0))),
                    ('vapour', 540, 1620, 1.2, dict(k=lambda tl, d: 1 - smooth((tl - 3.0) / 1.2)))])
EP.shot('came_back', lines=['g6', 'm4', 'd6'], pre=0.3, post=0.5, **TR, cam=move((540, 1400, 1.1), (560, 1440, 1.2)),
        sfx=[(at('d6'), 'ding')],
        props_back=[('sun', 860, 420, 1.2), ('salt_plate', 540, 1680, 1.1, dict(dry=1.0))],
        actors=[gappu(at=(230, 1805), scale=1.0, arms='up', expr='shock', look=(0.5, 0.6), jump=bounce(0.2, 6, 0, 1.2)),
                mili(at=(850, 1800), scale=1.0, arms='chin', expr='thinking', look=(-0.5, 0.6), turn=-0.3),
                ])
EP.shot('eating', lines=['g7', 'c8'], pre=0.3, post=0.6, **K, cam=move((480, 1200, 1.0), (560, 1040, 1.2)),
        actors=[chipku(smile=pick('c8', 0.4, 0.9), brows=pick('c8', 0.0, 0.5)), dabba(eyes='happy', look=(-0.4, -0.6)),
                gappu(at=(480, 1885), hold='laddoo', arms='give', expr='curious', look=(0.4, -0.9)),
                mili(at=(220, 1872), expr='joy', arms='cover_eyes', look=(0.6, -0.6))])

# ================================================================ 5-7
words('d7', [('MIXTURE', 'two or more things mixed together'), ('FILTRATION', 'a filter lets liquid through and stops the solids'),
             ('EVAPORATION', 'drying away the water to leave the solid behind')])
EP.shot('try', lines=['m5', 'a4'], pre=0.4, post=0.8, **T_, fade=True, cam=fixed(*TABLE),
        props_back=[('muddy', 380, 1200, 1.1, dict(settle=0.0)), ('muddy', 700, 1200, 1.1, dict(settle=1.0))],
        actors=[mili_t(expr='happy', arms=pick('a4', 'point_r', 'down')), aai_t(expr=pick('a4', 'kind', 'worried'), arms=pick('a4', 'down', 'point_up'))])
end('c9')
