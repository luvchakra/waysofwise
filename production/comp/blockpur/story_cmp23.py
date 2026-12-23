"""Advanced 3 "Chacha's Flying Shopping List": Python lists. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending, swarm, burst

ID = 'cmp23'
TITLE = "Chacha's Flying Shopping List"
SEASON_LINE = 'Advanced \u00b7 Episode 3'
SOURCE = ['From the textbook', 'Class 9 to 12 Computer Science books, Lists in Python', 'append, remove, sort and index']
WORDS = [('List', 'many things in order, under one name'), ('Append', 'adds one more at the end'), ('Index', 'the place number, starting from zero')]
NUGGET = 'Lists start\ncounting from zero.'


def boxes_(items, hi=-1, num=True):
    """The list as a row of numbered boxes."""
    return A('row', [A('col', [A('tag', i, n, 110, ts=32), A('label', str(k), 40, (60, 40, 20), (255, 214, 80, 250) if k == hi else (225, 228, 240, 250), 'pix', (8, 20))]
                       if num else [A('tag', i, n, 110, ts=32)]) for k, (i, n) in enumerate(items)], 14)


ON, SU, CA, GH, JA = ('onion', 'onions'), ('sugar', 'sugar'), ('candle', 'candles'), ('ghee', 'ghee'), ('jalebi', 'jalebi')
GANG = {'rafiq': (0.2, 5.2), 'kabir': (3.6, 5.0), 'chutki': (7.0, 4.4), 'pixel': (12.4, 4.2)}
SHOTS = [
    shot('street', 'n1 e01 r1 e02 e03 f1', {'rafiq': (2.6, 5.2), 'chutki': (7.6, 4.4)}, 'shop', props=[
        P(A('row', [A('icon', 'scrap', 110)] * 6, 4), (500, 640), 'n1@fifty'), P(A('row', [A('icon', 'scrap', 110)] * 6, 4), (500, 760), 'n1@little'),
        P(A('tag', 'sugar', 'sugar', 130), (240, 940), 'r1@sugar'), P(A('tag', 'candle', 'candles', 130), (500, 940), 'r1@candles'), P(A('tag', 'ghee', '???', 130), (760, 940), 'r1@ghee')], acts={'rafiq': [('shake', 'r1@somewhere', 0.6)], 'chutki': [('hop', 'e02')]}),
    shot('street', 'n2 e04 e05 cz wait:0.9', {'rafiq': (2.6, 5.2), 'chutki': (7.6, 4.4)}, 'mystery', tint=[(None, (0, 0, 0, 0)), ('n2@wind', (70, 90, 130, 80))], props=[
        P(swarm(['scrap'], [(-60, 980), (330, 760), (620, 860), (1140, 540)], 90, 90, 0.16, 1.7, 70), (0, 0), 'n2@wind', sfx='whoosh')], acts={'rafiq': [('hop', 'cz'), ('tilt', 'n2@wind', 8)], 'chutki': [('hop', 'e05'), ('hop', 'e05+0.9')]}, sfx=[('cz', 'whoosh')]),
    *opening(),
    shot('street', 'e06', {'rafiq': (0.6, 5.2), 'kabir': (4.6, 5.0), 'chutki': (8.6, 4.4)}, 'game', props=[
        P('scrap', (200, 960), 'start', move=[('e06@they jumped', (480, 760), 1.2), ('e06@over the', (820, 600), 1.4), ('e06@waved', (960, 480), 1.2)], sway=20)], acts={q: [('hop', 'e06@jumped'), ('hop', 'e06@ran'), ('hop', 'e06@climbed')] for q in ('kabir', 'chutki', 'rafiq')}),
    shot('street', 'n3 e07 e08 k1 e09 e10', GANG, 'home', props=[
        P(A('over', A('icon', 'scrap', 260), A('label', 'onions', 46, (40, 40, 66), (255, 255, 255, 0))), (500, 760), 'n3@one scrap', 'k1', then=[('e07@an onion', A('icon', 'onion', 280))]), P(A('card', 'ONE LIST', ['0', '1', '2'], 'paper', size=52), (500, 780), 'k1@one list')]),
    shot('street', 'p1 e11', cast('rafiq kabir jeebo pixel'), None, props=[
        P(A('code', ('shop = ["onions"]',), title='list.py'), (500, 640), 'p1'), P(A('label', '.append( )', 56, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 860), 'p1@append'), P(A('row', [A('label', q, 60, (60, 40, 20), (255, 240, 200, 250), 'pix', (30, 40), 6) for q in '0123'], 10), (500, 1010), 'e11@one box', sfx='land')], acts={'jeebo': [('hop', 'e11')]}),
    shot('street', 'c1 e12 r2 k2 e13 e14 f2 c2 p2 e15 e16 e17', GANG, 'game', poster='c1.end', props=[
        P(boxes_([ON]), (500, 760), 'start', anim='none', sfx='', then=[('c1+0.3', boxes_([ON, SU])), ('c1@append candles', boxes_([ON, SU, CA])), ('c1@append ghee', boxes_([ON, SU, CA, GH])), ('k2@gone', boxes_([ON, CA, GH])), ('c2@number', boxes_([ON, CA, GH], 0))]),
        P('cross', (425, 730), 'k2@remove', 'k2@gone', sfx='thunk', guard=False), P(A('label', 'len(shop) = 3', 52, (190, 255, 190), (24, 74, 50, 250), 'pix'), (500, 980), 'k2@three', 'c2'), P(A('label', '0, 1, 2 ...', 60, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 980), 'p2', 'e16'), P(A('label', 'steps from the door: 0', 48, (60, 40, 20), (255, 214, 80, 250)), (500, 980), 'e16@how many', 'e17'), P(A('label', 'Monday: period 0', 50), (500, 980), 'e17')],
        sfx=[('c1+0.3', 'pop'), ('c1@append candles', 'pop'), ('c1@append ghee', 'pop'), ('k2@gone', 'whoosh')], acts={'chutki': [('hop', 'c1')], 'rafiq': [('shake', 'r2', 0.5)]}),
    shot('street', 'x1 e18 e19 x2 x3 e20 x4 e21 wait:0.4', {'rafiq': (0.0, 5.2), 'kabir': (3.2, 5.0), 'chutki': (6.4, 4.4), 'mausa': (9.4, 5.6), 'pixel': (13.4, 4.0)}, None, props=[
        P(boxes_([ON, CA, GH]), (500, 760), 'start', anim='none', sfx='', then=[('x2', boxes_([CA, GH, ON])), ('x4', boxes_([CA, GH, ON], 0)), ('x4@one', boxes_([CA, GH, ON], 1)), ('x4@two', boxes_([CA, GH, ON], 2))]),
        P(A('label', 'shop.sort( )', 52, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 980), 'x1@sort', 'x3'), P(A('label', 'shop[2] = ?', 52, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 980), 'x3@number')],
        sfx=[('x2', 'whoosh'), ('x4', 'blip'), ('x4@one', 'blip'), ('x4@two', 'ding')], acts={'rafiq': [('hop', 'x4@i am')], 'chutki': [('hop', 'e21')]}),
    shot('street', 'n4 e22 e23 r3 wait:0.6', cast('rafiq kabir chutki jeebo'), 'home', props=[
        P(boxes_([CA, GH, ON]), (500, 740), 'start', anim='none', sfx='', then=[('r3@jalebi', boxes_([CA, GH, ON, JA], 3))]), P(swarm(['cloud'], [(-60, 560), (500, 640), (1140, 520)], 12, 90, 0.6, 1.8, 30), (0, 0), 'n4', 'e23', sfx='whoosh'), P(A('row', [A('icon', 'tick', 90)] * 4, 60), (500, 940), 'e23@ticked', 'r3', sfx='ding'),
        P(burst(('heart', 'jalebi'), (500, 780)), (0, 0), 'r3@for you', sfx='sparkle')], acts={'chutki': [('hop', 'r3@for you')]}),
    shot('street_night', 'e24 e25', {'rafiq': (0.2, 5.2), 'lady': (3.6, 5.6), 'man': (6.8, 5.8), 'mausa': (10.6, 5.6)}, None, props=[
        P(A('row', [A('icon', 'candle', 110)] * 6), (500, 660), 'e24@glowing', bob=6), P(A('row', [A('icon', 'onion', 110)] * 3), (500, 840), 'e24@onions', 'e25'),
        P(A('row', [A('icon', 'jalebi', 170), A('icon', 'jalebi', 170)], 40), (500, 860), 'e25@number')], acts={'mausa': [('hop', 'e25@so is')]}),
    words('e26 e27 e28'),
    now_you_try('e29 e30 e31', 'kabir chutki mausa', [
        P(boxes_([('ball', 'ball'), ('horse', 'horse'), ('gift', 'box'), ('tv', 'robot'), ('coin', 'coin')], num=False), (480, 800), 'e29@five', then=[('e29@number them', boxes_([('ball', 'ball'), ('horse', 'horse'), ('gift', 'box'), ('tv', 'robot'), ('coin', 'coin')])), ('e30', boxes_([('ball', 'ball'), ('horse', 'horse'), ('gift', 'box'), ('tv', 'robot'), ('coin', 'coin')], 3))])], acts={'chutki': [('hop', 'e30')]}),
    ending({'chutki': (1.6, 5.4), 'kabir': (5.6, 5.8), 'pixel': (10.6, 5.0)}, [
        P(A('tag', 'heart', 'he helped someone', 180, ts=44), (500, 720), 'nh@he helped', 'end', bob=8), P(A('tag', 'house', 'what could you solve?', 150, ts=40), (500, 980), 'nh@small problem', 'end')]),
]
