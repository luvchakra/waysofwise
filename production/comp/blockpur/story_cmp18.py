"""Intermediate 8 "Who Swapped the Mango Labels?": training data, testing, accuracy. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending, burst

ID = 'cmp18'
TITLE = 'Who Swapped the Mango Labels?'
SEASON_LINE = 'Intermediate \u00b7 Episode 8'
SOURCE = ['From the textbook', 'Class 6 to 8 AI and Computer books, Data and Labels', 'Training data, testing and accuracy']
WORDS = [('Training data', 'the examples a machine learns from'), ('Label', 'the name we give each example'), ('Accuracy', 'how many answers it gets right')]
NUGGET = 'Wrong labels in,\nwrong answers out.'

RIPE = lambda n, i='mango': A('tag', i, n, 160, ts=42, bg=(230, 130, 30, 250) if n == 'RIPE' else (70, 140, 60, 250))
GANG = {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'seekho': (7.4, 5.0), 'pixel': (12.6, 4.2)}
SHOTS = [
    shot('yard', 'n1 e01 e02 c1 e03', {'mausa': (0.2, 5.4), 'chutki': (3.4, 4.4), 'kabir': (6.6, 5.0), 'seekho': (10.2, 5.0)}, 'arrival', props=[
        P(A('tag', 'cup', 'aam ras', 170), (240, 680), 'n1@aam ras', 'n1@ripe here', bob=10), P(RIPE('RIPE'), (300, 760), 'n1@ripe here', then=[('c1@every', RIPE('RIPE'))]), P(RIPE('RAW', 'rawmango'), (700, 760), 'n1@raw there'), P(A('label', '200 mangoes!', 54, (60, 40, 20), (255, 214, 80, 250)), (500, 960), 'e02@two hundred', 'e03')], acts={'chutki': [('hop', 'c1')]}),
    shot('yard_night', 'n2 e04 e05 f1 e06 cz wait:0.8', {'jeebo': (0.6, 5.0), 'mausa': (4.4, 5.4), 'gadbad': (10.0, 7.6)}, 'gadbad', poster=None, enter={'gadbad': ('walk', 0)}, props=[
        P('mango', (300, 700), 'start', 'cz', anim='none', sfx=''), P('rawmango', (700, 700), 'start', 'cz', anim='none', sfx=''),
        P(A('label', 'RIPE', 46, (255, 255, 255), (230, 130, 30, 250)), (300, 840), 'start', 'cz', anim='none', sfx='', move=[('n2@swap', (700, 840), 0.5), ('n2@swap#2', (300, 840), 0.5), ('n2@swap#3', (700, 840), 0.5)]),
        P(A('label', 'RAW', 46, (255, 255, 255), (70, 140, 60, 250)), (700, 840), 'start', 'cz', anim='none', sfx='', move=[('n2@swap', (300, 840), 0.5), ('n2@swap#2', (700, 840), 0.5), ('n2@swap#3', (300, 840), 0.5)]),
        P(RIPE('RIPE', 'rawmango'), (440, 860), 'cz', then=[('cz@raw!', A('over', RIPE('RIPE', 'rawmango'), A('icon', 'cross', 170), 0, -30))]), P('drop', (640, 900), 'cz@raw!', scale=0.6)],
        acts={'mausa': [('hide', 'start'), ('show', 'e05'), ('hop', 'cz@raw!'), ('shake', 'cz@raw!', 1.0)], 'jeebo': [('hide', 'start'), ('show', 'e05')], 'gadbad': [('hop', 'e04@hee'), ('hide', 'e05')]}, tint=[(None, (0, 0, 0, 0)), ('e05', (255, 170, 90, 60))], sfx=[('n2@swap', 'whoosh'), ('n2@swap#2', 'whoosh'), ('n2@swap#3', 'whoosh'), ('cz@raw!', 'glitch')]),
    *opening(),
    shot('yard', 'e07 k1 e08 p1 e09', cast('mausa kabir chutki seekho pixel'), 'mystery', props=[
        P(RIPE('RIPE', 'rawmango'), (300, 700), 'k1+0.3'), P(RIPE('RAW', 'mango'), (700, 700), 'k1+0.3', sfx=''), P(A('label', 'wrong labels!', 50, (255, 255, 255), (210, 60, 60, 250)), (500, 900), 'p1@were wrong')], acts={'mausa': [('shake', 'e07', 1.0)], 'seekho': [('shake', 'k1', 0.8), ('tilt', 'e08', 8)]}),
    shot('yard', 'k2 e10 p2 e11 e12 e13', {'mausa': (0.2, 5.6), 'kabir': (3.2, 5.0), 'chutki': (6.4, 4.4), 'gadbad': (10.4, 7.6), 'pixel': (13.4, 4.0)}, None, props=[
        P(RIPE('RIPE', 'rawmango'), (300, 700), 'start', anim='none', sfx=''), P(RIPE('RAW', 'mango'), (700, 700), 'start', anim='none', sfx=''),
        P(A('label', 'TRAINING DATA', 50, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 940), 'p2@training', sfx='ding')], acts={'gadbad': [('hide', 'start'), ('show', 'e11@purple'), ('shake', 'e12', 0.8)], 'chutki': [('hop', 'e11')]}),
    shot('yard', 'n3 e14 c2 e15 e16 e17', GANG, 'game', props=[
        P(A('row', [RIPE('RIPE'), RIPE('RAW', 'rawmango')], 120), (500, 680), 'n3', 'c2'), P(A('row', [A('icon', 'tick', 100), A('icon', 'tick', 100)], 180), (500, 880), 'n3@twice', 'c2', sfx='ding'),
        P(A('icon', 'mango', 210), (260, 720), 'c2@big'), P(A('icon', 'mango', 110), (460, 740), 'c2@small'), P(RIPE('RIPE', 'rawmango'), (720, 720), 'c2@green'),
        P(A('label', 'all the different kinds', 52, (60, 40, 20), (255, 214, 80, 250)), (500, 960), 'e17@all the')], acts={'pixel': [('hop', 'e17')]}),
    shot('yard', 'k3 x1 x2 e18', cast('kabir mausa seekho pixel'), None, props=[
        P(A('tag', 'chest', 'hidden for the test', 220, ts=42), (500, 760), 'k3@mangoes'), P(A('icon', 'lock', 110), (740, 690), 'x1@hidden', 'x2'), P(A('card', 'EXAM', ['Answers:', 'A  C  B'], 'red', size=44), (770, 640), 'x2+0.3', scale=0.8, guard=False), P(A('card', 'EXAM', ['1. B', '2. D', '1. How?'], 'paper', 2, 44), (240, 700), 'e18@question', then=[], guard=False)]),
    shot('yard', 'n4 e19 c3 e20 e21 f2 m1 wait:0.6', cast('kabir chutki mausa seekho pixel'), 'quiz', poster='c3+1.2', props=[
        P(RIPE('RIPE'), (200, 680), 'n4@ripe', 'm1'), P(RIPE('RIPE'), (400, 680), 'n4@ripe#2', 'm1'), P(RIPE('RAW', 'rawmango'), (600, 680), 'n4@raw', 'm1'), P(RIPE('RIPE'), (800, 680), 'n4@ripe#3', 'm1'),
        P(A('label', '19 out of 20', 60), (500, 890), 'c3@nineteen', 'e21'), P(A('label', '95%', 80, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 1030), 'c3@ninety', 'e21', sfx='ding'), P(RIPE('RIPE', 'rawmango'), (500, 940), 'e21@this one', 'm1'),
        P(A('tag', 'cup', 'aam ras', 220, ts=46), (500, 760), 'm1'), P(burst(('heart', 'mango'), (500, 760)), (0, 0), 'm1@now', sfx='sparkle')], acts={'mausa': [('hop', 'm1@now')]}),
    shot('yard', 'e22 e23 e24 wait:0.6', {'mausa': (0.6, 5.6), 'gadbad': (4.8, 7.6), 'seekho': (10.0, 5.0)}, 'home', props=[
        P(A('row', [A('tag', 'cup', 'aam ras', 130)] * 3), (460, 740), 'e23@enough', 'e24'), P('mango', (640, 760), 'e24@shiniest', scale=1.3, bob=8), P(burst(('star', 'heart'), (640, 760)), (0, 0), 'e24@just to', sfx='sparkle')], acts={'gadbad': [('hop', 'e23')], 'seekho': [('hop', 'e24@shiniest')]}),
    words('e25 e26 e27'),
    now_you_try('e28 e29 e30', 'kabir chutki mausa', [
        P(A('row', [A('label', 'CHAIR', 50), A('label', 'DOOR', 50), A('label', 'FAN', 50)], 24), (500, 800), 'e28@sticky'), P(A('row', [A('label', 'BED', 50), A('label', 'TABLE', 50, (60, 40, 20), (255, 214, 80, 250))], 24), (500, 920), 'e28@swap', 'e29', sfx='whoosh'),
        P(A('row', [A('person', 'mausa', 0.9), A('label', 'SOFA', 60, (60, 40, 20), (255, 214, 80, 250))], 20), (500, 980), 'e29@sofa')], acts={'mausa': [('shake', 'e30', 0.6)]}),
    ending({'chutki': (1.6, 5.4), 'mausa': (5.6, 6.4), 'seekho': (9.8, 5.4)}, [
        P(A('card', 'CHECK THE LABEL', ['Who told you?', 'How do they know?'], 'gold', size=50), (500, 780), 'nh@check the label', 'end')]),
]
