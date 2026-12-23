"""Intermediate 3 "The Shop With the Sneaky L": web addresses, the lock and DNS. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, ending

ID = 'cmp13'
TITLE = 'The Shop With the Sneaky L'
SEASON_LINE = 'Intermediate \u00b7 Episode 3'
SOURCE = ['From the textbook', 'Class 6 to 8 Computer books, Websites and Safe Browsing', 'Web addresses, the lock sign and DNS']
WORDS = [('URL', 'the address of a page on the web'), ('Domain', "the name before the dot in: whose house it is"),
         ('DNS', "the internet's phone book")]
NUGGET = 'Read the name,\nletter by letter.'

GREEN, FAKE = (95, 185, 85), (217, 72, 59)
REAL_STALL = A('stall', 'FIX-IT POINT', 'fixitpoint.in', 1.0, GREEN)
FAKE_OPEN, FAKE_HALF, FAKE_SHUT = [A('stall', 'FIX-IT POINT', 'fixitpolnt.in', q, FAKE) for q in (1.0, 0.45, 0.0)]
GANG = {'kabir': (0.6, 5.0), 'chutki': (4.2, 4.4), 'mausa': (7.6, 5.4), 'pixel': (12.4, 4.4)}
SHOTS = [
    shot('sandy', 'n1 k1 c1 cz wait:0.9', {'kabir': (8.6, 5.0), 'chutki': (2.6, 4.4)}, 'mystery', props=[
        P(REAL_STALL, (300, 930), 'start', anim='none', sfx=''), P(FAKE_OPEN, (700, 930), 'start', anim='none', sfx='', then=[('cz@door', FAKE_HALF), ('cz@close', FAKE_SHUT)]),
        P(A('tag', 'gift', 'FREE!', 110, bg=(210, 60, 60, 245)), (700, 610), 'k1@free', bob=8)],
        acts={'kabir': [('to', 'c1+0.3', 40, -90, 0.9), ('hide', 'cz@already')], 'chutki': [('hop', 'c1')]}, sfx=[('cz@close', 'thunk')]),
    *opening(),
    shot('sandy', 'p1 k2 n2 c2', {'kabir': (1.0, 5.0), 'chutki': (5.0, 4.4), 'pixel': (10.4, 4.4)}, 'tour', poster='n2.end-0.2', props=[
        P(A('browser', 'fixitpolnt.in', None, 640, 100, False), (500, 640), 'p1@address', then=[('n2@one name', A('browser', 'fixitpoint.in', None, 640, 100, False, 'i', False)), ]),
        P(A('row', [A('label', c, 74, (40, 40, 66), (255, 255, 255, 245), 'fred', (6, 14), 10) for c in 'fixitpoint'], 5), (500, 800), 'n2@one name',
          then=[('n2@real i', A('row', [A('label', c, 74, (40, 40, 66), (150, 230, 150, 250) if k == 7 else (255, 255, 255, 245), 'fred', (6, 14), 10) for k, c in enumerate('fixitpoint')], 5))]),
        P(A('row', [A('label', c, 74, (40, 40, 66), (255, 255, 255, 245), 'fred', (6, 14), 10) for c in 'fixitpolnt'], 5), (500, 960), 'n2@the other',
          then=[('n2@sneaky', A('row', [A('label', c, 74, (40, 40, 66), (255, 140, 130, 250) if k == 7 else (255, 255, 255, 245), 'fred', (6, 14), 10) for k, c in enumerate('fixitpolnt')], 5))]),
        P('tick', (825, 720), 'n2@real i', scale=0.5, sfx='ding'), P('cross', (825, 1050), 'n2@sneaky', scale=0.5, sfx='glitch')]),
    shot('street', 'm1 k3 p2', GANG, 'home', props=[
        P(A('browser', 'fixitpoint.in', None, 640, 100, True), (500, 640), 'm1+0.2', then=[('m1@the name', A('browser', 'fixitpoint.in', None, 640, 100, True, 'fixitpoint'))]),
        P(A('card', 'POSTCARD', ['To: the house', 'called fixitpoint'], 'paper', 1, 46), (500, 860), 'm1@postcard', 'k3'),
        P(A('icon', 'lock', 200), (300, 860), 'k3@lock', bob=8),
        P(A('label', 'nobody can peep', 42, (255, 255, 255), (60, 160, 90, 245)), (610, 810), 'p2@nobody'),
        P(A('label', 'but is it honest?', 42, (60, 40, 20), (255, 214, 80, 250)), (610, 910), "p2@doesn't")]),
    shot('street', 'x1 x2 x3 x4 wait:0.5', GANG, None, props=[
        P(A('browser', 'fixitpoint.freegifts.in', None, 720, 100, True), (500, 620), 'x1+0.4', 'x4', then=[('x2+0.3', A('browser', 'fixitpoint.freegifts.in', None, 720, 100, True, 'freegifts', True))]),
        P(A('tag', 'gift', "Free Gifts' house", 170, bg=(210, 60, 60, 245)), (500, 850), 'x2@belongs', 'x4'),
        P(A('label', 'start here, read backwards', 40, (60, 40, 20), (255, 214, 80, 250)), (560, 740), 'x3@start', 'x4', anim='right'),
        P(A('card', 'DNS PHONE BOOK', ['fixitpoint.in', '203.0.113.7'], 'blue', 1, 50), (500, 760), 'x4@secret')],
        acts={'chutki': [('hop', 'x3')]}),
    shot('sandy', 'n3 j1 wait:0.6', {'kabir': (8.6, 3.6), 'jeebo': (1.0, 5.0), 'chutki': (4.6, 4.4)}, 'game', props=[
        P(REAL_STALL, (300, 930), 'start', anim='none', sfx='', guard=False), P(FAKE_OPEN, (700, 930), 'start', anim='none', sfx=''),
        P(A('icon', 'tick', 130), (300, 650), 'j1@real', sfx='ding')],
        acts={'kabir': [('to', 'start', 0, -150, 0.01), ('to', 'n3+0.4', 0, 150, 3.0)], 'jeebo': [('hop', 'j1')]}),
    words(),
    ending({'chutki': (1.6, 5.4), 'mausa': (5.6, 6.4), 'pixel': (10.6, 5.0)}, [
        P(A('tag', 'gift', 'FREE! HURRY!', 170, bg=(210, 60, 60, 245)), (320, 760), 'nh@something free', 'end', bob=6),
        P(A('tag', 'eye', 'slow down', 170), (660, 760), 'nh@read the name', 'end', bob=6)]),
]
