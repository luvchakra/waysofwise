"""Advanced 8 "Why Did Nani Send Boxes?": ASCII and Unicode. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, ending, burst, swarm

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
    shot('street', 'n1 c1 n2 cz wait:1.2', {'chutki': (5.4, 4.4)}, 'home', props=[
        P(A('icon', 'phone', 150), (180, 700), 'start', anim='none', sfx=''), P(MSG(HI), (560, 640), 'n1@hindi'), P(A('label', 'SEND', 50, (255, 255, 255), (70, 170, 95, 255)), (690, 760), 'c1@send', 'n2', sfx='whoosh'),
        P(BOX, (560, 880), 'n2@nothing', sfx='pop')], acts={'chutki': [('hop', 'c1@send')]}),
    *opening('mystery'),
    shot('bshop', 'p1 k1 p2 c2 p3', {'kabir': (0.6, 4.6), 'chutki': (4.4, 4.2), 'pixel': (11.0, 4.2)}, None, props=[
        P(NUM('A', '65'), (430, 700), 'p1@every letter', 'p2', guard=False), P(A('table', ('letter', 'number'), (('A', '65'), ('B', '66'), ('C', '67'), ('Z', '90')), size=44), (330, 730), 'p2', 'p3', guard=False),
        P(A('label', 'ASCII', 60, (60, 40, 20), (255, 214, 80, 250), 'pix'), (680, 620), 'p2@agreed', 'p3', guard=False), P(NUM('\u0905', '???'), (690, 820), 'c2', 'p3', guard=False),
        P(A('label', 'UNICODE', 64, (60, 40, 20), (255, 214, 80, 250), 'pix'), (430, 620), 'p3@unicode', guard=False, sfx='ding'), P(NUM('\u0905', '2309'), (190, 800), 'p3@hindi', guard=False),
        P(SMILE('128514'), (700, 800), 'p3@smiley', guard=False)]),
    shot('meadow', 'x1 x2 x3 x4 wait:0.5', GANG, 'quiz', poster='x4.end', props=[
        P(A('label', 'KABIR', 80, font='pix'), (500, 620), 'x1', 'x3'), P(NUM('K', '75'), (240, 860), 'x2', 'x3'), P(NUM('A', '65'), (500, 860), 'x2@a is', 'x3'), P(NUM('B', '66'), (760, 860), 'x2@b is', 'x3'),
        P(SMILE('?'), (500, 760), 'x3', then=[('x4@fourteen', SMILE('128514'))], bob=8)], acts={'chutki': [('hop', 'x3')]}, sfx=[('x4@fourteen', 'ding')]),
    shot('street', 'n3 c3 wait:1.0', GANG, 'home', props=[
        P(BOX, (500, 660), 'start', anim='none', sfx='', then=[('n3@began', MSG(BACK, (200, 50, 100)))]), P(A('label', 'UPDATE', 54, (255, 255, 255), (60, 160, 90, 250), 'pix'), (500, 860), 'n3@one update', 'c3', sfx='blip'),
        P(A('person', 'nani', 1.1), (500, 930), 'c3'), P(burst(('heart', 'star'), (500, 760)), (0, 0), 'c3', sfx='sparkle')], acts={'chutki': [('hop', 'c3'), ('hop', 'c3.end-0.6')]}, sfx=[('n3@began', 'sparkle')]),
    words(),
    ending({'chutki': (1.6, 5.4), 'kabir': (5.6, 5.8), 'pixel': (10.6, 5.0)}, [
        P(BOX, (500, 640), 'nh', 'nh@so before', scale=0.9), P(A('label', 'What did you mean?', 56), (500, 700), 'nh@ask', 'nh@and your', sfx='pop'),
        P(A('row', [A('label', c, 90, (40, 40, 66), (255, 255, 255, 250), 'baloo', (6, 30)) for c in ('\u0915', 'A', '\u091a')], 24), (500, 760), 'nh@and your', 'end')]),
]
