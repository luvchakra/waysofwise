"""Episode 2: The Emptiness of the Bowl (friendship). Megh is called Raakh until she says her name."""
from whisker.engine import *

S = SPOTS
EP = Episode(
    id='ep02', title='The Emptiness of the Bowl',
    nugget='Make room, and a friend will fill it.',
    nugget_sub="Friendship isn't what you pour into someone. It's the space you leave for them.",
    source='Tao Te Ching, chapter 11', tod='morning', rain=False, seed=2)

EP.lines([
    ('n1', 'narrator', 'A new cat had come to the alley. Thin and grey, with a torn ear, she slept behind the broken water cooler.'),
    ('n2', 'narrator', 'The others called her Raakh. Ash. Because nobody bothered to ask her real name.'),
    ('n3', 'narrator', 'Tiger decided to be her friend.'),
    ('t1', 'tiger', 'Hi! I brought you half a biscuit! And I know all the best rooftops!'),
    ('t2', 'tiger', "That's where the milkman spills. Stay away from the black dog. And you're sitting wrong! Sit in the sun!"),
    ('t2b', 'tiger', 'Look, a feather! Come and play!'),
    ('n4', 'narrator', 'On the third day, Raakh slipped deeper behind the cooler, and would not come out.'),
    ('t3', 'tiger', "I've given her everything! Food, tips, toys, my best stories. And she hides from me. Some cats don't want friends."),
    ('w1', 'whisker', 'What makes this bowl useful?'),
    ('t4', 'tiger', 'The steel?'),
    ('w2', 'whisker', 'Pour water into a block of steel.'),
    ('t5', 'tiger', 'The hollow, then. The empty part.'),
    ('w3', 'whisker', 'Yes. A bowl is useful because of the space it leaves. A friend is the same. You came to her so full of things to give, there was no room left for her.'),
    ('t6', 'tiger', 'So what do I do? Give nothing?'),
    ('w4', 'whisker', 'Bring less. Say less. Leave a space, and see what she puts in it.'),
    ('n5', 'narrator', 'The next morning, Tiger came with nothing at all. Lay down a few tails away, and said only...'),
    ('t7', 'tiger', 'Good morning.'),
    ('n6', 'narrator', "Nothing happened. The sun crawled across the bricks. Tiger's paws itched, but Tiger stayed. Near noon, a soft grey shape came out, and lay down. Not close. But not far."),
    ('n7', 'narrator', 'Later, without a word, Raakh nudged a scrap of fried dough toward Tiger. The only thing she had.'),
    ('b1', 'bruno', 'Playing with the ash cat now?'),
    ('m1', 'megh', 'My name is Megh.'),
    ('n8', 'narrator', 'Megh. Cloud.'),
    ('t8', 'tiger', "Whisker! She told me her name! I didn't even ask!"),
    ('w5', 'whisker', 'That is why she told you.'),
    ('w6', 'whisker', 'Make room, and a friend will fill it.'),
])

C = S['COOLER']
COOLER = ('cooler', C[0], C[1], 1.0)
PEEK, HIDDEN = (760, 1600), (850, 1590)
TALK = (560, 1730)
W_CARD = lambda **k: Actor('whisker', 'sit', at=(330, 1790), **k)
T_BY_W = (640, 1780)
BOWL = ('bowl', 490, 1810, 0.85)
PIGEON = ('pigeon', 130, 1505, 0.8)
NOPUD = dict(puddle_on=False)

EP.shot('title', dur=4.2, cam=move((540, 760, 1.02), (540, 940, 1.02)), music='intro', **NOPUD, rays=0.3,
        props_back=[PIGEON], props_front=[COOLER],
        actors=[Actor('whisker', 'curl', at=S['CARD'])])
EP.shot('raakh', lines=['n1', 'n2'], pre=0.5, gap=0.6, cam=move((700, 1450, 1.2), (790, 1480, 2.2)), **NOPUD,
        props_front=[COOLER], actors=[Actor('megh', 'sit', at=PEEK, look=(-0.6, 0.2), eye=0.7, tilt=0.15)])
