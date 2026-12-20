"""The Ways of Money, Season 1, Episode 5: A Hundred Rupees for the Week (a first budget: plan where every rupee
goes before spending; keep a record of money in, money out and what's left).
Plan: the Money channel's 01-series-plan.md, S1E5, written in the series voice with the storybook narrator, a cold
open cliffhanger and the series intro (docs/rules/episodes.md). ElevenLabs voices.
Sums: Ira 10 x 5 = 50 snacks + 10 pencil + 20 notebook = 80, 100 - 80 = 20 left; Monty 50 + 50 = 100 by Tuesday;
Monty's new budget 50 + 20 + 20 + 10 = 100."""
from mon.engine import *
from mon.staging import *
from mon.intro import series_intro

EP = Episode(
    id='mon05', title='A Hundred Rupees for the Week', subtitle='The Ways of Money · Episode 5',
    nugget='Plan first, then spend, and write it down.',
    nugget_sub='A budget is a plan for your money. A record shows money in, money out, and what is left.',
    source='', tod='morning', rain=False, seed=35, tts='eleven',
    quotes=[("NFO Grades 1-2 handbook", "Budgeting"),
            ("SCO International Finance Olympiad, Grade 2", "Earning and Basic Budgeting"),
            ("School: money and bills in your maths book", "Classes 4 and 5")])
EP.source_head = 'Find this in your Olympiad and school books'
EP.syllabus = True
T, F, pick, after, at = timers(EP)

EP.lines([
    # 1 cold open
    ('nr1', 'narrator', "[kind]On Monday morning, Papa gave Ira and Monty a hundred rupees each. For the whole school week."),
    ('p1', 'papa', "[sure]Your snacks for five days, and a notebook. It has to last till Friday."),
    ('m1', 'monty', "[excited]A hundred rupees! I'm a crorepati!"),
    ('m2', 'monty', "[joy]Kulfi Uncle! Kulfi for all my friends!"),
    ('k1', 'kulfi', "[joy]Five kulfis! That's fifty rupees, Monty Baba."),
    ('nr2', 'narrator', "[curious]On Tuesday, Monty bought a bouncy ball and a giant packet of chips. Another fifty rupees."),
    ('nr3', 'narrator', "[tense]And on Wednesday morning, Monty opened his wallet... and a little moth flew out. It was only Wednesday."),
    # 2 paise ki paheli
    ('i1', 'ira', "[curious]Today's riddle. A hundred rupees, five school days. [question]How do you make it last till Friday?"),
    # 3 sikka uchhalo
    ('nr4', 'narrator', "[curious]Up on the shelf, Nani's old clay gullak began to rattle. Ting. Ting. Ting."),
    ('c1', 'chavanni', "[smug]Empty by Wednesday! In nineteen eighty-eight, I lived in a college boy's wallet. Every month, his money was gone by the tenth."),
    ('m3', 'monty', "[worried]My tummy is empty too. What do I do?"),
    ('c2', 'chavanni', "[proud]Ab main chalti nahi... par sab jaanti hoon! Chalo, sikka uchhalo!"),
    ('c3', 'chavanni', "[kind]What you need is a budget. A budget is a plan for your money. Before you spend, you decide where every rupee will go."),
    ('i2', 'ira', "[proud]I made one on Monday! Snacks, ten rupees a day, for five days. That's fifty. A pencil, ten. A notebook, twenty."),
    ('c4', 'chavanni', "[sure]Fifty, ten and twenty make eighty. And a hundred minus eighty?"),
    ('i3', 'ira', "[joy]Twenty rupees left over!"),
    ('c5', 'chavanni', "[kind]And every evening, Ira writes down what she really spent. That's called keeping a record. Money in, money out, and what's left."),
    ('m4', 'monty', "[thinking]I can write a record too. Monday, kulfi party, fifty. Tuesday, ball and chips, fifty. [disappointed]Left... zero."),
    ('c6', 'chavanni', "[kind]A record tells you a story. What does yours say?"),
    ('m5', 'monty', "[disappointed]That I spent my whole week in two days."),
    ('d1', 'dheeru', "[proud]I... eat... one... leaf... a... day."),
    ('i4', 'ira', "[sarcastic]That's a very slow budget, Dheeru."),
    # 4 the twist
    ('nr5', 'narrator', "[kind]On Thursday at snack time, Monty sat alone with his empty wallet. Then Ira sat down next to him."),
    ('i5', 'ira', "[kind]I have twenty rupees left over, remember? Ten for your snack today, and ten for tomorrow."),
    ('m6', 'monty', "[shock]You saved... and now you're sharing it with ME?"),
    ('i6', 'ira', "[smug]That's why it's called a budget, not a kulfi party."),
    ('nr6', 'narrator', "[kind]The next Monday, Monty sat at the kitchen table with a pencil, before he spent a single rupee."),
    ('m7', 'monty', "[sure]Snacks, fifty. Notebook, twenty. Twenty for my gullak. And ten... for ONE kulfi. That's a hundred!"),
    ('p2', 'papa', "[joy]Now that's a budget!"),
    ('m8', 'monty', "[joy]And this kulfi will taste even better, because I planned it."),
    # 5 heart to heart
    ('nr7', 'narrator', "[kind]Little one, money doesn't run away by itself. It goes where we send it. So make a plan, write it down, and your money will still be there on Friday."),
    # 6 money words
    ('c7', 'chavanni', "Money Words! Budget: a plan for your money, made before you spend. Record: writing down what you really spent. Balance: the money that is left."),
    # 7 try it at home
    ('i7', 'ira', "[excited]Pretend you have a hundred rupees for a week. Write a budget: what will you buy, and how much is left? Then keep a record for one real week!"),
    # 8 end
    ('c8', 'chavanni', "[sure]Plan first, then spend, and write it down."),
    ('cs', 'chavanni', "[kind]Count it, save it, grow it. This was The Ways of Money."),
])



