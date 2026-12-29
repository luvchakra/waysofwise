"""The Ways of Science, Season 1, Episode 7: Kankar in the Dal (separating mixtures in the kitchen).
Script: production/sci/SEASON1.md (2026-12-18)."""
import math
from sci.engine import *
from sci.kit import *

EP = Episode(
    id='sci07', title="Crunch! Who Put a Stone in the Dal?", subtitle='The Ways of Science · Episode 7',
    nugget="Pick it, shake it, blow it. Got you, little stone!",
    nugget_sub='Picking, sieving, winnowing, settling, filtering and evaporating.',
    source='', tod='morning', rain=False, seed=17, title_hold=2.4)   # shorter: the series intro now comes first
bind(EP)
school(EP, ("Class 6 Science · Curiosity", "Chapter 9: Methods of Separation in Everyday Life"))
EP.poster_t = 22.0

EP.lines([
    # storybook narration (production/sci/narration/narration.py, the founder 2026-12-19: child story feel, heart to heart)
    ('n1', 'narrator', "[kind]It was lunchtime in Gulmohar Society. Hot dal, hot rice, and a very hungry Gappu took a very big bite."),
    ('n2', 'narrator', "[curious]Up on the kitchen wall, Chipku had been watching Aai cook all morning."),
    ('n3', 'narrator', "[kind]Aai poured a heap of uncooked dal onto a big steel plate. Can you spot the stones?"),
    ('n4', 'narrator', "[kind]Up on the terrace, the wind was blowing. Aai lifted the soop up high, and let the rice fall, slowly."),
    ('n5', 'narrator', "[thinking]Back in the kitchen, Gappu had a harder question."),
    ('n6', 'narrator', "[kind]Tick, tock. Tick, tock. One whole hour later..."),
    ('n7', 'narrator', "[kind]By now it was four o'clock. Chai time."),
    ('n8', 'narrator', "[kind]The plate sat in the hot sun, all day long. What do you think was left behind?"),
    ('n9', 'narrator', "[kind]Every grandmother you know is a little bit of a scientist. Next time you're in the kitchen, watch closely. And say thank you."),
    ('n10', 'narrator', "[joy]Now, little scientist, shall we make some muddy water? Just to watch, not to drink!"),
    # cold-open cliffhanger (the founder rule: setup -> GOOD cliffhanger -> intro). Chipku unseen behind the tube light.
    ('c0', 'chipku', "[curious]One tiny stone, hiding in a whole pot of dal? [small]Hmm... where there is one kankar, there are always more."),
    ('g0', 'gappu', "[shock]More stones?! [scared]Aai... how many more are hiding in my dal?"),
    # 1 cold open
    ('g1', 'gappu', "[shock]Ow! Aai! The dal bit me!"),
    ('a1', 'aai', "[worried]Oh no, a little kankar. I must have missed one when I cleaned the dal."),
    # 2 why
    ('m1', 'mili', "[curious]Question number seven. Why do we have to clean dal? And how do you get tiny stones out of a big pile?"),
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
    ('m5', 'mili', "[excited]Try it at home! Stir a spoon of soil into a glass of water. Leave it for an hour. Draw it before and after in your Why Diary!"),
    ('a4', 'aai', "[kind]But don't drink it, even when it looks clear. Settled water is not clean enough to drink."),
    # 7 end
    ('c9', 'chipku', "[sure]Mixtures can be separated. Just find what's different. [kind]Stay curious. This was The Ways of Science."),
])

T_ = dict(set='table')
TR = dict(set='terrace', tod='morning', board=0.0)


def aai_t(**kw):
    kw.setdefault('look', (-0.6, 0.2))
    return aai(at=kw.pop('at', (980, 2330)), scale=kw.pop('scale', 1.45), **kw)


