"""Advanced 4 "The Upside-Down House": functions and parameters. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, ending, burst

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
    shot('meadow', 'n1 j1 n2', {'kabir': (0.8, 5.0), 'jeebo': (8.4, 5.0)}, 'arrival', props=[
        P(A('code', SAME, title='300 lines'), (500, 780), 'n1@three', 'j1', then=[('n1@changed', A('code', SAME, hi=3, title='300 lines'))]),
        P(HUT(1, False), (500, 1010), 'j1', 'n2', scale=0.5, anim='fade'), P(HUT(-1, True), (500, 850), 'n2', anim='drop', then=[('n2@walls', HUT(1, True)), ('n2@door', HUT(3, True))]),
        P(A('label', 'roof first?', 48, (255, 255, 255), (205, 45, 55, 250)), (500, 1130), 'n2+0.4', 'n2@walls', guard=False)], sfx=[('n2@walls', 'land'), ('n2@door', 'land')], acts={'jeebo': [('hop', 'j1')]}),
    shot('meadow', 'c1 cz wait:1.2', {'kabir': (0.8, 5.0), 'jeebo': (9.4, 5.0)}, 'mystery', props=[P(HUT(3, True, 'chutki'), (500, 830), 'start', anim='none', sfx='', sway=9)], acts={'kabir': [('hop', 'cz')], 'jeebo': [('shake', 'cz@wobbling', 1.5)]}, sfx=[('cz@wobbling', 'crumble')]),
    *opening(),
    shot('meadow', 'k1 p1 k2 p2', {'kabir': (1.0, 5.0), 'jeebo': (6.2, 5.0), 'pixel': (11.6, 4.2)}, None, props=[
        P(A('code', SAME, title='300 lines'), (500, 780), 'start', 'k2', anim='none', sfx='', then=[('p1@changed', A('code', SAME, err=3, title='300 lines'))]),
        P(A('code', DEF, title='one name'), (500, 700), 'k2@once', then=[('k2@name', A('code', DEF, hi=0, title='one name'))]), P(A('label', 'FUNCTION', 60, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 940), 'p2@function', sfx='ding')]),
    shot('meadow', 'k3 n3 wait:0.5', {'kabir': (0.8, 5.0), 'jeebo': (9.4, 5.0)}, 'game', poster='n3.end-0.3', props=[
        P(A('code', CALL, title='house.py'), (500, 690), 'k3', 'n3', then=[(f'k3@build wall#{i}' if i > 1 else 'k3', A('code', CALL, hi=i - 1, title='house.py')) for i in (2, 3, 4)] + [('k3@add', A('code', CALL, hi=4, title='house.py'))]),
        P(A('label', '300 lines', 60), (300, 620), 'n3', 'n3@and the house', guard=False), P(A('label', '40 lines', 60, (60, 40, 20), (255, 214, 80, 250)), (700, 620), 'n3@forty', 'n3@and the house', guard=False),
        P(HUT(3, False, 'chutki'), (500, 830), 'n3@and the house', anim='drop')], sfx=[('k3', 'pop'), ('k3@build wall#2', 'pop'), ('k3@build wall#3', 'pop'), ('k3@build wall#4', 'pop'), ('k3@add', 'land')]),
    shot('meadow', 'x1 x2 x3 x4 c2 wait:0.5', GANG, None, props=[
        P(A('label', 'build_wall("blue")', 40, (255, 255, 255), (28, 30, 56, 248), 'pix'), (500, 560), 'x1@build', then=[('x1@red', A('label', 'build_wall("red")', 40, (255, 255, 255), (28, 30, 56, 248), 'pix')), ('x2', A('label', 'build_wall("pink")', 40, (255, 200, 225), (28, 30, 56, 248), 'pix'))]),
        P(HUT(1, False, '', BLUE, 250), (230, 780), 'x1@blue'), P(HUT(1, False, '', RED, 250), (500, 780), 'x1@red'), P(HUT(1, False, '', PINK, 250), (770, 780), 'x2@pink', then=[('x4', HUT(3, False, '', PINK, 250))]),
        P(A('label', 'parameter = the colour', 46, (60, 40, 20), (255, 214, 80, 250)), (500, 1010), 'x3@parameter', 'x4'), P(burst(('heart', 'star'), (640, 800)), (0, 0), 'c2', sfx='sparkle')], acts={'chutki': [('hop', 'x2'), ('hop', 'c2'), ('hop', 'c2.end-0.6')], 'jeebo': [('hop', 'x4')]}),
    words(),
    ending({'chutki': (1.6, 5.4), 'kabir': (5.6, 5.8), 'jeebo': (10.0, 5.4)}, [
        P(A('code', ('def get_ready():', '    brush()', '    wash()', '    eat()', '    pack_bag()'), title='my morning'), (500, 780), 'nh@get ready', 'end')]),
]
