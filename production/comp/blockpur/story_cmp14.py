"""Intermediate 4 "Who Turned Mausa-ji Upside Down?": HTML tags, pairs, CSS, links. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending, burst

ID = 'cmp14'
TITLE = 'Who Turned Mausa-ji Upside Down?'
SEASON_LINE = 'Intermediate \u00b7 Episode 4'
SOURCE = ['From the textbook', 'Class 6 to 8 Computer books, Making a Web Page with HTML', 'Tags, headings, pictures and links']
WORDS = [('Tag', 'a label in < > marks, like <h1>'), ('HTML', 'the language of tags every page is built with'),
         ('CSS', 'says how the page should look')]
NUGGET = 'Try it, laugh,\nfix one thing.'

SHOP = {'kabir': (722, 1530, 1.0), 'chutki': (450, 1550, 1.0), 'mausa': (212, 1162, 0.78)}
SIGN = lambda txt: A('label', txt, 48, (255, 244, 210), (120, 72, 36, 255), 'pix', (26, 30), 12)
L1, L2, L3 = '<h1>Fix-It Point</h1>', '<p>We mend radios</p>', '<img mausa.png>'
GANG = {'kabir': (0.6, 5.0), 'chutki': (4.2, 4.4), 'mausa': (7.6, 5.4), 'pixel': (12.4, 4.4)}
SHOTS = [
    shot('shop', 'n1 e01 m1 e02 e03 c1 e04 cz wait:1.2', SHOP, 'home', cam=(1.0, 1.02, 500, 900), props=[
        P(SIGN('FIX-IT POINT'), (495, 650), 'start', anim='none', sfx='', then=[('c1@sign', SIGN(' IX-IT POINT')), ('cz@block', SIGN(' X-IT  OI T')), ('cz@name', SIGN('  X- T  O  T')),
          ('cz@fading', SIGN('   -    O  T')), ('wait', SIGN('        O   ')), ('wait+0.6', SIGN('            '))]),
        P(A('card', '', ['Fix-It Point', '0 pages found'], 'paper', size=46), 'screen', 'start')],
        sfx=[('c1@sign', 'crumble'), ('cz@name', 'place'), ('cz@fading', 'place'), ('wait', 'place'), ('wait+0.6', 'thunk')]),
    *opening(),
    shot('shop', 'k1 e05', SHOP, None, props=[
        P(SIGN('  X- T  O  T'), (495, 650), 'start', anim='none', sfx=''),
        P(A('card', '', ['Fix-It Point', '0 pages found'], 'paper', size=46), 'screen', 'start', then=[('k1@web page', A('card', '', ['Our new page', 'coming tonight!'], 'gold', size=46))])], acts={'kabir': [('hop', 'k1@tonight')]}),
    shot('meadow', 'p1 e06 e07', cast('kabir chutki jeebo pixel'), 'forge', props=[
        P(A('browser', 'fixitpoint.in', None, 640, 430), (500, 730), 'p1@page is', None),
        P(A('row', [A('label', '<h1>', 46, (40, 40, 66), (255, 214, 80, 250), 'pix'), A('label', '<p>', 46, (40, 40, 66), (150, 230, 150, 250), 'pix'), A('label', '<img>', 46, (40, 40, 66), (255, 170, 200, 250), 'pix')], 20), (500, 760), 'e06@labels', anim='drop'),
        P(A('label', 'top to bottom', 46), (500, 1020), 'e07@from top')], acts={'jeebo': [('hop', 'e07')]}),
    shot('meadow', 'k2 e08 e09 e10 e11 c2 e12', GANG, None, props=[
        P(A('code', [''], title='shop.html', w=700, size=25), (500, 640), 'start', then=[('k2@heading', A('code', [L1], 0, title='shop.html', w=700, size=25)), ('k2@p is', A('code', [L1, L2], 1, title='shop.html', w=700, size=25)), ('c2@img', A('code', [L1, L2, L3], 2, title='shop.html', w=700, size=25))]),
        P(A('row', [A('label', '<h1>', 40, (40, 40, 66), (255, 214, 80, 250), 'pix'), A('label', 'a big heading', 42)]), (500, 860), 'k2+0.3', then=[('e09@a bit', A('row', [A('label', 'h1', 66, (40, 40, 66), (255, 214, 80, 250), 'pix'), A('label', 'h2', 52, (40, 40, 66), (255, 214, 80, 250), 'pix'), A('label', 'h6', 26, (40, 40, 66), (255, 214, 80, 250), 'pix')])), ('e10', A('row', [A('label', '<h1>', 40, (40, 40, 66), (255, 214, 80, 250), 'pix'), A('label', 'a big heading', 42)]))]),
        P(A('row', [A('label', '<p>', 40, (40, 40, 66), (150, 230, 150, 250), 'pix'), A('label', 'a paragraph', 42)]), (500, 960), 'k2@p is'),
        P(A('row', [A('label', '<img>', 40, (40, 40, 66), (255, 170, 200, 250), 'pix'), A('label', 'a picture', 42)]), (500, 1060), 'c2@img'), P('heart', (800, 960), 'e10@hearts', 'c2', scale=0.6)], acts={'mausa': [('hop', 'e11')]}),
    shot('meadow', 'n2 m2 c3 e13 e14 k3 e15 e16 wait:0.6', cast('kabir chutki mausa jeebo'), 'game', poster='m2.end', props=[
        P(A('browser', 'fixitpoint.in', A('page', True, True), 700, 480), (500, 770), 'n2@heading', then=[('k3@fix one', A('browser', 'fixitpoint.in', A('page', False, True), 700, 480)),
          ('k3@fix one#2', A('browser', 'fixitpoint.in', A('page', False, False), 700, 480))]),
        P(A('label', 'Call: Nani ??', 52, (60, 40, 20), (255, 214, 80, 250)), (500, 1065), 'e15@phone number', sfx='glitch')], acts={'chutki': [('hop', 'c3'), ('hop', 'c3+0.8')], 'mausa': [('shake', 'm2', 0.8)], 'jeebo': [('hop', 'e13')]}, sfx=[('k3@fix one', 'blip'), ('k3@fix one#2', 'blip')]),
    shot('meadow', 'x1 x2 e17 e18 e19 x3 x4 e20 e21 e22 wait:0.4', GANG, None, props=[
        P(A('row', [A('label', '<p>', 56, (40, 40, 66), (150, 230, 150, 250), 'pix'), A('label', 'hello', 60, (40, 40, 66), (255, 255, 255, 245)), A('label', '</p>', 56, (40, 40, 66), (255, 170, 160, 250), 'pix')]), (500, 680), 'x1@one opens', 'x3'),
        P(A('label', 'opens', 42), (265, 800), 'x1@one opens', 'x3'), P(A('label', 'closes', 42), (735, 800), 'x1@slash', 'x3'),
        P(A('tag', 'ghee', 'tiffin', 150), (500, 940), 'x2@tiffin', 'e19', then=[('e18@everywhere', A('tag', 'drop', 'dal everywhere!', 150))]),
        P(A('row', [A('label', '<b>', 56, (40, 40, 66), (255, 214, 80, 250), 'pix'), A('label', 'ALL OF IT', 60, (40, 40, 66), (255, 255, 255, 245)), A('label', '</b> ?', 56, (40, 40, 66), (255, 170, 160, 250), 'pix')]), (500, 950), 'e19@bold', 'x3'),
        P(A('browser', 'fixitpoint.in', A('page'), 640, 410), (500, 720), 'x3', then=[('x4@css says', A('browser', 'fixitpoint.in', A('page', colour=(225, 60, 110)), 640, 410)), ('e22@yellow', A('browser', 'fixitpoint.in', A('page', colour=(226, 150, 20)), 640, 410)), ('e22@purple', A('browser', 'fixitpoint.in', A('page', colour=(130, 60, 190)), 640, 410)), ('e22@polite', A('browser', 'fixitpoint.in', A('page', colour=(226, 150, 20)), 640, 410))]),
        P(A('code', ['h1 { color: pink }'], title='style.css', size=26), (500, 1020), 'x4@css.', 'e20'),
        P(A('label', 'HTML = bones', 48), (300, 1010), 'e20@bones'), P(A('label', 'CSS = clothes', 48, (60, 40, 20), (255, 214, 80, 250)), (700, 1010), 'e20@clothes')], acts={'pixel': [('hop', 'e21')]}),
    shot('street', 'n3 e23 m3 wait:0.6', {'mausa': (0.6, 5.4), 'chutki': (3.6, 4.4), 'kabir': (6.6, 5.0), 'lady': (11.0, 5.0)}, 'arrival', enter={'lady': ('walk', 0)}, props=[
        P(A('browser', 'fixitpoint.in', A('page', colour=(226, 150, 20), link=True), 640, 410), (500, 720), 'n3+0.2', 'm3'),
        P('radio', (800, 1010), 'n3@radio', scale=0.8), P(A('row', [A('icon', 'cup', 120)] * 4), (420, 800), 'm3@chai'), P(burst(('star', 'heart'), (450, 760)), (0, 0), 'm3', sfx='sparkle')],
        acts={'mausa': [('hop', 'm3'), ('hop', 'm3+1')]}),
    shot('shop', 'e24 e25 wait:0.6', SHOP, 'home', cam=(1.0, 1.02, 500, 900), props=[
        P(SIGN('            '), (495, 650), 'start', anim='none', sfx='', then=[('e24@f.', SIGN('F           ')), ('e24@i.', SIGN('FI          ')), ('e24@x.', SIGN('FIX         ')), ('e25', SIGN('FIX-IT      ')), ('e25@today', SIGN('FIX-IT POINT'))]),
        P(A('card', '', ['Fix-It Point', '1 happy customer'], 'gold', size=46), 'screen', 'start')], sfx=[('e24@f.', 'blip'), ('e24@i.', 'blip'), ('e24@x.', 'blip'), ('e25@today', 'sparkle')]),
    words('e26 e27 e28'),
    now_you_try('e29 e30 e31', 'kabir chutki mausa', [
        P(A('browser', 'my page', None, 560, 380), (500, 880), 'e29@draw', then=[('e29@one big', A('browser', 'my page', A('label', 'I LOVE ...', 70, (225, 60, 110), (255, 255, 255, 255)), 560, 380)), ('e29@one picture', A('browser', 'my page', A('col', [A('label', 'MY KITE', 56, (225, 60, 110), (255, 255, 255, 255)), A('icon', 'heart', 120)], 4), 560, 380)),
          ('e30@tap here', A('browser', 'my page', A('col', [A('label', 'MY KITE', 56, (225, 60, 110), (255, 255, 255, 255)), A('icon', 'heart', 110), A('label', 'tap here', 36, (255, 255, 255), (60, 160, 90, 255))], 2), 560, 380))]), P(A('icon', 'laddoo', 120), (820, 1010), 'e31@sweet', bob=8)]),
    ending({'chutki': (1.6, 5.4), 'mausa': (5.6, 6.4), 'pixel': (10.6, 5.0)}, [
        P(A('browser', 'my first page', A('page', False, True), 600, 400), (500, 740), 'nh@upside down', 'end', then=[('nh@fix one', A('browser', 'my first page', A('page'), 600, 400)), ('nh@about yourself', A('browser', 'all about me', A('label', 'I am ...', 90, (225, 60, 110), (255, 255, 255, 255)), 600, 400))])]),
]
