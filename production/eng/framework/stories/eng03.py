"""The Ways of English, Season 1, Episode 3: The Train That Wouldn't Go (verbs: doing words; is, am, are).
Script: /mnt/project-files/waysofwise-english/s1e03-the-train-that-wouldnt-go.md (modelled on eng01.py)."""
import math
from eng.engine import *
from eng.engine import CAST
from eng.people import PEOPLE, HATS, person
from eng.sets import PROPS
from eng import shabd, scisets

EP = Episode(
    id='eng03', title="The Train That Wouldn't Go", subtitle='The Ways of English · Episode 3',
    nugget="A sentence without a verb is a train without steam. It just sits there.",
    nugget_sub="Verbs are doing words: run, eat, wave, whistle. Is, am and are are verbs too: they tell us what something is, or how it is.",
    source='', tod='morning', rain=False, seed=21,
    quotes=[("Class 2 English · Mridang", "Action words (\"It is Fun\")"),
            ("Class 3 English · Santoor", "Action words (\"Colours\")")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True

# ---- two small speaking parts: the train driver (seen in the cab window) and a passenger heard off screen
PEOPLE['driver'] = dict(PEOPLE['pappu'], name='driver', top='#2f4f7f', top_shade='#203a60', top_print='#2f4f7f',
                        check=False, pen=False, cap='driver')
CAST['driver'] = dict(pal=None, kind='human', voice='pappu', size=1.0, sub='#ffd9a8')
CAST['passenger'] = dict(pal=None, kind='human', voice='dadi', size=1.0, sub='#e8dcc8')


def _hat_driver(ctx, P, hx, hy, hr, s, lw, t):
    shabd._cap(ctx, hx, hy, hr, s, lw, hr * 0.98, hr * 0.55, hy - hr * 0.6, '#2a2a30', '#d23a32')


HATS['driver'] = _hat_driver

EP.lines([
    # 1 cold open
    ('b1', 'bittu', "[proud]Attention please! The nine fifteen train. To Hilltop. On platform number one. Thank you."),
    ('a1', 'aunty', "[question]The train... what? Is it coming? Is it going? [worried]Has it already gone?"),
    ('p1', 'passenger', "[question]Is it on fire?"),
    ('b2', 'bittu', "[surprised]I told them everything! The train, the time, the place!"),
    ('n1', 'nanu', "[kind]You told them everything, Bittu. Except what the train is doing."),
    # 2 attention please
    ('b3', 'bittu', "[disappointed]Attention please. Today's question is arriving on platform number one."),
    ('r1', 'rumi', "[curious]Bittu said the train, the time and the platform. [question]So what was missing?"),
    # 3 word by word
    ('m1', 'myna', "[sarcastic]Ahem! A train, a time and a platform. Lovely nouns. And not one single verb."),
    ('b4', 'bittu', "[question]What's a verb?"),
    ('m2', 'myna', "[sure]A doing word. It tells us what someone or something does. [teacher]Ahem! Chalo, word by word!"),
    ('m3', 'myna', "[question]What could the train do? Fill the gap."),
    ('r2', 'rumi', "[thinking]It... leaves!"),
    ('b5', 'bittu', "[excited]It arrives! It waits! It whistles! It goes choo choo!"),
    ('m4', 'myna', "[joy]Leaves, arrives, waits, whistles. All verbs. A sentence without a verb is a train without steam. It just sits there."),
    ('r3', 'rumi', "[curious]So how do I know if a word is a verb?"),
    ('m5', 'myna', "[sure]Ask: can I do it? Let's test. Verb or not? I call it, you do it. Run!"),
    ('m6', 'myna', "[teacher]Hop!"),
    ('m7', 'myna', "[teacher]Wave!"),
    ('m8', 'myna', "[smug]Bench!"),
    ('b6', 'bittu', "[worried]I can't do a bench!"),
    ('r4', 'rumi', "[joy]Because \"bench\" isn't a verb. It's a noun! You can sit on a bench, but you can't bench."),
    ('m9', 'myna', "[teacher]Splendid. Sneeze!"),
    ('m10', 'myna', "[teacher]And... sleep."),
    ('n2', 'nanu', "[sarcastic]That one he knows very well."),
    ('r5', 'rumi', "[excited]Verbs are everywhere! Look. Nanu whistles. Chompu chews. Flippy flips. Myna Ma'am flies."),
    ('m11', 'myna', "[smug]Gracefully. Myna Ma'am flies gracefully."),
    ('b7', 'bittu', "[thinking]And the clock... ticks! And the kettle in the tea stall... boils! And Suitcase Aunty..."),
    ('a2', 'aunty', "[question]...worries?"),
    ('b8', 'bittu', "[joy]Worries! That's a verb too!"),
    ('m12', 'myna', "[kind]It is. Worrying is something you do. Ask Suitcase Aunty, she does it all day."),
    ('m13', 'myna', "[sure]Now here's a secret. A sentence can be very short, as long as it has a verb."),
    ('r6', 'rumi', "[surprised]Two words, and it's a whole sentence?"),
    ('m14', 'myna', "[proud]A naming word and a doing word. Who, and what she does. That's enough."),
    ('b9', 'bittu', "[excited]Even shorter! Run!"),
    ('m15', 'myna', "[joy]One word. \"Run!\" The doer is hiding, but the verb is there."),
    ('r7', 'rumi', "[thinking]But what about \"The train is late\"? Nobody is doing anything."),
    ('m16', 'myna', "[kind]Clever girl. Is, am and are are verbs too. They don't show an action. They tell us what something is, or how it is. I am a myna. You are a station master's granddaughter. The train is late."),
    ('n3', 'nanu', "[sarcastic]The train is always late."),
    ('r8', 'rumi', "[joy]Ooh, new word! \"Verb.\" Into the wallet!"),
    # 4 the twist
    ('b10', 'bittu', "[proud]Attention please. The nine fifteen train to Hilltop arrives on platform number one. It leaves at nine twenty. Please get on quickly."),
    ('a3', 'aunty', "[joy]Arrives! Leaves! Get on! Now I know what to DO!"),
    ('d1', 'driver', "[question]Nanu ji, where is the green flag?"),
    ('n4', 'nanu', "[sure]Chompu. Stop. Drop. Give."),
    ('m17', 'myna', "[smug]Three verbs. And even the goat understood."),
    ('b11', 'bittu', "[joy]The train GOES! [proud]That's my favourite verb!"),
    # 5 ticket words
    ('tw1', 'myna', "[teacher]Ticket Words! Verb: a doing word that tells us what someone or something does."),
    ('tw2', 'myna', "[teacher]Action: something you can do, like run, hop or wave."),
    ('tw3', 'myna', "[teacher]Is, am, are: verbs that tell us what something is, or how it is."),
    # 6 try it at home
    ('r9', 'rumi', "[excited]Play Verb Charades with your family. One person acts out a verb, like brushing, dancing or yawning, and everyone else guesses it. Then make a two-word sentence with your own name: \"Rumi reads.\""),
    ('b12', 'bittu', "[joy]\"Bittu eats.\" \"Bittu sleeps.\" \"Bittu eats again.\""),
    # 7 end
    ('m18a', 'myna', "[sure]A sentence without a verb is a train without steam. It just sits there."),
    ('m18b', 'myna', "[kind]Mind your words, and your words will mind you. [sure]This was The Ways of English."),
])


# ---- timing helpers: times measured from when a line starts or ends, worked out after the voices are made
def _shot_of(lid):
    return next(s for s in EP.shots if lid in s.line_ids)


def T(lid, dt=0.0, end=False):
    l = EP.L[lid]
    return l['at'] - _shot_of(lid).start + dt + (l['dur'] if end else 0)


def after(lid, a, b, dt=0.0, span=0.5, end=False):
    return lambda tl, d: lerp(a, b, smooth((tl - T(lid, dt, end)) / span))


def pick(lid, a, b, dt=0.0, end=False):
    return lambda tl, d: a if tl < T(lid, dt, end) else b


def at(lid, dt=0.0, end=False):   # an sfx time
    return lambda: T(lid, dt, end)


def ramp(t0, t1):
    return lambda tl, d: smooth((tl - t0) / max(t1 - t0, 1e-3))


def bleat_at(lid, dt=0.4, end=True, span=0.8):
    return lambda tl, d: 0.9 if T(lid, dt, end) < tl < T(lid, dt + span, end) else 0.0


def lips(spk, shot):
    """Mouth of a speaker drawn as a prop (the driver in his cab)."""
    return lambda tl, d: EP.mouth(spk, next(s for s in EP.shots if s.name == shot).start + tl)


# ---- new art
def loudspeaker(ctx, x, y, sc, t=0.0, buzz=0.0):
    """The station's old horn loudspeaker, bolted to the lamp post; (x, y) = the bolt on the post."""
    s = sc
    j = math.sin(t * 60) * 2 * buzz
    ctx.rectangle(x - 10 * s, y - 14 * s, 34 * s, 28 * s)
    fill_stroke(ctx, '#2a2a30', 3 * s, LINE)
    ctx.move_to(x + 24 * s, y - 14 * s + j)
    ctx.line_to(x + 120 * s, y - 52 * s + j)
    ctx.line_to(x + 120 * s, y + 52 * s + j)
    ctx.line_to(x + 24 * s, y + 14 * s + j)
    ctx.close_path()
    ctx.set_source(lin_grad(0, y - 52 * s, 0, y + 52 * s, [(0, '#dfe3e8'), (0.5, '#a8b0ba'), (1, '#7a828c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5 * s)
    ctx.stroke()
    ellipse(ctx, x + 120 * s, y + j, 16 * s, 54 * s)
    fill_stroke(ctx, '#3a3a44', 3.5 * s, LINE)
    if buzz > 0.05:   # sound rings
        for k in range(3):
            ph = (t * 1.6 + k / 3) % 1
            ctx.arc(x + 130 * s, y, (40 + ph * 90) * s, -0.6, 0.6)
            setc(ctx, (1, 1, 1, 0.6 * (1 - ph) * buzz))
            ctx.set_line_width(4 * s)
            ctx.stroke()


def cab_driver(ctx, x, y, sc, t=0.0, train_x=420, mouth=0.0, expr='curious', look=(-0.6, 0.2)):
    """The driver leaning out of the blue train's cab window (train_x = the train's engine front)."""
    cx = train_x + 219
    ctx.save()
    ctx.rectangle(train_x + 150, 900, 160, 1100 - 900)
    ctx.clip()
    person(ctx, PEOPLE['driver'], cx - 4, 1232, 0.25, t, mouth=mouth, expr=expr, look=look, turn=-0.3, legs=False)
    ctx.restore()


def snoozer(ctx, x, y, sc, t=0.0, mouth=0.0, z=1.0):
    """Bittu asleep, lying along the bench; (x, y) = his feet."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-math.pi / 2)
    ctx.translate(-x, -y)
    person(ctx, PEOPLE['bittu'], x, y, sc, t, eye_open=0.05, mouth=mouth, expr='kind', arms='pray',
           smile=0.3, talk_bob=0.0)
    ctx.restore()
    if z > 0.01:
        for k in range(3):
            ph = (t * 0.5 + k / 3) % 1
            scisets._text(ctx, 'z', x - 470 * sc + ph * 120, y - 120 - ph * 200, 40 + ph * 40, '#ffffff',
                          font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)


def flag_prop(ctx, x, y, sc, t=0.0, ang=0.0, col='#2f9a4a'):
    """A loose flag (on the floor or in a goat's mouth); (x, y) = the bottom of its stick."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    shabd.flag(ctx, 0, -30 * sc, sc, 3.5 * sc, col, t)
    ctx.restore()


PROPS['loudspeaker'] = loudspeaker
PROPS['cab_driver'] = cab_driver
PROPS['snoozer'] = snoozer
PROPS['flag'] = flag_prop
PROPS['goatp'] = lambda ctx, x, y, sc, t=0.0, **k: shabd.goat(ctx, x, y, sc, t, **k)

# ---- places on the platform
RUMI_AT, BITTU_AT, AUNTY_AT, NANU_AT = (270, 1872), (540, 1885), (800, 1850), (330, 1860)
GOAT_AT = (1000, 1650)
FLIP_TOP = (930, 514)
TOWER = (250, 578)
LS = (482, 960)                 # the loudspeaker's bolt on the lamp post
LS_TOP = (548, 932)             # Myna Ma'am perched on the horn
BITTU_LS = (560, 1760)          # Bittu at the loudspeaker
CLOCK = (9, 10)
P = dict(set='platform', tod='morning', clock=CLOCK)
KIDS = (430, 1450, 1.35)
FLIP_CU = (800, 690, 1.95)
SUITCASE = ('suitcase', 975, 1858, 0.78)


def LOUD(buzz=0.0):
    return ('loudspeaker', LS[0], LS[1], 1.0, dict(buzz=buzz))


def rumi(arms='down', expr='neutral', look=(0.5, -0.2), at=RUMI_AT, **kw):
    return Actor('rumi', 'stand', at=at, scale=kw.pop('scale', 1.12), arms=arms, expr=expr, look=look, **kw)


def bittu(arms='down', expr='neutral', look=(-0.4, -0.3), at=BITTU_AT, **kw):
    return Actor('bittu', 'stand', at=at, scale=kw.pop('scale', 1.15), arms=arms, expr=expr, look=look, **kw)


def aunty(arms='down', expr='neutral', look=(-0.5, -0.1), at=AUNTY_AT, **kw):
    return Actor('aunty', 'stand', at=at, scale=kw.pop('scale', 1.0), arms=arms, expr=expr, look=look, **kw)


def nanu(arms='down', expr='kind', look=(0.5, -0.1), at=NANU_AT, **kw):
    return Actor('nanu', 'stand', at=at, scale=kw.pop('scale', 1.0), arms=arms, expr=expr, look=look, **kw)


def myna(at=FLIP_TOP, scale=0.55, **kw):
    return Actor('myna', 'sit', at=at, scale=scale, **kw)


def chompu(at=GOAT_AT, scale=0.78, face=-1, **kw):
    return Actor('chompu', 'stand', at=at, scale=scale, face=face, **kw)


ROW = lambda *r: tuple(r)
BOARD = dict(flip=ROW('9:15  HILLTOP', 'PLATFORM 1'), flip_mood='delayed')
TITLE_ROWS = ROW('THE TRAIN THAT', "WOULDN'T GO")
GAP = lambda w: ROW('THE 9:15 TRAIN', w, 'FROM PLATFORM 1.')
GAME = dict(flip_head='CAN I DO IT?')

# ================================================================ 1. cold open
EP.shot('open', dur=6.0, **P, **BOARD, music='calm', props_back=[LOUD()],
        cam=move((540, 1060, 1.0), (560, 1300, 1.15)), sfx=[(0.3, 'birds'), (2.6, 'birds')],
        actors=[nanu(at=(880, 1860), arms=lambda tl, d: 'give' if tl < 2.6 else 'down', hold=lambda tl, d: 'notice' if tl < 2.0 else None,
                     expr='kind', look=(-0.7, 0.2), turn=-0.3),
                Actor('bittu', 'walk', at=(720, 1885), to=BITTU_LS, move=(2.6, 5.2), scale=1.1,
                      hold=lambda tl, d: 'notice' if tl > 2.0 else 'whistle', arms=lambda tl, d: 'book' if tl > 2.0 else 'down',
                      expr='proud', look=(-0.6, -0.3)),
                aunty(at=(180, 1850), expr='neutral', look=(0.5, -0.4))])
EP.shot('announce', lines=['b1'], pre=0.4, post=0.6, **P, **BOARD, props_back=[LOUD(lambda tl, d: 1.0 if tl > 0.4 else 0.0)],
        cam=move((520, 1300, 1.3), (540, 1360, 1.45)), sfx=[(0.2, 'pop')],
        actors=[bittu(at=BITTU_LS, scale=1.1, arms='book', hold='notice', expr='proud', look=(-0.3, -0.6), turn=-0.2)])
EP.shot('confused', lines=['a1', 'p1'], pre=0.3, post=0.6, **P, **BOARD, props_back=[LOUD()],
        props_front=[('suitcase', 975, lambda tl, d: 1858 - 140 * abs(math.sin(tl * 1.6)) if tl < T('p1') else 1858, 0.78)],
        cam=move((780, 1420, 1.4), (820, 1440, 1.55)),
        actors=[aunty(arms=lambda tl, d: 'grip' if (tl < T('p1') and abs(math.sin(tl * 1.6)) > 0.3) else 'fan', wave=1.0,
                      expr=pick('a1', 'curious', 'worried', 2.4), look=(-0.3, -0.5), turn=-0.2,
                      sweat=after('a1', 0, 1, 2.6, 1.0))])
EP.shot('told_them', lines=['b2', 'n1'], pre=0.3, post=0.6, **P, **BOARD, props_back=[LOUD()],
        cam=move((440, 1420, 1.25), (460, 1440, 1.35)),
        actors=[bittu(at=(560, 1885), arms=pick('n1', 'shrug', 'down'), hold='notice', expr=pick('n1', 'surprised', 'worried'),
                      look=(-0.6, -0.3)),
                nanu(at=(270, 1860), arms=pick('n1', 'down', 'give', 0.8), expr='kind', look=(0.7, 0.1))])

# ================================================================ 2. attention please
EP.shot('question', lines=['b3', 'r1'], pre=0.4, post=0.8, **P, music='reveal', props_back=[LOUD()],
        flip=ROW('TODAY\'S QUESTION', 'PLATFORM 1'), flip_k=ramp(0.2, 1.6), sfx=[(0.2, 'flap')],
        cam=move((640, 1330, 1.12), (560, 1380, 1.22)),
        actors=[bittu(at=(820, 1512), scale=1.0, hold='notice', arms='book', expr='worried', look=(-0.6, -0.2)),
                rumi(at=(420, 1872), arms=pick('r1', 'down', 'chin', 2.0), hold='wallet', expr=pick('r1', 'curious', 'thinking', 2.0),
                     look=(0.4, -0.6), tilt=0.05)])
EP.shot('title', dur=7.0, **P, music='intro', flip=TITLE_ROWS, props_back=[LOUD()],
        flip_k=ramp(0.6, 2.4), sfx=[(0.6, 'flap')], cam=move((540, 1000, 1.0), (540, 1060, 1.06)),
        actors=[rumi(at=(300, 1872), hold='wallet', expr='curious', look=(0.6, -0.8)),
                bittu(at=(560, 1885), hold='notice', arms='book', expr='curious', look=(0.5, -0.8)),
                myna(at=TOWER, look=(0.5, 0.3))])

# ================================================================ 3. word by word
EP.shot('myna_lands', lines=['m1'], pre=1.8, post=0.5, **P, music='playful', flip=TITLE_ROWS, props_back=[LOUD()],
        cam=move((480, 900, 1.2), (520, 1000, 1.9)),
        actors=[Actor('myna', 'fly', at=TOWER, to=LS_TOP, move=(0.1, 1.6), scale=0.55,
                      flap=lambda tl, d: 1.0 if tl < 1.65 else 0.0, wing_up=pick('m1', 0.0, 0.6, 2.6), look=(0.3, 0.5))])
EP.shot('whats_verb', lines=['b4', 'm2'], pre=0.2, post=0.5, **P, flip=TITLE_ROWS, props_back=[LOUD()],
        cam=move((500, 1300, 1.05), (520, 1260, 1.12)),
        actors=[rumi(at=(260, 1872), hold='wallet', expr='curious', look=(0.5, -0.9)),
                bittu(at=(640, 1885), arms='chin', hold='notice', expr='curious', look=(-0.4, -0.9), tilt=0.06),
                myna(at=LS_TOP, look=(-0.2, 0.8), specs=after('m2', 0, 1, 0.3, 0.6), wing_up=pick('m2', 0.0, 0.7, 0.4))])
EP.shot('gap', sub='low', lines=['m3'], pre=1.8, post=0.6, **P, props_back=[LOUD()],
        flip=lambda tl, d: TITLE_ROWS if tl < 1.2 else GAP('______'), flip_head=lambda tl, d: 'ARRIVALS' if tl < 1.2 else 'FILL THE GAP',
        flip_k=lambda tl, d: 1.0 if tl < 1.2 else smooth((tl - 1.2) / 1.4), sfx=[(1.2, 'flap')],
        cam=move((720, 800, 1.4), FLIP_CU, 0.0, 1.6),
        actors=[Actor('myna', 'fly', at=LS_TOP, to=FLIP_TOP, move=(0.0, 1.2), scale=0.55,
                      flap=lambda tl, d: 1.0 if tl < 1.25 else 0.0, specs=1.0, look=(0, 0.6),
                      wing_up=lambda tl, d: 0.7 if tl > T('m3', 0.2) else 0.0)])
VERBS = lambda tl: ('LEAVES' if tl < T('b5', 0.1) else 'ARRIVES' if tl < T('b5', 1.4) else 'WAITS' if tl < T('b5', 2.4)
                    else 'WHISTLES')
VSTART = lambda tl: (T('r2', 0.8) if tl < T('b5', 0.1) else T('b5', 0.1) if tl < T('b5', 1.4) else T('b5', 1.4)
                     if tl < T('b5', 2.4) else T('b5', 2.4))
EP.shot('leaves', lines=['r2', 'b5'], pre=0.3, post=0.7, **P, props_back=[LOUD()], flip_head='FILL THE GAP',
        flip=lambda tl, d: GAP('______') if tl < T('r2', 0.8) else GAP(VERBS(tl)),
        flip_k=lambda tl, d: 1.0 if tl < T('r2', 0.8) else smooth((tl - VSTART(tl)) / 0.8),
        sfx=[(at('r2', 0.8), 'flap'), (at('b5', 0.1), 'flap'), (at('b5', 1.4), 'flap'), (at('b5', 2.4), 'flap'),
             (at('b5', 3.6), 'toot')],
        cam=move((720, 900, 1.15), (640, 1050, 1.05)),
        actors=[rumi(arms=pick('r2', 'chin', 'point_up', 0.6), hold='wallet', expr=pick('r2', 'thinking', 'joy', 0.6),
                     look=(0.6, -0.9)),
                bittu(hold='notice', arms=pick('b5', 'down', 'cheer'), wave=1.0, expr=pick('b5', 'curious', 'joy'),
                      look=(0.6, -0.9), jump=lambda tl, d: 0.3 * abs(math.sin(tl * 5)) if tl > T('b5') else 0),
                myna(specs=1.0, look=(-0.7, 0.7))])
EP.shot('steam', sub='low', lines=['m4'], pre=0.3, post=0.6, **P, props_back=[LOUD()], flip=GAP('WHISTLES'),
        flip_head='VERBS', cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=lambda tl, d: 0.8 if tl < T('m4', 3.5) else 0.3,
                     bow=lambda tl, d: 0.3 if tl > T('m4', -2.0, end=True) else 0.0)])
EP.shot('how_know', lines=['r3', 'm5'], pre=0.3, post=0.3, **P, props_back=[LOUD()], **GAME,
        flip=pick('m5', ROW('VERB?'), ROW('RUN'), -0.3, end=True),
        flip_k=lambda tl, d: 1.0 if tl < T('m5', -0.3, end=True) else smooth((tl - T('m5', -0.3, end=True)) / 0.6),
        sfx=[(at('m5', -0.3, end=True), 'flap')],
        cam=move((620, 1180, 1.05), (640, 1120, 1.12)),
        actors=[rumi(arms='chin', hold='wallet', expr='curious', look=(0.7, -0.9)),
                bittu(hold='notice', expr='curious', look=(0.6, -0.9)),
                myna(specs=1.0, look=(-0.7, 0.7), wing_up=pick('m5', 0.0, 0.8, 2.0))])
# -- the verb game: quick cuts
GAME_CAM = (560, 1500, 1.2)
EP.shot('run', dur=2.6, **P, props_back=[LOUD()], **GAME, flip=ROW('RUN'), sfx=[(0.2, 'footsteps')],
        cam=move(GAME_CAM, (560, 1520, 1.3)),
        actors=[rumi(at=(320, 1872), arms=((0.6, -1.6), (0.6, -1.6)), expr='joy', look=(0.6, 0.0), walk=1.0, lean=0.08),
                bittu(at=(680, 1885), arms=((0.6, -1.6), (0.6, -1.6)), expr='joy', look=(-0.6, 0.0), walk=1.0, lean=0.08)])
HOP = lambda tl, d: 0.4 * abs(math.sin(tl * 4.5))
EP.shot('hop', lines=['m6'], pre=0.1, post=1.8, **P, props_back=[LOUD()], **GAME,
        flip=ROW('HOP'), flip_k=ramp(0.05, 0.6), sfx=[(0.05, 'flap'), (at('m6', 0.3, end=True), 'boing'),
                                                       (at('m6', 1.0, end=True), 'boing')],
        cam=move((620, 1520, 1.15), (660, 1520, 1.2)),
        props_front=[('goatp', 960, lambda tl, d: 1880 - 120 * abs(math.sin(max(0, tl - T('m6', 0.3, end=True)) * 4.5)), 0.66,
                      dict(face=-1, look=(-1, 0)))],
        actors=[rumi(at=(320, 1872), arms='up', expr='joy', look=(0.6, -0.2), jump=HOP),
                bittu(at=(640, 1885), arms='up', expr='joy', look=(-0.6, -0.2),
                      jump=lambda tl, d: 0.4 * abs(math.sin(tl * 4.5 + 1.0)))])
EP.shot('wave', lines=['m7'], pre=0.1, post=1.6, **P, props_back=[LOUD()], **GAME,
        flip=ROW('WAVE'), flip_k=ramp(0.05, 0.6), sfx=[(0.05, 'flap')],
        cam=move((380, 1300, 1.05), (360, 1240, 1.1)),
        actors=[rumi(at=(320, 1872), arms='wave', wave=1.0, expr='joy', look=(-0.4, -0.9)),
                bittu(at=(620, 1885), arms='wave', wave=1.0, expr='joy', look=(-0.6, -0.9))])
EP.shot('bench', lines=['m8', 'b6', 'r4'], pre=0.1, post=0.6, **P, props_back=[LOUD()], **GAME,
        flip=ROW('BENCH'), flip_mood='cancelled', flip_k=ramp(0.05, 0.6), sfx=[(0.05, 'flap')],
        cam=move((620, 1480, 1.25), (560, 1480, 1.3)),
        actors=[rumi(at=(300, 1872), arms=pick('r4', 'up', 'point_r', 0.2), expr=pick('r4', 'shock', 'joy', 0.2),
                     look=(0.6, 0.0)),
                bittu(at=(680, 1885), arms=lambda tl, d: 'shell' if tl < T('r4') else 'shrug', expr=pick('b6', 'tense', 'worried'),
                      look=(-0.5, 0.2), lean=lambda tl, d: (0.25 + 0.08 * math.sin(tl * 7)) if tl < T('r4') else 0.0,
                      squash=lambda tl, d: 0.35 if tl < T('r4') else 0.0,
                      sweat=lambda tl, d: 1.0 if T('b6') < tl < T('r4', 1.0) else 0.0)])
SNEEZE = lambda tl, d: T('m9', 0.4, end=True)
EP.shot('sneeze', lines=['m9'], pre=0.1, post=1.8, **P, props_back=[LOUD()], **GAME,
        flip=ROW('SNEEZE'), flip_k=ramp(0.05, 0.6), flip_wobble=lambda tl, d: 1.0 if SNEEZE(tl, d) < tl < SNEEZE(tl, d) + 1.0 else 0.0,
        sfx=[(0.05, 'flap'), (at('m9', 0.4, end=True), 'pop'), (at('m9', 0.45, end=True), 'flap')],
        cam=move((640, 1150, 1.05), (640, 1180, 1.05), shake=lambda tl, d: 0.6 if SNEEZE(tl, d) < tl < SNEEZE(tl, d) + 0.5 else 0),
        actors=[bittu(at=(560, 1885), arms=lambda tl, d: 'fist' if tl < SNEEZE(tl, d) else 'up', expr='tense',
                      look=(0.3, -0.6), lean=lambda tl, d: -0.12 if tl < SNEEZE(tl, d) else 0.18,
                      eye=lambda tl, d: 0.2 if SNEEZE(tl, d) - 0.6 < tl < SNEEZE(tl, d) + 0.4 else 1.0),
                rumi(at=(260, 1872), arms=lambda tl, d: 'down' if tl < SNEEZE(tl, d) else 'cover_eyes', expr='shock',
                     look=(0.6, -0.4))])
EP.shot('sleep', lines=['m10', 'n2'], pre=0.1, post=1.6, **P, props_back=[LOUD()], **GAME,
        flip=ROW('SLEEP'), flip_k=ramp(0.05, 0.6), sfx=[(0.05, 'flap'), (at('m10', 0.4, end=True), 'thud')],
        props_front=[('snoozer', 1010, 1468, 0.62,
                      dict(show=lambda tl, d: 1 if tl > T('m10', 0.4, end=True) else 0,
                           mouth=lambda tl, d: 0.3 + 0.3 * math.sin(tl * 2.4)))],
        cam=move((760, 1450, 1.2), (720, 1470, 1.3)),
        actors=[bittu(at=(560, 1885), expr='kind', look=(0.7, -0.2),
                      scale=lambda tl, d: 1.15 if tl < T('m10', 0.4, end=True) else 0.001),
                nanu(at=(330, 1860), expr=pick('n2', 'kind', 'smug'), look=(0.8, -0.1))])
EP.shot('everywhere', lines=['r5', 'm11'], pre=0.3, post=0.6, **P, props_back=[LOUD()],
        flip=ROW('VERBS', 'EVERYWHERE'), flip_k=lambda tl, d: 1.0 if tl < T('r5', 4.0) else smooth((tl - T('r5', 4.0)) / 0.8),
        props_front=[('snoozer', 1010, 1468, 0.62, dict(mouth=lambda tl, d: 0.3 + 0.3 * math.sin(tl * 2.4)))],
        sfx=[(at('r5', 2.6), 'whistle'), (at('r5', 3.4), 'chew'), (at('r5', 4.0), 'flap')],
        cam=move((560, 1100, 1.0), (560, 1120, 1.02)),
        actors=[nanu(at=(260, 1860), hold='whistle', arms=lambda tl, d: 'chin' if T('r5', 2.4) < tl < T('r5', 3.6) else 'down',
                     expr='proud', look=(0.6, -0.2)),
                rumi(at=(520, 1872), arms='point_up', hold='wallet', expr='joy', look=(0.6, -0.8)),
                chompu(at=(1000, 1880), scale=0.66, chew=lambda tl, d: 1.0 if tl > T('r5', 3.2) else 0.0, look=(-1, 0)),
                myna(specs=1.0, look=(-0.6, 0.6), flap=lambda tl, d: 1.0 if T('r5', 4.8) < tl < T('m11', 0.0, end=True) else 0.0,
                     hop=lambda tl, d: 0.6 * abs(math.sin(tl * 3)) if T('r5', 4.8) < tl < T('m11', 0.0, end=True) else 0.0,
                     bow=pick('m11', 0.0, 0.35, 1.0))])
EP.shot('ticks', lines=['b7', 'a2', 'b8'], pre=0.3, post=0.5, **P, props_back=[LOUD()], props_front=[SUITCASE],
        sfx=[(at('b7', 1.0), 'click'), (at('b7', 1.5), 'click'), (at('b7', 4.0), 'ting')],
        cam=move((380, 980, 1.05), (640, 1400, 1.2), 0.0, 6.0),
        actors=[bittu(at=(560, 1885), arms=lambda tl, d: 'point_l' if tl < T('b7', 2.8) else ('chin' if tl < T('b8') else 'cheer'),
                      wave=1.0, expr=pick('b8', 'thinking', 'joy'), look=(-0.6, -0.8),
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 5)) if tl > T('b8') else 0),
                aunty(arms=pick('a2', 'grip', 'fan'), expr='worried', look=(-0.6, -0.3))])
EP.shot('all_day', lines=['m12'], pre=0.3, post=0.6, **P, props_back=[LOUD()], props_front=[SUITCASE],
        flip=ROW('WORRIES'), flip_head='VERBS', flip_k=ramp(0.3, 1.2), sfx=[(0.3, 'flap')],
        cam=move((820, 980, 1.05), (820, 1100, 1.0)),
        actors=[myna(specs=1.0, look=(-0.3, 0.8), wing_up=pick('m12', 0.0, 0.6, 1.5)),
                aunty(arms='fan', wave=1.0, expr='worried', look=(0.3, -0.9), sweat=0.8)])
EP.shot('secret', sub='low', lines=['m13'], pre=0.3, post=1.6, **P, props_back=[LOUD()],
        flip=pick('m13', ROW('WORRIES'), ROW('CHOMPU EATS.'), 0.4, end=True), flip_head='VERBS',
        flip_k=lambda tl, d: 1.0 if tl < T('m13', 0.4, end=True) else smooth((tl - T('m13', 0.4, end=True)) / 1.0),
        sfx=[(at('m13', 0.4, end=True), 'flap')], cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.5)])
EP.shot('two_words', lines=['r6', 'm14'], pre=0.3, post=0.6, **P, props_back=[LOUD()], flip=ROW('CHOMPU EATS.'),
        flip_head='VERBS', sfx=[(0.3, 'chew'), (at('m14', 1.0), 'chew')],
        cam=move((760, 1180, 1.05), (800, 1260, 1.1)),
        actors=[rumi(at=(420, 1872), hold='wallet', arms='point_r', expr='surprised', look=(0.6, -0.8)),
                chompu(chew=1.0, paper=0.5, head_down=0.1),
                myna(specs=1.0, look=(-0.6, 0.7), wing_up=pick('m14', 0.0, 0.7))])
EP.shot('run_one', lines=['b9', 'm15'], pre=0.3, post=0.6, **P, props_back=[LOUD()],
        flip=pick('b9', ROW('CHOMPU EATS.'), ROW('RUN!'), 0.2, end=True), flip_head='VERBS',
        flip_k=lambda tl, d: 1.0 if tl < T('b9', 0.2, end=True) else smooth((tl - T('b9', 0.2, end=True)) / 0.6),
        sfx=[(at('b9', 0.2, end=True), 'flap')],
        cam=move((420, 1100, 1.05), (560, 1150, 1.08)),
        actors=[bittu(at=(520, 1885), arms=pick('b9', 'cheer', 'point_l', 1.0), wave=1.0, expr='joy', look=(-0.6, -0.9)),
                rumi(at=(260, 1872), hold='wallet', expr='happy', look=(0.6, -0.6)),
                myna(specs=1.0, look=(-0.6, 0.7), wing_up=pick('m15', 0.3, 0.8))])
BE = ROW('I AM', 'YOU ARE', 'IT IS')
EP.shot('is_am_are', lines=['r7', 'm16'], pre=0.3, post=0.6, **P, props_back=[LOUD()],
        flip=pick('m16', ROW('THE TRAIN', 'IS LATE.'), BE, 5.0), flip_head=pick('m16', 'VERBS', 'IS  AM  ARE', 5.0),
        flip_k=lambda tl, d: smooth((tl - T('r7', 0.3)) / 1.0) if tl < T('m16', 5.0) else smooth((tl - T('m16', 5.0)) / 1.2),
        sfx=[(at('r7', 0.3), 'flap'), (at('m16', 5.0), 'flap')],
        cam=move((640, 1150, 1.05), (760, 900, 1.25), 0.0, 8.0),
        actors=[rumi(at=(300, 1872), arms=pick('m16', 'chin', 'down'), hold='wallet', expr=pick('m16', 'thinking', 'happy'),
                     look=(0.6, -0.9)),
                bittu(at=(560, 1885), hold='notice', arms='book', expr='curious', look=(0.6, -0.9)),
                myna(specs=1.0, look=(-0.6, 0.7), wing_up=lambda tl, d: 0.7 if tl > T('m16', 4.0) else 0.0,
                     bow=lambda tl, d: 0.3 if T('m16', 9.0) < tl < T('m16', 10.5) else 0.0)])
EP.shot('always_late', lines=['n3', 'r8'], pre=0.3, post=0.9, **P, props_back=[LOUD()], flip=BE, flip_head='IS  AM  ARE',
        cam=move((360, 1420, 1.25), (380, 1450, 1.35)), sfx=[(at('r8', 1.2), 'pop'), (at('r8', 1.4), 'ting')],
        actors=[nanu(at=(240, 1860), expr='smug', look=(0.6, -0.1), arms='hips'),
                rumi(at=(540, 1872), hold='wallet', arms=pick('r8', 'down', 'give', 1.0), expr='joy', look=(-0.4, 0.2))])

# ================================================================ 4. the twist
EP.shot('again', lines=['b10', 'a3'], pre=0.4, post=0.6, **P, music='playful', **BOARD,
        props_back=[LOUD(lambda tl, d: 1.0 if tl < T('b10', 0.0, end=True) else 0.0)], props_front=[SUITCASE],
        cam=move((560, 1300, 1.2), (700, 1420, 1.25), 0.0, 10.0), sfx=[(0.2, 'pop')],
        actors=[bittu(at=BITTU_LS, scale=1.1, arms='book', hold='notice', expr='proud', look=(-0.3, -0.6), turn=-0.2),
                aunty(arms=pick('a3', 'down', 'cheer'), wave=1.0, expr=pick('a3', 'curious', 'joy'), look=(-0.5, -0.4),
                      jump=lambda tl, d: 0.2 * abs(math.sin(tl * 4)) if tl > T('a3') else 0)])
TRAIN = dict(train_x=lambda tl, d: lerp(1300, 420, smooth(min(tl / 4.6, 1.0))), train_moving=lambda tl, d: 1.0 - smooth(tl / 4.6))
EP.shot('train_in', dur=5.8, **P, **TRAIN, flip=ROW('9:15  HILLTOP', 'ARRIVING'), props_back=[LOUD()],
        flip_mood='on_time', flip_k=ramp(0.4, 1.8),
        sfx=[(0.0, 'chug'), (0.4, 'flap'), (2.2, 'horn')],
        cam=move((640, 1150, 1.0), (560, 1250, 1.1)),
        actors=[rumi(at=(240, 1872), hold='wallet', expr='joy', look=(0.6, -0.4)),
                bittu(at=(470, 1885), hold='notice', expr='joy', arms='cheer', wave=1.0, look=(0.6, -0.4),
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 5))),
                Actor('aunty', 'walk', at=(820, 1850), to=(1300, 1850), move=(2.0, 5.8), scale=1.0, arms='grip',
                      expr='joy', look=(0.6, -0.2)),
                nanu(at=(700, 1860), hold='whistle', expr='proud', look=(0.4, -0.2))])
