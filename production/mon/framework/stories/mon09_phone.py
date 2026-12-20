"""The Ways of Money, Season 1, Episode 9: The Phone That Pays (paying with a QR code moves money from one bank
account to another; the phone only sends the message, the money stays in the bank; never share a PIN; a "you won a
prize" message that asks for a PIN is a trick).
Plan: the Money channel's 01-series-plan.md, S1E9, with the storybook narrator, a cold open cliffhanger and the
series intro (docs/rules/episodes.md). ElevenLabs voices. The plan's Pixel crossover is left out: this kit has no
Pixel art, and Shunya was the crossover in mon06.
Sums: two kulfis at 40 = 80 rupees."""
from mon.engine import *
from mon.staging import *
from mon.intro import series_intro

EP = Episode(
    id='mon09', title='The Phone That Pays', subtitle='The Ways of Money · Episode 9',
    nugget='A phone can pay, but your PIN stays a secret.',
    nugget_sub='Scanning a QR code tells the bank to move money. Never share a PIN or a code, even for a prize.',
    source='', tod='morning', rain=False, seed=39, tts='eleven',
    quotes=[("NFO Grades 1-2 handbook", "Digital Money & Money Safety"),
            ("SCO International Finance Olympiad, Grade 6", "digital payments")])
EP.source_head = 'Find this in your Olympiad and school books'
EP.syllabus = True
T, F, pick, after, at = timers(EP)

EP.lines([
    # 1 cold open: no notes, no coins
    ('nr1', 'narrator', "[kind]On Sunday evening, Papa took Ira and Monty for kulfi at the haat. Two kulfis, eighty rupees."),
    ('k1', 'kulfi', "[joy]No change needed, sir! Just scan the code on my cart."),
    ('m1', 'monty', "[shock]Papa paid with his phone? No notes? No coins? It's magic!"),
    ('nr2', 'narrator', "[curious]That night, Mumma's phone went ping. A message: You won ten thousand rupees! Send your PIN to get your prize!"),
    ('m2', 'monty', "[excited]We're rich! Mumma, what's your PIN? I'll send it right now!"),
    ('nr3', 'narrator', "[tense]Was it really a prize? Or was somebody trying to trick the family?"),
    # 2 paise ki paheli
    ('i1', 'ira', "[curious]Today's riddle. Papa paid the kulfi wala without a single note or coin. [question]So how did the money get to him?"),
    # 3 sikka uchhalo
    ('nr4', 'narrator', "[curious]Up on the shelf, Nani's old clay gullak began to rattle. Ting. Ting. Ting."),
    ('c1', 'chavanni', "[curious]A phone that pays? In my day, money had to jingle in a pocket! Now it whooshes through the air. Let's find out."),
    ('c2', 'chavanni', "[proud]Ab main chalti nahi... par sab jaanti hoon! Chalo, sikka uchhalo!"),
    ('c3', 'chavanni', "[kind]When Papa scans the QR code, his phone tells his bank: send eighty rupees to the kulfi wala's bank. The money moves from one account to the other."),
    ('m3', 'monty', "[question]So the phone is a magic gullak?"),
    ('c4', 'chavanni', "[smug]No! The phone only carries the message. The money stays in the bank. And the bank only listens when Papa types his secret PIN."),
    ('c5', 'chavanni', "[sure]A PIN is like the key to your bank. Never tell it to anyone. Not a friend, not a caller, not a message that says you won a prize."),
    # 4 the twist: the prize message
    ('i2', 'ira', "[worried]Monty, wait! Chavanni said never share a PIN!"),
    ('mu1', 'mumma', "[kind]Good catch, Ira. A real prize never asks for your PIN. This message is a trick to take our money. We delete it, and we tell the bank."),
    ('m4', 'monty', "[shock]So somebody tried to steal our money with one message?"),
    ('mu2', 'mumma', "[kind]Yes. That's why only grown-ups use the phone to pay, and a PIN stays a secret."),
    ('m5', 'monty', "[kind]Sorry, Mumma. No more prizes for me."),
    # 5 heart to heart
    ('nr7', 'narrator', "[kind]Little one, a phone can pay, but only a grown-up should use it to pay. Never share a PIN or a code with anyone, even if a message promises a prize. If a message asks for money or a secret number, show it to a grown-up right away."),
    # 6 money words
    ('c6', 'chavanni', "Money Words! QR code: a square of dots that tells the phone who to pay. PIN: a secret number that unlocks your bank. Scam: a trick to steal money."),
    # 7 try it at home
    ('i3', 'ira', "[excited]Make a family rule card: We never share a PIN or a code. We show strange messages to a grown-up. Stick it on your fridge!"),
    # 8 end
    ('c7', 'chavanni', "[sure]A phone can pay, but your PIN stays a secret."),
    ('cs', 'chavanni', "[kind]Count it, save it, grow it. This was The Ways of Money."),
])

