"""Advanced 3 "Chacha's Flying Shopping List": Python lists. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, ending, swarm, burst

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
    shot('street', 'n1 r1', {'rafiq': (5.0, 5.2)}, 'shop', props=[
        P(A('row', [A('icon', 'scrap', 110)] * 6, 4), (500, 640), 'n1@fifty'), P(A('row', [A('icon', 'scrap', 110)] * 6, 4), (500, 760), 'n1@little'),
        P(A('tag', 'sugar', 'sugar', 130), (240, 940), 'r1@sugar'), P(A('tag', 'candle', 'candles', 130), (500, 940), 'r1@candles'), P(A('tag', 'ghee', '???', 130), (760, 940), 'r1@ghee')], acts={'rafiq': [('shake', 'r1@somewhere', 0.6)]}),
    shot('street', 'n2 cz wait:0.9', {'rafiq': (5.0, 5.2)}, 'mystery', tint=[(None, (0, 0, 0, 0)), ('n2@wind', (70, 90, 130, 80))], props=[
        P(swarm(['scrap'], [(-60, 980), (330, 760), (620, 860), (1140, 540)], 50, 90, 0.07, 1.5, 70), (0, 0), 'n2@wind', sfx='whoosh')], acts={'rafiq': [('hop', 'cz'), ('tilt', 'n2@wind', 8)]}, sfx=[('cz', 'whoosh')]),
    *opening(),
    shot('street', 'n3 k1 p1', GANG, 'home', props=[
        P(A('over', A('icon', 'scrap', 260), A('label', 'onions', 46, (40, 40, 66), (255, 255, 255, 0))), (500, 760), 'n3@one scrap', 'p1'),
        P(A('code', ('shop = ["onions"]',), title='list.py'), (500, 640), 'p1'), P(A('label', '.append( )', 56, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 860), 'p1@append')]),
    shot('street', 'c1 r2 k2 c2 p2', GANG, 'game', poster='c1.end', props=[
        P(boxes_([ON]), (500, 760), 'start', anim='none', sfx='', then=[('c1+0.3', boxes_([ON, SU])), ('c1@append candles', boxes_([ON, SU, CA])), ('c1@append ghee', boxes_([ON, SU, CA, GH])), ('k2@gone', boxes_([ON, CA, GH])), ('c2@number', boxes_([ON, CA, GH], 0))]),
        P('cross', (425, 730), 'k2@remove', 'k2@gone', sfx='thunk', guard=False), P(A('label', 'len(shop) = 3', 52, (190, 255, 190), (24, 74, 50, 250), 'pix'), (500, 980), 'k2@three', 'c2'), P(A('label', '0, 1, 2 ...', 60, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 980), 'p2')],
        sfx=[('c1+0.3', 'pop'), ('c1@append candles', 'pop'), ('c1@append ghee', 'pop'), ('k2@gone', 'whoosh')], acts={'chutki': [('hop', 'c1')], 'rafiq': [('shake', 'r2', 0.5)]}),
    shot('street', 'x1 x2 x3 x4 wait:0.5', GANG, None, props=[
        P(boxes_([ON, CA, GH]), (500, 760), 'start', anim='none', sfx='', then=[('x2', boxes_([CA, GH, ON])), ('x4', boxes_([CA, GH, ON], 0)), ('x4@one', boxes_([CA, GH, ON], 1)), ('x4@two', boxes_([CA, GH, ON], 2))]),
        P(A('label', 'shop.sort( )', 52, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 980), 'x1@sort', 'x3'), P(A('label', 'shop[2] = ?', 52, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 980), 'x3@number')],
        sfx=[('x2', 'whoosh'), ('x4', 'blip'), ('x4@one', 'blip'), ('x4@two', 'ding')], acts={'rafiq': [('hop', 'x4@i am')]}),
    shot('street', 'n4 r3 wait:0.8', {'rafiq': (1.0, 5.2), 'kabir': (5.0, 5.0), 'chutki': (9.0, 4.4)}, 'home', props=[
        P(boxes_([CA, GH, ON]), (500, 740), 'start', anim='none', sfx='', then=[('r3@jalebi', boxes_([CA, GH, ON, JA], 3))]), P(swarm(['cloud'], [(-60, 560), (500, 640), (1140, 520)], 5, 90, 0.4, 1.8, 30), (0, 0), 'n4', sfx='whoosh'),
        P(burst(('heart', 'jalebi'), (500, 780)), (0, 0), 'r3@for you', sfx='sparkle')], acts={'chutki': [('hop', 'r3@for you')]}),
    words(),
    ending({'chutki': (1.6, 5.4), 'kabir': (5.6, 5.8), 'pixel': (10.6, 5.0)}, [
        P(A('tag', 'heart', 'he helped someone', 180, ts=44), (500, 720), 'nh@he helped', 'end', bob=8), P(A('tag', 'house', 'what could you solve?', 150, ts=40), (500, 980), 'nh@small problem', 'end')]),
]