TRAIN_IN = dict(train_x=420, train_moving=0.0, flip=ROW('9:15  HILLTOP', 'ARRIVED'), flip_mood='on_time')
EP.shot('driver', lines=['d1'], pre=0.4, post=0.6, **dict(P, notice_on=False), **TRAIN_IN, props_back=[LOUD()],
        props_front=[('cab_driver', 0, 0, 1.0, dict(train_x=420, mouth=lips('driver', 'driver')))],
        cam=move((700, 1110, 2.3), (680, 1095, 2.6)))
FLAG_MOUTH = (772, 1550)
GOAT_FLAG = (900, 1700)
EP.shot('flag_gone', dur=3.6, **P, **TRAIN_IN, props_back=[LOUD()],
        props_front=[('flag', FLAG_MOUTH[0], FLAG_MOUTH[1], 0.8, dict(ang=-1.35))],
        sfx=[(0.6, 'chew'), (2.0, 'chew')], cam=move((620, 1450, 1.15), (800, 1500, 1.5)),
        actors=[nanu(at=(380, 1860), arms='shrug', expr='shock', look=(0.8, -0.1)),
                rumi(at=(180, 1872), hold='wallet', expr='surprised', look=(0.8, -0.2)),
                chompu(at=GOAT_FLAG, chew=1.0, eye=0.6, look=(1, 0))])
