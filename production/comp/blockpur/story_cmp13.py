"""Intermediate 3 "The Shop With the Sneaky L": web addresses, the lock and DNS. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending

ID = 'cmp13'
TITLE = 'The Shop With the Sneaky L'
SEASON_LINE = 'Intermediate \u00b7 Episode 3'
SOURCE = ['From the textbook', 'Class 6 to 8 Computer books, Websites and Safe Browsing', 'Web addresses, the lock sign and DNS']
WORDS = [('Web address', 'takes you to one website; also called a URL'), ('IP address', 'the secret number behind the name'),
         ('DNS', "the internet's phone book")]
NUGGET = 'Read the name,\nletter by letter.'

GREEN, FAKE = (95, 185, 85), (217, 72, 59)
REAL_STALL = A('stall', 'FIX-IT POINT', 'fixitpoint.in', 1.0, GREEN)
FAKE_OPEN, FAKE_HALF, FAKE_THIN, FAKE_SHUT = [A('stall', 'FIX-IT POINT', 'fixitpolnt.in', q, FAKE) for q in (1.0, 0.45, 0.16, 0.0)]
GANG = {'kabir': (0.6, 5.0), 'chutki': (4.2, 4.4), 'mausa': (7.6, 5.4), 'pixel': (12.4, 4.4)}
SHOTS = [
    shot('sandy', 'n1 e01 e02', {'chutki': (2.6, 4.4), 'mausa': (6.4, 5.6)}, 'mystery', props=[
        P(REAL_STALL, (300, 930), 'start', anim='none', sfx='', guard=False), P(FAKE_OPEN, (700, 930), 'start', anim='none', sfx='', guard=False)], acts={'mausa': [('shake', 'e02', 0.8)]}),
    shot('sandy', 'k1 e03 c1 e04 cz e05 e06 wait:0.6', {'kabir': (8.6, 5.0), 'chutki': (2.6, 4.4), 'mausa': (-0.2, 5.6)}, None, props=[
        P(REAL_STALL, (300, 930), 'start', anim='none', sfx='', guard=False), P(FAKE_OPEN, (700, 930), 'start', anim='none', sfx='', then=[('cz@door', FAKE_HALF), ('e06', FAKE_THIN)]),
        P(A('tag', 'gift', 'FREE!', 110, bg=(210, 60, 60, 245)), (700, 610), 'k1@free', 'e03', bob=8),
        P(A('row', [A('icon', q, 92) for q in ('candle', 'phone', 'fan')], 22), (700, 625), 'e03@golden', 'cz', bob=8), P(A('label', 'HURRY!', 54, (255, 255, 255), (210, 60, 60, 250), 'pix'), (300, 640), 'e03@hurry', 'c1', sfx='ding')],
        acts={'kabir': [('to', 'c1+0.3', 40, -90, 0.9), ('hide', 'cz@already')], 'chutki': [('hop', 'c1')]}, sfx=[('cz@close', 'thunk'), ('e06', 'thunk')]),
    *opening(),
    shot('sandy', 'p1 e07 k2 n2 c2', cast('kabir chutki jeebo pixel'), 'tour', poster='n2.end-0.2', props=[
        P(A('browser', 'fixitpolnt.in', None, 640, 100, False), (500, 640), 'p1@address', then=[('n2@one name', A('browser', 'fixitpoint.in', None, 640, 100, False, 'i', False)), ]),
        P(A('row', [A('label', c, 74, (40, 40, 66), (255, 255, 255, 245), 'fred', (6, 14), 10) for c in 'fixitpoint'], 5), (500, 800), 'n2@one name',
          then=[('n2@real i', A('row', [A('label', c, 74, (40, 40, 66), (150, 230, 150, 250) if k == 7 else (255, 255, 255, 245), 'fred', (6, 14), 10) for k, c in enumerate('fixitpoint')], 5))]),
        P(A('row', [A('label', c, 74, (40, 40, 66), (255, 255, 255, 245), 'fred', (6, 14), 10) for c in 'fixitpolnt'], 5), (500, 960), 'n2@the other',
          then=[('n2@sneaky', A('row', [A('label', c, 74, (40, 40, 66), (255, 140, 130, 250) if k == 7 else (255, 255, 255, 245), 'fred', (6, 14), 10) for k, c in enumerate('fixitpolnt')], 5))]),
        P('tick', (825, 720), 'n2@real i', scale=0.5, sfx='ding'), P('cross', (825, 1050), 'n2@sneaky', scale=0.5, sfx='glitch')]),
    shot('sandy', 'e08 e09 e10 e11 e12', cast('kabir chutki mausa pixel'), None, props=[
        P(A('icon', 'eye', 230), (500, 700), 'e08@read', 'e10', bob=8), P(A('label', 'in a hurry!', 52, (60, 40, 20), (255, 214, 80, 250)), (500, 890), 'e09@hurry', 'e10'),
        P(A('tag', 'gift', 'FREE ?', 190, bg=(210, 60, 60, 245)), (500, 740), 'e10', 'e11@form', bob=8),
        P(A('card', 'YOUR FREE FAN', ['Name:', 'Phone number:', 'Password:'], 'phone', size=46), (500, 800), 'e11@form', None, then=[('e11@name', A('card', 'YOUR FREE FAN', ['Name:', 'Phone number:', 'Password:'], 'phone', 0, 46)),
          ('e11@phone', A('card', 'YOUR FREE FAN', ['Name:', 'Phone number:', 'Password:'], 'phone', 1, 46)), ('e11@password', A('card', 'YOUR FREE FAN', ['Name:', 'Phone number:', 'Password:'], 'phone', 2, 46))]),
        P('cross', (760, 1040), 'e12@put it back', scale=0.7, sfx='thunk')], acts={'kabir': [('shake', 'e12', 0.8)]}),
    shot('street', 'm1 e13 e14 k3 e15 p2 e16 e17', GANG, 'home', props=[
        P(A('browser', 'fixitpoint.in', None, 640, 100, True), (500, 640), 'm1+0.2', then=[('m1@the name', A('browser', 'fixitpoint.in', None, 640, 100, True, 'fixitpoint'))]),
        P(A('card', 'POSTCARD', ['To: the house', 'called fixitpoint'], 'paper', 1, 46), (500, 860), 'm1@postcard', 'e14'),
        *[P(A('label', q, 46, (60, 40, 20), (255, 214, 80, 250), 'pix'), (240 + i * 260, 860), f'e14@{w}', 'k3') for i, (q, w) in enumerate((('.in', 'dot in'), ('.com', 'dot com'), ('.org', 'dot org')))],
        P(A('icon', 'lock', 200), (300, 860), 'k3@lock', bob=8), P(A('icon', 'moustache', 130), (300, 1010), 'e16@cheat', bob=8),
        P(A('label', 'nobody can peep', 42, (255, 255, 255), (60, 160, 90, 245)), (610, 810), 'p2@nobody'),
        P(A('label', 'but is it honest?', 42, (60, 40, 20), (255, 214, 80, 250)), (610, 910), "p2@doesn't")]),
    shot('street', 'x1 x2 x3 x4 e18 e19 wait:0.5', GANG, None, props=[
        P(A('browser', 'fixitpoint.freegifts.in', None, 720, 100, True), (500, 620), 'x1+0.4', 'x4', then=[('x2+0.3', A('browser', 'fixitpoint.freegifts.in', None, 720, 100, True, 'freegifts', True))]),
        P(A('tag', 'gift', "Free Gifts' house", 170, bg=(210, 60, 60, 245)), (500, 850), 'x2@belongs', 'x4'),
        P(A('label', 'start here, read backwards', 40, (60, 40, 20), (255, 214, 80, 250)), (560, 740), 'x3@start', 'x4', anim='right'),
        P(A('card', 'DNS PHONE BOOK', ['fixitpoint.in', '203.0.113.7'], 'blue', 1, 50), (500, 760), 'x4@secret', then=[('e19@the name', A('card', 'DNS PHONE BOOK', ['fixitpoint.in', '203.0.113.7'], 'blue', 0, 50)), ('e19@the number', A('card', 'DNS PHONE BOOK', ['fixitpoint.in', '203.0.113.7'], 'blue', 1, 50))])],
        acts={'chutki': [('hop', 'x3')]}),
    shot('sandy', 'n3 e20 e21 j1 wait:0.4', {'kabir': (8.6, 3.6), 'jeebo': (1.0, 5.0), 'chutki': (4.6, 4.4)}, 'game', props=[
        P(REAL_STALL, (300, 930), 'start', anim='none', sfx='', guard=False), P(FAKE_HALF, (700, 930), 'start', anim='none', sfx='', guard=False, then=[('e21@pop', FAKE_OPEN), ('e21@shut', FAKE_SHUT)]),
        P(A('icon', 'tick', 130), (300, 650), 'j1@real', sfx='ding')],
        acts={'kabir': [('to', 'start', 0, -150, 0.01), ('to', 'n3+0.4', 0, 80, 3.0), ('to', 'e21@pop', 0, 70, 0.4)], 'jeebo': [('hop', 'e20@one'), ('hop', 'j1')], 'chutki': [('hop', 'e20@two')]}, sfx=[('e21@pop', 'pop'), ('e21@shut', 'thunk')]),
    shot('street', 'e22 e23 e24 e25 e26 wait:0.4', cast('kabir chutki mausa jeebo'), 'home', props=[
        P(A('icon', 'chest', 220), (500, 740), 'e22@treasure', 'e23@people', bob=8), P(A('label', 'happy + in a hurry', 58, (60, 40, 20), (255, 214, 80, 250)), (500, 740), 'e23@people who', 'e24'),
        P(A('card', '', ['LOOK TWICE', 'at the name!'], 'gold', 0, 66), (500, 720), 'e25@painted', anim='drop'), P(A('label', 'l', 120, (40, 40, 66), (255, 140, 130, 250), 'fred', (10, 40)), (500, 960), 'e25@sneaky'), P(A('icon', 'moustache', 110), (500, 985), 'e25@moustache'),
        P('tick', (760, 960), 'e26@reported', scale=0.7, sfx='ding')], acts={'chutki': [('hop', 'e24')], 'jeebo': [('hop', 'e26')]}),
    words('e27 e28 e29'),
    now_you_try('e30 e31 e32', 'kabir chutki mausa', [
        P(A('label', 'GOLU', 110, (40, 40, 66), (255, 255, 255, 250), 'pix', (24, 34)), (330, 840), 'e30@write'), P(A('label', 'G0LU', 110, (40, 40, 66), (255, 200, 190, 250), 'pix', (24, 34)), (330, 1035), 'e30@change'),
        P(A('row', [A('label', 'o', 76), A('label', '0', 76)], 18), (720, 840), 'e30@an o'), P(A('row', [A('label', 'i', 76), A('label', 'l', 76)], 18), (720, 1035), 'e30@an i')]),
    ending({'chutki': (1.6, 5.4), 'mausa': (5.6, 6.4), 'pixel': (10.6, 5.0)}, [
        P(A('tag', 'gift', 'FREE! HURRY!', 170, bg=(210, 60, 60, 245)), (320, 760), 'nh@something free', 'end', bob=6),
        P(A('tag', 'eye', 'slow down', 170), (660, 760), 'nh@read the name', 'end', bob=6)]),
]
