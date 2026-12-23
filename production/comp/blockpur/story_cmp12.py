"""Intermediate 2 "How Does a Message Reach Nani?": packets, routers and the internet. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending, burst, swarm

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
    shot('shop', 'c1 e01 e02 n1 c2 e03', SHOP, 'shop', props=[
        P(A('phone', ['Happy birthday', 'Nani!'], 'To: Nani', 'SEND', body=A('icon', 'note', 110)), (700, 660), 'c1+0.4', 'n1@pieces', scale=0.76),
        P('heart', (300, 640), 'e01@heart', 'n1', bob=12), P('note', (420, 560), 'e01@sang', 'n1', bob=16),
        P(swarm(['note', 'parcel'], [(700, 640), (300, 520), (450, 950)], 24, 60, 0.05, 1.3, 60), (0, 0), 'n1@broke', sfx='crumble'),
        P(A('row', [A('icon', 'note', 90)] * 5), 'screen', 'start')]),
    shot('river', 'cz e04 wait:0.9', {'kabir': (1.0, 4.6), 'chutki': (5.0, 4.0)}, 'mystery', props=[
        P(A('packet', 5, 130), (520, 560), 'cz@one piece', move=[('cz@falling', (610, 900), 0.8), ('e04', (720, 930), 1.6), ('wait', (820, 970), 1.0)], sway=16),
        P(A('icon', 'drop', 80), (560, 880), 'cz@falling+0.7', 'e04'), P(A('icon', 'drop', 60), (680, 860), 'cz@falling+0.8', 'e04')],
        acts={'chutki': [('hop', 'cz@falling')]}, sfx=[('cz@falling+0.7', 'whoosh')]),
    *opening(),
    shot('shop', 'e05', SHOP, None, props=[
        P(A('row', [A('icon', 'note', 90)] * 5), 'screen', 'start'), P(burst(('star', 'note'), (500, 900)), (0, 0), 'e05@whoosh')], sfx=[('e05@whoosh', 'whoosh')]),
    shot('river', 'n2 p1 e06', {'kabir': (0.6, 4.6), 'chutki': (4.6, 4.0), 'pixel': (10.6, 3.6)}, 'tour', props=[
        P(swarm([A('packet', 1, 92), A('packet', 4, 92), A('packet', 7, 92)], R1, 40, 92, 1.5, 2.6, 6), (0, 0), 'n2@parcels'),
        P(swarm([A('packet', 2, 92), A('packet', 3, 92), A('packet', 8, 92)], R2, 40, 92, 1.3, 2.2, 6), (0, 0), 'n2@racing'),
        P(swarm([A('packet', 6, 92), A('packet', 9, 92)], R3, 40, 92, 1.7, 2.8, 6), (0, 0), 'n2@every')]),
    shot('meadow', 'e07 e08 e09', cast('kabir chutki mausa pixel'), None, props=[
        P(A('label', 'ONE GIANT BUS', 60, (255, 255, 255), (210, 60, 60, 250), 'pix', (60, 40), 8), (500, 700), 'e07@giant bus', 'e08@little', sfx='thunk', anim='left'),
        P(swarm([A('tag', 'parcel', 'rickshaw', 90)], [(960, 1020), (520, 640), (-80, 980)], 40, 120, 0.55, 3.4, 14), (0, 0), 'e08@little')],
        acts={'pixel': [('hop', 'e09')]}),
    shot('river', 'c3 e10', {'kabir': (0.6, 4.6), 'chutki': (4.6, 4.0), 'pixel': (10.6, 3.6)}, None, props=[
        P(swarm([A('packet', 1, 92), A('packet', 4, 92), A('packet', 7, 92)], R1, 30, 92, 1.5, 2.6, 6), (0, 0), 'start'),
        P(swarm([A('packet', 2, 92), A('packet', 3, 92), A('packet', 8, 92)], R2, 30, 92, 1.3, 2.2, 6), (0, 0), 'start'),
        P(swarm([A('packet', 6, 92), A('packet', 9, 92)], R3, 30, 92, 1.7, 2.8, 6), (0, 0), 'start')], acts={'chutki': [('hop', 'c3')]}),
    shot('meadow', 'p2 e11 k1 e12 e13', {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'jeebo': (7.6, 5.0), 'pixel': (12.2, 4.2)}, None, props=[
        P(A('packet', 22, 380, 'TO: NANI'), (480, 780), 'p2@label', 'k1', then=[('p2@number', A('packet', 22, 380, 'TO: NANI', True)), ('e11@number seven', A('packet', 7, 380, 'TO: NANI', True))]),
        P(A('row', [A('packet', i, 128) for i in (3, 1, 4, 2)]), (490, 760), 'k1', then=[('k1@order', A('row', [A('packet', i, 128, 'NANI', True) for i in (1, 2, 3, 4)]))]),
        P(A('icon', 'book', 190), (490, 980), 'e13@book', bob=8)]),
    shot('meadow', 'x1 x2 x3 x4 wait:0.6', {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'jeebo': (7.6, 5.0), 'pixel': (12.2, 4.2)}, 'game', props=[
        P(A('card', 'ROUTER', ['Nani: this way'], 'blue', 0, 44, marks=['gear']), (500, 640), 'x1@router', 'x4'),
        P(A('packet', 2, 120), (180, 860), 'x1@reads', 'x4', anim='left', move=[('x1@points', (480, 860), 0.9), ('x3@next', (800, 880), 0.8)]),
        P(A('label', 'ROAD CLOSED', 40, (255, 255, 255), (210, 60, 60, 245)), (500, 1020), 'x2@closed', 'x4'),
        P(A('label', 'use the next road', 40, (255, 255, 255), (60, 160, 90, 245)), (690, 1020), 'x3@next', 'x4'),
        P(lambda img, t, u, c: net(img, t, u), (0, 0), 'x4')]),
    shot('meadow', 'e14 e15 e16 e17', cast('kabir chutki mausa pixel'), 'tour', props=[
        P(A('tag', 'tv', 'phone tower', 210), (250, 700), 'e14@tower', None), P(A('icon', 'bulb', 90), (250, 545), 'e14@blinking', bob=6),
        P(swarm([A('packet', 5, 84), 'note'], [(300, 640), (560, 560), (820, 700)], 60, 84, 0.7, 2.2, 10), (0, 0), 'e15@through'),
        P(A('label', '~ ~ ~  under the sea  ~ ~ ~', 44, (220, 245, 255), (40, 100, 200, 250), 'fred', (18, 60)), (520, 980), 'e15@under'),
        P(A('icon', 'worm', 100), (330, 885), 'e16@fish', 'e17', move=[('e16@fish', (760, 885), 3.0)], bob=10)], acts={'chutki': [('hop', 'e16')]}),
    shot('street', 'n3 j1 e18 c4 e19 p3 e20 e21 n4 e22 e23 wait:0.5', {'nani': (0.2, 5.0), 'chutki': (3.4, 4.2), 'kabir': (6.4, 5.0), 'jeebo': (9.6, 5.0), 'pixel': (13.2, 4.0)}, 'quiz', poster='j1+1', props=[
        P(A('packet', i, 122), (200 + (i - 1) * 150, 760), f'n3@{w}', anim='drop') for i, w in ((1, 'one,'), (2, 'two,'), (3, 'three,'), (4, 'four...'))] + [
        P(A('label', '5?', 48, (60, 40, 20), (255, 214, 80, 250), 'pix'), (806, 765), 'n3@gap', 'n4@five', bob=6),
        P(A('card', '', ['Number 5, once more, please!'], 'phone', size=42), (500, 960), 'p3@number', 'e21'),
        P(A('tag', 'phone', 'the first copy is safe', 150), (500, 980), 'e21@first copy', 'n4'),
        P(A('packet', 5, 122, 'NANI', True), (800, 760), 'n4@five', anim='right', sfx='whoosh'),
        P(A('label', '100 of 100', 64, (60, 40, 20), (255, 214, 80, 250), 'pix'), (400, 960), 'e22@one hundred'), P(A('icon', 'tick', 100), (400, 1080), 'wait', sfx='ding')], acts={'chutki': [('hop', 'c4')]}),
    shot('meadow', 'n5 e24 wait:1.0', {'nani': (6.0, 5.0)}, 'home', props=[
        P(A('phone', ['from Chutki'], 'PLAY', body=A('icon', 'note', 130)), (300, 740), 'n5+0.4'),
        P(swarm(['note', 'heart'], [(400, 900), (640, 700), (560, 480)], 60, 80, 0.4, 2.2, 30), (0, 0), 'n5@play')], acts={'nani': [('hop', 'e24@heart')]}),
    shot('meadow', 'e25 e26 e27 wait:0.5', cast('kabir chutki mausa'), None, props=[
        P(A('packet', 1, 130), (250, 640), 'e25@one', 'e27', anim='drop'), P(A('packet', 2, 130), (430, 640), 'e25@two', 'e27', anim='drop'), P(A('packet', 3, 130), (610, 640), 'e25@three', 'e27', anim='drop'),
        P(A('phone', ['Come soon, my', 'little singing bird.'], 'From: Nani', '', body=A('icon', 'heart', 120)), (500, 800), 'e27')], acts={'chutki': [('hop', 'e25')]}),
    words('e28 e29 e30'),
    now_you_try('e31 e32 e33', 'kabir chutki mausa', [
        P(A('card', '', ['Dear Dadi, I lost', 'a tooth today!'], 'paper', size=50), (500, 860), 'e31@write', 'e31@cut'),
        P(A('row', [A('packet', q, 104) for q in (1, 2, 3, 4, 5, 6)], 8), (500, 860), 'e31@cut', then=[('e31@mix', A('row', [A('packet', q, 104) for q in (4, 1, 6, 3, 5, 2)], 8)),
          ('e32@hide', A('row', [A('packet', q, 104) for q in (4, 1, 6, 3, 2)], 8))])], acts={'chutki': [('hop', 'e32')]}),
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
