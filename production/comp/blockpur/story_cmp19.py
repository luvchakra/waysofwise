"""Intermediate 9 "The Robot Who Picked Only Tall Kids": bias in AI and how to mend it. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending, burst, swarm

ID = 'cmp19'
TITLE = 'The Robot Who Picked Only Tall Kids'
SEASON_LINE = 'Intermediate \u00b7 Episode 9'
SOURCE = ['From the textbook', 'Class 6 to 8 AI and Computer books, AI Ethics', 'Bias and fair examples']
WORDS = [('Bias', 'a lopsided lesson that is unfair to some'), ('Fair', 'everyone gets a real chance'), ('Test', 'checking the answers for everyone')]
NUGGET = 'An unfair rule\ncan be mended.'

PICK = lambda txt, c=(60, 160, 90, 250): A('label', txt, 46, (255, 255, 255), c, 'pix')
SHOTS = [
    shot('yard', 'n1 e01 c1 e02 e03', {'chutki': (0.0, 4.2), 'kabir': (2.8, 5.0), 'golu': (5.8, 4.8), 'man': (8.4, 5.6), 'coach': (11.8, 5.6)}, 'arrival', props=[
        P('tape', (740, 640), 'n1@measuring', 'c1'), P(swarm(['ball'], [(200, 1080), (450, 640), (900, 640)], 2, 90, 0.8, 1.0, 0), (0, 0), 'c1@faster', 'e02', sfx='whoosh'), P(A('label', '6 times', 76, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 700), 'e02@six', then=[('e03', A('label', '7 times!', 76, (60, 40, 20), (255, 214, 80, 250), 'pix'))])], acts={'chutki': [('hop', 'c1'), ('hop', 'e03')]}),
    shot('yard', 'n2 e04 e05 cz wait:0.6', {'chutki': (0.4, 4.2), 'golu': (3.4, 4.8), 'man': (6.6, 5.4), 'coach': (10.8, 5.6)}, None, poster='n2.end', props=[
        P(PICK('TALL: YES'), (600, 700), 'n2@selected', 'n2@beep.#2'), P(PICK('TALL: YES'), (600, 700), 'n2@selected#2', 'n2@then'), P(PICK('SHORT: NO', (210, 60, 60, 250)), (400, 700), 'n2@down', then=[('e05@next', A('label', 'NEXT!', 60, (255, 255, 255), (210, 60, 60, 250), 'pix'))]), P('lock', (400, 900), 'n2@locked', sfx='thunk')],
        acts={'chutki': [('hop', 'e04')], 'golu': [('hop', 'n2@selected')], 'man': [('hop', 'n2@selected#2')]}, sfx=[('n2', 'blip'), ('n2@beep.#2', 'blip'), ('n2@down', 'glitch')]),
    *opening(),
    shot('yard', 'e06 k1 e07 e08 e09', {'chutki': (0.4, 4.2), 'kabir': (4.0, 5.0), 'jeebo': (7.6, 5.0), 'coach': (11.4, 5.6)}, 'mystery', props=[
        P('lock', (700, 800), 'start', anim='none', sfx=''), P('ball', (250, 1000), 'e06@rolled', 'k1', move=[('e06@one hand', (420, 1000), 0.8), ('e06@other', (250, 1000), 0.8)], spin=60),
        P(A('label', '7 times!', 70, (60, 40, 20), (255, 214, 80, 250), 'pix'), (400, 680), 'e08'), P('gear', (820, 640), 'e09@lid', spin=60, scale=0.8)], acts={'jeebo': [('hop', 'e09')]}),
    shot('bshop', 'n3 e10 e11 p1 e12 e13 m1 e14 e15 wait:0.4', {'kabir': (0.4, 4.6), 'chutki': (3.8, 4.2), 'mausa': (7.4, 5.5), 'pixel': (12.2, 4.2)}, None, props=[
        P(A('photo', 'man+man+man', '', 300, 'team'), (240, 720), 'n3@photos', 'm1'), P(A('photo', 'man+man+man', '', 300, 'team'), (500, 720), 'n3@hundred', 'm1'), P(A('photo', 'man+man+man', '', 300, 'team'), (760, 720), 'n3@every', 'm1', guard=False),
        P(A('label', 'good = tall ?', 54, (60, 40, 20), (255, 214, 80, 250)), (440, 950), 'p1@good', 'm1', guard=False, then=[('e13@somebody', A('label', 'somebody is missing', 54, (60, 40, 20), (255, 214, 80, 250)))]), P(A('label', 'BIAS', 100, (255, 255, 255), (210, 60, 60, 250), 'pix'), (470, 660), 'm1@bias', sfx='ding'), P(A('label', 'a lopsided lesson', 50), (470, 820), 'm1@lopsided')]),
    shot('meadow', 'k2 e16 c2 e17', cast('kabir chutki jeebo coach'), 'tour', props=[
        P(A('photo', 'chutki+golu', '', 290, 'team'), (240, 700), 'k2@short'), P(A('photo', 'lady+kabir', '', 290, 'team'), (500, 700), 'k2@girls'), P(A('photo', 'golu+man', '', 290, 'team'), (760, 700), 'k2@everyone'),
        P(A('row', [A('icon', 'eye', 110), A('icon', 'ball', 110)]), (500, 950), 'c2@how we play', then=[('e17@removing', A('over', A('icon', 'tape', 170), A('icon', 'cross', 160))), ('e17@did', A('row', [A('icon', 'ball', 120), A('icon', 'stumps', 150)]))])], acts={'jeebo': [('hop', 'e17')]}),
    shot('meadow', 'x1 x2 e18 x3 e19 x4 wait:0.3', {'kabir': (0.2, 5.0), 'chutki': (3.4, 4.4), 'coach': (6.4, 6.4), 'mausa': (9.6, 5.5), 'pixel': (13.4, 4.2)}, None, props=[
        P(A('bars', (('tall', .5, '5'), ('short', .5, '5')), 'WHO GOT PICKED?'), (500, 680), 'x2@test', 'x4', then=[('e18@tall ones', A('bars', (('tall', .95, '10'), ('short', .06, '0')), 'STILL WRONG?')), ('x3', A('bars', (('tall', .5, '5'), ('short', .5, '5')), 'WHO GOT PICKED?'))]), P(A('label', 'Did we leave you out?', 48), (500, 900), 'x3', 'x4'),
        P('tape', (500, 720), 'x4', bob=8, scale=1.3), P('tick', (690, 760), 'x4@checks', sfx='ding')]),
    shot('meadow', 'e20 e21', cast('kabir chutki mausa'), None, props=[
        P(A('icon', 'phone', 230), (300, 740), 'e20'), P(A('label', 'faces', 52), (650, 640), 'e21@faces'), P(A('label', 'voices', 52), (650, 750), 'e21@voices'), P(A('label', 'spoke up, and mended', 50, (255, 255, 255), (60, 160, 90, 250)), (560, 930), 'e21@spoke', sfx='ding')]),
    shot('yard', 'n4 e22 j1 e23 n5 wait:0.8', {'chutki': (0.4, 4.2), 'jeebo': (4.4, 5.2), 'coach': (9.4, 5.6)}, 'game', props=[
        P(A('icon', 'stumps', 210), (740, 700), 'start', anim='none', sfx='', then=[('e22.end', A('icon', 'stumps_down', 210))]), P(swarm(['ball'], [(220, 1080), (480, 600), (740, 720)], 1, 90, 0.8, 0.8, 0), (0, 0), 'e22.end-0.75', sfx='whoosh'),
        P(PICK('SELECTED!'), (440, 640), 'n5@selected', sfx='ding'), P(burst(('star', 'star'), (400, 760)), (0, 0), 'n5@selected', sfx='sparkle')], sfx=[('e22.end', 'crumble')], acts={'chutki': [('to', 'n4@ran', 60, 0, 0.6), ('hop', 'e23'), ('hop', 'n5@selected')], 'jeebo': [('hop', 'j1')]}),
    shot('yard', 'e24 e25', {'chutki': (0.0, 4.2), 'golu': (3.0, 4.4), 'man': (6.4, 5.8), 'mausa': (11.0, 5.6)}, 'home', props=[
        P(A('photo', 'chutki+golu+man', 'our team', 340, 'team'), (460, 740), 'e24@team'), P(A('icon', 'kettle', 140), (780, 960), 'e25@tea', guard=False)], acts={'mausa': [('hop', 'e25')]}),
    words('e26 e27 e28'),
    now_you_try('e29 e30 e31', 'kabir chutki mausa', [
        P('book', (250, 850), 'e29@open', scale=1.3), P(A('card', 'WHO IS HERE?', ['girls', 'boys', 'grandparents', 'mice: 0'], 'paper', size=44), (620, 880), 'e29@count', then=[('e31', A('card', 'WHO IS HERE?', ['girls', 'boys', 'grandparents', 'mice: 0'], 'paper', 3, 44))])], acts={'chutki': [('hop', 'e30')]}),
    ending({'chutki': (1.6, 5.4), 'mausa': (5.6, 6.4), 'pixel': (10.6, 5.0)}, [
        P(A('icon', 'lock', 190), (330, 760), 'nh@outside', 'end'), P(A('tag', 'heart', 'speak up', 190, ts=46), (660, 760), 'nh@speaks up', 'end', bob=8)]),
]
