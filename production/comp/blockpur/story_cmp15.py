"""Intermediate 5 "Achoo! Pixel Catches a Virus": malware, antivirus, updates. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, ending, put, draw
import math

ID = 'cmp15'
TITLE = 'Achoo! Pixel Catches a Virus'
SEASON_LINE = 'Intermediate \u00b7 Episode 5'
SOURCE = ['From the textbook', 'Class 6 to 8 Computer books, Viruses and Cyber Safety', 'Malware, antivirus and updates']
WORDS = [('Virus', 'a sneaky program that copies itself'), ('Antivirus', 'finds the fakes and sweeps them out'), ('Update', 'mends the cracks in a program')]
NUGGET = 'Free! Hurry!\nThat is your signal to stop.'

SPOTS = [(500, 1010), (320, 1010), (680, 1010), (230, 860), (410, 860), (590, 860), (770, 860), (500, 720)]


def copies(times, march=None):
    """More and more fake Pixels: times = when there are 1, 2, 4, 8 of them; march = when they walk off to the right."""
    def f(img, t, u, c):
        n = sum(k for r_, k in zip(times, (1, 1, 2, 4)) if t >= c['when'](r_))
        for i, (x, y) in enumerate(SPOTS[:n]):
            if march and t > c['when'](march):
                x += (t - c['when'](march)) * 260
            put(img, draw(A('person', 'pixel2', 0.85, mouth=1.0 if int(t * 5 + i) % 3 == 0 else 0.0)), x, y - abs(math.sin(t * 5 + i)) * 26)
    return f


def swept(ref):
    """Eight fakes, popped one by one by the broom."""
    def f(img, t, u, c):
        t0 = c['when'](ref)
        k = max(0, int((t - t0) / 0.32))
        for i, (x, y) in enumerate(SPOTS):
            if i >= k:
                put(img, draw(A('person', 'pixel2', 0.85)), x, y - abs(math.sin(t * 5 + i)) * 20)
        if k < 8:
            x, y = SPOTS[min(k, 7)]
            put(img, draw(A('icon', 'broom', 230)).rotate(24 * math.sin(t * 14)), x + 60, y - 60)
    return f


GANG = {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'mausa': (7.0, 5.6), 'jeebo': (10.4, 5.0)}
SHOTS = [
    shot('meadow', 'n1 p1 n2', {'pixel': (7.0, 4.4)}, 'game', props=[
        P(A('tag', 'goldblock', 'FREE! CLICK!', 210, bg=(210, 60, 60, 245), ts=42), (400, 740), 'n1@message', 'n2@then purple', bob=12, anim='left'),
        P(A('label', 'click', 44, (40, 40, 66), (255, 255, 255, 245)), (400, 960), 'n2+0.1', 'n2@green'), P(A('person', 'pixel2', 1.3), (300, 1090), 'n2@two of him')],
        acts={'pixel': [('to', 'n2', -40, -20, 0.4), ('shake', 'n2@green', 1.6)]}, tint=[(None, (0, 0, 0, 0)), ('n2@green', (60, 200, 90, 70)), ('n2@purple', (120, 50, 190, 90))],
        sfx=[('n2', 'blip'), ('n2@green', 'glitch')]),
    shot('meadow', 'c1 cz wait:1.6', {'kabir': (0.6, 5.0), 'chutki': (4.6, 4.4)}, 'gadbad', tint=[(None, (120, 50, 190, 90))], props=[
        P(copies(('start', 'start', 'c1@four', 'c1@eight'), 'cz@marching'), (0, 0), 'start')], acts={'chutki': [('hop', 'c1')], 'kabir': [('hop', 'cz')]}, sfx=[('c1@four', 'pop'), ('c1@eight', 'pop'), ('cz@marching', 'whoosh')]),
    *opening('mystery'),
    shot('vault', 'm1 k1 m2 j1 wait:0.5', GANG, None, props=[
        P(A('tag', 'gift', 'something nice', 170), (330, 720), 'm1@hides', 'm2', then=[('m1@inside', A('tag', 'virus', 'a virus inside!', 170, bg=(120, 60, 180, 245)))]),
        P(A('row', [A('icon', 'virus', 110)] * 3), (680, 720), 'm1@copies', 'm2'),
        P(A('card', '', ['1. Shut the gate', '2. Clean'], 'paper', 0, 54), (500, 760), 'm2@first', then=[('m2@clean', A('card', '', ['1. Shut the gate', '2. Clean'], 'paper', 1, 54))]),
        P(A('icon', 'lock', 130), (330, 990), 'j1@gate', sfx='thunk'), P(A('icon', 'broom', 150), (660, 990), 'j1@broom', sway=10)], acts={'jeebo': [('hop', 'j1')]}),
    shot('meadow', 'n3 wait:0.6', {'jeebo': (1.0, 5.0), 'pixel': (11.0, 4.0)}, 'game', poster='n3+1', props=[
        P(swept('n3@pop'), (0, 0), 'start'), P('heart', (760, 760), 'wait', scale=0.7)], sfx=[('n3', 'whoosh'), ('n3+0.6', 'whoosh')] + [(f'n3@pop+{i * 0.32:.2f}', 'pop') for i in range(8)]),
    shot('meadow', 'k2 m3', {'kabir': (1.0, 5.0), 'mausa': (5.6, 5.6), 'pixel': (11.0, 4.4)}, 'home', props=[
        P(A('wall', 'crack'), (500, 780), 'k2', then=[('m3@mends', A('wall', 'mended'))]), P(A('label', 'UPDATE', 54, (255, 255, 255), (60, 160, 90, 250), 'pix'), (500, 1010), 'm3@an update', sfx='ding')]),
    shot('meadow', 'x1 x2 x3 x4 wait:0.4', {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'jeebo': (7.6, 5.0), 'pixel': (12.4, 4.2)}, None, props=[
        P(A('label', 'MALWARE', 56, (255, 255, 255), (120, 60, 180, 250), 'pix'), (500, 570), 'x2@malware'),
        P(A('tag', 'virus', 'virus', 170), (230, 780), 'x2@a virus'), P(A('tag', 'worm', 'worm', 170), (500, 780), 'x2@a worm', anim='left'),
        P(A('tag', 'horse', 'trojan', 170), (770, 780), 'x2@a trojan', then=[('x3', A('tag', 'goldblock', 'trojan!', 170, bg=(210, 60, 60, 245)))]),
        P(A('label', 'click?', 44, (40, 40, 66), (255, 255, 255, 245)), (420, 1010), 'x4'), P(A('icon', 'cross', 110), (610, 1010), 'x4@not', sfx='thunk')], acts={'jeebo': [('shake', 'x4@not', 0.6)]}),
    shot('meadow_night', 'n4 p2 c2 wait:1.0', {'chutki': (2.4, 4.4), 'pixel': (8.4, 3.0)}, 'home', props=[
        P('heart', (430, 860), 'c2@come here', bob=14), P('heart', (620, 800), 'c2.end', scale=0.6, bob=10)], acts={'chutki': [('to', 'c2@come here', 70, 0, 0.8)], 'pixel': [('to', 'c2@come here', -90, 40, 0.8)]}),
    words(),
    ending({'chutki': (1.6, 5.4), 'mausa': (5.6, 6.4), 'pixel': (10.6, 5.0)}, [
        P(A('tag', 'gift', 'FREE! HURRY!', 180, bg=(210, 60, 60, 245)), (330, 760), 'nh@shouts', 'end', bob=6), P(A('label', 'STOP', 84, (255, 255, 255), (210, 50, 50, 255), 'pix', (26, 30)), (670, 740), 'nh@signal', 'end'),
        P(A('label', 'Tell a grown-up', 54, (60, 40, 20), (255, 214, 80, 250)), (500, 980), 'nh@tell a', 'end')]),
]
