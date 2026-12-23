"""Advanced 5 "Don't Pull the Bottom Plate!": stacks, undo and queues. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, ending, burst, draw, put
import math

ID = 'cmp25'
TITLE = "Don't Pull the Bottom Plate!"
SEASON_LINE = 'Advanced \u00b7 Episode 5'
SOURCE = ['From the textbook', 'Class 9 to 12 Computer Science books, Stack and Queue', 'Push, pop, undo and first in, first out']
WORDS = [('Stack', 'last on, first off'), ('Push and pop', 'put one on top, take one off the top'), ('Queue', 'first in, first out')]
NUGGET = 'Start at the top.\nOne plate at a time.'


def tower(steps, x=500, base=1130, w=230, sway=()):
    """A tower of plates standing on `base`. steps = [(ref, plates)], sway = [(ref, degrees)]; it leans more at the top."""
    def f(img, t, u, c):
        n = 0
        for ref, k in steps:
            if t >= c['when'](ref):
                n = k
        amp = 0
        for ref, k in sway:
            if t >= c['when'](ref):
                amp = k
        im = draw(A('plates', n, w, 1))
        for y in range(0, im.height, 15):
            q = (im.height - y) / im.height
            dx = amp * 10 * q * q * math.sin(t * 5)
            img.alpha_composite(im.crop((0, y, im.width, min(im.height, y + 15))), (int(x - im.width / 2 + dx), base - im.height + y))
    return f


GANG = {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'mausa': (7.4, 5.5), 'pixel': (12.0, 4.2)}
SHOTS = [
    shot('yard', 'n1 m1 k1 cz wait:1.2', {'jeebo': (9.6, 5.0), 'mausa': (1.0, 5.5), 'kabir': (5.0, 5.0)}, 'arrival', props=[
        P(tower([('start', 6), ('n1@washed', 14), ('n1@steel', 24), ('n1@stacked', 32), ('n1@sky', 37)], sway=[('cz@sway', 7)]), (0, 0), 'start'),
        P(A('label', 'Mausa-ji', 44, (60, 40, 20), (255, 214, 80, 250)), (770, 1100), 'm1@name', guard=False)],
        acts={'kabir': [('hop', 'k1')], 'mausa': [('to', 'cz', 60, 0, 0.5), ('hop', 'cz')]}, sfx=[('n1@washed', 'pop'), ('n1@steel', 'pop'), ('n1@stacked', 'pop'), ('n1@sky', 'ding'), ('cz@sway', 'crumble')]),
    *opening('mystery'),
    shot('yard', 'j1 p1 k2 c1 n2', {'jeebo': (0.4, 5.0), 'chutki': (4.0, 4.4), 'kabir': (7.4, 5.0), 'pixel': (12.6, 4.2)}, None, poster='c1', props=[
        P(tower([('start', 37), ('k2@push', 38), ('k2@pop', 37), ('c1', 36), ('c1@pop!#2', 35), ('c1@pop!#3', 34), ('n2', 28), ('n2@from the top', 18), ('n2@nobody', 8), ('n2@hurry', 3)], x=430, sway=[('start', 5), ('p1', 2), ('c1', 0)]), (0, 0), 'start'),
        P(A('label', 'last on, first off', 42), (720, 700), 'p1@the last', 'k2', guard=False), P(A('label', 'PUSH', 50, (255, 255, 255), (60, 160, 90, 250), 'pix'), (740, 620), 'k2@push', guard=False), P(A('label', 'POP', 50, (60, 40, 20), (255, 214, 80, 250), 'pix'), (740, 740), 'k2@pop', guard=False)],
        sfx=[('c1', 'pop'), ('c1@pop!#2', 'pop'), ('c1@pop!#3', 'pop'), ('n2', 'pop'), ('n2@from the top', 'pop'), ('n2@nobody', 'pop')], acts={'chutki': [('hop', 'c1'), ('hop', 'c1.end-0.5')], 'jeebo': [('shake', 'start', 1.4)]}),
    shot('meadow', 'm2 k3 c2', GANG, 'home', props=[
        P(A('tag', 'plate', 'Mausa-ji', 220, ts=46), (500, 760), 'm2', 'k3', bob=8), P(burst(('star', 'heart'), (500, 760)), (0, 0), 'm2', sfx='sparkle'),
        P(A('card', 'CHANGES', ['cut the tail', 'colour it blue', 'draw a peacock'], 'blue', 0, 44), (500, 720), 'k3@every', then=[('k3@top one', A('card', 'CHANGES', ['colour it blue', 'draw a peacock'], 'blue', 0, 44))]), P(A('label', 'UNDO', 54, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 960), 'k3@press', 'c2', sfx='blip'),
        P('peacock', (500, 1000), 'c2@peacock', scale=1.1)], acts={'mausa': [('hop', 'm2')], 'chutki': [('hop', 'c2')]}),
    shot('street', 'x1 x2 x3 x4 wait:0.6', GANG, None, props=[
        P(A('row', [A('person', w, 0.95) for w in ('mausa', 'lady', 'golu', 'man')], 26), (480, 760), 'x1', 'x4'), P('jalebi', (840, 740), 'x1@food', 'x4', scale=0.7), P(A('label', 'first in, first out', 50, (60, 40, 20), (255, 214, 80, 250)), (500, 980), 'x3@first', 'x4', sfx='ding'),
        P(A('col', [A('plates', 12, 230, 1), A('label', 'STACK', 48, font='pix')]), (290, 780), 'x4', scale=1.0), P(A('col', [A('row', [A('person', w, 0.6) for w in ('mausa', 'lady', 'golu')], 10), A('label', 'QUEUE', 48, font='pix')]), (700, 780), 'x4@a queue')], acts={'mausa': [('hop', 'x2')]}),
    words(),
    ending({'chutki': (1.6, 5.4), 'mausa': (5.6, 6.4), 'pixel': (10.6, 5.0)}, [
        P(A('card', '', ['the newest worry', 'the last unkind word', '...'], 'paper', size=48), (500, 720), 'nh@start at', 'end', then=[('nh@the newest', A('card', '', ['the newest worry', 'the last unkind word', '...'], 'paper', 0, 48)), ('nh@the last unkind', A('card', '', ['the last unkind word', '...'], 'paper', 0, 48))]),
        P(A('tag', 'heart', 'sorry', 150, ts=46), (500, 980), 'nh@say sorry', 'end', bob=8)]),
]