QR_CART = dict(props_back=(('qr_stand', 640, 1700, 0.9),))

# ================================================================ 1. cold open: no notes, no coins
EP.shot('haat', lines=['nr1', 'k1'], pre=0.8, post=0.3, music='playful', **H, sky_tod='sunset',
        cam=move((560, 1240, 1.0), (600, 1300, 1.08)), sfx=[(0.3, 'footsteps')],
        actors=[kulfi(at=(860, 1880), arms=pick('k1', 'hips', 'offer'), expr='happy'),
                papa(at=(420, 1880), arms='give', hold='phone', expr='kind', look=(0.6, -0.2), turn=0.3),
                monty(at=(220, 1880), arms='down', expr='curious', look=(0.6, -0.3), turn=0.3)])
EP.shot('paid', lines=['m1'], pre=0.2, post=0.4, **H, sky_tod='sunset', **QR_CART,
        cam=move((420, 1300, 1.1), (420, 1340, 1.18)), sfx=[(0.1, 'ting')],
        actors=[papa(at=(560, 1880), arms='give', hold='phone_paid', expr='happy', look=(-0.6, -0.2), turn=-0.3),
                monty(at=(300, 1880), arms='both_up', expr='shock', look=(0.6, -0.3), turn=0.3,
                      jump=lambda tl, d: hop(tl, d))])
EP.shot('ping', lines=['nr2', 'm2'], pre=0.3, post=0.3, **K, tiffins=0, cam=move((560, 1300, 1.05), (580, 1320, 1.12)),
        sfx=[(0.4, 'ting')],
        actors=[mumma(at=(820, 1880), arms='give', hold='phone_msg', expr=pick('m2', 'curious', 'worried'), look=(-0.7, -0.2)),
                monty(at=(520, 1880), arms=pick('m2', 'down', 'both_up'), expr=pick('m2', 'curious', 'joy'), look=(0.6, -0.3),
                      turn=0.3, jump=lambda tl, d: hop(tl, d) if tl > T('m2') else 0)])
EP.shot('cliffhanger', lines=['nr3'], pre=0.3, post=1.2, music='tension', **K, tiffins=0,
        cam=move((700, 1240, 1.05), (780, 1300, 1.3)), sfx=[(at('nr3', -0.4, end=True), 'gulp')],
        actors=[mumma(at=(820, 1880), arms='give', hold='phone_msg', expr='worried', look=(-0.3, 0.2))])
series_intro(EP)

# ================================================================ 2. paise ki paheli
paheli_shot(EP, 'i1', ['Papa paid ₹80.', 'No notes, no coins.', 'How did the money', 'get there?'], T)

