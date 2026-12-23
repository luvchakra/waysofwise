"""Advanced 10 "The Robot Who Locked the Shop": AI goals, safety and people in charge. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending, burst

ID = 'cmp30'
TITLE = 'The Robot Who Locked the Shop'
SEASON_LINE = 'Advanced \u00b7 Episode 10'
SOURCE = ['From the textbook', 'Class 9 to 12 AI and Computer Science books, AI Ethics', 'Goals, testing and people in charge']
WORDS = [('Goal', 'what we ask an AI to aim for'), ('Testing', 'trying strange questions before real ones'), ('Human in charge', 'a person can always say stop')]
NUGGET = 'Keep your heart\nin your code.'

GOAL = lambda *r, hi=-1, e=-1: A('code', r, hi=hi, err=e, title='helper.py', w=690)
OLD = ('goal = "sell more"',)
NEW = ('goal = "help people"', 'if person says "stop":', '    stop()')
SHOTS = [
    shot('bshop', 'n1 e01 e02', {'kabir': (0.4, 4.6), 'mausa': (3.6, 5.3), 'ai': (7.0, 4.8)}, 'arrival', props=[P(A('label', 'learned from 1000 customers', 42), (430, 680), 'n1@it had', guard=False)], acts={'kabir': [('hop', 'e01')], 'mausa': [('hop', 'e02')]}),
    shot('bshop', 'a1 e03 r1 e04 e05 cz e06 e07 n2 wait:0.6', {'rafiq': (0.4, 4.8), 'chutki': (3.8, 4.2), 'ai': (7.0, 4.8)}, None, props=[
        P(A('tag', 'wire', 'wire', 130), (180, 680), 'a1@small', 'cz', guard=False), P(A('tag', 'tv', 'television', 130), (400, 680), 'a1@television', 'cz', guard=False), P(A('row', [A('tag', 'fan', 'fan', 130)] * 2), (680, 680), 'a1@two', 'cz', guard=False),
        P(A('icon', 'lock', 250), (450, 760), 'n2@click', sfx='thunk', guard=False), P(A('label', 'toaster?', 60), (430, 760), 'e07@toaster', 'n2', guard=False)], acts={'rafiq': [('hop', 'r1'), ('shake', 'n2@click', 0.8)], 'chutki': [('hop', 'e06')]}, tint=[(None, (0, 0, 0, 0)), ('cz', (190, 40, 50, 80))]),
    *opening('mystery'),
    shot('bshop', 'e08', {'mausa': (0.8, 5.3), 'jeebo': (3.8, 4.8), 'ai': (7.4, 4.8)}, None, tint=[(None, (190, 40, 50, 60))], props=[P(A('icon', 'lock', 220), (430, 740), 'start', anim='none', sfx='', guard=False)], acts={'mausa': [('shake', 'start', 1.4)], 'jeebo': [('shake', 'e08@jeebo', 1.2)]}, sfx=[('e08@move', 'thunk')]),
    shot('bshop', 'k1 e09 e10 p1 e11 k2 e12 p2 e13 e14 n3 e15', {'kabir': (0.2, 4.6), 'chutki': (3.4, 4.2), 'ai': (6.8, 4.8), 'pixel': (12.4, 4.2)}, None, tint=[(None, (190, 40, 50, 60)), ('n3', (0, 0, 0, 0))], props=[
        P(GOAL('goal = ?'), (430, 680), 'p1@open', guard=False, then=[('k2', GOAL(*OLD, e=0)), ('n3', GOAL(NEW[0], hi=0)), ('n3@and one more', GOAL(NEW[0])), ('n3@a person can', GOAL(*NEW, hi=1))]),
        P(A('row', [A('label', 'honest?', 48), A('label', 'kind?', 48)], 20), (430, 880), 'p2@be honest', 'n3', guard=False)], acts={'kabir': [('shake', 'k1', 0.6)]}, sfx=[('k2', 'glitch'), ('n3', 'blip'), ('n3@a person can', 'ding')]),
    shot('bshop', 'e16 e17', {'kabir': (0.8, 4.6), 'ai': (7.0, 4.8)}, None, props=[P(A('label', 'STOP', 90, (255, 255, 255), (205, 45, 55, 250), 'pix'), (430, 720), 'e16', 'e17', guard=False), P(A('label', 'door open', 70, (255, 255, 255), (60, 160, 90, 250), 'pix'), (430, 720), 'e17@the door', sfx='ding', guard=False)]),
    shot('bshop', 'a2 r2 e18 x1 x2 e19 e20 x3 x4 e21 e22', {'rafiq': (0.2, 4.8), 'kabir': (3.8, 4.6), 'ai': (7.4, 4.8), 'pixel': (12.4, 4.2)}, 'home', poster='r2+0.5', props=[
        P(A('tag', 'wire', 'Rs 10', 190, ts=48), (430, 720), 'a2@one', 'x1', guard=False), P(burst(('heart', 'star'), (430, 760)), (0, 0), 'r2', sfx='sparkle'),
        P(A('card', 'TEST IT', ['strange questions', 'the people who use it'], 'board', size=46, marks=['', ''], w=660), (430, 720), 'x2', 'x3', guard=False, then=[('x2@strange', A('card', 'TEST IT', ['strange questions', 'the people who use it'], 'board', size=46, marks=['tick', ''], w=660)), ('x2@and ask', A('card', 'TEST IT', ['strange questions', 'the people who use it'], 'board', size=46, marks=['tick', 'tick'], w=660))]),
        P(A('icon', 'tv', 210), (430, 720), 'x3@television', guard=False, then=[('x4', A('over', A('icon', 'tv', 210), A('icon', 'cross', 150))), ('x4@wire', A('row', [A('icon', 'tv', 210), A('icon', 'wire', 150)], 20))])], acts={'rafiq': [('hop', 'r2')]}, sfx=[('x4@wire', 'ding')]),
    shot('meadow', 'e23', {'kabir': (0.6, 5.0), 'chutki': (4.2, 4.4), 'ai': (8.6, 5.0)}, None, props=[P(A('card', 'HELPER', ['Are you sure', 'you need that?'], 'gold', size=54), (500, 740), 'e23@everyone', sfx='sparkle')], acts={'chutki': [('hop', 'e23@everyone')]}),
    shot('bshop', 'e24', {'rafiq': (0.4, 4.8), 'jeebo': (4.4, 4.8), 'pixel': (11.0, 4.2)}, 'home', props=[P(A('row', [A('label', c, 80, (255, 255, 255), k, 'pix') for c, k in zip('10110', [(230, 90, 130, 250), (240, 160, 50, 250)] * 3)], 10), (430, 800), 'e24@cake', guard=False), P(burst(('star', 'heart'), (430, 700)), (0, 0), 'e24@cake', sfx='sparkle')], acts={'jeebo': [('hop', 'e24@jeebo')], 'rafiq': [('hop', 'e24@chacha')], 'pixel': [('hop', 'e24@and pixel')]}),
    shot('meadow', 'e25 e26 e27', {'kabir': (1.4, 5.0), 'chutki': (7.6, 4.4)}, None, props=[P(A('tag', 'laptop', 'the first day', 210), (500, 740), 'e25@first', 'e27'), P('heart', (500, 740), 'e27', bob=10)], acts={'kabir': [('hop', 'e26@fell')]}),
    shot('meadow', 'c1 m1 e28 wait:0.8', {'chutki': (2.0, 4.4), 'mausa': (7.4, 5.5)}, None, props=[P(A('icon', 'drop', 80), (560, 960), 'c1', bob=10), P(A('tag', 'onion', 'onions?', 190, ts=46), (500, 740), 'm1@onions')], acts={'mausa': [('shake', 'm1', 0.6)], 'chutki': [('hop', 'c1')]}),
    words('e29 e30 e31'),
    now_you_try('e32 e33 e34', 'kabir chutki mausa', [
        P(A('card', 'MY ROBOT', ['Goal: ...', 'Never: ...'], 'gold', size=52), (500, 890), 'e32@write its', then=[('e33', A('card', 'MY ROBOT', ['Goal: make friends', 'Never: hurry them'], 'gold', size=52)), ('e34', A('card', 'MY ROBOT', ['Goal: laddoos', 'Never: stop'], 'gold', size=52))])], acts={'chutki': [('hop', 'e33')]}),
    ending({'chutki': (0.2, 5.4), 'kabir': (3.6, 5.8), 'mausa': (7.4, 6.4), 'pixel': (12.0, 5.0)}, [
        P(A('icon', 'heart', 210), (500, 740), 'nh@the people who', 'end', bob=10), P(A('code', ('keep_wondering()', 'keep_building()'), title='you.py'), (500, 980), 'nh@so keep', 'end')]),
]
