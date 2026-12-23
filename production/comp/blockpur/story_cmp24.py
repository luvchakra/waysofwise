"""Advanced 4 "The Upside-Down House": functions and parameters. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending, burst

ID = 'cmp24'
TITLE = 'The Upside-Down House'
SEASON_LINE = 'Advanced \u00b7 Episode 4'
SOURCE = ['From the textbook', 'Class 9 to 12 Computer Science books, Functions in Python', 'def, calling and parameters']
WORDS = [('Function', 'steps with one name, written once'), ('Call', 'saying the name, so the steps run'), ('Parameter', 'something you hand to a function')]
NUGGET = 'Write it once.\nGive it a name.'

HUT = lambda n=3, flip=False, who='', c=(236, 200, 140), s=430: A('hut', c, n, flip, who, s)
SAME = tuple('build_a_wall()' if i % 2 else 'stack_blocks()' for i in range(8))
DEF = ('def build_wall():', '    stack_blocks()', '    make_it_straight()')
CALL = ('build_wall()',) * 4 + ('add_roof()',)
PINK, BLUE, RED = (250, 160, 200), (120, 170, 240), (235, 110, 100)
GANG = {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'jeebo': (7.4, 5.0), 'pixel': (12.4, 4.2)}
SHOTS = [
    shot('meadow', 'n1 e01 e02 j1 e03 n2 e04', {'kabir': (0.6, 5.0), 'chutki': (4.4, 4.4), 'jeebo': (8.8, 5.0)}, 'arrival', props=[
        P(A('code', SAME, title='300 lines'), (500, 780), 'n1@three', 'j1', then=[('n1@changed', A('code', SAME, hi=3, title='300 lines'))]),
        P(HUT(1, False), (500, 900), 'j1', 'n2', scale=0.7, anim='fade'), P(HUT(-1, True), (500, 850), 'n2', anim='drop', then=[('n2@walls', HUT(1, True)), ('n2@door', HUT(3, True))]),
        P(A('label', 'roof first?', 48, (255, 255, 255), (205, 45, 55, 250)), (500, 1130), 'n2+0.4', 'n2@walls', guard=False)], sfx=[('n2@walls', 'land'), ('n2@door', 'land')], acts={'jeebo': [('hop', 'j1'), ('hop', 'e04@over')], 'chutki': [('hop', 'e02'), ('hide', 'n2')]}),
    shot('meadow', 'c1 e05 e06 cz wait:1.2', {'kabir': (0.8, 5.0), 'jeebo': (9.4, 5.0)}, 'mystery', props=[P(HUT(3, True, 'chutki'), (500, 830), 'start', anim='none', sfx='', sway=9), P(A('icon', 'worm', 110), (180, 1090), 'e05@lizard', 'e06', move=[('e05@lizard', (820, 1090), 2.6)], bob=6, guard=False)], acts={'kabir': [('hop', 'cz')], 'jeebo': [('shake', 'cz@wobbling', 1.5)]}, sfx=[('cz@wobbling', 'crumble')]),
    *opening(),
    shot('meadow', 'e07 e08', {'kabir': (0.4, 5.0), 'mausa': (4.0, 5.6), 'jeebo': (9.6, 5.0)}, None, props=[P(HUT(3, True, 'chutki'), (500, 830), 'start', anim='none', sfx='', sway=14)], acts={'mausa': [('shake', 'e07', 0.8)]}, sfx=[('e08@leaned', 'crumble'), ('e08@leaned#2', 'crumble')]),
    shot('meadow', 'k1 e09 e10 p1 e11', {'kabir': (1.0, 5.0), 'jeebo': (6.2, 5.0), 'pixel': (11.6, 4.2)}, 'home', props=[
        P(A('code', SAME, title='300 lines'), (500, 780), 'start', anim='none', sfx='', then=[('p1@changed', A('code', SAME, err=3, title='300 lines'))])], acts={'jeebo': [('shake', 'e10', 1.6)]}),
    shot('meadow', 'e12 wait:0.3', {'kabir': (0.8, 5.0), 'jeebo': (9.4, 5.0)}, None, props=[P(HUT(3, True, 'chutki'), (500, 830), 'start', anim='none', sfx='', sway=12)]),
    shot('meadow', 'k2 e13 p2 e14 e15 e16', cast('kabir mausa chutki pixel'), None, props=[
        P(A('code', DEF, title='one name'), (500, 700), 'k2@once', then=[('k2@name', A('code', DEF, hi=0, title='one name')), ('e13@make chai', A('code', ('def make_chai():', '    # seven steps'), hi=0, title='kitchen')), ('p2', A('code', DEF, hi=0, title='one name'))]), P(A('label', 'FUNCTION', 60, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 940), 'p2@function', sfx='ding', then=[('e16', A('label', 'def = define', 60, (60, 40, 20), (255, 214, 80, 250), 'pix'))])]),
    shot('meadow', 'k3 e17 n3 wait:0.5', {'kabir': (0.8, 5.0), 'jeebo': (9.4, 5.0)}, 'game', poster='n3.end-0.3', props=[
        P(A('code', CALL, title='house.py'), (500, 690), 'k3', 'n3', then=[(f'k3@build wall#{i}' if i > 1 else 'k3', A('code', CALL, hi=i - 1, title='house.py')) for i in (2, 3, 4)] + [('k3@add', A('code', CALL, hi=4, title='house.py'))]),
        P(A('label', '300 lines', 60), (300, 620), 'n3', 'n3@and the house', guard=False), P(A('label', '40 lines', 60, (60, 40, 20), (255, 214, 80, 250)), (700, 620), 'n3@forty', 'n3@and the house', guard=False),
        P(HUT(3, False, 'chutki'), (500, 830), 'n3@and the house', anim='drop')], sfx=[('k3', 'pop'), ('k3@build wall#2', 'pop'), ('k3@build wall#3', 'pop'), ('k3@build wall#4', 'pop'), ('k3@add', 'land')], acts={'jeebo': [('hop', 'e17@on top')]}),
    shot('meadow', 'e18 e19', {'kabir': (0.8, 5.0), 'mausa': (9.6, 5.6)}, None, props=[
        P(A('code', DEF, hi=1, title='one place to fix'), (500, 640), 'e18@one place', sfx='blip'), P(A('row', [HUT(3, False, '', q, 190) for q in ((236, 200, 140), BLUE, RED)], 20), (500, 930), 'e18@all the walls')]),
    shot('meadow', 'x1 e20 x2 x3 x4 e21 wait:0.3', GANG, None, props=[
        P(A('label', 'build_wall("blue")', 40, (255, 255, 255), (28, 30, 56, 248), 'pix'), (500, 560), 'x1@build', then=[('x1@red', A('label', 'build_wall("red")', 40, (255, 255, 255), (28, 30, 56, 248), 'pix')), ('x2', A('label', 'build_wall("pink")', 40, (255, 200, 225), (28, 30, 56, 248), 'pix'))]),
        P(HUT(1, False, '', BLUE, 250), (230, 780), 'x1@blue'), P(HUT(1, False, '', RED, 250), (500, 780), 'x1@red'), P(HUT(1, False, '', PINK, 250), (770, 780), 'x2@pink', then=[('x4', HUT(3, False, '', PINK, 250))]),
        P(A('label', 'parameter = the colour', 46, (60, 40, 20), (255, 214, 80, 250)), (500, 1010), 'x3@parameter', 'x4'), P(HUT(3, False, '', (250, 214, 90), 150), (500, 1020), 'e21@very small', sfx='land')], acts={'chutki': [('hop', 'x2')], 'jeebo': [('hop', 'x4')]}),
    shot('meadow', 'c2 e22 e23 e24 wait:0.4', {'kabir': (2.0, 5.0), 'chutki': (7.4, 4.4)}, 'home', props=[
        P(burst(('heart', 'star'), (500, 780)), (0, 0), 'c2', sfx='sparkle'), P('heart', (500, 760), 'e24', bob=10)], acts={'chutki': [('hop', 'c2'), ('hop', 'c2.end-0.6'), ('to', 'e24', -40, 0, 0.8)]}),
    words('e25 e26 e27'),
    now_you_try('e28 e29 e30', 'kabir chutki mausa', [
        P(A('code', ('def wobbly_house():', '    hop()', '    spin()', '    clap()', '    wobble()'), title='my dance'), (500, 890), 'e28@four moves')],
        acts={'kabir': [('hop', 'e28@shout'), ('hop', 'e29')], 'chutki': [('hop', 'e28@shout'), ('hop', 'e29')], 'mausa': [('hop', 'e29'), ('shake', 'e30', 0.6)]}),
    ending({'chutki': (1.6, 5.4), 'kabir': (5.6, 5.8), 'jeebo': (10.0, 5.4)}, [
        P(A('code', ('def get_ready():', '    brush()', '    wash()', '    eat()', '    pack_bag()'), title='my morning'), (500, 780), 'nh@get ready', 'end')]),
]
