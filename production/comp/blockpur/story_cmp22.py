"""Advanced 2 "The Chai That Wouldn't Stop": while and for loops, endless loops. Scenes are data for stage.py."""
from PIL import Image, ImageDraw
from stage import A, P, shot, opening, words, now_you_try, cast, ending, swarm, W, H
import math

ID = 'cmp22'
TITLE = "The Chai That Wouldn't Stop"
SEASON_LINE = 'Advanced \u00b7 Episode 2'
SOURCE = ['From the textbook', 'Class 9 to 12 Computer Science books, Loops in Python', 'for, while and endless loops']
WORDS = [('Loop', 'doing something again and again'), ('For loop', 'once for each thing in a list'), ('Endless loop', 'a repeat that nobody told to stop')]
NUGGET = 'Every good loop\nknows when to stop.'


def flood(top0, top1, secs):
    """Chai rising over the floor from height top0 to top1."""
    def f(img, t, u, c):
        k = min(1, u / secs)
        top = top0 + (top1 - top0) * k
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        q = 24
        for x in range(0, W, q):
            y = int(top + 14 * math.sin(x / 90 + t * 3)) // 8 * 8
            d.rectangle([x, y, x + q, H], fill=(160, 88, 38, 225))
            d.rectangle([x, y, x + q, y + 12], fill=(236, 190, 130, 235))
        img.alpha_composite(ov)
    return f