# ================================================================ 3. sikka uchhalo
gullak_wakes(EP, 'nr4', 'c1', T, F)
uchhalo_shot(EP, 'c2', T, F, at)
FLOW = [dict(kind='phone', x=540, y=850, s=0.9, screen='qr'),
        dict(kind='bank', x=250, y=1200, s=0.9, cap="Papa's bank", cap_dy=130, cap_size=40),
        dict(kind='text', x=540, y=1170, s=0.9, txt='₹80 →', col='#a8f0b8'),
        dict(kind='bank', x=820, y=1200, s=0.9, cap="Kulfi wala's bank", cap_dy=130, cap_size=40)]
for i, it in enumerate(FLOW):
    it['at'] = (0, 1, 2, 2)[i]
board_shot(EP, 'flow', ['c3', 'm3', 'c4'], T, FLOW, [('c3', 'QR'), ('c3', 'his bank'), ('c3', 'moves')],
           title='How a phone pays', music='wise', chav=dict(arms='present'))
PIN = [dict(kind='lock', x=540, y=920, s=2.0, label='PIN'),
       dict(kind='text', x=540, y=1260, s=0.8, txt='Never share it!', col='#ffb0a8')]
PIN[1]['at'] = 1
board_shot(EP, 'pin', ['c5'], T, PIN, [('c5', 'PIN'), ('c5', 'Never')], title='A PIN is a key', chav=dict(arms='hips'))

# ================================================================ 4. the twist: the prize message
EP.shot('trick', lines=['i2', 'mu1', 'm4', 'mu2', 'm5'], pre=0.2, post=0.6, **K, tiffins=0, music='finale',
        cam=move((540, 1280, 1.02), (540, 1260, 1.06)),
        actors=[mumma(at=(820, 1880), arms='give', hold=pick('mu1', 'phone_msg', 'phone'), expr='kind', look=(-0.7, -0.2)),
                monty(at=(540, 1880), arms=pick('m4', 'down', 'both_up'), expr=lambda tl, d: 'kind' if tl > T('m5') else ('shock' if tl > T('m4') else 'curious'),
                      look=(0.6, -0.3), turn=0.3),
                ira(at=(260, 1880), hold='diary', arms=pick('mu1', 'point_r', 'hips'), expr=pick('mu1', 'worried', 'smug'),
                    look=(0.6, -0.3), turn=0.3)])

# ================================================================ 5. heart to heart
EP.shot('heart', lines=['nr7'], pre=0.4, post=0.8, **R, music='wise', balcony_tod='sunset',
        cam=move((520, 1260, 1.0), (520, 1220, 1.05)),
        actors=[chavanni(arms='hips', smile=0.9),
                ira(hold='diary', expr='kind', look=(0.4, -0.7), turn=0.2),
                monty(arms='down', expr='kind', look=(0.3, -0.8), turn=0.1)])

# ================================================================ 6. money words, 7. try it at home, 8. end
words_shot(EP, 'c6', [('QR CODE', 'tells the phone who to pay'), ('PIN', 'a secret number for your bank'),
                      ('SCAM', 'a trick to steal money')], T, at)
EP.shot('try', lines=['i3'], pre=0.4, post=0.8, **R, fade=True, cam=move((400, 1340, 1.08), (420, 1300, 1.14)),
        actors=[chavanni(arms='hips', smile=0.9),
                ira(arms=lambda tl, d: 'up' if tl < F('i3', 0.2) else 'write', hold='marker', expr='joy', look=(0.6, -0.3), turn=0.3),
                monty(arms='cheer', expr='joy', look=(-0.7, -0.3), turn=-0.2, jump=bounce(0.5, 0.15, 5))])
end_shot(EP, ['c7', 'cs'])

# The 2:59 Reel copy (MON_REEL=1) keeps the hook, the riddle, how a phone pays, the PIN, the trick and the safety words.
REEL_CUT = ('rattle', 'rollout', 'uchhalo', 'words', 'try')
REEL_LINES = dict(trick=['i2', 'mu1', 'm5'])
for _s in EP.shots:
    if _s.name in REEL_CUT:
        _s.reel = False
    if _s.name in REEL_LINES:
        _s.reel_lines = REEL_LINES[_s.name]