# ================================================================ 1. cold open
EP.shot('bite', lines=['n1', 'g1', 'a1'], pre=0.8, post=0.4, music='playful', **K, cam=move((620, 1340, 1.15), (680, 1420, 1.3)),
        sfx=[(at('g1', -0.1), 'boing')],
        actors=[aai(at=(860, 1872), arms=pick('a1', 'down', 'cover_eyes', 2.4), expr='worried', look=(-0.8, 0.0)),
                gappu(at=(600, 1885), arms=lambda tl, d: 'up' if tl > T('g1', -0.1) else 'give', expr=lambda tl, d: 'shock' if tl > T('g1', -0.1) else 'happy',
                      look=(0.7, -0.3), jump=lambda tl, d: 0.3 if T('g1', -0.1) < tl < T('g1', 0.3) else 0, shake=lambda tl, d: 0.4 if T('g1', -0.1) < tl < T('g1', 0.9) else 0)])

# tease: the camera drifts up to the tube light, where somebody unseen has been listening...
EP.shot('tease', lines=['c0'], pre=0.4, post=0.3, **K, music='none', sfx=[(0.2, 'tiptoe')],
        cam=move((700, 700, 1.4), (780, 470, 1.9)), actors=[])
# ...cliffhanger: Gappu heard it too
EP.shot('cliffhanger', lines=['g0'], pre=0.1, post=0.9, **K, sfx=[(0.05, 'boing'), (at('g0', end=True), 'slide_down')],
        cam=move((600, 1400, 1.2), (620, 1440, 1.32)),
        actors=[aai(at=(860, 1872), expr='worried', look=(-0.8, 0.0)),
                gappu(at=(600, 1885), arms='up', expr='shock', look=(0.5, -0.8), shake=0.3)])
series_intro()

# ================================================================ 2. episode title, then why?
EP.shot('title', dur=4.3, music='intro', **K, cam=move((540, 1120, 1.0), (540, 1220, 1.08)),
        actors=[dabba(look=(-0.3, -0.4)), gappu(expr='worried', arms='chin', look=(0.2, -0.8)),
                mili(arms='book', book=True, expr='curious', look=(0.2, -0.8))])
diary('diary', 'm1', ('Q7. Why do we clean dal?', 'How do you get tiny', 'stones out?'), 'dal')

# ================================================================ 3. the kitchen lab
EP.shot('chipku_in', lines=['n2', 'c1'], pre=1.2, post=0.4, music='reveal', **K, sfx=[(0.3, 'tap'), (0.6, 'tap')],
        cam=move((860, 420, 2.0), ON_CH, 0, 1.4),
        actors=[Actor('chipku', 'wall', at=(860, 300), to=CH, move=(0.2, 1.2), scale=0.62, walk=ease(1, 0, 1.0, 1.3),
                      look=(0, 0.5), smile=0.7, brows=0.4)])
EP.shot('pick', lines=['n3', 'c2', 'd1', 'g2'], pre=0.3, post=0.4, **T_, cam=fixed(*TABLE),
        sfx=[(at('d1'), 'ding'), (at('g2', 0.4), 'pop'), (at('g2', 1.2), 'pop'), (at('g2', end=True), 'slide_up')],
        props_back=[('dal_plate', 540, 1200, 1.3, dict(stones=4, picked=lambda tl, d: min(1.0, max(0.0, (tl - T('g2', 0.3)) / 1.6))))],
        actors=[chipku_t(smile=0.6), gappu_t(expr=pick('g2', 'curious', 'proud'), arms=pick('g2', 'down', 'cheer'))])
EP.shot('sieve', lines=['c3', 'a2', 'd2'], pre=0.3, post=0.4, **T_, music='none', cam=fixed(*TABLE), sfx=[(at('a2'), 'drips')],
        props_back=[('chhalni', 540, 1180, 1.2, dict(k=lambda tl, d: smooth((tl - T('a2')) / 4.0),
                                                     shake=lambda tl, d: 1.0 if T('a2') < tl < T('a2', 4.0) else 0.0))],
        actors=[chipku_t(smile=0.6, at=(200, 900), look=(0.3, 0.6)), aai_t(expr='kind')])