def moth(ctx, tl, t0):
    """A little grey moth flies up out of Monty's empty wallet (from t0)."""
    if tl < t0:
        return
    k = min(1.0, (tl - t0) / 2.2)
    x, y = 560 + 160 * k + 30 * math.sin(tl * 5), 1500 - 560 * k
    flap = abs(math.sin(tl * 22))
    for sgn in (-1, 1):
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(sgn, 1)
        ctx.move_to(0, 0)
        ctx.curve_to(30, -40 * flap - 6, 62, -20 * flap, 46, 10)
        ctx.curve_to(36, 26, 12, 16, 0, 0)
        ctx.set_source_rgba(0.62, 0.6, 0.56, 1)
        ctx.fill_preserve()
        ctx.set_source_rgba(0.2, 0.2, 0.25, 1)
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.restore()
    ctx.save()
    ctx.translate(x, y + 6)
    ctx.scale(1, 2.2)
    ctx.arc(0, 0, 7, 0, 2 * math.pi)
    ctx.restore()
    ctx.set_source_rgba(0.35, 0.33, 0.3, 1)
    ctx.fill()


# ================================================================ 1. cold open
EP.shot('monday', lines=['nr1', 'p1', 'm1'], pre=0.8, post=0.3, music='playful', **K, tiffins=8,
        cam=move((540, 1260, 1.0), (520, 1280, 1.08)), sfx=[(at('nr1', 2.0), 'ting')],
        actors=[papa(at=(820, 1880), arms=pick('p1', 'give', 'hips'), hold='note100', expr='kind', look=(-0.7, -0.2)),
                ira(at=(240, 1880), hold='diary', expr='happy', look=(0.6, -0.3), turn=0.3),
                monty(at=(500, 1880), arms=pick('m1', 'down', 'both_up'), hold='note100', expr=pick('m1', 'curious', 'joy'),
                      look=(0.6, -0.3), turn=0.3, jump=lambda tl, d: hop(tl, d) if tl > T('m1') else 0)])
EP.shot('kulfiparty', lines=['m2', 'k1'], pre=0.3, post=0.3, **H, cam=move((620, 1260, 1.08), (660, 1280, 1.15)),
        bell=lambda tl, d: 1.0 if tl < 1.2 else 0.0, sfx=[(0.2, 'bell'), (at('k1', 0.3), 'ting')],
        actors=[kulfi(at=(860, 1875), arms=pick('k1', 'down', 'give'), hold='kulfi', expr='joy'),
                monty(at=(520, 1880), arms='give', hold='note100', expr='joy', look=(0.7, -0.3), turn=0.3,
                      jump=bounce(0.3, 0.15, 6))])
