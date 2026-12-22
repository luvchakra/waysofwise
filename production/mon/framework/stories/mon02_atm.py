"""The Ways of Money, Season 1, Episode 2: Papa's Magic Money Machine (money comes from work; the ATM only gives
what is already in your account; earning and receiving a gift).
Script: the Money channel's s1e02-papas-magic-money-machine.md (2026-12-15), with the storybook narrator, a cold open
cliffhanger and the series intro (docs/rules/episodes.md). ElevenLabs voices (mon/eleven.py)."""
from mon.engine import *
from mon.staging import *
from mon.intro import series_intro

EP = Episode(
    id='mon02', title="Papa's Magic Money Machine", subtitle='The Ways of Money · Episode 2',
    nugget="Beep, beep! Who put the money in there?",
    nugget_sub="Grown-ups earn money by working. The bank keeps it in an account, and the ATM only gives back what is already there.",
    source='', tod='morning', rain=False, seed=32, tts='eleven',
    quotes=[("NFO Grades 1-2 handbook", "Where Does Money Come From?"),
            ("SCO International Finance Olympiad, Grade 2", "Earning and Basic Budgeting"),
            ("School: work and jobs in your EVS book", "Classes 3 to 5")])
EP.source_head = 'Find this in your Olympiad and school books'
EP.syllabus = True
T, F, pick, after, at = timers(EP)

EP.lines([
    # 1 cold open: the colony gate
    ('nr1', 'narrator', "[kind]One Saturday evening, Papa took Monty to the little Bharosa Bank at the colony gate. Beside it stood a small glass room, with a machine inside."),
    ('p1', 'papa', "[kind]Monty, turn around, please. Nobody watches when someone types a PIN. Not even family."),
    ('m1', 'monty', "[sure]Turning!"),
    ('nr2', 'narrator', "[curious]The machine whirred and hummed... and out slid three crisp notes."),
    ('m2', 'monty', "[shock]Papa! It's a magic money machine!"),
    ('p2', 'papa', "[sarcastic]It's an ATM, Monty."),
    ('m3', 'monty', "[excited]Let's take out one crore! I'll buy a cricket stadium, a hundred kulfis and a robot dog!"),
    ('p3', 'papa', "[kind]It only gives us what is already in our account."),
    # cliffhanger
    ('m4', 'monty', "[thinking]Then I know what to do. Tonight, when everybody's asleep... I'll build my OWN money machine!"),
    ('nr3', 'narrator', "[tense]And that night, a big cardboard box went missing from Mumma's kitchen. Uh oh."),
    # 2 paise ki paheli
    ('i1', 'ira', "[curious]Today's riddle. Where does money come from? [sure]And the answer is NOT the ATM."),
    # 3 sikka uchhalo
    ('nr4', 'narrator', "[curious]Up on the shelf, Nani's old clay gullak began to rattle. Ting. Ting. Ting."),
    ('c1', 'chavanni', "[smug]A magic money machine! In nineteen ninety-five, I lived inside its grandfather. A big steel cash box at a bank counter."),
    ('m5', 'monty', "[excited]Chavanni! Where does money come from?"),
    ('c2', 'chavanni', "[proud]Ab main chalti nahi... par sab jaanti hoon! Chalo, sikka uchhalo!"),
    ('c3', 'chavanni', "[kind]Let's follow one note. This is Sau, a hundred rupees. Every morning, your Mumma cooks twenty tiffins. Sharma Uncle buys one, and pays her a hundred rupees. That's Sau!"),
    ('i2', 'ira', "[thinking]So Mumma made the food, and Sharma Uncle paid her for her work."),
    ('c4', 'chavanni', "[joy]Exactly. Mumma has her own business. She earns money by selling something people want."),
    ('m6', 'monty', "[question]And Papa works at the bank. So all the bank's money is Papa's!"),
    ('p4', 'papa', "[sarcastic]I wish! I count other people's money all day. Not one rupee of it is mine."),
    ('c5', 'chavanni', "[kind]Papa has a job. Every month, the bank pays him for his work. That's called a salary."),
    ('c6', 'chavanni', "[sure]Both are earning: getting money because you did some work. Then the money goes into the family's bank account, and the bank writes it down. And the ATM? It just gives back your own money. It's not a magic tap. It's a little window into your account."),
    ('m7', 'monty', "[disappointed]So if nobody puts money in..."),
    ('c7', 'chavanni', "[sure]...nothing comes out."),
    ('m8', 'monty', "[thinking]But Mama-ji gave me fifty rupees. I didn't do any work for that!"),
    ('c8', 'chavanni', "[kind]That's a gift. Gifts are lovely. But you can't wait for Mama-ji every day."),
    ('m9', 'monty', "[excited]Then I want to earn!"),
    ('mu1', 'mumma', "[sure]Fold these forty tiffin napkins, and I'll pay you ten rupees."),
    ('nr5', 'narrator', "[kind]So Monty folded. And folded. And folded."),
    ('m10', 'monty', "[worried]Thirty-eight... thirty-nine... [disappointed]earning is hard."),
    ('m11', 'monty', "[proud]Forty! My first earned money! It feels heavier than a gift."),
    # 4 the twist: Monty's magic ATM
    ('nr6', 'narrator', "[curious]And the missing cardboard box? Here it is. Monty's magic ATM, with a very slow cashier."),
    ('i3', 'ira', "[smug]Okay. I want to take out ten rupees."),
    ('d1', 'dheeru', "[thinking]Ac... count... [disappointed]em... pty."),
    ('m12', 'monty', "[thinking]Of course! Nobody put any money in. [proud]There. Now ask."),
    ('i4', 'ira', "[joy]Ten rupees, please!"),
    ('d2', 'dheeru', "[kind]Ten... rupees... coming... out... [proud]tomorrow."),
    ('p5', 'papa', "[kind]My bank is a little faster than Dheeru."),
    # 5 heart to heart
    ('nr7', 'narrator', "[kind]Little one, every rupee in your home is somebody's work. Mumma's cooking, Papa's long day. So the next time someone buys you something, say thank you to the work behind it."),
    # 6 money words
    ('c9', 'chavanni', "Money Words! Earn: to get money for your work. Salary: the money a job pays you, every month. ATM: a machine that gives you only your own money, from the bank."),
    # 7 try it at home
    ('i5', 'ira', "[excited]Ask a grown-up at home: what work do you do to earn money? Then draw the journey of one note, from their work to your home."),
    # 8 end
    ('c10', 'chavanni', "[sure]Every rupee is somebody's work."),
    ('cs', 'chavanni', "[kind]Count it, save it, grow it. This was The Ways of Money."),
])

