"""Advanced 1 "Hello, Python! (Not the Snake)": print, errors, strings and numbers. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending, burst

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
    shot('bshop', 'n1 e01 e02 c1 k1 e03 n2 e04 e05', {'chutki': (0.4, 4.2), 'mausa': (3.6, 5.4), 'kabir': (9.4, 4.4)}, 'shop', props=[
        P(A('code', BAD, title='hello.py'), (500, 640), 'n1@first', None, then=[('n2', A('code', BAD, err=0, title='hello.py', out=None))], guard=False),
        P('snake', (240, 900), 'c1', 'k1@just', bob=10), P(A('icon', 'cross', 150), (240, 900), 'k1', 'k1@just', sfx='thunk'),
        P(A('label', 'ERROR', 84, (255, 255, 255), (205, 45, 55, 255), 'pix'), (500, 850), 'n2@error', sfx='glitch', guard=False), P(A('person', 'jeebo', 0.9), (240, 900), 'e03', 'n2', guard=False)],
        acts={'chutki': [('hop', 'c1')], 'kabir': [('shake', 'n2@error', 0.8)]}, sfx=[('k1@run', 'blip')]),
    shot('meadow', 'cz e06 wait:0.8', {'chutki': (2.0, 4.4), 'jeebo': (8.4, 5.0)}, 'mystery', grey=[('cz@turning', 1.0)], props=[
        P(A('label', '. . .', 60, (40, 40, 66), (255, 255, 255, 240)), (690, 1010), 'cz@stopped', anim='fade')], acts={'chutki': [('hop', 'cz')]}, sfx=[('cz@turning', 'whoosh')]),
    *opening(),
    shot('bshop', 'n3 e07 f1 e08 e09 e10 f2', {'kabir': (0.6, 4.6), 'mausa': (4.8, 5.4)}, 'home', props=[
        P(A('code', BAD, err=0, title='hello.py', out=ERR), (450, 700), 'start', 'e08', anim='none', sfx='', guard=False), P(A('row', [A('icon', 'radio', 150)] * 3), (450, 700), 'e08@radios', guard=False),
        P(A('row', [A('icon', 'gear', 80), A('icon', 'wire', 90), A('icon', 'gear', 80)]), (450, 860), 'e10@broke', sfx='crumble', guard=False)]),
    shot('bshop', 'p1 e11 k2 e12 e13 p2 k3 e14 f3', {'kabir': (0.6, 4.6), 'chutki': (4.6, 4.2), 'pixel': (11.0, 4.2)}, None, poster='k2.end', props=[
        P(A('code', BAD, err=0, title='hello.py', out=ERR), (450, 700), 'start', anim='none', sfx='', guard=False, then=[('k2@line one', A('code', BAD, hi=0, title='hello.py', out=ERR))]),
        P(A('label', '(  hug  )', 64, (60, 40, 20), (255, 200, 220, 250), 'pix'), (450, 930), 'e13@hug', 'p2', guard=False), P(A('label', ')  ?', 70, (60, 40, 20), (255, 214, 80, 250), 'pix'), (450, 930), 'p2@exact', guard=False, sfx='ding')],
        acts={'kabir': [('hop', 'k3')]}),
    shot('meadow', 'n4 e15 j1 e16 c2 e17 e18', GANG, None, grey=[('start', 1.0), ('j1', 0.0)], props=[
        P(A('code', BAD, title='hello.py'), (500, 680), 'start', anim='none', sfx='', then=[('n4@typed', A('code', GOOD, hi=0, title='hello.py')), ('j1', A('code', GOOD, title='hello.py', out='Hello, world!'))]),
        P(burst(('star', 'heart'), (500, 760)), (0, 0), 'c2', sfx='sparkle')], acts={'jeebo': [('hop', 'j1')], 'chutki': [('hop', 'c2')]}, sfx=[('n4@pressed', 'blip'), ('e16@plonk', 'thunk')]),
    shot('meadow', 'p3 e19 e20 e21 e22 f4', GANG, None, props=[
        P(A('code', GOOD, title='hello.py', out='Hello, world!'), (500, 680), 'start', anim='none', sfx='', then=[('e21', A('code', ('print("Chutki is the boss")',), title='hello.py')), ('e21@there', A('code', ('print("Chutki is the boss")',), title='hello.py', out='Chutki is the boss'))]),
        P('star', (500, 960), 'p3@first', scale=0.8, sfx='ding')], acts={'kabir': [('hop', 'e19')], 'chutki': [('hop', 'e20'), ('hop', 'e22')]}),
    shot('meadow', 'x1 x2 x3 e23 x4 wait:0.3', GANG, None, props=[
        P(A('label', '7 x 8 = ?', 80), (500, 700), 'x1', 'x2'),
        P(A('code', ('print(7 * 8)',), title='sums.py'), (500, 650), 'x2', then=[('x2.end-0.3', A('code', ('print(7 * 8)',), title='sums.py', out='56'))]),
        P(A('code', ('print("7 * 8")',), title='sums.py'), (500, 940), 'x3@put', then=[('x3@says', A('code', ('print("7 * 8")',), title='sums.py', out='7 * 8'))]),
        P(A('label', 'think!', 44, (60, 40, 20), (255, 214, 80, 250)), (790, 620), 'x4@no quotes', guard=False), P(A('label', 'copy me', 44, (60, 40, 20), (170, 235, 140, 250)), (790, 910), 'x4', guard=False)]),
    shot('meadow', 'e24 e25', cast('kabir chutki mausa pixel'), None, props=[
        P(A('label', '"Hello, world!"', 44, (190, 255, 190), (28, 30, 56, 250), 'pix'), (500, 680), 'e24'), P(A('label', 'STRING', 64, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 840), 'e24@string', sfx='ding'),
        P(A('row', [A('label', q, 56, (60, 40, 20), (250, 172, 52, 250), 'fred', (8, 18), 30) for q in 'MARIGOLD'], 6), (500, 980), 'e25@like')]),
    shot('bshop', 'e26 e27 wait:0.4', {'kabir': (0.6, 4.6)}, 'home', tint=[(None, (40, 40, 110, 90))], props=[
        P(A('label', 'ERROR 1', 46, (255, 255, 255), (205, 45, 55, 255), 'pix'), (450, 640), 'e26@four', then=[('e26@read', A('label', 'ERROR 2', 46, (255, 255, 255), (205, 45, 55, 255), 'pix')), ('e26@out loud', A('label', 'ERROR 3', 46, (255, 255, 255), (205, 45, 55, 255), 'pix')), ('e26@by the', A('label', 'ERROR 5', 46, (255, 255, 255), (205, 45, 55, 255), 'pix')), ('e27', A('label', 'hello again!', 60, (60, 40, 20), (255, 214, 80, 250)))], guard=False)], acts={'kabir': [('hop', 'e27')]}),
    words('e28 e29 e30'),
    now_you_try('e31 e32 e33', 'kabir chutki mausa', [
        P(A('code', ('print',), title='mine.py'), (500, 860), 'e31@type', then=[('e31@a bracket', A('code', ('print(',), title='mine.py')), ('e31@a quote', A('code', ('print("',), title='mine.py')), ('e31@your name', A('code', ('print("Meena',), title='mine.py')), ('e31@close', A('code', ('print("Meena")',), title='mine.py', out='Meena'))])], acts={'chutki': [('hop', 'e32'), ('hop', 'e32+1')], 'mausa': [('hop', 'e33')]}),
    ending({'chutki': (1.6, 5.4), 'kabir': (5.6, 5.8), 'pixel': (10.6, 5.0)}, [
        P(A('label', 'ERROR', 64, (255, 255, 255), (205, 45, 55, 255), 'pix'), (500, 680), 'nh@red message', 'end', then=[('nh@almost', A('label', 'almost! look here', 60, (60, 40, 20), (255, 214, 80, 250)))]),
        P(A('row', [A('icon', 'foot', 100)] * 4, 30), (500, 900), 'nh@one small', 'end')]),
]
