"""Advanced 6 "The Soggy Bill Book": databases, primary keys, queries and backups. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, cast, ending, burst, rainfall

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
    shot('street', 'n1 e01 r1 e02 e03 n2 e04 cz wait:1.0', {'rafiq': (0.4, 5.2), 'chutki': (4.4, 4.4), 'man': (8.4, 5.6)}, 'mystery', tint=STORM, props=[
        P(rainfall(), (0, 0), 'start', 'n2'), P(A('icon', 'book', 230), (500, 780), 'n1@bill book', 'n2+0.2', then=[('r1', A('icon', 'wetbook', 230))], bob=4),
        P(A('label', '20 years', 50), (500, 980), 'r1@twenty', 'e02'), P(A('label', '1 or 7 ?', 60, (30, 60, 150), (235, 240, 255, 250), 'fred'), (500, 980), 'e03@seven', 'n2+0.2'), P(A('card', '', ['I paid it all.'], 'phone', size=54), (560, 760), 'n2@i paid', 'e04'), P(A('label', 'Did you...?', 60), (400, 760), 'e04', 'cz'), P(A('label', '?', 170, (255, 255, 255), (205, 45, 55, 250), 'pix'), (500, 760), 'cz@nobody', sfx='glitch')],
        acts={'man': [('hide', 'start'), ('show', 'n2')], 'rafiq': [('shake', 'r1', 1.0)]}, sfx=[('n1', 'whoosh')]),
    *opening(),
    shot('street', 'e05', {'rafiq': (1.6, 5.2), 'man': (8.0, 5.6)}, None, tint=STORM, props=[P(rainfall(), (0, 0), 'start'), P(A('label', 'sure', 50), (300, 860), 'e05@quite sure'), P(A('label', 'sure', 50), (690, 860), 'e05@quite sure', sfx='')]),
    shot('bshop', 'k1 e06 e07 p1 e08', {'rafiq': (0.2, 4.8), 'kabir': (3.8, 4.6), 'jeebo': (7.4, 4.8), 'pixel': (12.2, 4.2)}, 'shop', props=[
        P(T(0), (430, 760), 'e07@on the computer', guard=False, then=[('p1', T(1, (0, None))), ('p1@one column', T(1, (0, 2)))]), P(A('label', '5 columns', 50, (60, 40, 20), (255, 214, 80, 250)), (430, 990), 'e08@five', sfx='ding', guard=False)], acts={'jeebo': [('hop', 'e08')], 'rafiq': [('hop', 'e06')]}),
    shot('bshop', 'r2 e09 k2 e10 e11 c1 e12', {'rafiq': (0.2, 4.8), 'kabir': (3.8, 4.6), 'chutki': (7.2, 4.2), 'pixel': (12.2, 4.2)}, None, props=[
        P(A('row', [A('label', 'M', 80, (40, 40, 66), (255, 255, 255, 250), 'pix'), A('label', 'N', 80, (40, 40, 66), (255, 255, 255, 250), 'pix')], 20), (430, 980), 'e09@he pressed', 'c1', guard=False, then=[('e09@he got', A('row', [A('label', 'M', 80, (40, 40, 66), (255, 255, 255, 250), 'pix'), A('label', 'N', 80, (255, 255, 255), (210, 60, 60, 250), 'pix')], 20)), ('e11', A('row', [A('label', 'M', 80, (255, 255, 255), (60, 160, 90, 250), 'pix'), A('label', 'N', 80, (40, 40, 66), (255, 255, 255, 250), 'pix')], 20))]),
        P(T(0), (430, 740), 'start', guard=False, anim='none', sfx='', then=[('e11', T(2)), ('c1', T(2, None, True)), ('c1@adds', T(4, None, True))])],
        acts={'chutki': [('hop', 'c1')], 'rafiq': [('hop', 'e11')], 'kabir': [('to', 'e10@closer', -40, 0, 0.6)]}, sfx=[('e11', 'pop'), ('c1@adds', 'ding')]),
    shot('street', 'n3 e13 r3 e14 n4 e15 e16 wait:0.3', {'rafiq': (0.2, 5.2), 'man': (3.8, 5.6), 'kabir': (7.4, 5.0), 'mausa': (11.0, 5.6)}, 'mystery', poster='r3+0.5', props=[
        P(T(1), (500, 740), 'start', 'n4@shook', anim='none', sfx='', then=[('n3@filled', T(2)), ('n3@row by row', T(3)), ('n3@until', T(4)), ('n3@own row', T(4, (3, None))), ('r3', T(4, (3, 3)))]), P(burst(('heart', 'star'), (500, 780)), (0, 0), 'n4@shook', sfx='sparkle'), P(A('row', [A('icon', 'scrap', 90)] * 4), (500, 1040), 'e13', 'r3', guard=False), P(A('row', [A('icon', 'cup', 150), A('icon', 'heart', 110), A('icon', 'cup', 150)], 20), (500, 760), 'e16@chai', bob=8), P(A('label', 'PAID', 70, (255, 255, 255), (60, 160, 90, 250), 'pix'), (500, 950), 'e16@paid', sfx='ding')],
        acts={'rafiq': [('hop', 'r3')], 'man': [('shake', 'n4@laughed', 0.8)]}, sfx=[('n3@filled', 'pop'), ('n3@row by row', 'pop'), ('n3@until', 'pop'), ('r3', 'ding')]),
    shot('bshop', 'x1 e17 x2 e18 x3 e19 x4 e20 p2', {'rafiq': (0.2, 4.8), 'kabir': (3.8, 4.6), 'chutki': (7.2, 4.2), 'pixel': (12.2, 4.2)}, 'home', props=[
        P(T(4), (430, 720), 'start', 'p2', anim='none', sfx='', guard=False, then=[('x1@same name', T(4, (1, 1))), ('x1@never', T(4, (2, 0))), ('x3', T(4)), ('x4', A('table', HEAD, (ROWS[3],), hi=(0, None), size=42, colw=(110, 210, 150, 150)))]),
        P(A('label', 'PRIMARY KEY', 50, (60, 40, 20), (255, 214, 80, 250), 'pix'), (430, 990), 'x2@primary', 'x3', sfx='ding', guard=False), P(A('label', 'Who still owes?', 50), (430, 990), 'x3@who', 'e20', guard=False, then=[('e19@query', A('label', 'QUERY', 56, (60, 40, 20), (255, 214, 80, 250), 'pix'))]), P(A('label', '3 out of 400', 54), (430, 990), 'e20@three', 'p2', guard=False),
        P(T(4), (300, 700), 'p2', scale=0.62, anim='none', guard=False), P(A('tag', 'chest', 'BACKUP', 190, ts=44), (720, 740), 'p2@vault', guard=False, sfx='thunk')], acts={'rafiq': [('hop', 'x4')]}, sfx=[('x4', 'blip')]),
    shot('street', 'e21 e22 wait:0.4', {'jeebo': (0.6, 5.0), 'rafiq': (8.4, 5.2)}, None, props=[
        P(A('tag', 'laptop', 'here', 170), (230, 720), 'e21@one copy here'), P(A('tag', 'chest', 'vault', 170), (500, 720), 'e21@in the vault'), P(A('tag', 'house', "Nani's house", 170), (770, 720), 'e21@nani'),
        P(A('label', 'SAVE', 84, (255, 255, 255), (60, 160, 90, 250), 'pix', (26, 40)), (500, 980), 'e22@pressed', sfx='ding')], acts={'jeebo': [('hop', 'e21')]}),
    words('e23 e24 e25'),
    now_you_try('e26 e27 e28', 'kabir chutki mausa', [
        P(A('table', ('Name', 'Birthday', 'Food'), (('Nani', '5 May', 'kheer'), ('Kabir', '2 June', 'dosa')), size=42), (500, 860), 'e26@one row', then=[('e27', A('table', ('Name', 'Food', 'Ticklish'), (('Kabir', 'dosa', '4 / 10'), ('Mausa-ji', 'laddoo', '9 / 10')), hi=(None, 2), size=42))])], acts={'chutki': [('hop', 'e27')], 'mausa': [('shake', 'e28', 0.7)]}),
    ending({'rafiq': (1.0, 6.4), 'kabir': (5.2, 6.0), 'pixel': (10.6, 5.0)}, [
        P(A('icon', 'phone', 190), (360, 760), 'nh@finds a phone', 'end', bob=6), P(A('tag', 'heart', 'slowly', 170, ts=46), (640, 760), 'nh@go slowly', 'end', bob=8)]),
]