EP.shot('tuesday', lines=['nr2'], pre=0.3, post=0.3, **H, cam=move((480, 1260, 1.05), (440, 1280, 1.1)),
        sfx=[(at('nr2', 1.8), 'boing'), (at('nr2', 3.0), 'boing')],
        actors=[monty(at=(440, 1880), arms='hold_up', hold='ball', expr='joy', look=(0.4, -0.6), turn=0.2,
                      jump=bounce(0.5, 0.2, 5))])
EP.shot('cliffhanger', lines=['nr3'], pre=0.4, post=1.2, music='tension', **R,
        cam=move((520, 1280, 1.05), (520, 1420, 1.5)), sfx=[(lambda: F('nr3', 0.55), 'whoosh')],
        actors=[monty(at=(520, 1880), arms='give', hold='bag', expr=lambda tl, d: 'shock' if tl > F('nr3', 0.5) else 'curious',
                      look=(0, 0.4))], fx=lambda ctx, tl, tg, d: moth(ctx, tl, F('nr3', 0.55)))
series_intro(EP)

# ================================================================ 2. paise ki paheli
paheli_shot(EP, 'i1', ['₹100,', 'five school days.', 'How do you make it', 'last till Friday?'], T)

# ================================================================ 3. sikka uchhalo
gullak_wakes(EP, 'nr4', 'c1', T, F)
EP.shot('hungry', lines=['m3'], pre=0.1, post=0.3, **R, cam=move((420, 1300, 1.05), (440, 1320, 1.12)),
        actors=[chavanni(arms='hips', smile=0.5, look=(0.3, 0.6)),
                monty(arms='shrug', expr='worried', look=(-0.6, -0.8), turn=-0.2),
                ira(expr='curious', hold='diary', look=(0.6, -0.7), turn=0.3)])
uchhalo_shot(EP, 'c2', T, F, at)
BUDGET = [dict(kind='label', x=620, y=760, s=1.4, txt='Money in: ₹100', col='#dff5e6', fg='#1f6b3a'),
          dict(kind='kulfi', x=260, y=1090, s=1.8, cap='snacks ₹10 x 5 = ₹50', cap_dy=90, cap_size=44),
          dict(kind='label', x=780, y=960, s=1.3, txt='pencil ₹10'),
          dict(kind='book', x=780, y=1120, s=1.0, title='NOTEBOOK', rows=('₹20',)),
          dict(kind='text', x=500, y=1290, s=0.9, txt='50 + 10 + 20 = ₹80'),
          dict(kind='text', x=460, y=1440, s=1.0, txt='Left: ₹20', col='#a8f0b8')]
board_shot(EP, 'budget', ['c3', 'i2', 'c4', 'i3'], T, BUDGET,
           [('c3', 'budget'), ('i2', 'Snacks'), ('i2', 'pencil'), ('i2', 'notebook'), ('c4', 'eighty'), ('i3', 'Twenty')],
           title="Ira's budget", music='wise', chav=dict(arms='present'))
RECORD = [dict(kind='book', x=540, y=820, s=1.2, title='IRA', rows=('In  ₹100', 'Mon  -₹10', 'Tue  -₹20', 'Wed  -₹10')),
          dict(kind='book', x=540, y=1180, s=1.2, title='MONTY', rows=('In  ₹100', 'Mon  -₹50', 'Tue  -₹50', 'Left  ₹0')),
          dict(kind='label', x=420, y=1460, s=1.3, txt='Left: ₹0', col='#ffe2d6', fg='#b03a2e')]
board_shot(EP, 'record', ['c5', 'm4', 'c6', 'm5'], T, RECORD,
           [('c5', 'record'), ('m4', 'Monday'), ('m4', 'zero')], title='Keeping a record', chav=dict(arms='point_up'))
EP.shot('leaf', lines=['d1'], pre=0.3, post=0.4, **R, cam=move(DHEERU_CAM, (820, 1400, 2.4)),
        actors=[dheeru(smile=0.7, lids=0.5)])
EP.shot('slowbudget', lines=['i4'], pre=0.2, post=0.5, **R, cam=move((440, 1300, 1.05), (460, 1280, 1.1)),
        actors=[chavanni(arms='hips', smile=0.8),
                monty(arms='down', expr='worried', look=(-0.6, -0.8), turn=-0.2),
                ira(expr='smug', hold='diary', arms='hips', look=(0.6, -0.7), turn=0.3)])

