"""Intermediate 4 "Who Turned Mausa-ji Upside Down?": HTML tags, pairs, CSS, links. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, ending, burst

ID = 'cmp14'
TITLE = 'Who Turned Mausa-ji Upside Down?'
SEASON_LINE = 'Intermediate \u00b7 Episode 4'
SOURCE = ['From the textbook', 'Class 6 to 8 Computer books, Making a Web Page with HTML', 'Tags, headings, pictures and links']
WORDS = [('HTML', 'tags that say what each piece of a page is'), ('Tag', 'a label in < > marks, like <h1>'),
         ('CSS', 'says how the page should look')]
NUGGET = 'Try it, laugh,\nfix one thing.'

SHOP = {'kabir': (722, 1530, 1.0), 'chutki': (450, 1550, 1.0), 'mausa': (212, 1162, 0.78)}
SIGN = lambda txt: A('label', txt, 48, (255, 244, 210), (120, 72, 36, 255), 'pix', (26, 30), 12)
L1, L2, L3 = '<h1>Fix-It Point</h1>', '<p>We mend radios</p>', '<img mausa.png>'
GANG = {'kabir': (0.6, 5.0), 'chutki': (4.2, 4.4), 'mausa': (7.6, 5.4), 'pixel': (12.4, 4.4)}
SHOTS = [
    shot('shop', 'n1 m1 c1 cz wait:1.2', SHOP, 'home', cam=(1.0, 1.05, 500, 900), props=[
        P(SIGN('FIX-IT POINT'), (495, 650), 'start', anim='none', sfx='', then=[('c1@sign', SIGN('FIX-IT POI T')), ('cz@block', SIGN('F X-IT  OI T')), ('cz@name', SIGN('F X- T  O  T')),
          ('cz@fading', SIGN('   -    O  T')), ('wait', SIGN('        O   ')), ('wait+0.6', SIGN('            '))]),
        P(A('card', '', ['Fix-It Point', '0 pages found'], 'paper', size=46), 'screen', 'start')],
        sfx=[('c1@sign', 'crumble'), ('cz@name', 'place'), ('cz@fading', 'place'), ('wait', 'place'), ('wait+0.6', 'thunk')]),
    *opening(),
    shot('meadow', 'k1 p1 k2 c2', GANG, 'forge', props=[
        P(A('code', [''], title='shop.html', w=700, size=25), (500, 640), 'k1@web page', then=[('p1@tags', A('code', [L1], title='shop.html', w=700, size=25)),
          ('k2@heading', A('code', [L1], 0, title='shop.html', w=700, size=25)), ('k2@p is', A('code', [L1, L2], 1, title='shop.html', w=700, size=25)), ('c2@img', A('code', [L1, L2, L3], 2, title='shop.html', w=700, size=25))]),
        P(A('row', [A('label', '<h1>', 40, (40, 40, 66), (255, 214, 80, 250), 'pix'), A('label', 'a big heading', 42)]), (500, 860), 'k2+0.3'),
        P(A('row', [A('label', '<p>', 40, (40, 40, 66), (150, 230, 150, 250), 'pix'), A('label', 'a paragraph', 42)]), (500, 960), 'k2@p is'),
        P(A('row', [A('label', '<img>', 40, (40, 40, 66), (255, 170, 200, 250), 'pix'), A('label', 'a picture', 42)]), (500, 1060), 'c2@img')]),
    shot('meadow', 'n2 m2 c3 k3 wait:0.8', GANG, 'game', poster='m2.end', props=[
        P(A('browser', 'fixitpoint.in', A('page', True, True), 700, 480), (500, 770), 'n2@heading', then=[('k3@fix one', A('browser', 'fixitpoint.in', A('page', False, True), 700, 480)),
          ('k3@fix one#2', A('browser', 'fixitpoint.in', A('page', False, False), 700, 480))]),
        P(A('icon', 'tick', 110), (500, 1080), 'wait', sfx='ding')], acts={'chutki': [('hop', 'c3'), ('hop', 'c3+0.8')], 'mausa': [('shake', 'm2', 0.8)]}, sfx=[('k3@fix one', 'blip'), ('k3@fix one#2', 'blip')]),
    shot('meadow', 'x1 x2 x3 x4 wait:0.4', GANG, None, props=[
        P(A('row', [A('label', '<p>', 56, (40, 40, 66), (150, 230, 150, 250), 'pix'), A('label', 'hello', 60, (40, 40, 66), (255, 255, 255, 245)), A('label', '</p>', 56, (40, 40, 66), (255, 170, 160, 250), 'pix')]), (500, 680), 'x1@one opens', 'x3'),
        P(A('label', 'opens', 42), (265, 800), 'x1@one opens', 'x3'), P(A('label', 'closes', 42), (735, 800), 'x1@slash', 'x3'),
        P(A('tag', 'ghee', 'tiffin', 150), (500, 940), 'x2@tiffin', 'x3'),
        P(A('browser', 'fixitpoint.in', A('page'), 640, 410), (500, 720), 'x3', then=[('x4@css says', A('browser', 'fixitpoint.in', A('page', colour=(225, 60, 110)), 640, 410))]),
        P(A('code', ['h1 { color: pink }'], title='style.css', size=26), (500, 1020), 'x4@css.')]),
    shot('street', 'n3 m3 wait:1.0', {'mausa': (0.6, 5.4), 'chutki': (3.6, 4.4), 'kabir': (6.6, 5.0), 'lady': (11.0, 5.0)}, 'arrival', enter={'lady': ('walk', 0)}, props=[
        P(A('browser', 'fixitpoint.in', A('page', colour=(225, 60, 110), link=True), 640, 410), (500, 720), 'n3+0.2', 'm3'),
        P('radio', (800, 1010), 'n3@radio', scale=0.8), P(A('row', [A('icon', 'cup', 120)] * 4), (420, 800), 'm3@chai'), P(burst(('star', 'heart'), (450, 760)), (0, 0), 'm3', sfx='sparkle')],
        acts={'mausa': [('hop', 'm3'), ('hop', 'm3+1')]}),
    words(),
    ending({'chutki': (1.6, 5.4), 'mausa': (5.6, 6.4), 'pixel': (10.6, 5.0)}, [
        P(A('browser', 'my first page', A('page', False, True), 600, 400), (500, 740), 'nh@upside down', 'end', then=[('nh@fix one', A('browser', 'my first page', A('page'), 600, 400)), ('nh@about yourself', A('browser', 'all about me', A('label', 'I am ...', 90, (225, 60, 110), (255, 255, 255, 255)), 600, 400))])]),
]
