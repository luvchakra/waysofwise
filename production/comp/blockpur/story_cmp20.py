"""Intermediate 10 "Who Owns Chutki's Peacock?": copyright, credit, free licences. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending, burst

ID = 'cmp20'
TITLE = "Who Owns Chutki's Peacock?"
SEASON_LINE = 'Intermediate \u00b7 Episode 10'
SOURCE = ['From the textbook', 'Class 6 to 8 Computer books, Copyright and Credit', 'Asking first, and free licences']
WORDS = [('Copyright', 'what you make is yours from that moment'), ('Credit', 'saying who made it'), ('Creative Commons', 'work that says: please share me')]
NUGGET = 'Ask first,\nand say who made it.'

GANG = {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'mausa': (7.4, 5.4), 'pixel': (12.0, 4.2)}
CROWD = {'chutki': (0.4, 4.0), 'lady': (3.6, 5.6), 'golu': (7.0, 4.4), 'man': (10.4, 5.6)}
SHOTS = [
    shot('street', 'n1 e01 c1 e02', {'chutki': (1.0, 4.2), 'mausa': (5.4, 5.6)}, 'arrival', props=[
        P(A('banner', '', 430), (500, 780), 'n1@banner', anim='drop'), P(A('label', 'too long!', 40, (60, 40, 20), (255, 214, 80, 250)), (770, 600), 'e01@too long', 'c1')], acts={'chutki': [('hop', 'c1')]}),
    shot('street', 'n2 e03 e04 cz wait:0.5', CROWD, None, props=[
        P(A('banner', '', 430), (500, 780), 'start', anim='none', sfx='', then=[('n2@name', A('banner', 'Golu', 430))]), P(A('row', [A('label', 'clap', 44)] * 3), (500, 1100), 'cz@clapping', guard=False), P(A('person', 'kabir', 0.9), (850, 960), 'e03', 'e04', guard=False)],
        acts={'golu': [('hop', 'e04@waving')], 'chutki': [('hop', 'cz@nobody')], 'lady': [('hop', 'cz@clapping'), ('hop', 'cz@clapping+1')], 'man': [('hop', 'cz@clapping+0.2'), ('hop', 'cz@clapping+1.2')]}),
    *opening(),
    shot('meadow', 'e05 p1 e06 e07 m1 e08 e09', GANG, 'home', props=[
        P(A('card', 'peacock.png', ['made by: Chutki', 'saved: last week'], 'blue', size=44), (500, 720), 'p1@file', 'm1', then=[('p1@saved', A('card', 'peacock.png', ['made by: Chutki', 'saved: last week'], 'blue', 1, 44)), ('e06@layer', A('card', 'peacock.png', ['made by: Chutki', 'saved: last week', 'layer 1: beak', 'layer 2: crown', 'layer 3: feather'], 'blue', 1, 40))]),
        P(A('tag', 'peacock', 'mine!', 230, ts=48), (330, 740), 'm1'), P(A('tag', 'note', 'bath song', 170), (720, 740), 'e09@song', bob=8), P(A('label', 'COPYRIGHT', 50, (60, 40, 20), (255, 214, 80, 250), 'pix'), (560, 960), 'm1@copyright', sfx='ding')]),
    shot('meadow', 'k1 m2 e10 e11 e12', cast('kabir chutki mausa jeebo'), None, props=[
        P(A('card', '', ['1. Ask me first', '2. Say who made it'], 'paper', size=54, marks=['tick', 'tick']), (500, 760), 'm2')], acts={'jeebo': [('hop', 'e11')], 'chutki': [('hop', 'e12')]}),
    shot('street', 'n3 c2 e13 n4 e14 k2 e15 e16 n5 e17 c3 wait:0.4', {'chutki': (0.4, 4.2), 'golu': (4.0, 4.4), 'kabir': (7.4, 5.0), 'lady': (10.8, 5.6)}, 'tour', poster='n5.end', props=[
        P(A('banner', 'Golu', 430), (500, 780), 'start', anim='none', sfx='', then=[('n5@new name', A('banner', '', 430)), ('n5@big', A('banner', 'Chutki', 430))]),
        P(A('label', 'free?', 56, (60, 40, 20), (255, 214, 80, 250)), (800, 620), 'n4@free', 'n5', then=[('e14', A('icon', 'drop', 80)), ('k2', A('label', 'not free!', 56, (255, 255, 255), (210, 60, 60, 250)))], guard=False), P(burst(('heart', 'star'), (500, 780)), (0, 0), 'n5@clapped', sfx='sparkle')],
        acts={'golu': [('shake', 'n4', 0.8), ('hop', 'e16'), ('hop', 'n5@climbed')], 'lady': [('hop', 'n5@clapped')], 'chutki': [('hop', 'c3')]}, sfx=[('n5@new name', 'whoosh')]),
    shot('meadow', 'e18 e19 e20', {'chutki': (0.8, 4.4), 'golu': (4.8, 4.6), 'jeebo': (9.0, 5.0)}, 'home', props=[
        P(A('icon', 'drop', 190), (270, 720), 'e18@a drop'), P(A('icon', 'peacock', 290), (640, 720), 'e18@a tail', bob=6), P(A('label', '9 legs!', 50, (60, 40, 20), (255, 214, 80, 250)), (640, 930), 'e20@nine')], acts={'chutki': [('hop', 'e19')], 'jeebo': [('hop', 'e20')]}),
    shot('meadow', 'x1 e21 x2 e22 e23 e24', GANG, None, props=[
        P(A('label', 'TIGER by Monday!', 56, (60, 40, 20), (255, 214, 80, 250)), (500, 740), 'e21@tiger', 'x2'),
        P(A('card', 'YOU CAN USE', ['things you made'], 'board', size=46, marks=['tick'], w=660), (500, 700), 'x2+0.2', 'e23', then=[('x2@asked for', A('card', 'YOU CAN USE', ['things you made', 'things you asked for'], 'board', size=46, marks=['tick'] * 2, w=660)), ('x2@free licence', A('card', 'YOU CAN USE', ['things you made', 'things you asked for', 'a free licence (CC)'], 'board', size=46, marks=['tick'] * 3, w=660))]),
        P(A('browser', 'picture search', A('label', 'filter: CC', 60, (60, 40, 20), (255, 214, 80, 255)), 640, 330), (500, 740), 'e23@when', 'e24'), P(A('row', [A('icon', 'note', 170), A('icon', 'book', 170), A('icon', 'laptop', 170)], 30), (500, 740), 'e24')]),
    shot('meadow', 'x3 x4 e25 wait:0.3', {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'mausa': (7.2, 5.6), 'jeebo': (10.8, 5.0)}, None, props=[
        P(A('card', 'MY PROJECT', ['Picture: a tiger', 'Made by: Meera'], 'paper', 1, 50), (500, 720), 'x3'), P(A('label', 'CREDIT', 56, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 940), 'x4@credit', sfx='ding'), P('coin', (790, 940), 'x4@costs', then=[('x4@nothing', A('over', A('icon', 'coin', 160), A('icon', 'cross', 170)))], scale=0.8)], acts={'jeebo': [('hop', 'e25')]}),
    shot('street', 'e26 wait:0.6', {'chutki': (2.4, 4.4), 'golu': (8.0, 4.4)}, 'home', props=[
        P(A('banner', 'Chutki', 330), (290, 780), 'e26@two banners', anim='drop'), P(A('banner', 'Golu', 330), (710, 780), 'e26@other one', anim='drop')], acts={'golu': [('hop', 'e26@golu')], 'chutki': [('hop', 'e26@golu')]}),
    words('e27 e28 e29'),
    now_you_try('e30 e31 e32', 'kabir chutki mausa', [
        P('peacock', (500, 850), 'e30@draw', scale=1.4), P(A('label', 'Meena, 23 Dec', 42, (60, 60, 110), (255, 255, 255, 250)), (680, 1010), 'e30@sign it', then=[('e31@after', A('label', 'after Chutki', 42, (60, 60, 110), (255, 255, 255, 250)))])]),
    ending({'chutki': (1.6, 5.4), 'golu': (5.6, 5.4), 'pixel': (10.6, 5.0)}, [
        P(A('row', [A('icon', 'peacock', 210), A('icon', 'peacock', 210)], 60), (500, 760), 'nh+1', 'end', bob=6), P(A('label', 'I see you', 56), (500, 960), 'nh@i see you', 'end')]),
]
