"""Intermediate 9 "The Robot Who Picked Only Tall Kids": bias in AI and how to mend it. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, ending, burst, swarm

ID = 'cmp19'
TITLE = 'The Robot Who Picked Only Tall Kids'
SEASON_LINE = 'Intermediate \u00b7 Episode 9'
SOURCE = ['From the textbook', 'Class 6 to 8 AI and Computer books, AI Ethics', 'Bias and fair examples']
WORDS = [('Bias', 'a lopsided lesson that is unfair to some'), ('Fair', 'everyone gets a real chance'), ('Test', 'checking the answers for everyone')]
NUGGET = 'An unfair rule\ncan be mended.'

PICK = lambda txt, c=(60, 160, 90, 250): A('label', txt, 46, (255, 255, 255), c, 'pix')
SHOTS = [
    shot('yard', 'n1 c1 n2 cz wait:0.6', {'chutki': (0.4, 4.2), 'golu': (3.4, 4.8), 'man': (6.6, 5.4), 'coach': (10.8, 5.6)}, 'arrival', poster='n2.end', props=[
        P('tape', (740, 640), 'n1@measuring', 'n2'), P(swarm(['ball'], [(200, 1080), (450, 640), (900, 640)], 2, 90, 0.8, 1.0, 0), (0, 0), 'c1@faster', sfx='whoosh'),
        P(PICK('TALL: YES'), (600, 700), 'n2@selected', 'n2@beep.#2'), P(PICK('TALL: YES'), (600, 700), 'n2@selected#2', 'n2@then'), P(PICK('SHORT: NO', (210, 60, 60, 250)), (400, 700), 'n2@down'), P('lock', (400, 900), 'n2@locked', sfx='thunk')],
        acts={'chutki': [('hop', 'c1')], 'golu': [('hop', 'n2@selected')], 'man': [('hop', 'n2@selected#2')]}, sfx=[('n2', 'blip'), ('n2@beep.#2', 'blip'), ('n2@down', 'glitch')]),
    *opening(),
    shot('bshop', 'k1 n3 p1 m1 wait:0.4', {'kabir': (0.4, 4.6), 'chutki': (3.8, 4.2), 'mausa': (7.4, 5.5), 'pixel': (12.2, 4.2)}, 'mystery', props=[
        P(A('photo', 'man+man+man', '', 300, 'team'), (240, 720), 'n3@photos', 'm1'), P(A('photo', 'man+man+man', '', 300, 'team'), (500, 720), 'n3@hundred', 'm1'), P(A('photo', 'man+man+man', '', 300, 'team'), (760, 720), 'n3@every', 'm1', guard=False),
        P(A('label', 'good = tall ?', 54, (60, 40, 20), (255, 214, 80, 250)), (440, 950), 'p1@good', 'm1', guard=False), P(A('label', 'BIAS', 100, (255, 255, 255), (210, 60, 60, 250), 'pix'), (470, 660), 'm1@bias', sfx='ding'), P(A('label', 'a lopsided lesson', 50), (470, 820), 'm1@lopsided')]),
    shot('meadow', 'k2 c2 x1 x2 x3 x4 wait:0.4', {'kabir': (0.2, 5.0), 'chutki': (3.4, 4.4), 'coach': (6.4, 6.4), 'mausa': (9.6, 5.5), 'pixel': (13.4, 4.2)}, 'tour', props=[
        P(A('photo', 'chutki+golu', '', 290, 'team'), (240, 700), 'k2@short', 'x1'), P(A('photo', 'lady+kabir', '', 290, 'team'), (500, 700), 'k2@girls', 'x1'), P(A('photo', 'golu+man', '', 290, 'team'), (760, 700), 'k2@everyone', 'x1'),
        P(A('row', [A('icon', 'eye', 110), A('icon', 'ball', 110)]), (500, 950), 'c2@how we play', 'x1'),
        P(A('bars', (('tall', .5, '5'), ('short', .5, '5')), 'WHO GOT PICKED?'), (500, 680), 'x2@test', 'x4', then=[]), P(A('label', 'Did we leave you out?', 48), (500, 900), 'x3', 'x4'),
        P('tape', (500, 720), 'x4', bob=8, scale=1.3), P('tick', (690, 760), 'x4@checks', sfx='ding')]),
    shot('yard', 'n4 j1 n5 wait:0.8', {'chutki': (0.4, 4.2), 'jeebo': (4.4, 5.2), 'coach': (9.4, 5.6)}, 'game', props=[
        P(A('icon', 'stumps', 210), (740, 700), 'start', anim='none', sfx='', then=[('n4.end', A('icon', 'stumps_down', 210))]), P(swarm(['ball'], [(220, 1080), (480, 600), (740, 720)], 1, 90, 0.8, 0.8, 0), (0, 0), 'n4.end-0.75', sfx='whoosh'),
        P(PICK('SELECTED!'), (440, 640), 'n5@selected', sfx='ding'), P(burst(('star', 'star'), (400, 760)), (0, 0), 'n5@selected', sfx='sparkle')], sfx=[('n4.end', 'crumble')], acts={'chutki': [('to', 'n4@ran', 60, 0, 0.6), ('hop', 'n5@selected')], 'jeebo': [('hop', 'j1')]}),
    words(),
    ending({'chutki': (1.6, 5.4), 'mausa': (5.6, 6.4), 'pixel': (10.6, 5.0)}, [
        P(A('icon', 'lock', 190), (330, 760), 'nh@outside', 'end'), P(A('tag', 'heart', 'speak up', 190, ts=46), (660, 760), 'nh@speaks up', 'end', bob=8)]),
]