EP.shot('decides', lines=['n3'], pre=0.3, post=0.6, music='playful', **NOPUD,
        cam=move(frame_on(TALK, 'tiger', zoom=2.4), frame_on(TALK, 'tiger', zoom=2.7)),
        props_front=[COOLER], actors=[Actor('tiger', 'sit', at=TALK, look=(0.8, 0), smile=1, brows=0.3)])
EP.shot('day1', lines=['t1'], pre=0.3, post=0.4, card='Day one', **NOPUD, cam=move((680, 1540, 1.7), (690, 1540, 1.85)),
        props_back=[('biscuit', 690, 1660, 1.2)], props_front=[COOLER], sfx=[(0.1, 'footsteps')],
        actors=[Actor('megh', 'sit', at=PEEK, look=(-0.5, 0.3), eye=0.7, tilt=0.2),
                Actor('tiger', 'run', at=(240, 1700), to=TALK, move=(0, 1.0), look=(0.8, 0), smile=1)])
EP.shot('day2', lines=['t2'], pre=0.3, post=0.4, card='Day two', **NOPUD, cam=move((690, 1540, 1.7), (700, 1520, 1.9)),
        props_front=[COOLER],
        actors=[Actor('megh', 'sit', at=PEEK, look=(-0.3, 0.6), eye=0.55, tilt=0.3),
                Actor('tiger', 'sit', at=TALK, look=(0.8, -0.2), smile=0.8, tilt=lambda tl, d: 0.12 * math.sin(tl * 3))])
EP.shot('day3', lines=['t2b', 'n4'], pre=0.3, gap=0.7, post=0.8, card='Day three', music='sad', **NOPUD,
        cam=move((690, 1540, 1.8), (720, 1520, 2.1)), props_back=[('feather', 640, 1700, 1.2)], props_front=[COOLER],
        actors=[Actor('megh', 'sit', at=PEEK, to=HIDDEN, move=(2.0, 3.5), look=(0.2, 0.6), eye=0.5),
                Actor('tiger', 'sit', at=TALK, look=(0.8, 0), smile=ease(1, 0, 2.5, 4))])
EP.shot('stomps', lines=['t3'], pre=0.3, post=0.5, **NOPUD, cam=move((430, 1610, 1.6), (480, 1640, 1.75)),
        props_back=[PIGEON],
        actors=[W_CARD(look=(-0.6, -0.8), eye=0.6, smile=0.3),
                Actor('tiger', 'walk', at=(820, 1700), to=T_BY_W, move=(0, 1.6), brows=1.2, mood='alert', fur_spiky=1)])
EP.shot('bowl', lines=['w1', 't4', 'w2', 't5'], pre=0.4, gap=0.5, post=0.4, music='wise', **NOPUD,
        cam=move((490, 1640, 1.9), (490, 1660, 2.1)), props_back=[BOWL],
        actors=[W_CARD(look=(0.5, 0.6), eye=0.55, smile=0.3), Actor('tiger', 'sit', at=T_BY_W, look=(-0.6, 0.7), brows=0.3)])
EP.shot('space', lines=['w3'], pre=0.3, post=0.6, **NOPUD,
        cam=move(frame_on((330, 1790), 'whisker', zoom=2.3), frame_on((330, 1790), 'whisker', zoom=2.6)), props_back=[BOWL],
        actors=[W_CARD(look=(0.6, 0.1), eye=0.5, smile=0.4), Actor('tiger', 'sit', at=T_BY_W, look=(-0.8, 0))])
EP.shot('give_nothing', lines=['t6', 'w4'], pre=0.3, gap=0.5, post=0.7, **NOPUD,
        cam=move((490, 1640, 1.9), (500, 1640, 1.75)), props_back=[BOWL],
        actors=[W_CARD(look=(0.7, 0), eye=0.5, smile=0.5),
                Actor('tiger', 'sit', at=T_BY_W, look=(-0.8, 0.3), tilt=0.2, head_dy=8)])