WHILE = ('while True:', '    pour("chai")')
FOR = ('for guest in shop:', '    pour("chai")')
SEVEN = ('cups = 0', 'while cups < 7:', '    pour("chai")', '    cups = cups + 1')
CUPS = lambda n: A('row', [A('icon', 'cup', 100) if i < n else A('label', ' ', 60, bg=(0, 0, 0, 0)) for i in range(7)], 6)
POUR = P(swarm(['chaidrop'], [(640, 720), (640, 1000)], 60, 50, 0.16, 0.5, 6), (0, 0), 'start', sfx='')
GANG = {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'jeebo': (7.4, 5.0), 'pixel': (12.4, 4.2)}
SHOTS = [
    shot('bshop', 'n1 e01 e02 j1 e03 m1 e04 e05 f1', {'kabir': (0.0, 4.6), 'mausa': (3.6, 5.5), 'jeebo': (8.0, 4.8)}, 'shop', props=[
        P(A('person', 'lady', 0.8), (180, 730), 'n1+0.3', 'j1', guard=False), P(A('person', 'man', 0.8), (330, 730), 'n1+0.5', 'j1', guard=False), P(A('person', 'golu', 0.8), (480, 730), 'n1+0.7', 'j1', guard=False), P(A('label', '7 guests', 50), (660, 720), 'n1+0.9', 'j1', guard=False),
        P(A('icon', 'kettle', 210), (640, 640), 'j1', sway=8, guard=False), P(A('icon', 'cup', 120), (300, 760), 'j1+0.4', then=[('j1@pour one cup#2', A('row', [A('icon', 'cup', 120)] * 2)), ('j1@pour one cup#3', A('row', [A('icon', 'cup', 120)] * 3))], guard=False),
        P(flood(1760, 1640, 14), (0, 0), 'e04', layer='front')], sfx=[('j1', 'pop'), ('j1@pour one cup#2', 'pop'), ('j1@pour one cup#3', 'pop'), ('e04@pour one cup', 'pop'), ('e04@pour one cup#2', 'pop'), ('e04@pour one cup#3', 'pop')]),
    shot('bshop', 'cz e06 e07 wait:0.6', {'chutki': (0.4, 4.4), 'mausa': (4.0, 5.4), 'jeebo': (8.0, 4.8)}, 'mystery', props=[
        P(A('icon', 'kettle', 210), (640, 640), 'start', sway=8, anim='none', sfx='', guard=False), POUR, P(flood(1660, 1560, 3), (0, 0), 'start', layer='front', sfx='')], acts={'chutki': [('hop', 'cz'), ('hop', 'cz@knees')], 'mausa': [('hop', 'e06'), ('hop', 'e06@sailing')]}, sfx=[('cz', 'whoosh')]),
    *opening(),
    shot('bshop', 'n2 e08 e09 k1 e10 e11 p1 e12 e13 k2 e14 n3 f2', {'kabir': (0.2, 4.6), 'chutki': (3.6, 4.3), 'jeebo': (7.4, 4.8), 'pixel': (12.0, 4.2)}, 'gadbad', props=[
        P(A('row', [A('icon', 'cup', 100)] * 6), (450, 680), 'n2@thousand', 'e08', guard=False), P('laptop', (440, 780), 'e09', 'k1', sway=12, bob=16, guard=False), P(A('code', WHILE, title='chai.py'), (440, 690), 'k1', 'n3', guard=False, then=[('k1@true is', A('code', WHILE, hi=0, title='chai.py')), ('e14.end-0.4', A('code', WHILE, err=0, title='chai.py', out='stopped'))]),
        P(A('label', 'ENDLESS LOOP', 48, (255, 255, 255), (205, 45, 55, 255), 'pix'), (440, 930), 'p1@endless', 'k2', guard=False), P(A('label', 'Ctrl + C', 64, (40, 40, 66), (255, 255, 255, 250), 'pix'), (440, 940), 'k2@control', 'n3', guard=False),
        P(A('icon', 'kettle', 210), (500, 660), 'n3', guard=False), P('chaidrop', (500, 850), 'n3@drop', scale=0.5, guard=False), P(flood(1580, 1600, 9), (0, 0), 'start', layer='front', sfx='')], acts={'kabir': [('hop', 'k2'), ('hop', 'e14@jumped')]}, sfx=[('e14.end-0.4', 'thunk')]),
    shot('bshop', 'e15 e16 e17', {'kabir': (0.4, 4.6), 'mausa': (4.0, 5.4), 'jeebo': (8.0, 4.8)}, 'home', props=[
        P(A('icon', 'kettle', 210), (640, 640), 'start', anim='none', sfx='', guard=False), P('chaidrop', (640, 840), 'e15', 'e15+0.7', scale=0.5, move=[('e15', (640, 1050), 0.6)], guard=False), P('coin', (150, 1020), 'e15@a biscuit', 'e16', move=[('e15@a biscuit', (900, 1020), 1.6)], bob=8, guard=False),
        P(A('label', 'how to start', 46, (255, 255, 255), (60, 160, 90, 250)), (330, 800), 'e17@how to start', guard=False), P(A('label', 'how to end ?', 46, (255, 255, 255), (210, 60, 60, 250)), (330, 910), 'e17@how to end', guard=False), P(flood(1600, 1640, 9), (0, 0), 'start', layer='front', sfx='')]),
    shot('yard', 'k3 e18 e19 n4 e20 e21 f3 wait:0.3', cast('kabir chutki jeebo'), 'game', poster='n4.end-1.5', props=[
        P(A('code', FOR, title='chai.py'), (500, 650), 'k3'), P(A('row', [A('person', q, 0.75) for q in ('lady', 'man', 'golu', 'lady', 'man')], 4), (500, 930), 'k3@each', 'n4', guard=False), P(CUPS(1), (500, 920), 'n4', sfx='', then=[(f'n4@{w}', CUPS(i + 2)) for i, w in enumerate(('two', 'three', 'four', 'five', 'six', 'seven'))]),
        P('tick', (840, 1040), 'n4@he stopped', scale=0.7, sfx='ding')], sfx=[('n4', 'pop')] + [(f'n4@{w}', 'pop') for w in ('two', 'three', 'four', 'five', 'six', 'seven')], acts={'jeebo': [('hop', 'n4@he stopped'), ('hop', 'e20')]}),
    shot('meadow', 'x1 e22 e23 x2 e24 e25 x3', {'kabir': (0.2, 5.0), 'chutki': (3.4, 4.4), 'jeebo': (6.6, 5.0), 'mausa': (10.0, 5.5), 'pixel': (13.6, 3.4)}, None, props=[
        P(A('code', FOR, title='for'), (500, 620), 'x1', 'e23'), P(A('code', WHILE, title='while'), (500, 890), 'x1@a while', 'e23'), P(A('code', ('while not full:', '    pour()'), title='bucket'), (500, 640), 'e23@while the', 'x2'), P(A('code', ('while hungry:', '    eat()'), title='me'), (500, 900), 'e23@still hungry', 'x2'),
        P(A('code', SEVEN, title='while'), (500, 720), 'x2', None, then=[('x2@less', A('code', SEVEN, hi=1, title='while')), ('x2@add one', A('code', SEVEN, hi=3, title='while')), ('e24', A('code', SEVEN, err=3, title='while')), ('x3', A('code', SEVEN, title='while', out='done!'))])], acts={'jeebo': [('hop', 'x3')]}),
    shot('yard', 'm2 c1 e26 wait:0.4', cast('kabir chutki jeebo mausa'), 'home', props=[
        P('mop', (500, 720), 'm2', 'c1', sway=12), P(A('code', ('for friend in shop:', '    take("mop")'), title='mop.py'), (500, 640), 'c1'), P(A('row', [A('icon', 'mop', 130)] * 4), (500, 900), 'c1@take')], acts={'chutki': [('hop', 'c1')]}),
    words('e27 e28 e29'),
    now_you_try('e30 e31 e32', 'kabir chutki jeebo', [
        P(A('code', ('while music:', '    hop()'), title='dance'), (500, 860), 'e30@while'), P('note', (240, 1010), 'e30@while', bob=18), P('note', (760, 1010), 'e30@while', bob=18)], acts={'kabir': [('hop', 'e30@hop'), ('hop', 'e31')], 'chutki': [('hop', 'e30@hop'), ('hop', 'e31'), ('hop', 'e31+1')], 'jeebo': [('hop', 'e30@hop'), ('hop', 'e31+0.4')]}),
    ending({'chutki': (1.6, 5.4), 'kabir': (5.6, 5.8), 'pixel': (10.6, 5.0)}, [
        P(A('row', [A('icon', 'tv', 140)] * 3), (500, 740), 'nh@one more video', 'end', then=[('nh@the screen', A('code', ('while fun:', '    if tired:', '        stop()'), hi=2, title='my loop'))])]),
]
