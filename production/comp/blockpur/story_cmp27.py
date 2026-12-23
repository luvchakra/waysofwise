"""Advanced 7 "The Moustache at the Gate": AND, OR, NOT. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, ending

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
    shot('yard', 'n1 g1 n2 cz wait:0.8', {'kabir': (0.6, 5.0), 'chutki': (9.6, 4.4)}, 'gadbad', props=[
        P(G(), (440, 860), 'start', anim='none', sfx='', then=[('n2@swung', G(0.5, 't')), ('n2@open', G(1.0, 't')), ('cz@shut', G(0, '-'))]),
        P(A('label', 'friend? open.', 44, (190, 255, 190), (24, 74, 50, 250), 'pix'), (440, 590), 'n1@if they', 'cz'), P(FAKE, (770, 960), 'g1', 'n2@open', anim='right', bob=6), P(FAKE, (440, 960), 'n2@open+0.2', 'cz@shut', anim='fade', sfx='')],
        acts={'chutki': [('hide', 'start'), ('show', 'n2.end-0.3'), ('hop', 'cz')], 'kabir': [('shake', 'n2@moustache', 0.6)]}, sfx=[('n2@swung', 'whoosh'), ('cz@shut', 'thunk')]),
    *opening('mystery'),
    shot('yard', 'k1 p1 k2 p2', {'kabir': (0.8, 5.0), 'chutki': (5.0, 4.4), 'pixel': (11.4, 4.2)}, None, props=[
        P(L('says: friend'), (500, 620), 'k1', 'k2', then=[('p1@only', L('only 1 check', False))]), P(L('knows password'), (500, 610), 'k2@knows', 'p2'), P(A('label', 'AND', 74, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 730), 'k2@and is', 'p2', sfx='ding'), P(L('is on the list'), (500, 850), 'k2@on the list', 'p2'),
        P(TRUTH(None), (500, 740), 'p2', then=[('p2@both', TRUTH((0, 2))), ('p2@with or', TRUTH((1, 3)))])]),
    shot('meadow', 'x1 x2 x3 x4 c1', {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'mausa': (7.4, 5.5), 'pixel': (12.0, 4.2)}, 'home', props=[
        P(A('label', 'NOT', 90, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 630), 'x1@not'), P(A('row', [L('true', True), A('label', '>', 60, font='pix'), L('false', False)], 20), (500, 800), 'x2@true', 'x3', sfx='blip'), P(A('row', [L('false', False), A('label', '>', 60, font='pix'), L('true', True)], 20), (500, 920), 'x2@and false', 'x3', sfx='blip'),
        P(A('row', [A('label', 'sleepy = ', 48), L('false', False)], 16), (500, 800), 'x3', 'c1', then=[('x4', A('row', [A('label', 'sleepy = ', 48), L('true!', True)], 16))]), P(A('over', A('icon', 'moustache', 190), A('icon', 'cross', 150)), (500, 840), 'c1')], acts={'chutki': [('hop', 'c1'), ('shake', 'x3', 0.6)]}, sfx=[('x4', 'ding')]),
    shot('yard', 'j1 n3 g2 j2 n4 wait:0.8', {'jeebo': (0.6, 5.0), 'chutki': (9.6, 4.4)}, 'game', poster='g2+0.6', props=[
        P(G(0, '---'), (440, 860), 'start', anim='none', sfx='', then=[('j1@true', G(0, 't--')), ('j1@true.', G(0, 't--')), ('j1@on the list', G(0, 'tt-')), ('j1@fake', G(0, 'ttt')), ('j1@open', G(1, 'ttt')), ('g2', G(0.6, '---')), ('j2', G(0.6, 'fff')), ('n4@closed', G(0.3, 'fff')), ('n4@very', G(0, 'fff'))]),
        P(FAKE, (780, 960), 'n3@moustache', 'n4.end', anim='right', bob=6)],
        acts={'chutki': [('hop', 'j1@open'), ('hide', 'n3@and then')], 'jeebo': [('hop', 'j2')]}, sfx=[('j1@true', 'blip'), ('j1@on the list', 'blip'), ('j1@fake', 'blip'), ('j1@open', 'ding'), ('j2', 'glitch'), ('n4@very', 'thunk')]),
    words(),
    ending({'chutki': (1.6, 5.4), 'kabir': (5.6, 5.8), 'pixel': (10.6, 5.0)}, [
        P(A('gate', 0, 'MY GATE', 380, ''), (500, 800), 'nh@real friends', 'end', then=[('nh@open your gate', A('gate', 0.7, 'MY GATE', 380, ''))])]),
]
