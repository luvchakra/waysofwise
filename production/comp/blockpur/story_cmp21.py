"""Advanced 1 "Hello, Python! (Not the Snake)": print, errors, strings and numbers. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, ending, burst

ID = 'cmp21'
TITLE = 'Hello, Python! (Not the Snake)'
SEASON_LINE = 'Advanced \u00b7 Episode 1'
SOURCE = ['From the textbook', 'Class 9 to 12 Computer Science books, Getting Started with Python', 'print, strings, numbers and errors']
WORDS = [('Python', 'a language for talking to computers'), ('Error', 'a note that says: look here'), ('String', 'words inside quotes, copied just as they are')]
NUGGET = 'Red words don\u2019t shout.\nThey point.'

BAD = ('print("Hello, world!"',)
GOOD = ('print("Hello, world!")',)
ERR = "SyntaxError: '('\nwas never closed"
GANG = {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'jeebo': (7.4, 5.0), 'pixel': (12.4, 4.2)}
SHOTS = [
    shot('bshop', 'n1 c1 k1 n2', {'chutki': (2.6, 4.2), 'kabir': (8.8, 4.4)}, 'shop', props=[
        P(A('code', BAD, title='hello.py'), (500, 640), 'n1@first', then=[('n2', A('code', BAD, err=0, title='hello.py', out=None))], guard=False),
        P('snake', (240, 900), 'c1', 'k1@just', bob=10), P(A('icon', 'cross', 150), (240, 900), 'k1', 'k1@just', sfx='thunk'),
        P(A('label', 'ERROR', 84, (255, 255, 255), (205, 45, 55, 255), 'pix'), (500, 850), 'n2@error', sfx='glitch', guard=False)],
        acts={'chutki': [('hop', 'c1')], 'kabir': [('shake', 'n2@error', 0.8)]}, sfx=[('k1@run', 'blip')]),
    shot('meadow', 'cz wait:1.2', {'chutki': (2.0, 4.4), 'jeebo': (8.4, 5.0)}, 'mystery', grey=[('cz@turning', 1.0)], props=[
        P(A('label', '. . .', 60, (40, 40, 66), (255, 255, 255, 240)), (690, 1010), 'cz@stopped')], acts={'chutki': [('hop', 'cz')]}, sfx=[('cz@turning', 'whoosh')]),
    *opening(),
    shot('bshop', 'n3 p1 k2 p2 k3', {'kabir': (0.6, 4.6), 'chutki': (4.6, 4.2), 'pixel': (11.0, 4.2)}, 'home', poster='k2.end', props=[
        P(A('code', BAD, err=0, title='hello.py', out=ERR), (450, 700), 'start', anim='none', sfx='', guard=False, then=[('k2@line one', A('code', BAD, hi=0, title='hello.py', out=ERR))]),
        P(A('label', ')  ?', 70, (60, 40, 20), (255, 214, 80, 250), 'pix'), (450, 930), 'p2@exact', guard=False, sfx='ding')],
        acts={'kabir': [('hop', 'k3')]}),
    shot('meadow', 'n4 j1 c2 p3 wait:0.4', GANG, None, grey=[('start', 1.0), ('j1', 0.0)], props=[
        P(A('code', BAD, title='hello.py'), (500, 680), 'start', anim='none', sfx='', then=[('n4@typed', A('code', GOOD, hi=0, title='hello.py')), ('j1', A('code', GOOD, title='hello.py', out='Hello, world!'))]),
        P(burst(('star', 'heart'), (500, 760)), (0, 0), 'c2', sfx='sparkle')], acts={'jeebo': [('hop', 'j1')], 'chutki': [('hop', 'c2')]}, sfx=[('n4@pressed', 'blip')]),
    shot('meadow', 'x1 x2 x3 x4 wait:0.6', GANG, None, props=[
        P(A('label', '7 x 8 = ?', 80), (500, 700), 'x1', 'x2'),
        P(A('code', ('print(7 * 8)',), title='sums.py'), (500, 650), 'x2', then=[('x2.end-0.3', A('code', ('print(7 * 8)',), title='sums.py', out='56'))]),
        P(A('code', ('print("7 * 8")',), title='sums.py'), (500, 940), 'x3@put', then=[('x3@says', A('code', ('print("7 * 8")',), title='sums.py', out='7 * 8'))]),
        P(A('label', 'think!', 44, (60, 40, 20), (255, 214, 80, 250)), (790, 620), 'x4@no quotes', guard=False), P(A('label', 'copy me', 44, (60, 40, 20), (170, 235, 140, 250)), (790, 910), 'x4', guard=False)]),
    words(),
    ending({'chutki': (1.6, 5.4), 'kabir': (5.6, 5.8), 'pixel': (10.6, 5.0)}, [
        P(A('label', 'ERROR', 64, (255, 255, 255), (205, 45, 55, 255), 'pix'), (500, 680), 'nh@red message', 'end', then=[('nh@almost', A('label', 'almost! look here', 60, (60, 40, 20), (255, 214, 80, 250)))]),
        P(A('row', [A('icon', 'foot', 100)] * 4, 30), (500, 900), 'nh@one small', 'end')]),
]
