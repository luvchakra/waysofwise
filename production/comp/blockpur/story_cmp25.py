"""Advanced 5 "Don't Pull the Bottom Plate!": stacks, undo and queues. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending, burst, draw, put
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
    shot('yard', 'n1 e01 e02 m1 e03 f1 k1 e04 cz wait:1.2', {'mausa': (0.0, 5.5), 'kabir': (4.4, 5.0), 'chutki': (7.6, 4.4), 'jeebo': (11.2, 5.0)}, 'arrival', props=[
        P(tower([('start', 6), ('n1@washed', 14), ('n1@steel', 24), ('n1@stacked', 32), ('n1@sky', 37)], sway=[('cz@sway', 7)]), (0, 0), 'start'),
        P(A('label', 'Mausa-ji', 44, (60, 40, 20), (255, 214, 80, 250)), (770, 1100), 'm1@name', guard=False), P(A('tag', 'laddoo', 'from this plate only', 130), (200, 760), 'e03@laddoos', 'k1', bob=8, guard=False), P(A('label', '99 others!', 50), (200, 760), 'e04@ninety', 'cz', guard=False)],
        acts={'kabir': [('hop', 'k1')], 'jeebo': [('hop', 'e02')], 'chutki': [('hop', 'e04')], 'mausa': [('to', 'cz', 60, 0, 0.5), ('hop', 'cz')]}, sfx=[('n1@washed', 'pop'), ('n1@steel', 'pop'), ('n1@stacked', 'pop'), ('n1@sky', 'ding'), ('cz@sway', 'crumble')]),
    *opening('mystery'),
    shot('yard', 'e05 j1 e06 e07', {'jeebo': (0.4, 5.0), 'mausa': (4.4, 5.5), 'lady': (8.4, 5.6), 'man': (11.6, 5.8)}, None, props=[
        P(tower([('start', 37)], x=430, sway=[('start', 7)]), (0, 0), 'start'), P(A('label', 'ting!', 56, (60, 40, 20), (255, 214, 80, 250)), (700, 600), 'e07@ting', sfx='ding', guard=False)], acts={'jeebo': [('shake', 'j1', 1.4)], 'mausa': [('shake', 'e06', 1.0)]}, sfx=[('e05@left', 'crumble'), ('e05@right', 'crumble')]),
    shot('yard', 'p1 e08 e09 k2 e10 c1 e11 n2 e12 e13 f2', {'jeebo': (0.0, 5.0), 'chutki': (3.2, 4.4), 'kabir': (6.2, 5.0), 'mausa': (9.4, 5.6), 'pixel': (13.4, 4.0)}, None, poster='c1', props=[
        P(tower([('start', 37), ('k2@push', 38), ('k2@pop', 37), ('c1', 36), ('c1@pop!#2', 35), ('c1@pop!#3', 34), ('e11', 32), ('e11@chutki', 30), ('e11@guests', 27), ('e11@round', 24), ('n2', 22), ('n2@from the top', 20), ('n2@nobody', 18), ('e12', 15), ('e13', 10), ('e13@jealous', 4)], x=430, sway=[('start', 3), ('c1', 0)]), (0, 0), 'start'),
        P(A('label', 'last on, first off', 42), (720, 700), 'p1@the last', 'k2', guard=False), P(A('label', 'PUSH', 50, (255, 255, 255), (60, 160, 90, 250), 'pix'), (740, 620), 'k2@push', guard=False), P(A('label', 'POP', 50, (60, 40, 20), (255, 214, 80, 250), 'pix'), (740, 740), 'k2@pop', guard=False), P(A('label', '99 pops', 46), (740, 880), 'e10@ninety', 'e12', guard=False), P(A('label', '50 left', 50), (740, 880), 'e12@fifty', guard=False)],
        sfx=[('c1', 'pop'), ('c1@pop!#2', 'pop'), ('c1@pop!#3', 'pop'), ('n2', 'pop'), ('n2@from the top', 'pop'), ('n2@nobody', 'pop')], acts={'chutki': [('hop', 'c1'), ('hop', 'c1.end-0.5')], 'mausa': [('shake', 'e13', 0.6)]}),
    shot('meadow', 'm2 e14 k3 e15 e16 c2 e17', GANG, 'home', props=[
        P(A('tag', 'plate', 'Mausa-ji', 220, ts=46), (500, 760), 'm2', 'k3', bob=8), P(burst(('star', 'heart'), (500, 760)), (0, 0), 'm2', sfx='sparkle'), P(A('row', [A('icon', 'laddoo', 110)] * 4), (500, 970), 'e14@four', 'k3'),
        P(A('card', 'CHANGES', ['cut the tail', 'colour it blue', 'draw a peacock'], 'blue', 0, 44), (500, 720), 'k3@every', then=[('k3@top one', A('card', 'CHANGES', ['colour it blue', 'draw a peacock'], 'blue', 0, 44)), ('e16@the next', A('card', 'CHANGES', ['draw a peacock'], 'blue', 0, 44))]), P(A('label', 'UNDO', 54, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 960), 'k3@press', 'c2', sfx='blip'),
        P('peacock', (500, 1000), 'c2@peacock', scale=1.1)], acts={'mausa': [('hop', 'm2')], 'chutki': [('hop', 'c2')]}),
    shot('street', 'x1 x2 x3 e18 e19 x4 e20 e21 e22 wait:0.3', GANG, None, props=[
        P(A('row', [A('person', w, 0.95) for w in ('mausa', 'lady', 'golu', 'man')], 26), (480, 760), 'x1', 'x4'), P('jalebi', (840, 740), 'x1@food', 'x4', scale=0.7), P(A('label', 'printers and games too', 44), (500, 1070), 'e19@printer', 'x4'), P(A('label', 'first in, first out', 50, (60, 40, 20), (255, 214, 80, 250)), (500, 980), 'x3@first', 'x4', sfx='ding'),
        P(A('col', [A('plates', 12, 230, 1), A('label', 'STACK', 48, font='pix')]), (290, 780), 'x4', scale=1.0), P(A('col', [A('row', [A('person', w, 0.6) for w in ('mausa', 'lady', 'golu')], 10), A('label', 'QUEUE', 48, font='pix')]), (700, 780), 'x4@a queue'), P(A('label', 'midnight...', 54, (255, 255, 255), (40, 44, 100, 250)), (700, 980), 'e21@midnight')], acts={'mausa': [('hop', 'x2'), ('shake', 'e22', 1.0)]}),
    shot('yard', 'e23 wait:0.6', {'jeebo': (1.0, 5.0), 'mausa': (9.0, 5.5)}, 'home', props=[
        P(A('row', [A('plates', 8, 130, 0)] * 5, 16), (500, 860), 'e23@ten small'), P(A('tag', 'plate', 'Mausa-ji', 130), (500, 660), 'e23@special', anim='drop')], acts={'mausa': [('hop', 'e23@right on')], 'jeebo': [('hop', 'e23@ten small')]}),
    words('e24 e25 e26'),
    now_you_try('e27 e28 e29', 'kabir chutki mausa', [
        P(A('col', [A('icon', 'book', 130)] * 3, 0), (300, 910), 'e27@stack'), P(A('label', "don't pull!", 50, (255, 255, 255), (210, 60, 60, 250)), (680, 830), 'e27@pull'), P(A('row', [A('person', w, 0.6) for w in ('lady', 'man', 'golu')], 8), (680, 990), 'e28@queues')]),
    ending({'chutki': (1.6, 5.4), 'mausa': (5.6, 6.4), 'pixel': (10.6, 5.0)}, [
        P(A('card', '', ['the newest worry', 'the last unkind word', '...'], 'paper', size=48), (500, 720), 'nh@start at', 'end', then=[('nh@the newest', A('card', '', ['the newest worry', 'the last unkind word', '...'], 'paper', 0, 48)), ('nh@the last unkind', A('card', '', ['the last unkind word', '...'], 'paper', 0, 48))]),
        P(A('tag', 'heart', 'sorry', 150, ts=46), (500, 980), 'nh@say sorry', 'end', bob=8)]),
]
