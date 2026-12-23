"""Intermediate 10 "Who Owns Chutki's Peacock?": copyright, credit, free licences. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, ending, burst

ID = 'cmp20'
TITLE = "Who Owns Chutki's Peacock?"
SEASON_LINE = 'Intermediate \u00b7 Episode 10'
SOURCE = ['From the textbook', 'Class 6 to 8 Computer books, Copyright and Credit', 'Asking first, and free licences']
WORDS = [('Copyright', 'what you make is yours from that moment'), ('Credit', 'saying who made it'), ('Creative Commons', 'work that says: please share me')]
NUGGET = 'Ask first,\nand say who made it.'

GANG = {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'mausa': (7.4, 5.4), 'pixel': (12.0, 4.2)}
CROWD = {'chutki': (0.4, 4.0), 'lady': (3.6, 5.6), 'golu': (7.0, 4.4), 'man': (10.4, 5.6)}
SHOTS = [
    shot('street', 'n1 c1 n2 cz wait:0.5', CROWD, 'arrival', props=[
        P(A('banner', '', 430), (500, 780), 'n1@banner', anim='drop', then=[('n2@name', A('banner', 'Golu', 430))]), P(A('row', [A('label', 'clap', 44)] * 3), (500, 1100), 'cz@clapping', guard=False)],
        acts={'chutki': [('hop', 'c1'), ('hop', 'cz@nobody')], 'lady': [('hop', 'cz@clapping'), ('hop', 'cz@clapping+1')], 'man': [('hop', 'cz@clapping+0.2'), ('hop', 'cz@clapping+1.2')]}),
    *opening(),
    shot('meadow', 'p1 m1 k1 m2 wait:0.4', GANG, 'home', props=[
        P(A('card', 'peacock.png', ['made by: Chutki', 'saved: last week'], 'blue', size=44), (500, 720), 'p1@file', 'm1', then=[('p1@saved', A('card', 'peacock.png', ['made by: Chutki', 'saved: last week'], 'blue', 1, 44))]),
        P(A('tag', 'peacock', 'mine!', 230, ts=48), (330, 740), 'm1', 'm2'), P(A('label', 'COPYRIGHT', 50, (60, 40, 20), (255, 214, 80, 250), 'pix'), (560, 960), 'm1@copyright', 'm2', sfx='ding'),
        P(A('card', '', ['1. Ask me first', '2. Say who made it'], 'paper', size=54, marks=['tick', 'tick']), (500, 760), 'm2')]),
    shot('street', 'n3 c2 n4 k2 n5 c3 wait:0.8', {'chutki': (0.4, 4.2), 'golu': (4.0, 4.4), 'kabir': (7.4, 5.0), 'lady': (10.8, 5.6)}, 'tour', poster='n5.end', props=[
        P(A('banner', 'Golu', 430), (500, 780), 'start', anim='none', sfx='', then=[('n5@new name', A('banner', '', 430)), ('n5@big', A('banner', 'Chutki', 430))]),
        P(A('label', 'free?', 56, (60, 40, 20), (255, 214, 80, 250)), (800, 620), 'n4@free', 'n5', then=[('k2', A('label', 'not free!', 56, (255, 255, 255), (210, 60, 60, 250)))], guard=False), P(burst(('heart', 'star'), (500, 780)), (0, 0), 'n5@clapped', sfx='sparkle')],
        acts={'golu': [('shake', 'n4', 0.8), ('hop', 'n5@climbed')], 'lady': [('hop', 'n5@clapped')], 'chutki': [('hop', 'c3')]}, sfx=[('n5@new name', 'whoosh')]),
    shot('meadow', 'x1 x2 x3 x4 wait:0.5', GANG, None, props=[
        P(A('card', 'YOU CAN USE', ['things you made'], 'board', size=46, marks=['tick'], w=660), (500, 700), 'x2+0.2', 'x3', then=[('x2@asked for', A('card', 'YOU CAN USE', ['things you made', 'things you asked for'], 'board', size=46, marks=['tick'] * 2, w=660)), ('x2@free licence', A('card', 'YOU CAN USE', ['things you made', 'things you asked for', 'a free licence (CC)'], 'board', size=46, marks=['tick'] * 3, w=660))]),
        P(A('card', 'MY PROJECT', ['Picture: a peacock', 'Made by: Chutki'], 'paper', 1, 50), (500, 720), 'x3', then=[]), P(A('label', 'CREDIT', 56, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 940), 'x4@credit', sfx='ding'), P('coin', (790, 940), 'x4@costs', then=[('x4@nothing', A('over', A('icon', 'coin', 160), A('icon', 'cross', 170)))], scale=0.8)]),
    words(),
    ending({'chutki': (1.6, 5.4), 'golu': (5.6, 5.4), 'pixel': (10.6, 5.0)}, [
        P(A('row', [A('icon', 'peacock', 210), A('icon', 'peacock', 210)], 60), (500, 760), 'nh+1', 'end', bob=6), P(A('label', 'I see you', 56), (500, 960), 'nh@i see you', 'end')]),
]
