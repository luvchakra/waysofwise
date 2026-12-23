"""Advanced 7 "The Moustache at the Gate": AND, OR, NOT. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending

ID = 'cmp27'
TITLE = 'The Moustache at the Gate'
SEASON_LINE = 'Advanced \u00b7 Episode 7'
SOURCE = ['From the textbook', 'Class 9 to 12 Computer Science books, Boolean Logic', 'AND, OR, NOT and truth tables']
WORDS = [('AND', 'true only when both are true'), ('OR', 'true when at least one is true'), ('NOT', 'flips true and false around')]
NUGGET = 'With AND,\nboth must be true.'

G = lambda door=0.0, l='-', s=430: A('gate', door, 'INPUT GATE', s, l)
L = lambda txt, ok=None: A('label', txt, 44, (255, 255, 255), (60, 50, 120, 245) if ok is None else (60, 160, 90, 250) if ok else (205, 45, 55, 250), 'pix')
TRUTH = lambda hi=None, n=4: A('table', ('A', 'B', 'A AND B', 'A OR B'), (('true', 'true', 'true', 'true'), ('true', 'false', 'false', 'true'), ('false', 'true', 'false', 'true'), ('false', 'false', 'false', 'false')), hi=hi, n=n, size=38)
FAKE = A('over', A('person', 'gadbad', 1.7), A('icon', 'moustache', 110), 0, 20)
SHOTS = [
    shot('yard', 'n1 e01 e02 g1 e03 n2 e04 e05 cz wait:0.8', {'kabir': (0.2, 5.0), 'jeebo': (3.6, 5.0), 'chutki': (10.6, 4.4)}, 'gadbad', props=[
        P(G(), (440, 860), 'start', anim='none', sfx='', then=[('n2@swung', G(0.5, 't')), ('n2@open', G(1.0, 't')), ('cz@shut', G(0, '-'))]),
        P(A('label', 'friend? open.', 44, (190, 255, 190), (24, 74, 50, 250), 'pix'), (440, 590), 'n1@if they', 'cz'), P(FAKE, (770, 960), 'g1', 'n2@open', anim='right', bob=6), P(FAKE, (440, 960), 'n2@open+0.2', 'cz@shut', anim='fade', sfx='')],
        acts={'chutki': [('hide', 'start'), ('show', 'e05'), ('hop', 'cz')], 'jeebo': [('hop', 'e02'), ('hop', 'e04')], 'kabir': [('shake', 'n2@moustache', 0.6)]}, sfx=[('n2@swung', 'whoosh'), ('cz@shut', 'thunk')]),
    *opening('mystery'),
    shot('yard', 'e06 k1 e07 p1 e08', {'kabir': (0.8, 5.0), 'chutki': (5.0, 4.4), 'pixel': (11.4, 4.2)}, None, props=[
        P(G(), (500, 860), 'start', 'k1', anim='none', sfx=''), P(A('label', 'CRASH!', 60, (255, 255, 255), (210, 60, 60, 250), 'pix'), (500, 640), 'e06@crash', 'k1', sfx='crumble'),
        P(L('says: friend'), (500, 640), 'k1', then=[('p1@only', L('only 1 check', False))]), P(A('label', "I'm a giraffe!", 56, (60, 40, 20), (255, 214, 80, 250)), (500, 800), 'e07@giraffe', 'p1')], acts={'chutki': [('hop', 'e06@knocked'), ('hop', 'e07')]}),
    shot('yard', 'k2 e09 e10 p2 e11 e12', cast('kabir chutki mausa pixel'), 'tour', props=[
        P(L('knows password'), (500, 610), 'k2@knows', 'p2'), P(A('label', 'AND', 74, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 730), 'k2@and is', 'p2', sfx='ding'), P(L('is on the list'), (500, 850), 'k2@on the list', 'p2'),
        P(TRUTH(None), (500, 740), 'p2', 'e11', then=[('p2@both', TRUTH((0, 2))), ('p2@with or', TRUTH((1, 3)))]), P(A('row', [A('tag', 'coin', 'coins', 150), A('label', 'OR', 64, (60, 40, 20), (255, 214, 80, 250), 'pix'), A('tag', 'scrap', 'notes', 150)], 20), (500, 660), 'e11@coins'), P(A('row', [A('label', 'ticket', 52), A('label', 'AND', 64, (60, 40, 20), (255, 214, 80, 250), 'pix'), A('label', 'shoes', 52)], 20), (500, 920), 'e12@ticket')]),
    shot('meadow', 'x1 x2 e13 e14 x3 x4 e15 c1', {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'mausa': (7.4, 5.5), 'pixel': (12.0, 4.2)}, 'home', props=[
        P(A('label', 'NOT', 90, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 630), 'x1@not'), P(A('row', [L('true', True), A('label', '>', 60, font='pix'), L('false', False)], 20), (500, 800), 'x2@true', 'x3', sfx='blip'), P(A('row', [L('false', False), A('label', '>', 60, font='pix'), L('true', True)], 20), (500, 920), 'x2@and false', 'x3', sfx='blip'),
        P(A('row', [A('label', 'sleepy = ', 48), L('false', False)], 16), (500, 800), 'x3', 'c1', then=[('x4', A('row', [A('label', 'sleepy = ', 48), L('true!', True)], 16))]), P(A('over', A('icon', 'moustache', 190), A('icon', 'cross', 150)), (500, 840), 'c1')], acts={'chutki': [('hop', 'c1'), ('shake', 'x3', 0.6)]}, sfx=[('x4', 'ding')]),
    shot('meadow', 'e16', {'kabir': (0.8, 5.0), 'chutki': (5.0, 4.4)}, None, props=[
        P(A('code', ('if password and on_list', '        and not fake:', '    open_gate()'), title='gate.py'), (500, 740), 'e16@three', then=[('e16@and, and', A('code', ('if password and on_list', '        and not fake:', '    open_gate()'), hi=0, title='gate.py')), ('e16@and not', A('code', ('if password and on_list', '        and not fake:', '    open_gate()'), hi=1, title='gate.py'))])]),
    shot('yard', 'j1 e17 n3 e18 g2 e19 j2 e20 n4 wait:0.6', {'jeebo': (0.6, 5.0), 'chutki': (9.6, 4.4)}, 'game', poster='g2+0.6', props=[
        P(G(0, '---'), (440, 860), 'start', anim='none', sfx='', then=[('j1@true', G(0, 't--')), ('j1@true.', G(0, 't--')), ('j1@on the list', G(0, 'tt-')), ('j1@fake', G(0, 'ttt')), ('j1@open', G(1, 'ttt')), ('g2', G(0.6, '---')), ('e19@false', G(0.6, 'f--')), ('e19@on the list', G(0.6, 'ff-')), ('e19@fake', G(0.6, 'fff')), ('n4@closed', G(0.3, 'fff')), ('n4@very', G(0, 'fff'))]),
        P(FAKE, (780, 960), 'n3@moustache', 'n4.end', anim='right', bob=6)],
        acts={'chutki': [('hop', 'j1@open'), ('hop', 'e17'), ('hide', 'n3@and then')], 'jeebo': [('hop', 'j2')]}, sfx=[('j1@true', 'blip'), ('j1@on the list', 'blip'), ('j1@fake', 'blip'), ('j1@open', 'ding'), ('e19@false', 'blip'), ('e19@on the list', 'blip'), ('j2', 'glitch'), ('n4@very', 'thunk')]),
    shot('yard', 'e21 e22 e23 e24 e25 f1', {'kabir': (0.6, 5.0), 'chutki': (4.6, 4.4), 'gadbad': (10.4, 7.6)}, 'home', props=[
        P(A('gate', 0.3, 'INPUT GATE', 380, ''), (440, 830), 'start', anim='none', sfx='', guard=False), P(A('icon', 'moustache', 170), (780, 720), 'e23', 'e24', then=[('e23@you have to', A('over', A('icon', 'moustache', 170), A('icon', 'cross', 130)))]), P('heart', (780, 720), 'e24@good', bob=10)], acts={'gadbad': [('hop', 'e24')], 'chutki': [('hop', 'e21')]}),
    shot('yard', 'e26 wait:0.6', {'kabir': (0.6, 5.0), 'jeebo': (4.8, 5.0), 'gadbad': (10.4, 7.6)}, None, props=[
        P(A('card', 'THE LIST', ['Chutki *', 'Nani', 'Mausa-ji'], 'paper', size=54), (500, 760), 'start', then=[('e26@one new', A('card', 'THE LIST', ['Chutki *', 'Nani', 'Mausa-ji', 'Gadbad'], 'paper', 3, 54))])], acts={'gadbad': [('hop', 'e26@one new'), ('hop', 'wait')]}, sfx=[('e26@one new', 'sparkle')]),
    words('e27 e28 e29'),
    now_you_try('e30 e31 e32', 'kabir chutki mausa', [
        P(A('card', 'MY DOOR', ['knows the password', 'AND NOT my brother'], 'gold', size=48), (500, 860), 'e30@you may', then=[('e31@mine', A('card', "CHUTKI'S DOOR", ['1 biscuit', 'OR 2 biscuits'], 'gold', size=48))])], acts={'chutki': [('hop', 'e31')]}),
    ending({'chutki': (1.6, 5.4), 'kabir': (5.6, 5.8), 'pixel': (10.6, 5.0)}, [
        P(A('gate', 0, 'MY GATE', 380, ''), (500, 800), 'nh@real friends', 'end', then=[('nh@open your gate', A('gate', 0.7, 'MY GATE', 380, ''))])]),
]
