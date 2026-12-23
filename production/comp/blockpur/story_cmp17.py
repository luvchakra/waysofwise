"""Intermediate 7 "The Machine That Copied Kabir": machine learning from examples. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending, swarm

ID = 'cmp17'
TITLE = 'The Machine That Copied Kabir'
SEASON_LINE = 'Intermediate \u00b7 Episode 7'
SOURCE = ['From the textbook', 'Class 6 to 8 AI and Computer books, Machine Learning', 'How machines learn from examples']
WORDS = [('Machine learning', 'finding a pattern by looking at examples'), ('Example', 'one thing the machine is shown'), ('Pattern', 'what is the same again and again')]
NUGGET = 'A learning machine\nonly knows what it is shown.'

THROW = [(330, 1080), (500, 620), (760, 560), (980, 800)]
SHOTS = [
    shot('yard', 'n1 e01 e02 e03', {'chutki': (0.6, 4.4), 'seekho': (4.6, 5.0), 'kabir': (8.6, 5.0), 'pixel': (13.0, 4.0)}, 'arrival', enter={'seekho': ('roll', 0)}, props=[
        P(swarm(['ball'], THROW, 7, 80, 0.7, 1.1, 0), (0, 0), 'n1@throw', 'e01'), P(A('label', '1', 70, (60, 40, 20), (255, 214, 80, 250), 'pix'), (250, 640), 'n1@throw', 'e01', then=[('n1@again', A('label', '25', 70, (60, 40, 20), (255, 214, 80, 250), 'pix')), ('n1@again#2', A('label', '60', 70, (60, 40, 20), (255, 214, 80, 250), 'pix')), ('n1@again#3', A('label', '100', 70, (60, 40, 20), (255, 214, 80, 250), 'pix'))])], acts={'chutki': [('hop', 'e03')]}),
    shot('yard', 'c1 e04 n2 e05 cz wait:0.8', {'chutki': (1.0, 4.4), 'seekho': (5.6, 5.0), 'kabir': (10.6, 5.0)}, None, props=[
        P(A('label', '100', 80, (60, 40, 20), (255, 214, 80, 250), 'pix'), (250, 640), 'c1@hundred', 'n2'), P(A('icon', 'ball', 110), (560, 800), 'e04@ball', 'n2', spin=70),
        P(swarm(['ball'], [(560, 1060), (560, 600), (760, 560), (980, 800)], 1, 90, 0.5, 1.1, 0), (0, 0), 'n2', sfx='whoosh'), P('star', (600, 660), 'n2@perfectly', 'e05', sfx='ding'),
        P(swarm(['sock'], [(560, 1060), (500, 640), (250, 980)], 8, 110, 0.35, 0.9, 0), (0, 0), 'cz@why is it throwing', sfx='whoosh')], acts={'chutki': [('hop', 'c1')], 'seekho': [('hop', 'n2')], 'kabir': [('shake', 'cz@why is it throwing', 1.0)]}),
    *opening(),
    shot('meadow', 'e06 j1 e07 m1 e08', {'jeebo': (0.6, 5.0), 'mausa': (4.2, 5.4), 'seekho': (7.6, 5.0), 'pixel': (12.6, 4.2)}, 'tour', props=[
        P(A('tag', 'list', 'Recipe Scroll?', 190), (500, 760), 'j1@where', None, then=[('m1@none', A('over', A('tag', 'list', 'no steps!', 190), A('icon', 'cross', 170), 0, -30))])], acts={'jeebo': [('hop', 'e08')]}),
    shot('meadow', 'e09 e10 p1 e11 e12 wait:0.4', {'chutki': (0.6, 4.4), 'mausa': (4.4, 5.6), 'seekho': (8.0, 5.0), 'pixel': (12.8, 4.2)}, None, props=[
        P(A('row', [A('label', 'Ma', 52), A('label', 'paani', 52), A('label', 'laddoo!', 52)], 20), (500, 700), 'e10', 'p1', bob=8),
        P(A('row', [A('icon', 'ball', 110)] * 5), (500, 640), 'p1@examples'), P(A('label', 'examples', 44), (500, 740), 'p1@examples'),
        P(A('label', 'pattern: throw like this', 46, (60, 40, 20), (255, 214, 80, 250)), (500, 900), 'p1@pattern', sfx='ding'),
        P(A('label', 'arm up, ball over', 46, (255, 255, 255), (60, 160, 90, 250)), (500, 1010), 'e12@the arm')], acts={'chutki': [('hop', 'e10')]}),
    shot('bshop', 'n3 e13 c2 e14 k1 e15 n4 e16 e17 e18 wait:0.4', {'chutki': (0.0, 4.2), 'mausa': (3.6, 5.2), 'seekho': (6.6, 4.6), 'kabir': (10.6, 4.6)}, 'game', poster='c2+0.8', props=[
        P(A('tag', 'sock', 'on the floor', 150), (230, 690), 'n3@socks', 'k1'), P(A('tag', 'cup', 'on the sofa', 150), (500, 690), 'n3@cup', 'k1'), P(A('tag', 'homework', 'later...', 150), (770, 690), 'n3@homework', 'k1'),
        P(A('label', '11 cups', 60, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 870), 'e14@eleven', 'k1'), P('chest', (760, 760), 'n4', guard=False), P(swarm(['sock'], [(300, 940), (520, 560), (760, 720)], 30, 100, 0.42, 0.8, 0), (0, 0), 'n4@picked'),
        P(A('label', '1', 64, (60, 40, 20), (255, 214, 80, 250), 'pix'), (280, 620), 'n4@once', then=[('n4@twice', A('label', '2', 64, (60, 40, 20), (255, 214, 80, 250), 'pix')), ('n4@ten', A('label', '10', 64, (60, 40, 20), (255, 214, 80, 250), 'pix'))])],
        acts={'chutki': [('hop', 'c2'), ('hop', 'e18')], 'seekho': [('hop', 'n4.end-0.8')], 'mausa': [('shake', 'e14', 0.6)]}),
    shot('meadow', 'x1 x2 e19 e20 e21', cast('kabir jeebo pixel'), None, props=[
        P(A('bars', (('3', .12, '?'),), 'EXAMPLES SHOWN'), (500, 700), 'x1@three', 'e19', then=[('x2@a hundred', A('bars', (('3', .12, '?'), ('100', .6, 'good')), 'EXAMPLES SHOWN')), ('x2@a thousand', A('bars', (('3', .12, '?'), ('100', .6, 'good'), ('1000', .95, 'better')), 'EXAMPLES SHOWN'))]),
        P(A('label', '1,000 spoons', 70, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 740), 'e19@one thousand', 'e20', sfx='ding'),
        P(A('row', [A('icon', 'eye', 170), A('icon', 'phone', 200)], 30), (500, 740), 'e20@phone'), P(A('label', 'a very good guesser', 50, (60, 40, 20), (255, 214, 80, 250)), (500, 930), 'e21@very good')]),
    shot('meadow', 'x3 x4 e22 e23 wait:0.4', {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'mausa': (7.4, 5.4), 'seekho': (11.0, 5.0)}, None, props=[
        P(A('row', [A('icon', 'sock', 150), A('label', '= a hat?', 60)]), (500, 690), 'x3@wrong', 'e22'), P(A('row', [A('label', 'cat', 60), A('label', '= teapot', 60, (60, 40, 20), (255, 214, 80, 250)), A('icon', 'kettle', 170)], 20), (500, 740), 'e22@cat')], acts={'chutki': [('hop', 'e23')]}),
    words('e24 e25 e26'),
    now_you_try('e27 e28 e29', 'kabir chutki mausa', [
        P(A('row', [A('icon', 'ball', 150), A('icon', 'plate', 160), A('icon', 'coin', 140)], 30), (500, 830), 'e27@a ball'), P(A('label', 'What is the rule?', 52), (500, 990), 'e27@how many'),
        P(A('icon', 'gift', 150), (820, 990), 'e28@square')]),
    ending({'chutki': (1.6, 5.4), 'kabir': (5.6, 5.8), 'seekho': (9.8, 5.4)}, [
        P(A('tag', 'eye', 'somebody small is watching you', 220, ts=44), (500, 760), 'nh@somebody small', 'end', bob=6)]),
]