ATM_X = 760
# ================================================================ 1. cold open: the ATM at the colony gate
EP.shot('gate', reel_lines=['p1'], lines=['nr1', 'p1', 'm1'], pre=0.8, post=0.3, music='playful', **B, sky_tod='dusk',
        cam=move((540, 1150, 1.0), (620, 1250, 1.1)), sfx=[(0.3, 'footsteps')],
        actors=[papa(at=(560, 1880), arms='down', look=(0.5, -0.3), turn=0.3),
                monty(at=(300, 1880), arms=pick('m1', 'down', 'cover_eyes'), expr=pick('m1', 'curious', 'joy'),
                      look=(0.6, -0.4), turn=pick('m1', 0.3, -0.4))])
EP.shot('whirr', lines=['nr2', 'm2', 'p2'], pre=0.3, post=0.3, **B, sky_tod='dusk',
        atm_notes=lambda tl, d: smooth((tl - F('nr2', 0.5)) / 1.2),
        cam=move((680, 1300, 1.25), (650, 1320, 1.3)), sfx=[(lambda: F('nr2', 0.2), 'whir'), (lambda: F('nr2', 0.7), 'shutter')],
        actors=[papa(at=(560, 1880), arms=pick('m2', 'point_r', 'hips'), expr=pick('p2', 'kind', 'smug'), look=(-0.6, -0.2)),
                monty(at=(300, 1880), arms=pick('m2', 'cover_eyes', 'both_up'), expr=pick('m2', 'curious', 'shock'),
                      look=(0.7, -0.5), turn=0.3, jump=lambda tl, d: hop(tl, d) if T('m2') < tl < T('p2') else 0)])
EP.shot('crore', lines=['m3', 'p3'], pre=0.2, post=0.4, **B, sky_tod='dusk', atm_notes=1.0,
        cam=move((520, 1320, 1.2), (560, 1330, 1.25)),
        actors=[papa(at=(560, 1880), arms=pick('p3', 'hips', 'shrug'), hold='notes', expr='kind', look=(-0.6, -0.2)),
                monty(at=(300, 1880), arms=pick('p3', 'cheer', 'down'), expr=pick('p3', 'joy', 'thinking'),
                      look=(0.7, -0.5), turn=0.3, jump=lambda tl, d: hop(tl, d) if tl < T('p3') else 0)])
EP.shot('cliffhanger', lines=['m4', 'nr3'], pre=0.4, post=1.2, music='tension', set='kitchen', tiffins=8, steam=0.0,
        cam=move((540, 1200, 1.0), (520, 1300, 1.12)), sfx=[(at('nr3', 0.3), 'footsteps'), (at('nr3', -0.2, end=True), 'gulp')],
        props_back=[('box_atm', lambda tl, d: 640 + smooth((tl - F('nr3', 0.3)) / 2.4) * 660, 1880, 0.8)],
        actors=[Actor('monty', 'walk', at=(420, 1880), to=(1300, 1880), move=(lambda: F('nr3', 0.3), lambda: F('nr3', 0.3) + 2.4),
                      scale=1.12, arms='hips', expr='smug', look=(0.7, -0.3), turn=0.3)])