EP.shot('next_morning', lines=['n5', 't7'], pre=0.6, gap=0.4, post=0.8, card='The next morning', fade=True, music='calm',
        **NOPUD, cam=move((640, 1500, 1.4), (680, 1560, 1.7)), props_front=[COOLER], rays=0.35,
        actors=[Actor('megh', 'sit', at=HIDDEN, eye=0.6), Actor('tiger', 'curl', at=(520, 1700), eye=0.8, head_lift=0.3)])
EP.shot('waiting', lines=['n6'], pre=0.6, post=1.0, **NOPUD, cam=move((660, 1560, 1.7), (650, 1560, 1.45)),
        props_front=[COOLER], rays=lambda tl, d: 0.2 + 0.25 * tl / d, sfx=[(1.0, 'bell'), (4.0, 'tap')],
        actors=[Actor('tiger', 'curl', at=(520, 1700), eye=0.8, head_lift=0.3),
                Actor('megh', 'walk', at=HIDDEN, to=(800, 1640), move=(8.0, 10.5), then='curl', eye=0.8, face=-1)])
EP.shot('dough', lines=['n7'], pre=0.4, post=1.0, **NOPUD, music='reveal',
        cam=move((660, 1600, 1.9), (650, 1620, 2.2)),
        props_back=[COOLER, ('dough', ease(700, 610, 1.0, 3.5), 1712, 1.3)],
        actors=[Actor('tiger', 'curl', at=(520, 1700), eye=0.9, head_lift=0.4, smile=ease(0, 1, 4, 5)),
                Actor('megh', 'curl', at=(800, 1640), eye=0.7, head_lift=0.3)])
EP.shot('bruno', lines=['b1'], pre=0.3, post=0.3, music='tension', **NOPUD, cam=move((700, 1600, 1.5), (720, 1620, 1.55)),
        props_back=[COOLER],
        actors=[Actor('tiger', 'curl', at=(520, 1700), eye=1, head_lift=0.5),
                Actor('megh', 'curl', at=(800, 1640), eye=1, head_lift=0.5),
                Actor('bruno', 'walk', at=(1200, 1860), to=(930, 1820), move=(0, 1.8), then=None, swagger=1, tail_up=0.9)])
EP.shot('name', lines=['m1', 'n8'], pre=0.5, gap=0.8, post=0.8, music='reveal', **NOPUD,
        cam=move(frame_on((720, 1660), 'megh', zoom=2.4), frame_on((720, 1660), 'megh', zoom=2.9)),
        props_back=[COOLER],
        actors=[Actor('megh', 'sit', at=(720, 1660), look=(0.8, 0), eye=0.85, smile=0.3)])
EP.shot('runs_back', lines=['t8'], pre=0.2, post=0.3, music='playful', **NOPUD, sfx=[(0.1, 'footsteps')],
        cam=move((520, 1620, 1.4), (430, 1640, 1.7)), props_back=[PIGEON],
        actors=[Actor('whisker', 'curl', at=S['CARD'], eye=0.3, eye_open_r=0.6),
                Actor('tiger', 'run', at=(900, 1700), to=(620, 1770), move=(0, 1.5), smile=1, look=(-0.8, 0))])
EP.shot('why', lines=['w5'], pre=0.4, post=1.0, music='finale', **NOPUD,
        cam=move(frame_on(S['CARD'], 'whisker', 'curl', 2.8), frame_on(S['CARD'], 'whisker', 'curl', 3.2)),
        actors=[Actor('whisker', 'curl', at=S['CARD'], eye=0.0, eye_open_r=0.0, smile=1, head_lift=0.1)])
EP.shot('end', lines=['w6'], pre=0.6, post=3.5, **NOPUD, tod='sunset', cam=move((640, 1460, 1.3), (640, 1470, 1.4)),
        props_back=[COOLER],
        actors=[Actor('tiger', 'sit', at=(600, 1700), look=(0.6, 0), eye=0.8, smile=0.6),
                Actor('megh', 'sit', at=(730, 1690), look=(-0.6, 0), eye=0.8, smile=0.6)])
