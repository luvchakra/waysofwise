"""Intermediate 6 "The Photo That Wouldn't Go Away": digital footprints, asking first, saying sorry. Data for stage.py."""
from stage import A, P, shot, opening, words, ending, put, draw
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
    shot('bshop', 'n1 k1', {'chutki': (3.0, 4.0), 'kabir': (9.4, 4.4)}, 'shop', props=[
        P(A('label', 'z Z z', 60, (60, 60, 110), (255, 255, 255, 230)), (330, 1010), 'n1+0.4', 'k1', bob=10, guard=False), P(A('icon', 'camera', 130), (700, 960), 'n1@took', 'k1', guard=False),
        P(A('photo', 'chutki', 'hee hee!', 330), (500, 720), 'n1.end-0.3', then=[('k1@post', A('phone', [], 'Everyone', 'POSTED', body=A('photo', 'chutki', '', 230)))])],
        acts={'chutki': [('sleep', 'start')]}, sfx=[('n1@took', 'ding'), ('k1@post', 'whoosh')]),
    shot('street', 'n2 c1 cz wait:1.0', {'lady': (0.4, 5.6), 'man': (3.6, 5.6), 'chutki': (7.4, 4.0), 'kabir': (11.6, 4.8)}, 'mystery', props=[
        P(A('photo', 'chutki', '', 330), (500, 720), 'start', 'cz@why', anim='none', sfx='', then=[('cz', A('over', A('photo', 'chutki', '', 330), A('icon', 'cross', 230)))]),
        P(A('row', [A('icon', 'laugh', 110)] * 3), (500, 970), 'n2@laughed', 'n2@except', guard=False), P(everywhere, (0, 0), 'cz@why')], sfx=[(f'cz@why+{i * 0.32:.2f}', 'pop') for i in range(8)],
        acts={'lady': [('hop', 'n2@laughed')], 'man': [('hop', 'n2@laughed+0.2')], 'kabir': [('shake', 'cz@why', 1.0)]}),
    *opening(),
    shot('walk', 'n3 p1 k2 p2 wait:0.6', GANG, 'tour', cam=(1.0, 1.0, 540, 960), props=[
        P(everywhere, (0, 0), 'n3@photo', 'p2'), P(trail, (0, 0), 'p2@footprint'), P(A('label', "won't wash away", 46), (500, 700), "p2@don't")],
        sfx=[(f'n3@photo+{i * 0.32:.2f}', 'pop') for i in range(8)]),
    shot('meadow', 'x1 x2 x3 wait:1.0', GANG, None, poster='x1.end-0.2', props=[
        P(A('tag', 'foot', 'searched', 150), (240, 760), 'x1@searched', 'x3@choose'), P(A('tag', 'foot', 'liked', 150), (500, 760), 'x1@liked', 'x3@choose'), P(A('tag', 'foot', 'tapped', 150), (760, 760), 'x1@tapped', 'x3@choose'),
        P(A('card', 'SETTINGS', ['Everyone', 'Friends I know', 'My location'], 'blue', size=46, marks=['tick', 'tick', 'tick']), (500, 780), 'x3@choose',
          then=[('x3@who can', A('card', 'SETTINGS', ['Everyone', 'Friends I know', 'My location'], 'blue', size=46, marks=['cross', 'tick', 'tick'])), ('x3@switch', A('card', 'SETTINGS', ['Everyone', 'Friends I know', 'My location'], 'blue', size=46, marks=['cross', 'tick', 'cross']))])],
        sfx=[('x3@who can', 'blip'), ('x3@switch', 'blip')]),
    shot('meadow', 'n4 k3 c2 n5 wait:0.6', {'kabir': (2.4, 5.0), 'chutki': (8.0, 4.4)}, 'home', props=[
        P(A('photo', 'chutki', '', 330), (500, 740), 'n4+0.2', 'k3@asked', then=[('n4@his friend', A('photo', 'chutki', 'my friend', 330, 'smile'))]),
        P(A('card', '', ['Please delete it.', 'I am sorry.'], 'phone', size=50), (500, 760), 'k3@asked', 'n5'), P('heart', (500, 760), 'n5@laughed', bob=12, sfx='sparkle')],
        acts={'kabir': [('to', 'k3', 60, 0, 0.8)], 'chutki': [('hop', 'n5@laughed')]}),
    words(),
    ending({'chutki': (1.6, 5.4), 'kabir': (5.6, 5.8), 'pixel': (10.6, 5.0)}, [
        P(A('card', 'BEFORE YOU POST', ['Happy if everyone sees it?', 'Is the other person happy?'], 'paper', size=42, marks=['tick', 'tick']), (500, 780), 'nh@would i', 'end')]),
]