series_intro(EP)

# ================================================================ 2. paise ki paheli
paheli_shot(EP, 'i1', ['Where does', 'money come from?', '(NOT the ATM!)', ''], T)

# ================================================================ 3. sikka uchhalo
gullak_wakes(EP, 'nr4', 'c1', T, F)
EP.shot('where', lines=['m5'], pre=0.1, post=0.3, **R, cam=move((420, 1300, 1.05), (440, 1320, 1.12)),
        actors=[chavanni(arms='hips', smile=0.8, look=(0.3, 0.6)),
                monty(arms='both_up', expr='joy', look=(-0.6, -0.8), turn=-0.2),
                ira(expr='curious', hold='diary', look=(0.6, -0.7), turn=0.3)])
uchhalo_shot(EP, 'c2', T, F, at)

SAU = [dict(kind='tiffin', x=290, y=1200, s=2.3, cap='20 tiffins', cap_dy=55),
       dict(kind='note', x=720, y=1000, s=2.5, val='100', face=True, cap='Sau', cap_dy=125)]
board_shot(EP, 'sau', ['c3', 'i2', 'c4'], T, SAU, [('c3', 'Mumma'), ('c3', 'Sau!')], title='Where does Sau come from?',
           music='wise', chav=dict(arms='present'))
EP.shot('bankmoney', lines=['m6', 'p4'], pre=0.2, post=0.4, **R, cam=move((520, 1300, 1.05), (560, 1300, 1.1)),
        sfx=[(at('p4', -0.6), 'footsteps')],
        actors=[chavanni(arms='hips', smile=0.6),
                monty(arms=pick('m6', 'down', 'point_r'), expr='curious', look=(0.6, -0.5), turn=0.2),
                Actor('papa', 'walk', at=(1200, 1880), to=(820, 1880), move=(lambda: T('p4', -0.8), lambda: T('p4', 0.4)),
                      scale=1.0, arms='hips', expr=pick('p4', 'kind', 'smug'), look=(-0.7, -0.2), turn=-0.3)])
SAL = [dict(kind='tiffin', x=270, y=930, s=1.4, cap='Mumma: business', cap_dy=55, cap_size=40),
       dict(kind='bank', x=730, y=960, s=1.25, cap='Papa: salary', cap_dy=55, cap_size=40),
       dict(kind='book', x=360, y=1330, s=1.25, title='ACCOUNT', rows=('+ ₹100', '+ salary')),
       dict(kind='atm', x=800, y=1490, s=0.95, notes=lambda k: smooth(max(0, k - 3.2))),
       ]
board_shot(EP, 'salary', ['c5', 'c6', 'm7', 'c7'], T, SAL,
           [('c5', 'Papa'), ('c5', 'salary'), ('c6', 'account'), ('c6', 'ATM')], title='Earning',
           chav=dict(arms='point_up', at=(580, 1440), scale=0.5), sfx=[(lambda: said_at(EP, T, 'c6', 'window'), 'ding')])
EP.shot('gift', lines=['m8', 'c8', 'm9'], pre=0.2, post=0.3, **R, cam=move((430, 1320, 1.1), (460, 1300, 1.18)),
        actors=[chavanni(arms=pick('c8', 'hips', 'present'), smile=0.8),
                monty(arms=pick('m9', 'shrug', 'cheer'), expr=pick('m9', 'thinking', 'joy'), look=(-0.6, -0.8), turn=-0.2,
                      jump=lambda tl, d: hop(tl, d) if tl > T('m9') else 0),
                ira(expr='happy', hold='diary', look=(0.6, -0.7), turn=0.3)])
EP.shot('napkins', lines=['mu1', 'nr5', 'm10'], pre=0.3, post=0.3, **K, music='playful', tiffins=8,
        napkins=lambda tl, d: 1.0 - 0.95 * smooth((tl - T('nr5')) / max(T('m10', end=True) - T('nr5'), 0.5)),
        cam=move((560, 1300, 1.05), (560, 1320, 1.15)), sfx=[(at('nr5', 0.3), 'tap'), (at('nr5', 1.6), 'tap')],
        actors=[mumma(at=(860, 1880), arms=pick('mu1', 'down', 'point_l'), expr='sure', look=(-0.8, -0.2)),
                monty(at=(420, 1880), arms=lambda tl, d: 'write' if tl > T('nr5') else 'down', hold='napkin',
                      expr=pick('m10', 'curious', 'worried'), look=(0.5, 0.2), turn=0.3)])
