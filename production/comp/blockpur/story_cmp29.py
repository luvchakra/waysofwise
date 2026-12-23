"""Advanced 9 "The Laptop Nobody Won": phishing, OTPs and strong passwords. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, ending, burst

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
    shot('meadow_night', 'n1 k1 n2 cz wait:0.8', {'kabir': (2.0, 5.0)}, 'mystery', props=[
        P(A('icon', 'laptop', 220), (560, 720), 'n1@dreamed', 'n1@ping', bob=12), P(WIN('Send your OTP'), (640, 790), 'n1@ping', sfx='ding', then=[('n2', WIN('OTP: _ _ _ _ _ _')), ('cz', WIN('OTP: _ _ _ _ _ _', '10 minutes left!'))])],
        acts={'kabir': [('hop', 'k1'), ('to', 'cz@finger', 60, 0, 0.6)]}, sfx=[('cz', 'blip'), ('cz@finger', 'blip')]),
    *opening(),
    shot('meadow_night', 'p1 k2 p2 n3', {'kabir': (1.2, 5.0), 'pixel': (10.6, 4.4)}, 'home', props=[
        P(WIN('10 minutes left!'), (480, 760), 'start', 'n3@put', anim='none', sfx='', scale=0.9), P(A('label', 'Which contest?', 46), (480, 1050), 'p1@which', 'p2'), P(A('label', 'Why the hurry?', 46), (480, 1050), 'p2@why', 'n3'), P(A('person', 'mausa', 1.2), (560, 800), 'n3@find', anim='right')],
        acts={'kabir': [('shake', 'k2', 0.5)]}),
    shot('meadow', 'm1 m2 k3 c1 m3 wait:0.4', GANG, None, poster='m1.end', props=[
        P(HOOKS(0), (500, 720), 'm1', 'm2', then=[('m1@a prize', HOOKS(1)), ('m1@a big', HOOKS(2)), ('m1@and it', HOOKS(3))]), P(A('tag', 'key', 'OTP', 210, ts=60), (330, 760), 'm2', 'k3'), P(A('tag', 'lock', 'your account', 210, ts=44), (660, 760), 'm2@key', 'k3', sfx='thunk'),
        P(A('label', 'PHISHING', 70, (255, 255, 255), (205, 45, 55, 250), 'pix'), (500, 640), 'k3@phishing', 'm3', sfx='ding'), P(A('icon', 'hook', 200), (420, 860), 'k3@fish', 'm3', sway=10), P(A('icon', 'laptop', 130), (620, 900), 'k3@fish', 'm3', sfx=''), P(A('tag', 'star', 'you stopped', 190, ts=48), (500, 760), 'm3', sfx='sparkle')],
        acts={'chutki': [('hop', 'c1')], 'kabir': [('hop', 'm3@cleverest')]}, sfx=[('m1@a prize', 'pop'), ('m1@a big', 'pop'), ('m1@and it', 'pop')]),
    shot('meadow', 'x1 x2 x3 x4 wait:0.7', GANG, 'game', props=[
        P(A('card', 'PASSWORD', ['kabir123'], 'phone', size=52, w=700), (500, 680), 'x1@password', then=[('x2', A('card', 'PASSWORD', ['* * * * * * * * * * * *'], 'phone', size=52, w=700)), ('x3', A('card', 'PASSWORD', ['purple camel biscuit'], 'phone', size=52, w=700)), ('x4', A('over', A('card', 'PASSWORD', ['purple camel biscuit'], 'phone', size=52, w=700), A('icon', 'cross', 180)))]),
        P(A('bars', (('strong?', .15, 'weak'),), ''), (500, 900), 'x1.end-0.3', then=[('x2@long', A('bars', (('strong?', .95, 'strong'),), '')), ('x4', A('bars', (('strong?', .1, 'told!'),), ''))])], acts={'chutki': [('hop', 'x3')], 'mausa': [('hop', 'x4')]}, sfx=[('x2@long', 'ding'), ('x4', 'glitch')]),
    words(),
    ending({'chutki': (1.6, 5.4), 'mausa': (5.6, 6.4), 'pixel': (10.6, 5.0)}, [
        P(A('label', 'SLOW DOWN', 60, (255, 255, 255), (205, 45, 55, 250), 'pix'), (500, 600), 'nh@slow down', 'end'), P(A('label', 'Never share an OTP', 54), (500, 750), 'nh@never share', 'end'),
        P(A('label', 'Tell a grown-up', 54, (60, 40, 20), (255, 214, 80, 250)), (500, 890), 'nh@tell a', 'end'), P(A('label', 'India cyber helpline: 1930', 44, (40, 40, 66), (255, 255, 255, 245)), (500, 1020), 'nh@telling fast', 'end')]),
]