EP.shot('wind', lines=['c4', 'a3'], pre=0.2, post=0.4, **K, cam=move((540, 1200, 1.0), (600, 1260, 1.1)),
        actors=[chipku(smile=0.6), aai(arms=pick('a3', 'down', 'point_up'), look=(-0.7, -0.4)),
                dabba(at=(660, 1885), look=(-0.4, -0.6)), gappu(at=(470, 1890), expr='curious', look=(0.6, -0.6)),
                mili(at=(230, 1880), expr='curious', look=(0.6, -0.6))])
EP.shot('winnow', lines=['n4', 'm2', 'd3'], pre=0.8, post=0.6, **TR, music='teamwork', cam=move((560, 1350, 1.0), (580, 1380, 1.12)), sfx=[(0.2, 'whoosh'), (2.0, 'whoosh')],
        props_front=[('soop', 430, 1360, 1.1, dict(k=lambda tl, d: smooth(tl / d), toss=1.0))],
        actors=[aai(at=(260, 1800), scale=1.0, arms='grip', look=(0.6, 0.4), turn=0.3),
                mili(at=(720, 1800), scale=1.0, arms=pick('m2', 'down', 'point_l'), expr='joy', look=(-0.6, 0.0), turn=-0.3),
                gappu(at=(880, 1805), scale=1.0, expr='curious', look=(-0.6, 0.0), turn=-0.3)])
EP.shot('muddy', lines=['n5', 'g3', 'c5', 'n6', 'g4', 'd4'], pre=0.3, post=0.5, **T_, cam=fixed(*TABLE), music='calm',
        sfx=[(at('n6', 0.2), 'tiptoe'), (at('g4', -0.2), 'sparkle')],
        props_back=[('muddy', 540, 1200, 1.3, dict(settle=lambda tl, d: smooth((tl - T('n6', 0.4)) / max(T('g4', -0.1) - T('n6', 0.4), 0.5)),
                                                   pour=lambda tl, d: smooth((tl - T('d4', 3.4)) / 2.0)))],
        actors=[chipku_t(smile=pick('c5', 0.4, 0.8)), gappu_t(expr=pick('g4', 'curious', 'shock'), arms=pick('g4', 'chin', 'up'))])
EP.shot('chai', lines=['n7', 'c6', 'm3', 'd5'], pre=0.3, post=0.5, **T_, cam=fixed(*TABLE), music='none', sfx=[(at('m3'), 'drips')],
        props_back=[('strainer', 520, 1200, 1.3, dict(k=lambda tl, d: smooth((tl - T('c6', end=True)) / 3.2)))],
        actors=[chipku_t(smile=0.6), mili_t(expr='joy', arms=pick('m3', 'down', 'point_r'))])

# ================================================================ 4. the twist: salt from salty water
EP.shot('salty', lines=['g5', 'c7'], pre=0.3, post=0.4, **T_, cam=fixed(*TABLE), music='playful',
        props_back=[('glass', 540, 1190, 1.3, dict(fill='#eef6fb', level=0.8))],
        actors=[chipku_t(smile=pick('c7', 0.3, 0.7), brows=-0.3), gappu_t(expr='smug', arms='hips')])
EP.shot('sunny', lines=['n8'], pre=0.8, post=1.0, **TR, fade=True, music='reveal',
        cam=move((540, 1500, 1.3), (540, 1560, 1.6)), sfx=[(0.2, 'whoosh'), (lambda: T('n8', end=True), 'birds')],
        props_back=[('sun', 860, 420, 1.2), ('salt_plate', 540, 1640, 1.3, dict(dry=lambda tl, d: smooth((tl - 0.8) / max(d - 1.6, 1.0)))),
                    ('vapour', 540, 1620, 1.2, dict(k=lambda tl, d: 1 - smooth((tl - (d - 1.8)) / 1.2)))])