EP.shot('earned', lines=['m11'], pre=0.3, post=0.6, **K, music='triumph', tiffins=8, napkins=0.0,
        cam=move((480, 1320, 1.25), (470, 1300, 1.32)), sfx=[(0.2, 'ting')],
        actors=[mumma(at=(820, 1880), arms='give', expr='happy', look=(-0.8, -0.2)),
                monty(at=(420, 1880), arms='coin_up', hold='coin10', expr='joy', look=(0.6, -0.4), turn=0.3,
                      jump=bounce(0.3, 0.2, 6))])

# ================================================================ 4. the twist: Monty's magic ATM
EP.shot('magicatm', lines=['nr6', 'i3', 'd1'], pre=0.4, post=0.4, **R, music='playful', fade=True,
        cam=move((560, 1300, 1.05), (640, 1340, 1.15)), props_back=[('box_atm', 700, 1720, 0.9)],
        actors=[dheeru(at=(700, 1500), scale=0.55, smile=0.4, lids=0.6),
                ira(at=(330, 1880), arms='hips', hold='diary', expr='smug', look=(0.7, -0.3), turn=0.3),
                monty(at=(180, 1880), arms='hips', expr='proud', look=(0.8, -0.2), turn=0.3)])
EP.shot('coin_in', lines=['m12', 'i4', 'd2'], pre=0.2, post=0.4, **R, cam=move((600, 1360, 1.2), (640, 1380, 1.3)),
        props_back=[('box_atm', 700, 1720, 0.9)], sfx=[(lambda: F('m12', 0.7), 'ting')],
        actors=[dheeru(at=(700, 1500), scale=0.55, smile=pick('d2', 0.3, 0.9), lids=0.55),
                ira(at=(330, 1880), arms=pick('i4', 'hips', 'clap'), hold='diary', expr=pick('i4', 'smug', 'joy'),
                    look=(0.7, -0.3), turn=0.3),
                monty(at=(500, 1880), arms=lambda tl, d: 'give' if tl < F('m12', 0.8) else 'hips', expr='proud',
                      look=(0.6, -0.2), turn=0.3)])
EP.shot('faster', lines=['p5'], pre=0.3, post=0.8, **R, music='finale', cam=move((540, 1300, 1.05), (560, 1280, 1.1)),
        props_back=[('box_atm', 640, 1720, 0.8)],
        actors=[dheeru(at=(640, 1520), scale=0.5, smile=0.3, lids=0.7),
                papa(at=(860, 1880), arms='hips', expr='smug', look=(-0.7, -0.2)),
                monty(at=(400, 1880), arms='cover_eyes', expr='joy', look=(0.6, -0.3), turn=0.3),
                ira(at=(180, 1880), arms='clap', hold='diary', expr='joy', look=(0.6, -0.3), turn=0.3)])

# ================================================================ 5. heart to heart
EP.shot('heart', lines=['nr7'], pre=0.4, post=0.8, **K, music='wise', tiffins=8, steam=0.6,
        cam=move((540, 1200, 1.0), (540, 1150, 1.05)),
        actors=[mumma(at=(820, 1880), arms='down', expr='kind', look=(-0.6, -0.2)),
                papa(at=(640, 1880), arms='down', expr='kind', look=(-0.4, -0.2), scale=0.98),
                monty(at=(400, 1880), arms='wave', wave=0.5, expr='kind', look=(0.2, 0.2), turn=0.1),
                ira(at=(190, 1880), arms='wave', wave=0.4, hold='diary', expr='kind', look=(0.2, 0.2), turn=0.1)])

# ================================================================ 6. money words, 7. try it at home, 8. end
words_shot(EP, 'c9', [('EARN', 'to get money for your work'), ('SALARY', 'what a job pays you, every month'),
                      ('ATM', 'gives you only your own money')], T, at)
EP.shot('try', lines=['i5'], pre=0.4, post=0.8, **R, fade=True, cam=move((400, 1340, 1.08), (420, 1300, 1.14)),
        actors=[chavanni(arms='hips', smile=0.9),
                ira(arms=lambda tl, d: 'up' if tl < F('i5', 0.2) else 'give', hold='diary', expr='joy', look=(0.6, -0.3), turn=0.3),
                monty(arms='cheer', expr='joy', look=(-0.7, -0.3), turn=-0.2, jump=bounce(0.5, 0.15, 5))])
end_shot(EP, ['c10', 'cs'])

# The 2:59 Reel copy (MON_REEL=1) keeps the hook, the riddle and the main lesson: where money comes from.
for _s in EP.shots:
    if _s.name in ('whirr', 'rattle', 'where', 'bankmoney', 'gift', 'napkins', 'earned', 'faster', 'heart', 'words', 'try'):
        _s.reel = False
    if _s.name == 'salary':
        _s.reel_lines = ['c5', 'c6', 'c7']