DROP = lambda tl, d: T('n4', 1.6)
EP.shot('stop_drop', lines=['n4'], pre=0.3, post=2.6, **P, **TRAIN_IN, props_back=[LOUD()],
        props_front=[('flag', lambda tl, d: FLAG_MOUTH[0] if tl < T('n4', 1.6) else lerp(760, 560, smooth((tl - T('n4', 2.6)) / 1.4)),
                      lambda tl, d: FLAG_MOUTH[1] if tl < T('n4', 1.6) else lerp(1550, 1760, smooth((tl - T('n4', 1.6)) / 0.4)),
                      0.8, dict(ang=lambda tl, d: -1.35 if tl < T('n4', 1.6) else -1.57))],
        sfx=[(at('n4', 1.7), 'thud')], cam=move((640, 1500, 1.25), (620, 1520, 1.35)),
        actors=[nanu(at=(380, 1860), arms=lambda tl, d: 'give' if tl < T('n4', 2.6) else 'point_r', expr='angry',
                     look=(0.8, 0.2)),
                Actor('chompu', 'stand', at=GOAT_FLAG, scale=0.78, face=-1,
                      chew=lambda tl, d: 1.0 if tl < T('n4', 0.6) else 0.0, eye=1.0,
                      head_down=lambda tl, d: 0.6 if T('n4', 2.6) < tl < T('n4', 4.4) else 0.0)])
