"""The Ways of Money, Season 1, Episode 8: Why the Bank Doesn't Keep a Box With Your Name (a bank vs a gullak;
deposit and withdrawal; the passbook writes down every rupee; the bank pays a little extra, called interest).
Plan: the Money channel's 01-series-plan.md, S1E8, with the storybook narrator, a cold open cliffhanger and the
series intro (docs/rules/episodes.md). ElevenLabs voices.
Sums: Nani put in 200 a year ago; about 3 percent a year adds about 6, so the passbook says 206;
Monty deposits 50 from his gullak: 206 + 50 = 256."""
from mon.engine import *
from mon.staging import *
from mon.intro import series_intro

EP = Episode(
    id='mon08', title="Why the Bank Doesn't Keep a Box With Your Name", subtitle='The Ways of Money · Episode 8',
    nugget='A bank keeps your money safe, and writes down every rupee.',
    nugget_sub='Putting money in is a deposit, taking it out is a withdrawal. The passbook shows it all, and the bank adds a little interest.',
    source='', tod='morning', rain=False, seed=38, tts='eleven',
    quotes=[("NFO Grade 5, Unit 2", "Understanding Banks"),
            ("SCO International Finance Olympiad, Grade 4", "Banking Basics and Introduction to Interest"),
            ("School: money and the bank", "EVS and maths, Classes 4 and 5")])
EP.source_head = 'Find this in your Olympiad and school books'
EP.syllabus = True
T, F, pick, after, at = timers(EP)

EP.lines([
    # 1 cold open: no box at the bank
    ('nr1', 'narrator', "[kind]A year ago, on Monty's birthday, Nani opened a bank account for him at Bharosa Bank, and put in two hundred rupees."),
    ('m1', 'monty', "[proud]Papa, I've come to see my two hundred rupees! Which box is mine?"),
    ('p1', 'papa', "[kind]There's no box with your name, Monty. The bank doesn't keep your coins in a box."),
    ('m2', 'monty', "[shock]No box? Then the bank has lost my money!"),
    ('nr2', 'narrator', "[tense]Had the bank really lost Monty's money? And where do all the rupees in a bank go?"),
    # 2 paise ki paheli
    ('i1', 'ira', "[curious]Today's riddle. Monty's money is in the bank, but there's no box with his name. [question]So where is it?"),
    # 3 sikka uchhalo
    ('nr4', 'narrator', "[curious]Up on the shelf, Nani's old clay gullak began to rattle. Ting. Ting. Ting."),
    ('c1', 'chavanni', "[curious]A bank? I lived in one for a week, in nineteen sixty-eight, in a cloth bag with a thousand other coins. Very crowded. Very safe. Let's find out."),
    ('c2', 'chavanni', "[proud]Ab main chalti nahi... par sab jaanti hoon! Chalo, sikka uchhalo!"),
    ('c3', 'chavanni', "[kind]A bank doesn't keep your own coins. It puts everybody's money together, keeps it safe, and writes down exactly how much is yours."),
    ('m3', 'monty', "[question]Then how does it know which money is mine?"),
    ('c4', 'chavanni', "[smug]With your passbook! Putting money in is a deposit. Taking money out is a withdrawal. The bank writes every one down."),
    # 4 the passbook
    ('nr5', 'narrator', "[curious]So Papa gave Monty's passbook to the bank. The printer went brr, brr, brr, and out it came."),
    ('m4', 'monty', "[shock]Two hundred and six rupees? The bank gave me six rupees more!"),
    ('p2', 'papa', "[kind]That's interest, Monty. The bank lends money to people who need it, and pays savers a little extra for keeping their money there."),
    ('i2', 'ira', "[thinking]So a bank is like a gullak that writes everything down, and grows a little."),
    ('m5', 'monty', "[excited]Then my gullak money goes in too! Fifty rupees!"),
    ('c5', 'chavanni', "[sure]Two hundred and six, plus fifty. Now the passbook says two hundred and fifty-six rupees!"),
    ('m6', 'monty', "[kind]Sorry, Bharosa Bank. You didn't lose my money after all."),
    # 5 heart to heart
    ('nr7', 'narrator', "[kind]Little one, a gullak is a good start, and a bank is the next step. It keeps your money safe, writes down every rupee, and even adds a little extra. Always ask a grown-up before you put money in or take it out."),
    # 6 money words
    ('c6', 'chavanni', "Money Words! Deposit: putting money into the bank. Withdrawal: taking money out. Interest: the little extra the bank pays you for saving."),
    # 7 try it at home
    ('i3', 'ira', "[excited]Make a pretend passbook! Every time a coin goes into your gullak, write down the date, how much, and the new total."),
    # 8 end
    ('c7', 'chavanni', "[sure]A bank keeps your money safe, and writes down every rupee."),
    ('cs', 'chavanni', "[kind]Count it, save it, grow it. This was The Ways of Money."),
])

