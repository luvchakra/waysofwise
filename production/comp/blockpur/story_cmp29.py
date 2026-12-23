"""Advanced 9 "The Laptop Nobody Won": phishing, OTPs and strong passwords. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending, burst

ID = 'cmp29'
TITLE = 'The Laptop Nobody Won'
SEASON_LINE = 'Advanced \u00b7 Episode 9'
SOURCE = ['From the textbook', 'Class 9 to 12 Computer Science books, Cyber Safety', 'Phishing, OTPs and strong passwords']
WORDS = [('Phishing', 'a fake message fishing for your secrets'), ('OTP', 'a one-time key to your account'), ('Strong password', 'long, and only yours')]
NUGGET = 'Slow down. Never share an OTP.\nTell a grown-up.'

WIN = lambda *rows, btn='CLAIM NOW': A('phone', list(rows), 'You WON!', btn, 400, 'gold', A('icon', 'laptop', 170))
HOOKS = lambda n: A('card', 'THREE HOOKS', ['a prize you never entered', 'a big hurry', 'asks for a secret'][:max(n, 1)] + [''] * (3 - max(n, 1)), 'red', size=46, marks=['hook'] * n, w=700)
GANG = {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'mausa': (7.4, 5.5), 'pixel': (12.0, 4.2)}
SHOTS = [
    shot('meadow_night', 'n1 e01 k1 e02 e03 n2 e04 cz e05 wait:0.4', {'kabir': (2.0, 5.0)}, 'mystery', props=[
        P(A('icon', 'laptop', 220), (560, 720), 'n1@dreamed', 'e01', bob=12), P(A('label', 'Rs 400 + 1 button', 54), (580, 720), 'e01@four', 'k1'), P(WIN('Send your OTP'), (640, 790), 'k1', sfx='ding', then=[('n2', WIN('OTP: _ _ _ _ _ _')), ('e04@there they', WIN('OTP: 4 8 2 9 1 7', 'Do not share')), ('cz', WIN('OTP: _ _ _ _ _ _', '10 minutes left!')), ('e05', WIN('OTP: _ _ _ _ _ _', '9 minutes left!'))])],
        acts={'kabir': [('hop', 'k1'), ('to', 'cz@finger', 60, 0, 0.6)]}, sfx=[('n1@ping', 'ding'), ('e04@there they', 'ding'), ('cz', 'blip'), ('e05', 'blip')]),
    *opening(),
    shot('meadow_night', 'p1 e06 k2 e07 p2 e08 e09 n3', {'kabir': (1.2, 5.0), 'pixel': (10.6, 4.4)}, 'home', props=[
        P(WIN('10 minutes left!'), (480, 760), 'start', 'n3@put', anim='none', sfx='', scale=0.9), P(A('label', 'Which contest?', 46), (480, 1050), 'p1@which', 'p2'), P(A('label', 'Why the hurry?', 46), (480, 1050), 'p2@why', 'n3'), P(A('person', 'mausa', 1.2), (560, 800), 'n3@find', anim='right')],
        acts={'kabir': [('shake', 'k2', 0.5)]}),
    shot('meadow_night', 'e10 e11 wait:0.3', {'kabir': (1.2, 5.0), 'mausa': (8.6, 5.5)}, None, props=[P(A('label', '12 steps', 56), (500, 720), 'e10@twelve', 'e10@hundred'), P(A('label', '100 steps!', 72), (500, 720), 'e10@hundred', 'e11'), P(A('icon', 'phone', 170), (500, 760), 'e11')], acts={'kabir': [('to', 'e10@ashamed', 120, 0, 1.4)]}),
    shot('meadow', 'm1 e12 e13 m2 e14 e15 k3 c1 m3 wait:0.4', GANG, None, poster='m1.end', props=[
        P(HOOKS(0), (500, 720), 'm1', 'm2', then=[('m1@a prize', HOOKS(1)), ('m1@a big', HOOKS(2)), ('m1@and it', HOOKS(3))]), P(A('row', [A('label', w, 50, (255, 255, 255), (210, 60, 60, 250)) for w in ('bank', 'police', 'phone lady')], 16), (500, 960), 'e15', 'k3'), P(A('tag', 'key', 'OTP', 210, ts=60), (330, 760), 'm2', 'k3'), P(A('tag', 'lock', 'your account', 210, ts=44), (660, 760), 'm2@key', 'k3', sfx='thunk'),
        P(A('label', 'PHISHING', 70, (255, 255, 255), (205, 45, 55, 250), 'pix'), (500, 640), 'k3@phishing', 'm3', sfx='ding'), P(A('icon', 'hook', 200), (420, 860), 'k3@fish', 'm3', sway=10), P(A('icon', 'laptop', 130), (620, 900), 'k3@fish', 'm3', sfx=''), P(A('tag', 'star', 'you stopped', 190, ts=48), (500, 760), 'm3', sfx='sparkle')],
        acts={'chutki': [('hop', 'c1')], 'kabir': [('hop', 'm3@cleverest')]}, sfx=[('m1@a prize', 'pop'), ('m1@a big', 'pop'), ('m1@and it', 'pop')]),
    shot('bshop', 'e16 e17 e18 e19', {'kabir': (0.4, 4.6), 'mausa': (3.6, 5.3), 'jeebo': (7.0, 4.8)}, 'home', props=[
        P(A('label', 'REPORT + BLOCK', 44, (255, 255, 255), (205, 45, 55, 250), 'pix'), (430, 720), 'e16@reported', 'e18', guard=False, sfx='thunk'), P(A('icon', 'laptop', 220), (430, 740), 'e18', guard=False, then=[('e19@cracked', A('tag', 'laptop', 'old, but yours', 220))])], acts={'jeebo': [('hop', 'e17@sitting')], 'kabir': [('hop', 'e19@yours')]}),
    shot('meadow', 'x1 e20 e21 x2 e22 x3 x4 e23 e24 wait:0.3', GANG, 'game', props=[
        P(A('card', 'PASSWORD', ['kabir123'], 'phone', size=52, w=700), (500, 680), 'x1@password', then=[('e20', A('card', 'PASSWORD', ['1234'], 'phone', size=52, w=700)), ('x2', A('card', 'PASSWORD', ['* * * * * * * * * * * *'], 'phone', size=52, w=700)), ('x3', A('card', 'PASSWORD', ['purple camel biscuit'], 'phone', size=52, w=700)), ('x4', A('over', A('card', 'PASSWORD', ['purple camel biscuit'], 'phone', size=52, w=700), A('icon', 'cross', 180))), ('e24', A('card', 'PASSWORD', ['* * * * * * * * * * * *'], 'phone', size=52, w=700))]),
        P(A('bars', (('strong?', .15, 'weak'),), ''), (500, 900), 'x1.end-0.3', then=[('x2@long', A('bars', (('strong?', .95, 'strong'),), '')), ('x4', A('bars', (('strong?', .1, 'told!'),), '')), ('e24@didn', A('bars', (('strong?', .95, 'secret'),), ''))])], acts={'chutki': [('hop', 'x3')], 'mausa': [('hop', 'x4')]}, sfx=[('x2@long', 'ding'), ('x4', 'glitch')]),
    shot('bshop', 'e25 wait:0.6', {'kabir': (1.0, 4.6), 'mausa': (5.0, 5.3)}, None, props=[P(A('tag', 'laptop', '11 days', 230), (430, 740), 'start', anim='none', sfx='', guard=False, then=[('e25@hummed', A('tag', 'laptop', 'it works!', 230))]), P(burst(('star', 'heart'), (430, 760)), (0, 0), 'e25@hummed', sfx='sparkle')], acts={'kabir': [('hop', 'e25@hummed')]}),
    words('e26 e27 e28'),
    now_you_try('e29 e30 e31', 'kabir chutki mausa', [
        P(HOOKS(3), (500, 900), 'e29@prize', 'e30'), P(A('card', 'MY SECRET', ['* * * * * *'], 'phone', size=52, w=600), (500, 880), 'e30')], acts={'mausa': [('shake', 'e31', 0.7)]}),
    ending({'chutki': (1.6, 5.4), 'mausa': (5.6, 6.4), 'pixel': (10.6, 5.0)}, [
        P(A('label', 'SLOW DOWN', 60, (255, 255, 255), (205, 45, 55, 250), 'pix'), (500, 600), 'nh@slow down', 'end'), P(A('label', 'Never share an OTP', 54), (500, 750), 'nh@never share', 'end'),
        P(A('label', 'Tell a grown-up', 54, (60, 40, 20), (255, 214, 80, 250)), (500, 890), 'nh@tell a', 'end'), P(A('label', 'India cyber helpline: 1930', 44, (40, 40, 66), (255, 255, 255, 245)), (500, 1020), 'nh@telling fast', 'end')]),
]
