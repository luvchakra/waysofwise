"""Advanced 6 "The Soggy Bill Book": databases, primary keys, queries and backups. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, ending, burst, rainfall

ID = 'cmp26'
TITLE = 'The Soggy Bill Book'
SEASON_LINE = 'Advanced \u00b7 Episode 6'
SOURCE = ['From the textbook', 'Class 9 to 12 Computer Science books, Database Concepts', 'Tables, rows, columns and keys']
WORDS = [('Database', 'tables that remember everything neatly'), ('Primary key', 'a number that belongs to one row only'), ('Backup', 'a second copy, kept somewhere safe')]
NUGGET = 'One row for each sale.\nOne copy in the vault.'

HEAD = ('No.', 'Name', 'Bill', 'Paid')
ROWS = (('1', 'Meena', '200', '200'), ('2', 'Ravi', '150', '150'), ('3', 'Ravi', '300', '300'), ('4', 'Suresh', '500', '250'))
T = lambda n=4, hi=None, total=False: A('table', HEAD, ROWS, hi=hi, n=n, size=42, colw=(110, 210, 150, 150), total=('', 'Total', *(str(sum(int(r[c]) for r in ROWS[:n])) for c in (2, 3))) if total else None)
GANG = {'rafiq': (0.2, 5.2), 'kabir': (3.6, 5.0), 'chutki': (7.0, 4.4), 'pixel': (12.4, 4.2)}
STORM = [(None, (50, 70, 110, 110))]
SHOTS = [
    shot('street', 'n1 r1 n2 cz wait:1.0', {'rafiq': (1.6, 5.2), 'man': (8.0, 5.6)}, 'mystery', tint=STORM, props=[
        P(rainfall(), (0, 0), 'start', 'n2'), P(A('icon', 'book', 230), (500, 780), 'n1@bill book', 'n2+0.2', then=[('r1', A('icon', 'wetbook', 230))], bob=4),
        P(A('label', '20 years', 50), (500, 980), 'r1@twenty', 'n2+0.2'), P(A('card', '', ['I paid it all.'], 'phone', size=54), (560, 760), 'n2@i paid', 'cz'), P(A('label', '?', 170, (255, 255, 255), (205, 45, 55, 250), 'pix'), (500, 760), 'cz@nobody', sfx='glitch')],
        acts={'man': [('hide', 'start'), ('show', 'n2')], 'rafiq': [('shake', 'r1', 1.0)]}, sfx=[('n1', 'whoosh')]),
    *opening(),
    shot('bshop', 'k1 p1 r2 k2 c1', {'rafiq': (0.2, 4.8), 'kabir': (3.8, 4.6), 'chutki': (7.2, 4.2), 'pixel': (12.2, 4.2)}, 'shop', props=[
        P(T(0), (430, 760), 'k1@table', guard=False, then=[('p1', T(1, (0, None))), ('p1@one column', T(1, (0, 2))), ('r2', T(1)), ('k2', T(2)), ('c1', T(2, None, True)), ('c1@adds', T(4, None, True))])],
        acts={'chutki': [('hop', 'c1')]}, sfx=[('p1', 'pop'), ('k2', 'pop'), ('c1@adds', 'ding')]),
    shot('street', 'n3 r3 n4 wait:0.6', {'rafiq': (0.8, 5.2), 'man': (5.2, 5.6), 'kabir': (10.0, 5.0)}, 'mystery', poster='r3+0.5', props=[
        P(T(1), (500, 740), 'start', 'n4@shook', anim='none', sfx='', then=[('n3@filled', T(2)), ('n3@row by row', T(3)), ('n3@until', T(4)), ('n3@own row', T(4, (3, None))), ('r3', T(4, (3, 3)))]), P(burst(('heart', 'star'), (500, 780)), (0, 0), 'n4@shook', sfx='sparkle')],
        acts={'rafiq': [('hop', 'r3')], 'man': [('shake', 'n4@laughed', 0.8)]}, sfx=[('n3@filled', 'pop'), ('n3@row by row', 'pop'), ('n3@until', 'pop'), ('r3', 'ding')]),
    shot('bshop', 'x1 x2 x3 x4 p2 wait:0.6', {'rafiq': (0.2, 4.8), 'kabir': (3.8, 4.6), 'chutki': (7.2, 4.2), 'pixel': (12.2, 4.2)}, 'home', props=[
        P(T(4), (430, 720), 'start', 'p2', anim='none', sfx='', guard=False, then=[('x1@same name', T(4, (1, 1))), ('x1@never', T(4, (2, 0))), ('x3', T(4)), ('x4', A('table', HEAD, (ROWS[3],), hi=(0, None), size=42, colw=(110, 210, 150, 150)))]),
        P(A('label', 'PRIMARY KEY', 50, (60, 40, 20), (255, 214, 80, 250), 'pix'), (430, 990), 'x2@primary', 'x3', sfx='ding', guard=False), P(A('label', 'Who still owes?', 50), (430, 990), 'x3@who', 'x4', guard=False),
        P(T(4), (300, 700), 'p2', scale=0.62, anim='none', guard=False), P(A('tag', 'chest', 'BACKUP', 190, ts=44), (720, 740), 'p2@vault', guard=False, sfx='thunk')], acts={'rafiq': [('hop', 'x4')]}, sfx=[('x4', 'blip')]),
    words(),
    ending({'rafiq': (1.0, 6.4), 'kabir': (5.2, 6.0), 'pixel': (10.6, 5.0)}, [
        P(A('icon', 'phone', 190), (360, 760), 'nh@finds a phone', 'end', bob=6), P(A('tag', 'heart', 'slowly', 170, ts=46), (640, 760), 'nh@go slowly', 'end', bob=8)]),
]