# ================================================================ 1. cold open: no box at the bank
EP.shot('gate', lines=['nr1'], pre=0.8, post=0.3, music='playful', **B, sky_tod='morning',
        cam=move((540, 1180, 1.0), (540, 1220, 1.06)), sfx=[(0.3, 'footsteps')],
        actors=[papa(at=(700, 1880), arms='down', expr='kind', look=(-0.6, -0.2)),
                monty(at=(420, 1880), arms='hips', hold='passbook', expr='joy', look=(0.6, -0.3), turn=0.3)])
EP.shot('nobox', lines=['m1', 'p1', 'm2'], pre=0.2, post=0.4, **B, inside=True,
        cam=move((520, 1260, 1.02), (540, 1320, 1.12)),
        actors=[papa(at=(760, 1880), arms=pick('p1', 'down', 'shrug'), expr='kind', look=(-0.6, -0.2)),
                monty(at=(420, 1880), arms=pick('m2', 'give', 'both_up'), hold=pick('m2', 'passbook', None),
                      expr=pick('m2', 'joy', 'shock'), look=(0.6, -0.4), turn=0.3,
                      jump=lambda tl, d: hop(tl, d) if tl > T('m2') else 0)])
EP.shot('cliffhanger', lines=['nr2'], pre=0.3, post=1.2, music='tension', **B, sky_tod='dusk',
        cam=move((540, 1180, 1.0), (560, 1300, 1.3)), sfx=[(at('nr2', -0.4, end=True), 'gulp')],
        actors=[monty(at=(480, 1880), arms='down', expr='worried', look=(0.3, -0.4))])
series_intro(EP)

# ================================================================ 2. paise ki paheli
paheli_shot(EP, 'i1', ['Monty’s ₹200 is', 'in the bank. No box', 'with his name.', 'Where is it?'], T)

# ================================================================ 3. sikka uchhalo
gullak_wakes(EP, 'nr4', 'c1', T, F)
uchhalo_shot(EP, 'c2', T, F, at)
BANK = [dict(kind='bank', x=540, y=1000, s=1.0),
        dict(kind='coin', x=200, y=930, s=1.1, val='10', to=(490, 1030, 0.4), at=0),
        dict(kind='note', x=880, y=930, s=0.9, val='100', to=(600, 1030, 0.4), at=0),
        dict(kind='book', x=540, y=1230, s=1.2, title='PASSBOOK', rows=('IN ₹200',)),
        dict(kind='text', x=480, y=1420, s=0.6, txt='Deposit: money in', col='#ffffff'),
        dict(kind='text', x=480, y=1510, s=0.6, txt='Withdrawal: money out', col='#ffe9a0')]
for i, it in enumerate(BANK):
    it['at'] = (0, 0, 0, 1, 2, 3)[i]
board_shot(EP, 'together', ['c3', 'm3', 'c4'], T, BANK, [('c3', 'together'), ('c4', 'passbook'), ('c4', 'deposit'),
                                                       ('c4', 'withdrawal')],
           title='How a bank keeps money', music='wise', chav=dict(arms='present'))

