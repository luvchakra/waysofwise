"""Intermediate 6 "The Photo That Wouldn't Go Away": digital footprints, asking first, saying sorry. Data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending, swarm, put, draw
import math

ID = 'cmp16'
TITLE = "The Photo That Wouldn't Go Away"
SEASON_LINE = 'Intermediate \u00b7 Episode 6'
SOURCE = ['From the textbook', 'Class 6 to 8 Computer books, Digital Footprint and Netiquette', 'What we leave behind online']
WORDS = [('Digital footprint', 'everything you leave behind online'), ('Privacy settings', 'where you choose who can see'), ('Permission', 'asking first, and waiting for a yes')]
NUGGET = 'Ask first.\nPost later.'

PIC = A('photo', 'chutki', '', 250)
WALLS = [(210, 640), (500, 600), (790, 650), (330, 900), (640, 910), (180, 1010), (820, 1000), (490, 760)]


def everywhere(img, t, u, c):
    """The same photo popping up all over the town."""
    for i, (x, y) in enumerate(WALLS):
        q = u - i * 0.32
        if q > 0:
            k = min(1, q / 0.2)
            im = draw(A('photo', 'chutki', '', 190))
            put(img, im.resize((max(1, int(im.width * k)), max(1, int(im.height * k)))).rotate((i * 37 % 17) - 8, expand=True), x, y)


def trail(img, t, u, c):
    """Footprints walking across the picture; they stay."""
    for i in range(min(9, int(u / 0.35) + 1)):
        im = draw(A('icon', 'foot', 100)).rotate(-70, expand=True)
        put(img, im, 170 + i * 82, 960 + (34 if i % 2 else -34))


GANG = {'kabir': (0.6, 5.0), 'chutki': (4.6, 4.4), 'pixel': (10.4, 4.4)}
SHOTS = [
    shot('bshop', 'n1 e01 e02 k1', {'chutki': (3.0, 4.0), 'kabir': (9.4, 4.4)}, 'shop', props=[
        P(A('label', 'z Z z', 60, (60, 60, 110), (255, 255, 255, 230)), (330, 1010), 'n1+0.4', 'k1', bob=10, guard=False), P(A('icon', 'camera', 130), (700, 960), 'n1@took', 'k1', guard=False),
        P(A('photo', 'chutki', 'hee hee!', 330), (500, 720), 'k1', then=[('k1@post', A('phone', [], 'Everyone', 'POSTED', body=A('photo', 'chutki', '', 230)))])],
        acts={'chutki': [('sleep', 'start')]}, sfx=[('n1@took', 'ding'), ('k1@post', 'whoosh')]),
    shot('meadow', 'e03', {'kabir': (6.0, 5.0)}, None, props=[
        P(A('photo', 'chutki', '', 170), (500, 600), 'e03@one friend'), P(A('row', [A('photo', 'chutki', '', 140)] * 2, 60), (500, 800), 'e03@two'), P(A('row', [A('photo', 'chutki', '', 120)] * 4, 40), (500, 990), 'e03@four')]),
    shot('street', 'n2 e04 c1 e05 cz wait:1.0', {'lady': (0.4, 5.6), 'man': (3.6, 5.6), 'chutki': (7.4, 4.0), 'kabir': (11.6, 4.8)}, 'mystery', props=[
        P(A('photo', 'chutki', '', 330), (500, 720), 'start', 'cz@why', anim='none', sfx='', then=[('e05@deleted', A('over', A('photo', 'chutki', '', 330), A('icon', 'cross', 230)))]),
        P(A('row', [A('icon', 'laugh', 110)] * 3), (500, 970), 'n2@laughed', 'n2@except', guard=False), P(A('icon', 'moustache', 110), (505, 765), 'e04@moustache', 'e05'), P(everywhere, (0, 0), 'cz@why')], sfx=[(f'cz@why+{i * 0.32:.2f}', 'pop') for i in range(8)],
        acts={'lady': [('hop', 'n2@laughed')], 'man': [('hop', 'n2@laughed+0.2')], 'kabir': [('shake', 'cz@why', 1.0)]}),
    *opening(),
    shot('street', 'e06 n3 e07 e08 p1 e09', cast('kabir jeebo mausa pixel'), 'tour', props=[
        P(A('photo', 'chutki', '', 250), (500, 700), 'e06@ping', 'n3@photo', sfx='ding'), P(everywhere, (0, 0), 'n3@photo', 'p1'),
        P(A('label', '41 removed', 54, (255, 255, 255), (60, 160, 90, 250)), (500, 640), 'e07@forty', 'p1'), P(A('label', '56 left!', 70, (255, 255, 255), (210, 60, 60, 250), 'pix'), (500, 780), 'e07@fifty', 'p1', sfx='glitch'),
        P(A('row', [A('over', A('photo', 'chutki', 'yours', 200), A('icon', 'cross', 150)), A('photo', 'chutki', 'theirs', 200), A('photo', 'chutki', 'theirs', 200)], 16), (500, 740), 'p1', 'e09'),
        P(swarm(['cloud'], [(500, 1050), (420, 620), (900, 560)], 26, 60, 0.18, 2.6, 60), (0, 0), 'e09@one second')], acts={'jeebo': [('hop', 'e07')]}, sfx=[(f'n3@photo+{i * 0.32:.2f}', 'pop') for i in range(8)]),
    shot('walk', 'k2 e10 e11 p2 e12 e13 wait:0.4', GANG, None, cam=(1.0, 1.0, 540, 960), props=[
        P(A('row', [A('icon', 'laugh', 130)] * 3), (500, 720), 'k2@joke', 'e11'), P(trail, (0, 0), 'p2@footprint'), P(A('label', "won't wash away", 46), (500, 700), "p2@don't", 'e12'),
        P(A('card', '', ['My cow', '(7 legs)'], 'paper', size=56), (500, 720), 'e12@cow'), P('heart', (730, 640), 'e13@smile', scale=0.7)], acts={'chutki': [('hop', 'e12')], 'pixel': [('hop', 'e13')]}),
    shot('meadow', 'x1 x2 e14 x3 e15 e16 wait:0.4', cast('kabir jeebo mausa pixel'), None, poster='x1.end-0.2', props=[
        P(A('tag', 'foot', 'searched', 150), (240, 760), 'x1@searched', 'x3@choose'), P(A('tag', 'foot', 'liked', 150), (500, 760), 'x1@liked', 'x3@choose'), P(A('tag', 'foot', 'tapped', 150), (760, 760), 'x1@tapped', 'x3@choose'), P(A('row', [A('tag', 'tv', 'trains', 100)] * 5), (500, 980), 'e14@trains.', 'x3'),
        P(A('card', 'SETTINGS', ['Everyone', 'Friends I know', 'My location'], 'blue', size=46, marks=['tick', 'tick', 'tick']), (500, 780), 'x3@choose',
          then=[('e15@only friends', A('card', 'SETTINGS', ['Everyone', 'Friends I know', 'My location'], 'blue', size=46, marks=['cross', 'tick', 'tick'])), ('e15@off', A('card', 'SETTINGS', ['Everyone', 'Friends I know', 'My location'], 'blue', size=46, marks=['cross', 'tick', 'cross'])),
            ('e16', A('card', 'NEVER SHARE', ['My school', 'My street', 'Where I am now'], 'blue', size=46, marks=['cross', 'cross', 'cross']))])],
        sfx=[('e15@only friends', 'blip'), ('e15@off', 'blip')]),
    shot('meadow', 'n4 e17 k3 e18 e19 e20 e21 c2 n5 wait:0.4', {'kabir': (0.6, 5.0), 'chutki': (5.6, 4.4), 'jeebo': (10.4, 5.0)}, 'home', props=[
        P(A('photo', 'chutki', '', 330), (500, 740), 'n4+0.2', 'k3@asked', then=[('n4@his friend', A('photo', 'chutki', 'my friend', 330, 'smile')), ('e17@jalebi', A('row', [A('icon', 'jalebi', 190), A('icon', 'heart', 110)]))]),
        P(A('card', '', ['Please delete it.', 'I am sorry.'], 'phone', size=50), (500, 760), 'k3@asked', 'c2', then=[('e18@knocked', A('row', [A('icon', 'house', 170)] * 3)), ('e21@one hundred', A('label', '112 doors', 84, (60, 40, 20), (255, 214, 80, 250), 'pix'))]), P('heart', (500, 760), 'n5@laughed', bob=12, sfx='sparkle')],
        acts={'kabir': [('to', 'k3', 50, 0, 0.8)], 'chutki': [('hop', 'n5@laughed')]}),
    shot('meadow', 'e22 e23 e24 e25 e26 wait:0.4', {'kabir': (1.6, 5.0), 'chutki': (7.4, 4.4)}, 'game', props=[
        P(A('photo', 'kabir', '?', 320), (500, 740), 'e22@photo', 'e26', then=[('e24@bucket', A('photo', 'kabir', 'the bucket!', 320))])], acts={'kabir': [('shake', 'e25', 0.9)], 'chutki': [('hop', 'e24')]}),
    words('e27 e28 e29'),
    now_you_try('e30 e31 e32', 'kabir chutki mausa', [
        P(trail, (0, 0), 'e30@walk', 'e31'), P(A('icon', 'camera', 200), (400, 860), 'e31@photo', bob=8), P(A('label', 'May I?', 70), (680, 860), 'e31@ask')]),
    ending({'chutki': (1.6, 5.4), 'kabir': (5.6, 5.8), 'pixel': (10.6, 5.0)}, [
        P(A('card', 'BEFORE YOU POST', ['Happy if everyone sees it?', 'Is the other person happy?'], 'paper', size=42, marks=['tick', 'tick']), (500, 780), 'nh@would i', 'end')]),
]