EP.shot('even_goat', lines=['m17'], pre=0.3, post=0.6, **P, **TRAIN_IN, props_back=[LOUD()],
        cam=move((820, 760, 1.4), (880, 620, 1.7)),
        actors=[myna(specs=1.0, look=(-0.6, 0.6), wing_up=0.5)])
OUT = dict(train_x=lambda tl, d: lerp(420, -1400, smooth(max(0.0, tl - 2.4) / 6.0) ** 1.4),
           train_moving=lambda tl, d: 0.0 if tl < 2.4 else 1.0, flip=ROW('9:15  HILLTOP', 'DEPARTED'), flip_mood='on_time')
EP.shot('depart', lines=['b11'], pre=3.2, post=2.4, **P, **OUT, props_back=[LOUD()],
        sfx=[(0.4, 'whistle'), (2.0, 'horn'), (2.4, 'chug'), (at('b11', 0.4, end=True), 'bleat')],
        cam=move((560, 1250, 1.05), (520, 1300, 1.12)),
        actors=[nanu(at=(720, 1860), hold='flag_green', arms=lambda tl, d: 'wave' if tl < 3.0 else 'point_up', wave=1.0,
                     expr='proud', look=(-0.6, -0.3)),
                bittu(at=(460, 1885), hold='notice', arms=pick('b11', 'down', 'cheer'), wave=1.0, expr='joy', look=(-0.6, -0.4),
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 5)) if tl > T('b11') else 0),
                rumi(at=(220, 1872), hold='wallet', expr='joy', look=(-0.6, -0.4)),
                chompu(at=(1000, 1880), scale=0.66, bleat=bleat_at('b11'), look=(-1, 0))])