# ================================================================ 4. the passbook
EP.shot('printer', lines=['nr5', 'm4', 'p2'], pre=0.3, post=0.3, **B, inside=True, music='playful',
        cam=move((520, 1260, 1.02), (540, 1300, 1.1)), sfx=[(lambda: F('nr5', 0.6), 'whir')],
        actors=[papa(at=(760, 1880), arms=pick('p2', 'down', 'point_l'), expr='kind', look=(-0.6, -0.2)),
                monty(at=(420, 1880), arms='give', hold='passbook', expr=pick('m4', 'curious', 'shock'), look=(0.2, 0.2),
                      turn=0.3, jump=lambda tl, d: hop(tl, d) if T('m4') < tl < T('p2') else 0)])
EP.shot('home', lines=['i2', 'm5'], pre=0.2, post=0.3, **R, cam=move((520, 1240, 1.05), (520, 1220, 1.1)),
        actors=[chavanni(arms='hips', smile=0.9),
                ira(hold='diary', expr='thinking', look=(0.6, -0.4), turn=0.3),
                monty(arms=pick('m5', 'down', 'coin_up'), hold=pick('m5', None, 'coin10'), expr=pick('m5', 'curious', 'joy'),
                      look=(0.3, -0.8), turn=0.1)])
SUM = [dict(kind='book', x=540, y=930, s=2.3, title='PASSBOOK', rows=('₹206', '+ ₹50', '= ₹256')),
       dict(kind='text', x=540, y=1330, s=1.0, txt='₹256', col='#a8f0b8')]
SUM[1]['at'] = 1
board_shot(EP, 'sum', ['c5', 'm6'], T, SUM, [('c5', 'Two hundred'), ('c5', 'Now')], title="Monty's passbook",
           chav=dict(arms='hips'))

# ================================================================ 5. heart to heart
EP.shot('heart', lines=['nr7'], pre=0.4, post=0.8, **B, music='wise', sky_tod='sunset',
        cam=move((540, 1180, 1.0), (540, 1140, 1.05)),
        actors=[papa(at=(760, 1880), arms='wave', wave=0.3, expr='happy', look=(-0.5, -0.2)),
                monty(at=(520, 1880), hold='passbook', arms='give', expr='kind', look=(0.4, -0.2), turn=0.1),
                ira(at=(280, 1880), hold='diary', expr='kind', look=(0.4, -0.2), turn=0.1)])

# ================================================================ 6. money words, 7. try it at home, 8. end
words_shot(EP, 'c6', [('DEPOSIT', 'putting money into the bank'), ('WITHDRAWAL', 'taking money out'),
                      ('INTEREST', 'the little extra the bank pays you')], T, at)
EP.shot('try', lines=['i3'], pre=0.4, post=0.8, **R, fade=True, cam=move((400, 1340, 1.08), (420, 1300, 1.14)),
        actors=[chavanni(arms='hips', smile=0.9),
                ira(arms=lambda tl, d: 'up' if tl < F('i3', 0.2) else 'write', hold='diary', expr='joy', look=(0.6, -0.3), turn=0.3),
                monty(arms='coin_up', hold='coin10', expr='joy', look=(-0.7, -0.3), turn=-0.2, jump=bounce(0.5, 0.15, 5))])
end_shot(EP, ['c7', 'cs'])

# The 2:59 Reel copy (MON_REEL=1) keeps the hook, the riddle, how a bank keeps money and the passbook.
REEL_CUT = ('rattle', 'rollout', 'uchhalo', 'heart', 'words', 'try')
REEL_LINES = dict(gate=['nr1'])
for _s in EP.shots:
    if _s.name in REEL_CUT:
        _s.reel = False
    if _s.name in REEL_LINES:
        _s.reel_lines = REEL_LINES[_s.name]