EP.shot('came_back', lines=['g6', 'm4', 'd6'], pre=0.3, post=0.5, **TR, cam=move((540, 1400, 1.1), (560, 1440, 1.2)),
        sfx=[(at('g6', -0.1), 'tada'), (at('d6'), 'ding')],
        props_back=[('sun', 860, 420, 1.2), ('salt_plate', 540, 1680, 1.1, dict(dry=1.0))],
        actors=[gappu(at=(230, 1805), scale=1.0, arms='up', expr='shock', look=(0.5, 0.6), jump=bounce(0.2, 6, 0, 1.2)),
                mili(at=(850, 1800), scale=1.0, arms='chin', expr='thinking', look=(-0.5, 0.6), turn=-0.3),
                ])
EP.shot('eating', lines=['g7', 'c8'], pre=0.3, post=0.6, **K, sfx=[(at('c8', end=True), 'wahwah')], cam=move((480, 1200, 1.0), (560, 1040, 1.2)),
        actors=[chipku(smile=pick('c8', 0.4, 0.9), brows=pick('c8', 0.0, 0.5)), dabba(eyes='happy', look=(-0.4, -0.6)),
                gappu(at=(480, 1885), hold='laddoo', arms='give', expr='curious', look=(0.4, -0.9)),
                mili(at=(220, 1872), expr='joy', arms='cover_eyes', look=(0.6, -0.6))])

# ================================================================ 5-7
words('d7', [('MIXTURE', 'two or more things mixed together'), ('FILTRATION', 'a filter lets liquid through and stops the solids'),
             ('EVAPORATION', 'drying away the water to leave the solid behind')])
EP.shot('try', lines=['n10', 'm5', 'a4'], pre=0.4, post=0.8, **T_, fade=True, cam=fixed(*TABLE),
        props_back=[('muddy', 380, 1200, 1.1, dict(settle=0.0)), ('muddy', 700, 1200, 1.1, dict(settle=1.0))],
        actors=[mili_t(expr='happy', arms=pick('a4', 'point_r', 'down')), aai_t(expr=pick('a4', 'kind', 'worried'), arms='down', at=(970, 2330))])
EP.shot('end', lines=['n9', 'c9'], pre=0.8, post=3.0, set='terrace', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[chipku(at=(250, 1480), scale=0.75, ang=0.0, smile=0.6, look=(0.4, 0.2))])

# ================================================================ big on-screen lists (rows appear as they are said)
EP.board(['pick', 'sieve'], 'Ways to separate', [
    ('d1', 'Handpicking', 'Handpicking: by hand'),
    ('d2', 'Sieving', 'Sieving: by size'),
])
EP.board(['winnow', 'muddy', 'chai'], 'Ways to separate', [   # Chipku sits under the list's spot in 'wind', so it steps out there
    ('d1', 'Handpicking', 'Handpicking: by hand'),
    ('d2', 'Sieving', 'Sieving: by size'),
    ('d3', 'Winnowing', 'Winnowing: by wind'),
    ('d4', 'Sedimentation', 'Settling: heavy sinks'),
    ('d4', 'Decantation', 'Decanting: pour off'),
    ('d5', 'Filtration', 'Filtering: catch solids'),
])
EP.board(['came_back'], 'Salt from salty water', [
    ('m4', 'evaporated', 'Water goes into the air'),
    ('m4', "salt couldn't", 'Salt stays behind'),
    ('d6', 'sea water', 'Sea salt is made this way'),
])
EP.board(['try'], 'Try it at home!', [
    ('m5', 'Stir', 'Stir soil into water'),
    ('m5', 'Leave it', 'Wait one hour'),
    ('m5', 'Draw', 'Draw before and after'),
    ('a4', "don't drink", "Don't drink it!"),
])
