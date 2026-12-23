"""Intermediate 8 "Who Swapped the Mango Labels?": training data, testing, accuracy. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, ending, burst

ID = 'cmp18'
TITLE = 'Who Swapped the Mango Labels?'
SEASON_LINE = 'Intermediate \u00b7 Episode 8'
SOURCE = ['From the textbook', 'Class 6 to 8 AI and Computer books, Data and Labels', 'Training data, testing and accuracy']
WORDS = [('Training data', 'the examples a machine learns from'), ('Label', 'the name we give each example'), ('Accuracy', 'how many answers it gets right')]
NUGGET = 'Wrong labels in,\nwrong answers out.'

RIPE = lambda n, i='mango': A('tag', i, n, 160, ts=42, bg=(230, 130, 30, 250) if n == 'RIPE' else (70, 140, 60, 250))
GANG = {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'seekho': (7.4, 5.0), 'pixel': (12.6, 4.2)}
SHOTS = [
    shot('yard', 'n1 c1', {'mausa': (0.8, 5.4), 'chutki': (4.4, 4.4), 'seekho': (8.4, 5.0)}, 'arrival', props=[
        P(A('tag', 'cup', 'aam ras', 170), (240, 680), 'n1@aam ras', 'n1@ripe here', bob=10), P(RIPE('RIPE'), (300, 760), 'n1@ripe here'), P(RIPE('RAW', 'rawmango'), (700, 760), 'n1@raw there')], acts={'chutki': [('hop', 'c1')]}),
    shot('yard_night', 'n2 cz wait:0.8', {'mausa': (4.4, 5.4), 'gadbad': (10.0, 7.6)}, 'gadbad', poster=None, enter={'gadbad': ('walk', 0)}, props=[
        P('mango', (300, 700), 'start', 'cz', anim='none', sfx=''), P('rawmango', (700, 700), 'start', 'cz', anim='none', sfx=''),
        P(A('label', 'RIPE', 46, (255, 255, 255), (230, 130, 30, 250)), (300, 840), 'start', 'cz', anim='none', sfx='', move=[('n2@swap', (700, 840), 0.5), ('n2@swap#2', (300, 840), 0.5), ('n2@swap#3', (700, 840), 0.5)]),
        P(A('label', 'RAW', 46, (255, 255, 255), (70, 140, 60, 250)), (700, 840), 'start', 'cz', anim='none', sfx='', move=[('n2@swap', (300, 840), 0.5), ('n2@swap#2', (700, 840), 0.5), ('n2@swap#3', (300, 840), 0.5)]),
        P(RIPE('RIPE', 'rawmango'), (440, 860), 'cz', then=[('cz@raw!', A('over', RIPE('RIPE', 'rawmango'), A('icon', 'cross', 170), 0, -30))]), P('drop', (640, 900), 'cz@raw!', scale=0.6)],
        acts={'mausa': [('hide', 'start'), ('show', 'cz-0.2'), ('hop', 'cz@raw!'), ('shake', 'cz@raw!', 1.0)], 'gadbad': [('hide', 'cz-0.1')]}, sfx=[('n2@swap', 'whoosh'), ('n2@swap#2', 'whoosh'), ('n2@swap#3', 'whoosh'), ('cz@raw!', 'glitch')]),
    *opening(),
    shot('yard', 'k1 p1 k2 p2', GANG, 'mystery', props=[
        P(RIPE('RIPE', 'rawmango'), (300, 700), 'k1+0.3'), P(RIPE('RAW', 'mango'), (700, 700), 'k1+0.3', sfx=''), P(A('label', 'wrong labels!', 50, (255, 255, 255), (210, 60, 60, 250)), (500, 900), 'p1@were wrong', 'p2'),
        P(A('label', 'TRAINING DATA', 50, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 940), 'p2@training', sfx='ding')], acts={'seekho': [('shake', 'k1', 0.8)]}),
    shot('yard', 'n3 c2 k3 x1 x2', GANG, 'game', props=[
        P(A('row', [RIPE('RIPE'), RIPE('RAW', 'rawmango')], 120), (500, 680), 'n3', 'c2'), P(A('row', [A('icon', 'tick', 100), A('icon', 'tick', 100)], 180), (500, 880), 'n3@twice', 'c2', sfx='ding'),
        P(A('icon', 'mango', 210), (260, 720), 'c2@big', 'k3'), P(A('icon', 'mango', 110), (460, 740), 'c2@small', 'k3'), P(RIPE('RIPE', 'rawmango'), (720, 720), 'c2@green', 'k3'),
        P(A('tag', 'chest', 'hidden for the test', 220, ts=42), (500, 760), 'k3@mangoes'), P(A('icon', 'lock', 110), (740, 690), 'x1@hidden', 'x2'), P(A('card', 'EXAM', ['Answers:', 'A  C  B'], 'red', size=44), (770, 640), 'x2+0.3', scale=0.8, guard=False)]),
    shot('yard', 'n4 c3 m1 wait:1.0', {'chutki': (0.6, 4.4), 'seekho': (4.6, 5.0), 'mausa': (9.6, 5.4)}, 'quiz', poster='c3+1.2', props=[
        P(RIPE('RIPE'), (200, 680), 'n4@ripe', 'm1'), P(RIPE('RIPE'), (400, 680), 'n4@ripe#2', 'm1'), P(RIPE('RAW', 'rawmango'), (600, 680), 'n4@raw', 'm1'), P(RIPE('RIPE'), (800, 680), 'n4@ripe#3', 'm1'),
        P(A('label', '19 out of 20', 60), (500, 890), 'c3@nineteen', 'm1'), P(A('label', '95%', 80, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 1030), 'c3@ninety', 'm1', sfx='ding'),
        P(A('tag', 'cup', 'aam ras', 220, ts=46), (500, 760), 'm1'), P(burst(('heart', 'mango'), (500, 760)), (0, 0), 'm1@now', sfx='sparkle')], acts={'mausa': [('hop', 'm1@now')]}),
    words(),
    ending({'chutki': (1.6, 5.4), 'mausa': (5.6, 6.4), 'seekho': (9.8, 5.4)}, [
        P(A('card', 'CHECK THE LABEL', ['Who told you?', 'How do they know?'], 'gold', size=50), (500, 780), 'nh@check the label', 'end')]),
]
