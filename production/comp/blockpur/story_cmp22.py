"""Advanced 2 "The Chai That Wouldn't Stop": while and for loops, endless loops. Scenes are data for stage.py."""
from PIL import Image, ImageDraw
from stage import A, P, shot, opening, words, ending, swarm, W, H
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
    shot('bshop', 'n1 j1 m1', {'mausa': (2.0, 5.5), 'jeebo': (8.0, 4.8)}, 'shop', props=[
        P(A('person', 'lady', 0.8), (180, 730), 'n1+0.3', 'j1', guard=False), P(A('person', 'man', 0.8), (330, 730), 'n1+0.5', 'j1', guard=False), P(A('person', 'golu', 0.8), (480, 730), 'n1+0.7', 'j1', guard=False), P(A('label', '7 guests', 50), (660, 720), 'n1+0.9', 'j1', guard=False),
        P(A('icon', 'kettle', 210), (640, 640), 'j1', sway=8, guard=False), P(A('icon', 'cup', 120), (300, 760), 'j1+0.4', then=[('j1@pour one cup#2', A('row', [A('icon', 'cup', 120)] * 2)), ('j1@pour one cup#3', A('row', [A('icon', 'cup', 120)] * 3))], guard=False),
        P(flood(1720, 1640, 3), (0, 0), 'm1', layer='front')], sfx=[('j1', 'pop'), ('j1@pour one cup#2', 'pop'), ('j1@pour one cup#3', 'pop'), ('m1.end-0.6', 'whoosh')]),
    shot('bshop', 'cz wait:1.4', {'chutki': (1.6, 4.4), 'jeebo': (8.0, 4.8)}, 'mystery', props=[
        P(A('icon', 'kettle', 210), (640, 640), 'start', sway=8, anim='none', sfx='', guard=False), POUR, P(flood(1660, 1560, 3), (0, 0), 'start', layer='front', sfx='')], acts={'chutki': [('hop', 'cz'), ('hop', 'cz@knees')]}, sfx=[('cz', 'whoosh')]),
    *opening(),
    shot('bshop', 'n2 k1 p1 k2 n3', {'kabir': (0.6, 4.6), 'jeebo': (7.4, 4.8), 'pixel': (12.0, 4.2)}, 'gadbad', props=[
        P(A('row', [A('icon', 'cup', 100)] * 6), (450, 680), 'n2@thousand', 'k1', guard=False), P(A('code', WHILE, title='chai.py'), (440, 690), 'k1', 'n3', guard=False, then=[('k1@true is', A('code', WHILE, hi=0, title='chai.py')), ('k2', A('code', WHILE, err=0, title='chai.py', out='stopped'))]),
        P(A('label', 'ENDLESS LOOP', 48, (255, 255, 255), (205, 45, 55, 255), 'pix'), (440, 930), 'p1@endless', 'k2', guard=False), P(A('label', 'Ctrl + C', 64, (40, 40, 66), (255, 255, 255, 250), 'pix'), (440, 940), 'k2@control', 'n3', guard=False, sfx='thunk'),
        P(A('icon', 'kettle', 210), (500, 660), 'n3', guard=False), P('chaidrop', (500, 850), 'n3@drop', scale=0.5, guard=False), P(flood(1580, 1600, 9), (0, 0), 'start', layer='front', sfx='')], acts={'kabir': [('hop', 'k2')]}),
    shot('yard', 'k3 n4 wait:0.6', {'kabir': (0.6, 5.0), 'jeebo': (7.0, 5.0)}, 'game', poster='n4.end-1.5', props=[
        P(A('code', FOR, title='chai.py'), (500, 650), 'k3'), P(CUPS(1), (500, 920), 'n4', sfx='', then=[(f'n4@{w}', CUPS(i + 2)) for i, w in enumerate(('two', 'three', 'four', 'five', 'six', 'seven'))]),
        P('tick', (840, 1040), 'n4@he stopped', scale=0.7, sfx='ding')], sfx=[('n4', 'pop')] + [(f'n4@{w}', 'pop') for w in ('two', 'three', 'four', 'five', 'six', 'seven')], acts={'jeebo': [('hop', 'n4@he stopped')]}),
    shot('meadow', 'x1 x2 x3 m2 c1 wait:0.5', {'kabir': (0.2, 5.0), 'chutki': (3.4, 4.4), 'jeebo': (6.6, 5.0), 'mausa': (10.0, 5.5), 'pixel': (13.6, 3.4)}, None, props=[
        P(A('code', FOR, title='for'), (500, 620), 'x1', 'x2'), P(A('code', WHILE, title='while'), (500, 890), 'x1@a while', 'x2'),
        P(A('code', SEVEN, title='while'), (500, 720), 'x2', 'm2', then=[('x2@less', A('code', SEVEN, hi=1, title='while')), ('x2@add one', A('code', SEVEN, hi=3, title='while'))]),
        P('mop', (500, 720), 'm2', 'c1', sway=12), P(A('code', ('for friend in shop:', '    take("mop")'), title='mop.py'), (500, 640), 'c1'), P(A('row', [A('icon', 'mop', 130)] * 4), (500, 900), 'c1@take')],
        acts={'jeebo': [('hop', 'x3')]}),
    words(),
    ending({'chutki': (1.6, 5.4), 'kabir': (5.6, 5.8), 'pixel': (10.6, 5.0)}, [
        P(A('row', [A('icon', 'tv', 140)] * 3), (500, 740), 'nh@one more video', 'end', then=[('nh@the screen', A('code', ('while fun:', '    if tired:', '        stop()'), hi=2, title='my loop'))])]),
]