# ================================================================ 4. the twist: Ira shares
EP.shot('alone', lines=['nr5'], pre=0.4, post=0.3, **H, music='calm', fade=True,
        cam=move((520, 1300, 1.05), (520, 1320, 1.15)),
        actors=[monty(at=(520, 1880), arms='down', hold='bag', expr='worried', look=(0.2, 0.3), turn=0.1)])
EP.shot('thursday', lines=['i5', 'm6', 'i6'], pre=0.2, post=0.5, **H, cam=move((580, 1300, 1.08), (590, 1300, 1.12)),
        sfx=[(at('i5', 1.0), 'ting')],
        actors=[monty(at=(450, 1880), arms=pick('m6', 'down', 'both_up'), hold='bag', expr=pick('m6', 'worried', 'shock'),
                      look=(0.6, 0.0), turn=0.3),
                ira(at=(720, 1880), arms=pick('i5', 'give', 'hips', end=True), hold='note20', expr=pick('i6', 'kind', 'smug'),
                    look=(-0.6, -0.1), turn=-0.3)])
EP.shot('nextmonday', lines=['nr6', 'm7', 'p2', 'm8'], pre=0.4, post=0.6, **K, music='triumph', tiffins=8,
        slate_lines=("MONTY'S BUDGET", 'SNACKS 50 · BOOK 20', 'GULLAK 20 · KULFI 10'),
        cam=move((540, 1260, 1.0), (520, 1240, 1.06)), sfx=[(at('m7', 0.3), 'chalk'), (at('p2', 0.1), 'tada')],
        actors=[papa(at=(820, 1880), arms=pick('p2', 'down', 'cheer'), expr=pick('p2', 'kind', 'joy'), look=(-0.7, -0.2)),
                monty(at=(500, 1880), arms=pick('m8', 'write', 'hold_up'), hold=pick('m8', 'marker', 'kulfi'), expr='joy',
                      look=(0.6, -0.3), turn=0.3),
                ira(at=(230, 1880), hold='diary', arms='clap', expr='joy', look=(0.6, -0.3), turn=0.3)])

# ================================================================ 5. heart to heart
EP.shot('heart', lines=['nr7'], pre=0.4, post=0.8, **H, music='wise', sky_tod='sunset',
        cam=move((540, 1200, 1.0), (540, 1150, 1.05)),
        actors=[kulfi(at=(860, 1875), expr='happy'),
                monty(at=(520, 1880), arms='hold_up', hold='kulfi', expr='kind', look=(0.2, 0.2), turn=0.1),
                ira(at=(250, 1880), hold='diary', expr='kind', look=(0.2, 0.2), turn=0.1)])

# ================================================================ 6. money words, 7. try it at home, 8. end
words_shot(EP, 'c7', [('BUDGET', 'a plan for your money, before you spend'), ('RECORD', 'writing down what you really spent'),
                      ('BALANCE', 'the money that is left')], T, at)
EP.shot('try', lines=['i7'], pre=0.4, post=0.8, **R, fade=True, cam=move((400, 1340, 1.08), (420, 1300, 1.14)),
        actors=[chavanni(arms='hips', smile=0.9),
                ira(arms=lambda tl, d: 'up' if tl < F('i7', 0.2) else 'write', hold='diary', expr='joy', look=(0.6, -0.3), turn=0.3),
                monty(arms='write', hold='marker', expr='joy', look=(-0.7, -0.3), turn=-0.2)])
end_shot(EP, ['c8', 'cs'])

# The 2:59 Reel copy (MON_REEL=1) keeps the hook, the riddle, Ira's budget, the record and Monty's new budget.
REEL_CUT = ('tuesday', 'rattle', 'hungry', 'leaf', 'slowbudget', 'alone', 'heart', 'words', 'try')
REEL_LINES = dict(monday=['nr1', 'p1'], budget=['c3', 'i2', 'c4', 'i3'], record=['m4', 'm5'], thursday=['i5', 'm6'],
                  nextmonday=['m7', 'p2'])
for _s in EP.shots:
    if _s.name in REEL_CUT:
        _s.reel = False
    if _s.name in REEL_LINES:
        _s.reel_lines = REEL_LINES[_s.name]
