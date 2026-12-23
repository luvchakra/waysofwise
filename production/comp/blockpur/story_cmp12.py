"""Intermediate 2 "How Does a Message Reach Nani?": packets, routers and the internet. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, ending, swarm

ID = 'cmp12'
TITLE = 'How Does a Message Reach Nani?'
SEASON_LINE = 'Intermediate \u00b7 Episode 2'
SOURCE = ['From the textbook', 'Class 6 to 8 Computer books, The Internet and Networks', 'Packets, routers and addresses']
WORDS = [('Packet', 'a small numbered piece of a big message'), ('Router', 'reads the label and points the way'),
         ('Internet', 'many computers, all joined together')]
NUGGET = 'Big messages travel\nin small, numbered pieces.'

SHOP = {'kabir': (722, 1530, 1.0), 'chutki': (450, 1550, 1.0), 'mausa': (212, 1162, 0.78)}
R1, R2, R3 = [(150, 1120), (180, 900), (330, 640), (470, 560)], [(500, 1130), (520, 880), (520, 600)], [(860, 1120), (840, 900), (680, 640), (570, 560)]
SHOTS = [
    shot('shop', 'c1 n1 c2', SHOP, 'shop', props=[
        P(A('phone', ['Happy birthday', 'Nani!'], 'To: Nani', 'SEND', body=A('icon', 'note', 110)), (700, 660), 'c1+0.4', 'n1@pieces', scale=0.76),
        P(swarm(['note', 'parcel'], [(700, 640), (300, 520), (450, 950)], 24, 60, 0.05, 1.3, 60), (0, 0), 'n1@broke', sfx='crumble'),
        P(A('row', [A('icon', 'note', 90)] * 5), 'screen', 'start')]),
    shot('river', 'cz wait:1.4', {'kabir': (1.0, 4.6), 'chutki': (5.0, 4.0)}, 'mystery', props=[
        P(A('packet', 5, 130), (520, 560), 'cz@one piece', move=[('cz@falling', (610, 900), 0.8), ('wait', (800, 960), 1.4)], sway=16),
        P(A('icon', 'drop', 80), (560, 880), 'cz@falling+0.7', 'wait+0.6'), P(A('icon', 'drop', 60), (680, 860), 'cz@falling+0.8', 'wait+0.6')],
        acts={'chutki': [('hop', 'cz@falling')]}, sfx=[('cz@falling+0.7', 'whoosh')]),
    *opening(),
    shot('river', 'n2 p1 c3 p2 k1 wait:0.5', {'kabir': (0.6, 4.6), 'chutki': (4.6, 4.0), 'pixel': (10.6, 3.6)}, 'tour', props=[
        P(swarm([A('packet', 1, 92), A('packet', 4, 92), A('packet', 7, 92)], R1, 30, 92, 1.5, 2.6, 6), (0, 0), 'n2@parcels', 'p2'),
        P(swarm([A('packet', 2, 92), A('packet', 3, 92), A('packet', 8, 92)], R2, 30, 92, 1.3, 2.2, 6), (0, 0), 'n2@racing', 'p2'),
        P(swarm([A('packet', 6, 92), A('packet', 9, 92)], R3, 30, 92, 1.7, 2.8, 6), (0, 0), 'n2@every', 'p2'),
        P(A('packet', 7, 380, 'TO: NANI'), (480, 780), 'p2@label', 'k1', then=[('p2@number', A('packet', 7, 380, 'TO: NANI', True))]),
        P(A('row', [A('packet', i, 128) for i in (3, 1, 4, 2)]), (490, 760), 'k1', then=[('k1@order', A('row', [A('packet', i, 128, 'NANI', True) for i in (1, 2, 3, 4)]))])]),
    shot('meadow', 'x1 x2 x3 x4 wait:0.6', {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'jeebo': (7.6, 5.0), 'pixel': (12.2, 4.2)}, 'game', props=[
        P(A('card', 'ROUTER', ['Nani: this way'], 'blue', 0, 44, marks=['gear']), (500, 640), 'x1@router', 'x4'),
        P(A('packet', 2, 120), (180, 860), 'x1@reads', 'x4', anim='left', move=[('x1@points', (480, 860), 0.9), ('x3@next', (800, 880), 0.8)]),
        P(A('label', 'ROAD CLOSED', 40, (255, 255, 255), (210, 60, 60, 245)), (500, 1020), 'x2@closed', 'x4'),
        P(A('label', 'use the next road', 40, (255, 255, 255), (60, 160, 90, 245)), (690, 1020), 'x3@next', 'x4'),
        P(lambda img, t, u, c: net(img, t, u), (0, 0), 'x4')]),
    shot('street', 'n3 j1 c4 p3 n4 wait:0.5', {'nani': (0.6, 5.0), 'chutki': (4.4, 4.2), 'jeebo': (8.0, 5.0), 'pixel': (12.6, 4.2)}, 'quiz', poster='j1+1', props=[
        P(A('packet', i, 122), (200 + (i - 1) * 150, 760), f'n3@{w}', anim='drop') for i, w in ((1, 'one,'), (2, 'two,'), (3, 'three,'), (4, 'four...'))] + [
        P(A('label', '5?', 48, (60, 40, 20), (255, 214, 80, 250), 'pix'), (806, 765), 'n3@gap', 'n4@five', bob=6),
        P(A('card', '', ['Number 5, once more, please!'], 'phone', size=42), (500, 960), 'p3@number', 'n4'),
        P(A('packet', 5, 122, 'NANI', True), (800, 760), 'n4@five', anim='right', sfx='whoosh'),
        P(A('icon', 'tick', 100), (500, 960), 'wait', sfx='ding')], acts={'chutki': [('hop', 'c4')]}),
    shot('meadow', 'n5 wait:1.0', {'nani': (6.0, 5.0)}, 'home', props=[
        P(A('phone', ['from Chutki'], 'PLAY', body=A('icon', 'note', 130)), (300, 740), 'n5+0.4'),
        P(swarm(['note', 'heart'], [(400, 900), (640, 700), (560, 480)], 20, 80, 0.4, 2.2, 30), (0, 0), 'n5@play')]),
    words(),
    ending({'chutki': (1.6, 5.4), 'mausa': (5.6, 6.4), 'pixel': (10.6, 5.0)}, [
        P(A('icon', 'phone', 190), (330, 760), 'nh@voice', 'end', bob=8), P(A('icon', 'heart', 150), (500, 760), 'nh@hear her', 'end', bob=12),
        P(A('person', 'nani', 1.0), (690, 760), 'nh@far away', 'end')]),
]


def net(img, t, u):
    """Many little computers joined by roads: a net."""
    import math
    import icons
    from PIL import ImageDraw
    pts = [(200, 600), (500, 540), (790, 610), (300, 820), (560, 780), (820, 860), (180, 1010), (480, 1010), (720, 1050)]
    d = ImageDraw.Draw(img)
    links = [(0, 1), (1, 2), (0, 3), (1, 4), (2, 5), (3, 4), (4, 5), (3, 6), (4, 7), (6, 7), (7, 8), (5, 8), (1, 3), (4, 8)]
    for i, (a, b) in enumerate(links):
        if u < i * 0.12:
            continue
        d.line([pts[a], pts[b]], fill=(255, 244, 190, 255), width=9)
        q = (t * 0.7 + i * 0.3) % 1
        x, y = pts[a][0] + (pts[b][0] - pts[a][0]) * q, pts[a][1] + (pts[b][1] - pts[a][1]) * q
        d.rectangle([x - 12, y - 12, x + 12, y + 12], fill=(214, 163, 92, 255), outline=(60, 40, 30, 255), width=3)
    for i, (x, y) in enumerate(pts):
        im = icons.get('laptop' if i % 3 else 'phone', 96)
        img.alpha_composite(im, (x - 48, y - 48))