# ================================================================ 5. ticket words
TW = lambda tl, d: (ROW('VERB') if tl < T('tw2') else ROW('ACTION') if tl < T('tw3') else ROW('IS  AM  ARE'))
TWK = lambda tl, d: smooth((tl - (T('tw1', 1.0) if tl < T('tw2') else T('tw2', 0.1) if tl < T('tw3') else T('tw3', 0.1))) / 0.9)
EP.shot('ticket_words', sub='low', lines=['tw1', 'tw2', 'tw3'], pre=0.4, post=1.0, **P, flip=TW, props_back=[LOUD()],
        flip_k=TWK, flip_head='TICKET WORDS', music='wise', fade=True,
        sfx=[(at('tw1', 1.0), 'flap'), (at('tw2', 0.1), 'flap'), (at('tw3', 0.1), 'flap')],
        cam=move(FLIP_CU, (800, 700, 2.0)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.4)])

# ================================================================ 6. try it at home
EP.shot('at_home', lines=['r9', 'b12'], pre=0.4, post=1.2, **P, props_back=[LOUD()], music='playful',
        flip=ROW('BITTU EATS.'), flip_k=lambda tl, d: smooth((tl - T('b12', 0.1)) / 0.8), flip_head='VERBS',
        cam=move((540, 1540, 1.2), (540, 1600, 1.3)), sfx=[(at('b12', 0.1), 'flap'), (at('b12', 0.5, end=True), 'bleat')],
        actors=[rumi(at=(260, 1640), scale=1.0, arms=lambda tl, d: ('up', 'wave', 'chin', 'cheer')[int(tl / 1.6) % 4]
                     if tl < T('r9', 7.0) else 'point_up', wave=1.0, expr='joy', look=(0.6, 0.6)),
                bittu(at=(580, 1650), scale=1.0, arms=pick('b12', 'down', 'cheer'), wave=1.0, expr='joy', look=(0.3, 0.4)),
                chompu(at=(980, 1700), scale=0.6, face=-1, chew=1.0, bleat=bleat_at('b12', 0.5))])

# ================================================================ 7. end
EP.shot('end', lines=['m18a', 'm18b'], pre=0.8, post=3.0, set='endcard', tod='morning', music='wise', clock=CLOCK,
        flip=ROW('MIND YOUR', 'WORDS'), flip_head='SHABDPUR JN.', sfx=[(0.4, 'flap')],
        cam=move((540, 1000, 1.0), (540, 980, 1.05)),
        actors=[myna(at=(540, 1500), scale=0.75, specs=1.0, look=(0, 0.2))])
