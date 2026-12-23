"""Advanced 8 "Why Did Nani Send Boxes?": ASCII and Unicode. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending, burst, swarm

ID = 'cmp28'
TITLE = 'Why Did Nani Send Boxes?'
SEASON_LINE = 'Advanced \u00b7 Episode 8'
SOURCE = ['From the textbook', 'Class 9 to 12 Computer Science books, Encoding Schemes', 'ASCII and Unicode']
WORDS = [('Encoding', 'giving every letter a number'), ('ASCII', 'a short old list, only for English'), ('Unicode', 'one big list for every language')]
NUGGET = 'Every letter\nhas its own number.'

HI = '\u0928\u093e\u0928\u0940, \u092e\u0941\u091d\u0947 \u0906\u092a\u0915\u0940 \u092f\u093e\u0926 \u0906\u0924\u0940 \u0939\u0948'          # "Nani, I miss you"
BACK = '\u092e\u0941\u091d\u0947 \u092d\u0940, \u092e\u0947\u0930\u0947 \u0928\u0928\u094d\u0939\u0947 \u0924\u093e\u0930\u0947'   # "Me too, my star"
MSG = lambda txt, fg=(40, 40, 66): A('label', txt, 50, fg, (255, 255, 255, 250), 'baloo', (18, 30), 26)
BOX = A('over', A('label', ' ' * 44, 60, (40, 40, 66), (255, 255, 255, 250), 'baloo', (26, 30), 26), A('boxes', 6))
NUM = lambda ch, n: A('col', [A('label', ch, 90, (40, 40, 66), (255, 255, 255, 250), 'baloo', (6, 34)), A('label', n, 44, (60, 40, 20), (255, 214, 80, 250), 'pix', (10, 18))], 8)
SMILE = lambda n: A('col', [A('icon', 'laugh', 170), A('label', n, 44, (60, 40, 20), (255, 214, 80, 250), 'pix', (10, 18))], 8)
GANG = {'kabir': (0.4, 5.0), 'chutki': (4.0, 4.4), 'pixel': (11.4, 4.2)}
SHOTS = [
    shot('street', 'n1 e01 c1 e02 n2 e03 cz e04 wait:0.6', {'kabir': (1.0, 5.0), 'chutki': (6.4, 4.4)}, 'home', props=[
        P(A('icon', 'phone', 150), (180, 700), 'start', anim='none', sfx=''), P(MSG(HI), (560, 640), 'n1@hindi'), P(A('label', 'SEND', 50, (255, 255, 255), (70, 170, 95, 255)), (690, 760), 'c1@send', 'n2', sfx='whoosh'),
        P(BOX, (560, 880), 'n2@nothing', sfx='pop'), P(A('icon', 'laugh', 110), (860, 760), 'e01@laughing', 'c1@send')], acts={'chutki': [('hop', 'c1@send')], 'kabir': [('hop', 'e02')]}),
    *opening('mystery'),
    shot('street', 'e05 f1', {'kabir': (1.0, 5.0), 'chutki': (6.4, 4.4)}, None, props=[P(BOX, (500, 760), 'start', anim='none', sfx='')], acts={'kabir': [('hop', 'e05@crows')]}),
    shot('bshop', 'p1 e06 e07 k1 e08 e09', {'kabir': (0.6, 4.6), 'chutki': (4.4, 4.2), 'pixel': (11.0, 4.2)}, None, props=[
        P(NUM('A', '65'), (430, 700), 'p1@every letter', 'e07', guard=False), P(A('row', [A('label', c, 62, (255, 255, 255), (60, 160, 90, 250) if c == '1' else (90, 90, 110, 250), 'pix') for c in '1000001'], 8), (430, 740), 'e07@switches', 'k1', guard=False), P(NUM('A', '65'), (430, 700), 'k1', 'e09', guard=False),
        P(A('row', [NUM('A', '65'), NUM('B', '66'), NUM('C', '67')], 24), (430, 700), 'e09@capital', guard=False)], acts={'pixel': [('hop', 'e09')]}),
    shot('bshop', 'p2 e10 c2 e11 e12 e13 p3 e14 e15 e16 f2', {'kabir': (0.4, 4.6), 'chutki': (3.6, 4.2), 'jeebo': (7.0, 4.8), 'pixel': (12.2, 4.2)}, None, props=[
        P(A('table', ('letter', 'number'), (('A', '65'), ('B', '66'), ('C', '67'), ('Z', '90')), size=44), (330, 730), 'p2', 'e12', guard=False),
        P(A('label', 'ASCII', 60, (60, 40, 20), (255, 214, 80, 250), 'pix'), (680, 620), 'p2@agreed', 'p3', guard=False), P(NUM('\u0905', '???'), (690, 820), 'c2', 'e12', guard=False), P(A('label', '128 places: FULL', 46, (255, 255, 255), (210, 60, 60, 250)), (430, 990), 'e10@full', 'c2', guard=False), P(BOX, (430, 760), 'e12@empty', 'p3', guard=False),
        P(A('label', 'UNICODE', 64, (60, 40, 20), (255, 214, 80, 250), 'pix'), (430, 620), 'p3@unicode', guard=False, sfx='ding'), P(NUM('\u0905', '2309'), (190, 800), 'p3@hindi', guard=False),
        P(SMILE('128514'), (700, 800), 'p3@smiley', guard=False), P(A('label', '150,000+ letters and signs', 44), (430, 1000), 'e14@more than', guard=False)]),
    shot('meadow', 'x1 e17 x2 e18 e19 x3 x4 e20 wait:0.3', cast('kabir chutki mausa pixel'), 'quiz', poster='x4.end', props=[
        P(A('label', 'KABIR', 80, font='pix'), (500, 620), 'x1', 'e18'), P(NUM('K', '75'), (240, 860), 'x2', 'e18'), P(NUM('A', '65'), (500, 860), 'x2@a is', 'e18'), P(NUM('B', '66'), (760, 860), 'x2@b is', 'e18'), P(NUM('\u0905', '?'), (500, 760), 'e18', 'x3', then=[('e19', NUM('\u0905', '2309'))]),
        P(SMILE('?'), (500, 760), 'x3', then=[('x4@fourteen', SMILE('128514'))], bob=8)], acts={'chutki': [('hop', 'x3')]}, sfx=[('x4@fourteen', 'ding'), ('e19', 'ding')]),
    shot('street', 'n3 e21 f3 e22 c3', {'kabir': (0.2, 5.0), 'chutki': (3.4, 4.4), 'jeebo': (7.0, 5.0), 'pixel': (12.2, 4.2)}, 'home', props=[
        P(BOX, (500, 660), 'start', anim='none', sfx='', then=[('e22@one curly', MSG(BACK, (200, 50, 100)))]), P(A('label', 'UPDATE', 54, (255, 255, 255), (60, 160, 90, 250), 'pix'), (500, 860), 'n3@one update', 'e22', sfx='blip'),
        P(A('person', 'nani', 1.1), (500, 930), 'c3'), P(burst(('heart', 'star'), (500, 760)), (0, 0), 'c3', sfx='sparkle')], acts={'chutki': [('hop', 'c3'), ('hop', 'c3.end-0.6')]}, sfx=[('e22@one curly', 'sparkle'), ('e22@shivered', 'glitch')]),
    shot('meadow_night', 'e23 e24 wait:0.5', {'chutki': (1.6, 4.4), 'mausa': (8.0, 5.5)}, None, props=[
        P(MSG(BACK, (200, 50, 100)), (500, 700), 'start', anim='none', sfx=''), P('heart', (500, 880), 'e24', bob=10)], acts={'chutki': [('hop', 'e23@read it to')], 'mausa': [('shake', 'e24', 0.6)]}),
    words('e25 e26 e27'),
    now_you_try('e28 e29 e30', 'kabir chutki mausa', [
        P(A('row', [NUM('A', '1'), NUM('B', '2'), NUM('C', '3')], 24), (500, 880), 'e28@a is', 'e29'), P(SMILE('27'), (500, 880), 'e29', 'e30'), P(SMILE('800'), (500, 880), 'e30')], acts={'chutki': [('hop', 'e29')]}),
    ending({'chutki': (1.6, 5.4), 'kabir': (5.6, 5.8), 'pixel': (10.6, 5.0)}, [
        P(BOX, (500, 640), 'nh', 'nh@so before', scale=0.9), P(A('label', 'What did you mean?', 56), (500, 700), 'nh@ask', 'nh@and your', sfx='pop'),
        P(A('row', [A('label', c, 90, (40, 40, 66), (255, 255, 255, 250), 'baloo', (6, 30)) for c in ('\u0915', 'A', '\u091a')], 24), (500, 760), 'nh@and your', 'end')]),
]
