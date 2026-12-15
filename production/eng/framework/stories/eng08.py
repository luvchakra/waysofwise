"""The Ways of English, Season 1, Episode 8: Yesterday, Today, Tomorrow (tense: past, present and future).
Script: /mnt/project-files/waysofwise-english/s1e08-yesterday-today-tomorrow.md"""
import math
from eng.engine import *
import eng.extras  # registers poster/umbrella/tiffin/ticket
from eng.extras import NOTICE_AT
from eng.sets import PROPS
from eng.art import setc

EP = Episode(
    id='eng08', title='Yesterday, Today, Tomorrow', subtitle='The Ways of English · Episode 8',
    nugget="The verb is the station clock: it tells you when.",
    nugget_sub="Yesterday: walked, went, ate. Every day: walk. Tomorrow: will walk.",
    source='', tod='morning', rain=False, seed=56,
    # From the script's end card and fact checks: Santoor Grade 4 "Hekko" teaches the past simple with -ed;
    # no Santoor lesson was found that names present and future as its topic, so Class 5 names the skill only.
    quotes=[("Class 4 English · Santoor", "The simple past tense, adding -ed (\"Hekko\")"),
            ("Class 5 English · Santoor", "Simple tenses: past, present and future")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True

EP.lines([
    # 1 cold open
    ('b1', 'bittu', "[announce]Attention please! The nine fifteen train arrived on platform number one!"),
    ('a1', 'aunty', "[shock]Arrived? Where? [worried]Did it come and go without me?"),
    ('b2', 'bittu', "[thinking]Oops. [announce]Attention please! The nine fifteen train... will arrive... yesterday!"),
    ('a2', 'aunty', "[worried]Yesterday? Then I'm a whole day late!"),
    ('n1', 'nanu', "[sarcastic]Yesterday's train went yesterday, Bittu. It isn't coming back for you."),
    ('r1', 'rumi', "[curious]Bittu, your words were right. Your time was wrong!"),
    # 2 attention please
    ('b3', 'bittu', "[disappointed]Attention please. Today's question is arriving on platform number one."),
    ('r2', 'rumi', "[curious]How do words tell us when something happens? [question]Yesterday, today or tomorrow?"),
    # 3 word by word
    ('m1', 'myna', "[sarcastic]Ahem! A train that arrived before it came, and will arrive yesterday. Even I can't catch that one."),
    ('b4', 'bittu', "[question]But I said \"arrive\". That's a verb!"),
    ('m2', 'myna', "[kind]A very good verb. But verbs do one more job, Bittu. They tell us WHEN. [teacher]That is called tense. Ahem! Chalo, word by word!"),
    ('r3', 'rumi', "[joy]Ooh, new word! \"Tense.\" Into the wallet!"),
    ('a3', 'aunty', "[worried]Tense? I am always tense!"),
    ('m3', 'myna', "[kind]A different tense, Aunty ji. In grammar, tense means time. [teacher]Let's start with every day. Rumi, what do you do every morning?"),
    ('r4', 'rumi', "[sure]Every morning, I walk to the ticket window."),
    ('m4', 'myna', "[sure]That's the present tense. For now, and for every day. Just the plain verb. [question]Now, did you walk there yesterday too?"),
    ('r5', 'rumi', "[thinking]Yes. Yesterday, I walked to the ticket window."),
    ('m5', 'myna', "[proud]Past tense! It has already happened. [teacher]For most verbs, just add E-D. Walk, walked. Wave, waved. Whistle..."),
    ('n2', 'nanu', "[sure]Whistled."),
    ('m6', 'myna', "[question]And tomorrow?"),
    ('r6', 'rumi', "[excited]Tomorrow, I will walk to the ticket window!"),
    ('m7', 'myna', "[joy]Future tense! It hasn't happened yet. [teacher]Put \"will\" in front of the verb. Will walk. Will wave. Will whistle."),
    ('b5', 'bittu', "[excited]Me, me! Yesterday, I jumped! Every day, I jump! Tomorrow, I will jump!"),
    ('n3', 'nanu', "[sarcastic]And every day, my poor bench shakes."),
    ('b6', 'bittu', "[smug]Easy! Now Chompu. Yesterday, Chompu eated a poster!"),
    ('m8', 'myna', "[kind]Ahem! Nearly, Bittu. But a few verbs don't like E-D. They change their whole shape. [teacher]Eat becomes... ate."),
    ('b7', 'bittu', "[thinking]Yesterday... Chompu ate a poster."),
    ('m9', 'myna', "[sure]Splendid. And go becomes went. [teacher]Every day, I go. Yesterday, I went."),
    ('r7', 'rumi', "[proud]Yesterday, we went to the bazaar with Nanu."),
    ('b8', 'bittu', "[question]And tomorrow? Do I say \"will went\"?"),
    ('m10', 'myna', "[kind]Tomorrow is the easy one. \"Will\" and the plain verb, always. Will go. Will eat."),
    ('b9', 'bittu', "[excited]So... every day, Chompu eats paper. Yesterday, Chompu ate a poster. Tomorrow, Chompu will eat..."),
    ('n4', 'nanu', "[sarcastic]...nothing of mine."),
    ('m11', 'myna', "[sure]So remember. \"Yesterday\" calls the past. \"Tomorrow\" calls \"will\". The verb must match the time. [teacher]Now, Mr Announcer. Try again."),
    ('b10', 'bittu', "[announce]Attention please! The nine fifteen train will arrive on platform number one in two minutes!"),
    ('a4', 'aunty', "[joy]Will arrive! It's still coming!"),
    # 4 the twist
    ('b11', 'bittu', "[excited]Attention please! The nine fifteen train is here! It will leave at nine twenty!"),
    ('b12', 'bittu', "[proud]Attention please! The nine fifteen train left at nine twenty. It went to Hilltop!"),
    ('m12', 'myna', "[joy]Will arrive, is here, left. Tomorrow, today and yesterday, all in five minutes!"),
    ('r8', 'rumi', "[excited]That train travelled through all three tenses!"),
    ('b13', 'bittu', "[sure]And tomorrow, Chompu will eat the timetable."),
    ('r9', 'rumi', "[surprised]Tomorrow came very fast!"),
    ('n5', 'nanu', "[sarcastic]Chompu ate the timetable. Past tense. [kind]I will write a new one. Future tense."),
    # 5 ticket words
    ('tw1', 'myna', "[teacher]Ticket Words! Past tense: for things that already happened. Most verbs add E-D, like walked; a few change, like went and ate."),
    ('tw2', 'myna', "[teacher]Present tense: for now and every day, like walk."),
    ('tw3', 'myna', "[teacher]Future tense: for things still to come: will and the plain verb, like will walk."),
    # 6 try it at home
    ('r10', 'rumi', "[excited]Make a Yesterday, Today, Tomorrow chart. Draw three columns on a paper and pick one verb, like \"play\". Write: \"Yesterday I played. Every day I play. Tomorrow I will play.\" [joy]Then try a tricky one: \"eat\"!"),
    ('b14', 'bittu', "[joy]Yesterday I ate a laddoo. Every day I eat a laddoo. Tomorrow I will eat two laddoos!"),
    # 7 end
    ('m13a', 'myna', "[sure]The verb is the station clock: it tells you when."),
    ('m13b', 'myna', "[kind]Mind your words, and your words will mind you. [sure]This was The Ways of English."),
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


def bleat_at(lid, dt=0.3, end=True, span=0.8):
    return lambda tl, d: 0.9 if T(lid, dt, end) < tl < T(lid, dt + span, end) else 0.0


# ---- the notice board's stand (the paper timetable is a poster, so the set's own notice is off)
def _stand(ctx, x, y, sc, t=0.0, **k):
    """The two wooden legs of the notice board, as the set draws them (x, y = the board's top-left)."""
    for dx in (80, 250):
        ctx.rectangle(x + dx, y + 210, 12, 140)
    setc(ctx, '#5a3a22')
    ctx.fill()


PROPS['eng08_stand'] = _stand
TT_LINES = ['9:15  to Hilltop', '12:40  to Lowfield', '5:40  to Hilltop']
STAND = ('eng08_stand', NOTICE_AT[0], NOTICE_AT[1], 1.0)


def timetable(lift=0.0, holes=0, show=1, tilt=0.0):
    """The paper timetable on the notice board; lift moves it up (Nanu pins it higher), holes = goat bites."""
    def lines(tl, d):
        n = int(V(holes, tl, d))
        out = []
        for i, ln in enumerate(TT_LINES):
            w = ln.split()
            out.append(' '.join(w[:1] + (['[]'] if i < n else w[1:])))
        return out
    return ('poster', NOTICE_AT[0], lambda tl, d: NOTICE_AT[1] - V(lift, tl, d), 1.0,
            dict(title='TIMETABLE', lines=lines, show=show, tilt=tilt))


# ---- places on the platform
RUMI_AT, BITTU_AT, AUNTY_AT, NANU_AT = (270, 1872), (540, 1885), (860, 1850), (330, 1860)
GOAT_AT = (1075, 1610)
FLIP_TOP = (930, 514)
TOWER = (250, 578)
P = dict(set='platform', tod='morning', clock=(9, 5), notice_on=False)
KIDS = (430, 1450, 1.35)
FLIP_CU = (800, 690, 1.95)
NOTICE_CU = (820, 1360, 2.3)
TICKET_WIN = (225, 1060)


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


SUITCASE = ('suitcase', 1040, 1858, 0.78)
ROW = lambda *r: tuple(r)
BOARD = [STAND, timetable()]          # the notice board as it stands for most of the episode
HILLTOP = dict(flip=ROW('9:15  HILLTOP'), flip_mood='on_time')
DELAYED = dict(flip=ROW('9:15  HILLTOP', 'DELAYED'), flip_mood='delayed')


def flip_at(lid, old, new, dt=0.0, end=False, span=1.2):
    """Flippy shows old, then clacks over to new at a line's time."""
    return dict(flip=pick(lid, old, new, dt, end),
                flip_k=lambda tl, d: 1.0 if tl < T(lid, dt, end) else smooth((tl - T(lid, dt, end)) / span))


# ================================================================ 1. cold open
EP.shot('open', dur=4.8, **P, **HILLTOP, music='calm', props_back=BOARD, props_front=[SUITCASE],
        cam=move((540, 1000, 1.0), (620, 1300, 1.15)), sfx=[(0.3, 'birds'), (2.6, 'birds')],
        actors=[aunty(expr='happy', look=(-0.3, -0.4)),
                Actor('bittu', 'walk', at=(-120, 1885), to=BITTU_AT, move=(0.8, 4.2), scale=1.15, hold='notice',
                      arms='book', expr='proud', look=(0.6, 0))])
EP.shot('arrived', lines=['b1'], pre=0.3, post=0.5, **P, **HILLTOP, props_back=BOARD, props_front=[SUITCASE],
        music='playful', cam=move((560, 1400, 1.2), (540, 1440, 1.32)), sfx=[(0.1, 'toot')],
        actors=[bittu(arms='book', hold='notice', expr='proud', look=(0.0, 0.2)),
                aunty(expr=pick('b1', 'happy', 'shock', 1.5), look=(-0.6, -0.2))])
EP.shot('where', lines=['a1'], pre=0.2, post=0.5, **P, **HILLTOP, props_back=BOARD, props_front=[SUITCASE],
        cam=move((760, 1300, 1.25), (720, 1360, 1.45)),
        actors=[aunty(arms=pick('a1', 'up', 'fan', 1.4), wave=1.0, expr=pick('a1', 'shock', 'worried', 1.4),
                      look=lambda tl, d: (math.sin(tl * 3), -0.6), turn=lambda tl, d: 0.35 * math.sin(tl * 3),
                      jump=ease(0, 0.4, 0.05, 0.35)),
                bittu(at=(420, 1885), arms='book', hold='notice', expr='proud', look=(0.6, -0.3))])
EP.shot('yesterday', lines=['b2', 'a2'], pre=0.3, post=0.6, **P, props_back=BOARD, props_front=[SUITCASE],
        **flip_at('b2', HILLTOP['flip'], DELAYED['flip'], 0.2, end=True),
        flip_mood=pick('b2', 'on_time', 'delayed', 0.2, end=True),
        sfx=[(at('b2', 0.2, end=True), 'flap')], cam=move((640, 1350, 1.15), (680, 1300, 1.12)),
        actors=[bittu(arms=pick('b2', 'chin', 'book', 1.0), hold=pick('b2', None, 'notice', 1.0),
                      expr=pick('b2', 'tense', 'proud', 1.0), look=(0.0, 0.2), turn=pick('b2', 0.4, 0.0, 1.0)),
                aunty(arms=pick('a2', 'down', 'fan'), wave=1.0, expr=pick('a2', 'curious', 'worried'),
                      look=(-0.6, -0.3), sweat=after('a2', 0, 1, 0.5, 0.8))])
EP.shot('went', lines=['n1'], pre=0.3, post=0.5, **P, **DELAYED, props_back=BOARD, props_front=[SUITCASE],
        cam=move((540, 1380, 1.15), (560, 1360, 1.2)),
        actors=[Actor('nanu', 'walk', at=(-150, 1860), to=(300, 1860), move=(0.0, 2.6), scale=1.0, hold='flag_green',
                      arms=((0.12, 0.08), (0.3, -0.6)), expr='smug', look=(0.6, 0)),
                bittu(at=(600, 1885), arms='book', hold='notice', expr='worried', look=(-0.6, 0.0)),
                aunty(expr='worried', look=(-0.6, -0.2))])
EP.shot('time_wrong', lines=['r1'], pre=0.3, post=1.0, **P, **DELAYED, props_back=BOARD,
        cam=move((420, 1440, 1.35), (460, 1460, 1.45)),
        actors=[Actor('rumi', 'walk', at=(-120, 1872), to=(250, 1872), move=(0.0, 1.6), scale=1.12, hold='wallet',
                      arms='point_r', expr='curious', look=(0.7, -0.2)),
                bittu(at=(600, 1885), arms='book', hold='notice', expr=pick('r1', 'worried', 'tense', 1.5),
                      look=(-0.6, -0.1))])

# ================================================================ 2. attention please
EP.shot('question', lines=['b3', 'r2'], pre=0.4, post=0.8, **P, props_back=BOARD, music='reveal',
        flip=ROW('TODAY\'S QUESTION', 'PLATFORM 1'), flip_k=ramp(0.2, 1.6), sfx=[(0.1, 'toot'), (0.2, 'flap')],
        cam=move((640, 1330, 1.12), (560, 1380, 1.22)),
        actors=[bittu(at=(820, 1512), scale=1.0, hold='whistle', arms=pick('r2', 'down', 'hips'), expr='worried',
                      look=(-0.6, -0.2)),
                rumi(at=(420, 1872), arms=pick('r2', 'down', 'chin'), hold='wallet', expr='curious',
                     look=(0.4, -0.6), tilt=0.05)])
EP.shot('title', dur=6.4, **P, props_back=BOARD, music='intro', flip=ROW('YESTERDAY', 'TODAY', 'TOMORROW'),
        flip_k=ramp(0.6, 2.4), sfx=[(0.6, 'flap')], cam=move((540, 1000, 1.0), (540, 1060, 1.06)),
        actors=[rumi(at=(300, 1872), hold='wallet', expr='curious', look=(0.6, -0.8)),
                bittu(at=(560, 1885), hold='whistle', expr='curious', look=(0.5, -0.8)),
                myna(at=TOWER, look=(0.5, 0.3))])

# ================================================================ 3. word by word
YTT = ROW('YESTERDAY', 'TODAY', 'TOMORROW')
EP.shot('myna_lands', lines=['m1'], pre=1.6, post=0.4, **P, props_back=BOARD, music='playful', flip=YTT,
        cam=move((620, 860, 1.05), (800, 700, 1.4)),
        actors=[Actor('myna', 'fly', at=TOWER, to=FLIP_TOP, move=(0.1, 1.4), scale=0.55,
                      flap=lambda tl, d: 1.0 if tl < 1.45 else 0.0, wing_up=pick('m1', 0.0, 0.6, 2.0))])
EP.shot('verb', lines=['b4', 'm2'], pre=0.3, post=0.6, **P, props_back=BOARD, flip=YTT,
        cam=move((620, 1180, 1.05), (660, 1120, 1.12)),
        actors=[rumi(hold='wallet', expr='curious', look=(0.7, -0.9)),
                bittu(arms=pick('m2', 'point_up', 'down'), hold='whistle', expr=pick('m2', 'curious', 'happy'),
                      look=(0.6, -0.9)),
                myna(specs=1.0, look=(-0.7, 0.7), wing_up=pick('m2', 0.0, 0.8, 4.0))])
EP.shot('wallet', lines=['r3', 'a3'], pre=0.3, post=0.6, **P, props_back=BOARD, flip=YTT, props_front=[SUITCASE],
        cam=move((560, 1440, 1.2), (640, 1430, 1.28)), sfx=[(at('r3', 1.2), 'pop'), (at('r3', 1.4), 'ting')],
        actors=[rumi(at=(300, 1872), hold='wallet', arms=pick('r3', 'down', 'give', 1.0), expr='joy', look=(0.5, 0.2)),
                aunty(at=(760, 1850), arms=pick('a3', 'down', 'fan'), wave=1.0, expr=pick('a3', 'curious', 'worried'),
                      look=(-0.5, -0.2), sweat=after('a3', 0, 1, 0.3, 0.6))])
EP.shot('aunty_ji', sub='low', lines=['m3'], pre=0.3, post=0.4, **P, props_back=BOARD, flip=YTT,
        cam=move((880, 580, 2.1), (880, 560, 2.3)),
        actors=[myna(specs=1.0, look=(-0.5, 0.5), bow=pick('m3', 0.3, 0.0, 1.5), wing_up=pick('m3', 0.0, 0.6, 3.5))])
EVERY = ROW('EVERY DAY', 'I WALK')
EP.shot('walk', lines=['r4'], pre=0.3, post=1.2, **P, props_back=BOARD, **flip_at('r4', YTT, EVERY, 0.2, end=True),
        sfx=[(at('r4', 0.2, end=True), 'flap')], cam=move((420, 1300, 1.2), (360, 1250, 1.3)),
        actors=[Actor('rumi', 'walk', at=(560, 1872), to=(300, 1760), move=(0.4, 3.0), scale=1.1, hold='wallet',
                      expr='happy', look=(-0.6, -0.2))])
EP.shot('present', sub='low', lines=['m4'], pre=0.3, post=0.6, **P, props_back=BOARD, flip=EVERY, flip_head='PRESENT',
        cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m4', 0.5, 0.0, 4.0))])
WALKED = ROW('YESTERDAY', 'I WALKED')
EP.shot('walked', lines=['r5'], pre=0.3, post=1.4, **P, props_back=BOARD, **flip_at('r5', EVERY, WALKED, 0.2, end=True),
        flip_head='PAST', sfx=[(at('r5', 0.2, end=True), 'flap'), (at('r5', 1.0, end=True), 'click'),
                               (at('r5', 1.2, end=True), 'click')],
        cam=move((600, 1150, 1.05), (640, 1080, 1.1)),
        actors=[rumi(at=(300, 1760), scale=1.1, hold='wallet', arms='chin', expr='thinking', look=(0.6, -0.9)),
                myna(specs=1.0, look=(-0.6, 0.7))])
EP.shot('past', sub='low', lines=['m5'], pre=0.3, post=0.3, **P, props_back=BOARD, flip=WALKED, flip_head='PAST',
        cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.6)])
EP.shot('whistled', lines=['n2'], pre=0.0, post=0.8, **P, props_back=BOARD, flip=WALKED, flip_head='PAST',
        cam=move((360, 1420, 1.5), (360, 1420, 1.6)), sfx=[(0.0, 'whistle')],
        actors=[nanu(at=(360, 1860), hold='flag_green', arms=((0.12, 0.08), (2.6, 0.2)), expr='smug', look=(0.6, -0.6))])
TOMORROW = ROW('TOMORROW', 'I WILL WALK')
EP.shot('tomorrow', lines=['m6', 'r6'], pre=0.3, post=1.0, **P, props_back=BOARD,
        **flip_at('r6', WALKED, TOMORROW, 0.2, end=True), flip_head=pick('r6', 'PAST', 'FUTURE', 0.2, end=True),
        sfx=[(at('r6', 0.2, end=True), 'flap')], cam=move((600, 1100, 1.05), (620, 1060, 1.12)),
        actors=[rumi(at=(300, 1872), hold='wallet', arms=pick('r6', 'down', 'point_up'), expr=pick('r6', 'curious', 'joy'),
                     look=(0.6, -0.9), jump=lambda tl, d: 0.2 * abs(math.sin(tl * 5)) if tl > T('r6') else 0),
                bittu(at=(560, 1885), hold='whistle', expr='curious', look=(0.5, -0.9)),
                myna(specs=1.0, look=(-0.7, 0.7))])
EP.shot('future', sub='low', lines=['m7'], pre=0.3, post=0.5, **P, props_back=BOARD, flip=TOMORROW, flip_head='FUTURE',
        cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m7', 0.3, 0.9, 2.5))])
# Bittu's three jumps on the bench, with Flippy calling out each tense
def _jt(k):
    return lambda: T('b5') + EP.L['b5']['dur'] * k


JK = (0.28, 0.58, 0.92)
JUMPS = lambda tl, d: max([0.0] + [math.sin(min(max((tl - (T('b5') + EP.L['b5']['dur'] * k)) / 0.5, 0), 1) * math.pi)
                                   for k in JK])
JROWS = lambda tl, d: (ROW('YESTERDAY', 'I JUMPED') if tl < T('b5') + EP.L['b5']['dur'] * 0.45 else
                       ROW('EVERY DAY', 'I JUMP') if tl < T('b5') + EP.L['b5']['dur'] * 0.75 else ROW('TOMORROW', 'I WILL JUMP'))
EP.shot('jumps', lines=['b5'], pre=0.3, post=0.6, **P, props_back=BOARD, flip=JROWS,
        flip_k=lambda tl, d: smooth((tl - max([T('b5', -0.3)] + [T('b5') + EP.L['b5']['dur'] * k
                                                                     for k in (0.45, 0.75) if tl > T('b5') + EP.L['b5']['dur'] * k])) / 0.8),
        sfx=[(_jt(k), 'boing') for k in JK] + [(_jt(0.45), 'flap'), (_jt(0.75), 'flap')],
        cam=move((760, 1180, 1.0), (780, 1220, 1.05)),
        actors=[bittu(at=(820, 1575), scale=1.0, hold='whistle', arms='cheer', wave=1.0, expr='joy', look=(-0.3, -0.4),
                      jump=JUMPS),
                rumi(at=(300, 1872), hold='wallet', expr='happy', look=(0.7, -0.6))])
EP.shot('shakes', lines=['n3'], pre=0.2, post=0.5, **P, props_back=BOARD, flip=ROW('TOMORROW', 'I WILL JUMP'),
        cam=move((640, 1450, 1.2), (680, 1470, 1.3), shake=lambda tl, d: 0.5 if tl < 1.0 else 0),
        actors=[nanu(at=(460, 1860), hold='flag_green', arms='hips', expr='smug', look=(0.7, -0.4)),
                bittu(at=(820, 1575), scale=1.0, hold='whistle', expr='happy', look=(-0.5, 0.2),
                      jump=lambda tl, d: 0.15 * abs(math.sin(tl * 6)) if tl < 1.0 else 0)])
EATED = ROW('CHOMPU EATED')
EP.shot('eated', lines=['b6'], pre=0.3, post=0.4, **P, props_back=BOARD,
        **flip_at('b6', ROW('TOMORROW', 'I WILL JUMP'), EATED, 0.0, end=True),
        sfx=[(at('b6', 0.0, end=True), 'flap')], cam=move((640, 1330, 1.12), (700, 1300, 1.18)),
        actors=[bittu(at=(520, 1885), hold='whistle', arms=pick('b6', 'hips', 'point_r', 1.0), expr='smug',
                      look=(0.7, -0.2)),
                chompu(at=(900, 1880), scale=0.7, face=-1, chew=1.0, paper=0.3)])
EP.shot('cancelled', sub='low', dur=2.2, **P, props_back=BOARD,
        flip=lambda tl, d: EATED if tl < 0.9 else ROW('CANCELLED'), flip_mood=lambda tl, d: 'on_time' if tl < 0.9 else 'cancelled',
        flip_k=lambda tl, d: 1.0 if tl < 0.9 else smooth((tl - 0.9) / 0.7), flip_wobble=lambda tl, d: 1.0 if tl > 0.9 else 0.0,
        sfx=[(0.9, 'flap'), (1.0, 'thud')], cam=move(FLIP_CU, (800, 690, 2.1)),
        actors=[myna(specs=1.0, look=(0, 0.6))])
ATE = ROW('EAT  >  ATE')
EP.shot('shape', sub='low', lines=['m8'], pre=0.3, post=0.6, **P, props_back=BOARD, flip_head='SHAPE CHANGERS',
        flip=pick('m8', ROW('CANCELLED'), ATE, -0.6, end=True), flip_mood=pick('m8', 'cancelled', 'on_time', -0.6, end=True),
        flip_k=lambda tl, d: 1.0 if tl < T('m8', -0.6, end=True) else smooth((tl - T('m8', -0.6, end=True)) / 0.8),
        sfx=[(at('m8', -0.6, end=True), 'flap')], cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m8', 0.0, 0.8, 2.0))])
WENT = ROW('EAT  >  ATE', 'GO  >  WENT')
EP.shot('ate', lines=['b7', 'm9'], pre=0.3, post=0.6, **P, props_back=BOARD, flip_head='SHAPE CHANGERS',
        **flip_at('m9', ATE, WENT, 1.0), sfx=[(at('m9', 1.0), 'flap')],
        cam=move((620, 1200, 1.05), (660, 1120, 1.12)),
        actors=[rumi(hold='wallet', expr='happy', look=(0.7, -0.9)),
                bittu(arms=pick('m9', 'chin', 'down'), hold='whistle', expr=pick('m9', 'thinking', 'happy'), look=(0.6, -0.9)),
                myna(specs=1.0, look=(-0.7, 0.7), wing_up=pick('m9', 0.0, 0.7, 0.8))])
EP.shot('bazaar', lines=['r7', 'b8'], pre=0.3, post=0.5, **P, props_back=BOARD, flip=WENT, flip_head='SHAPE CHANGERS',
        cam=move((430, 1450, 1.35), (430, 1440, 1.45)),
        actors=[rumi(hold='wallet', arms=pick('r7', 'down', 'point_r', 0.5), expr=pick('b8', 'proud', 'curious'),
                     look=(0.6, -0.3)),
                bittu(hold='whistle', arms=pick('b8', 'down', 'shrug'), expr=pick('b8', 'happy', 'curious'), look=(-0.6, -0.3),
                      tilt=pick('b8', 0.0, 0.08))])
WILL = ROW('WILL GO', 'WILL EAT')
EP.shot('easy', sub='low', lines=['m10'], pre=0.3, post=0.6, **P, props_back=BOARD, flip_head='TOMORROW',
        **flip_at('m10', WENT, WILL, 1.6), sfx=[(at('m10', 1.6), 'flap')], cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m10', 0.0, 0.7, 2.0))])
EP.shot('chompu_will', lines=['b9'], pre=0.3, post=1.4, **P, props_back=BOARD, flip=WILL, flip_head='TOMORROW',
        cam=move((640, 1450, 1.15), (800, 1500, 1.35)), sfx=[(at('b9', 0.3, end=True), 'bleat')],
        actors=[bittu(at=(470, 1885), hold='whistle', arms=pick('b9', 'point_r', 'shrug', -1.0, end=True), expr='excited',
                      look=(0.7, -0.1)),
                chompu(at=(900, 1880), scale=0.72, face=-1, bleat=bleat_at('b9'), eye=0.8, look=(-1, 0))])
EP.shot('mine', lines=['n4'], pre=0.1, post=1.0, **P, flip=WILL, flip_head='TOMORROW',
        props_back=[STAND, timetable(lift=after('n4', 0, 120, 0.3, 1.0, end=True))],
        cam=move((780, 1420, 1.3), (820, 1380, 1.4)),
        actors=[nanu(at=(700, 1860), arms=pick('n4', 'down', 'point_up', 0.0, end=True), expr='smug', look=(0.6, -0.8), turn=0.4),
                chompu(at=(980, 1880), scale=0.72, face=-1, eye=0.7, look=(0, -1))])
BOARD_UP = [STAND, timetable(lift=120)]
ONTIME = ROW('9:15  HILLTOP', 'ON TIME')
EP.shot('remember', sub='low', lines=['m11'], pre=0.3, post=0.8, **P, props_back=BOARD_UP,
        **flip_at('m11', WILL, ONTIME, -1.0, end=True), flip_mood=pick('m11', 'on_time', 'on_time'),
        flip_head=pick('m11', 'TOMORROW', 'ARRIVALS', -1.0, end=True),
        sfx=[(at('m11', -1.0, end=True), 'flap')], cam=move(FLIP_CU, (780, 720, 1.85)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m11', 0.6, 0.2, 3.0))])
EP.shot('try_again', lines=['b10', 'a4'], pre=0.3, post=0.8, **P, props_back=BOARD_UP, flip=ONTIME, music='calm',
        props_front=[SUITCASE], sfx=[(0.1, 'toot')], cam=move((640, 1400, 1.15), (700, 1420, 1.25)),
        actors=[bittu(at=(470, 1885), arms='book', hold='notice', expr='proud', look=(0.0, 0.2)),
                rumi(at=(240, 1872), hold='wallet', expr='happy', look=(0.6, -0.3)),
                aunty(arms=pick('a4', 'down', 'pray'), expr=pick('a4', 'curious', 'joy'), look=(-0.5, -0.3),
                      jump=lambda tl, d: 0.2 * abs(math.sin(tl * 4)) if T('a4') < tl < T('a4', end=True) else 0)])

# ================================================================ 4. the twist
TRAIN = dict(train_x=lambda tl, d: lerp(1300, 420, smooth(min(tl / 4.0, 1.0))), train_moving=lambda tl, d: 1.0 - smooth(tl / 4.0))
EP.shot('train_in', dur=4.8, **P, props_back=BOARD_UP, **TRAIN, music='playful', flip=ROW('9:15  HILLTOP', 'ARRIVING'),
        flip_k=ramp(0.4, 1.8), sfx=[(0.0, 'chug'), (0.4, 'flap'), (2.0, 'horn'), (4.0, 'whistle')],
        props_front=[SUITCASE], cam=move((640, 1150, 1.0), (560, 1250, 1.1)),
        actors=[rumi(at=(240, 1872), hold='wallet', expr='joy', look=(0.6, -0.4)),
                bittu(at=(470, 1885), hold='notice', arms='book', expr='joy', look=(0.6, -0.4),
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 5))),
                aunty(arms='cheer', wave=1.0, expr='joy', look=(-0.3, -0.4))])
HERE = dict(train_x=420, train_moving=0.0, flip=ROW('9:15  HILLTOP', 'ARRIVED'))
EP.shot('is_here', lines=['b11'], pre=0.3, post=0.5, **P, props_back=BOARD_UP, **HERE, props_front=[SUITCASE],
        sfx=[(0.1, 'toot')], cam=move((560, 1380, 1.2), (540, 1420, 1.32)),
        actors=[bittu(at=(470, 1885), arms='book', hold='notice', expr='joy', look=(0.0, 0.2)),
                aunty(expr='joy', look=(-0.6, -0.3))])
# Aunty and her suitcase board, Nanu waves the green flag, the train pulls out (to screen-left)
OUT = lambda tl, d: smooth(max(tl - 3.2, 0) / 3.6) ** 1.6
EP.shot('train_out', dur=6.4, **P, props_back=BOARD_UP, flip=ROW('9:15  HILLTOP', 'BOARDING'), flip_k=ramp(0.2, 1.2),
        train_x=lambda tl, d: 420 - 2200 * OUT(tl, d), train_moving=lambda tl, d: min(1.0, OUT(tl, d) * 4),
        props_front=[('suitcase', lambda tl, d: lerp(1040, 1480, min(tl / 2.6, 1)), lambda tl, d: lerp(1858, 1450, min(tl / 2.6, 1)),
                      lambda tl, d: lerp(0.78, 0.55, min(tl / 2.6, 1)))],
        sfx=[(0.2, 'flap'), (2.6, 'whistle'), (3.2, 'chug'), (3.6, 'horn')], cam=move((600, 1250, 1.05), (560, 1200, 1.0)),
        actors=[Actor('aunty', 'walk', at=(860, 1850), to=(1330, 1440), move=(0.0, 2.6),
                      scale=lambda tl, d: lerp(1.0, 0.7, smooth(tl / 2.6)), expr='joy', look=(0.6, -0.4)),
                nanu(at=(900, 1860), hold='flag_green', arms=lambda tl, d: 'down' if tl < 2.4 else ((0.12, 0.08), (2.6, 0.3)),
                     wave=lambda tl, d: 1.0 if tl > 2.4 else 0.0, expr='proud', look=(-0.7, -0.3)),
                rumi(at=(240, 1872), hold='wallet', arms=lambda tl, d: 'wave' if tl > 3.0 else 'down', wave=1.0, expr='joy',
                     look=(0.3, -0.4)),
                bittu(at=(470, 1885), hold='notice', arms='book', expr='happy', look=(0.3, -0.4))])
GONE = dict(train_x=None, flip=ROW('9:15  HILLTOP', 'DEPARTED'))
EP.shot('left', lines=['b12'], pre=0.3, post=0.5, **P, props_back=BOARD_UP, **GONE, sfx=[(0.1, 'toot')],
        cam=move((560, 1360, 1.15), (540, 1400, 1.28)),
        actors=[bittu(at=(470, 1885), arms='book', hold='notice', expr='proud', look=(0.0, 0.2)),
                nanu(at=(860, 1860), hold='flag_green', expr='proud', look=(-0.6, -0.2))])
THREE = ROW('WILL ARRIVE', 'IS HERE', 'LEFT')
EP.shot('three_tenses', lines=['m12', 'r8'], pre=0.3, post=0.6, **P, props_back=BOARD_UP, flip_head='THREE TENSES',
        flip=THREE, flip_k=lambda tl, d: smooth((tl - T('m12', 0.2)) / 2.0), sfx=[(at('m12', 0.2), 'flap')],
        cam=move((680, 900, 1.15), (620, 1080, 1.05)),
        actors=[myna(specs=1.0, look=(-0.6, 0.6), wing_up=0.7),
                rumi(at=(300, 1872), hold='wallet', arms=pick('r8', 'down', 'cheer'), wave=1.0, expr=pick('r8', 'happy', 'joy'),
                     look=(0.6, -0.9)),
                bittu(at=(560, 1885), hold='whistle', expr='happy', look=(0.5, -0.9))])
# Chompu stretches up to the timetable
EP.shot('reach', lines=['b13'], pre=0.3, post=0.3, **P, props_back=BOARD_UP, flip=THREE, flip_head='THREE TENSES',
        cam=move((640, 1450, 1.15), (760, 1420, 1.3)),
        actors=[bittu(at=(420, 1885), hold='whistle', arms='point_r', expr='sure', look=(0.7, -0.4)),
                Actor('chompu', 'walk', at=(1250, 1700), to=(980, 1640), move=(0.6, 3.2), scale=0.78, face=-1,
                      head_down=-0.4, look=(-1, -1))])
EP.shot('crunch', dur=2.8, **P, flip=THREE, flip_head='THREE TENSES',
        props_back=[STAND, timetable(lift=120, holes=lambda tl, d: min(3, int(tl / 0.6)),
                                     tilt=lambda tl, d: 0.12 * smooth((tl - 1.8) / 0.4),
                                     show=lambda tl, d: tl < 2.4)],
        cam=move((860, 1280, 1.9), (860, 1320, 2.0)), sfx=[(0.1, 'chew'), (1.0, 'chew'), (2.2, 'gulp')],
        actors=[chompu(at=(980, 1640), scale=0.78, chew=1.0, head_down=-0.4, paper=lambda tl, d: 0.6 if tl > 0.4 else 0.0)])
EP.shot('fast', lines=['r9', 'n5'], pre=0.3, post=1.6, **P, props_back=[STAND], flip=THREE, flip_head='THREE TENSES',
        cam=move((620, 1450, 1.2), (680, 1460, 1.3)), sfx=[(at('n5', 0.4, end=True), 'bleat')],
        actors=[rumi(at=(260, 1872), hold='wallet', arms=pick('n5', 'up', 'down'), expr=pick('n5', 'shock', 'happy'),
                     look=(0.7, -0.2)),
                nanu(at=(620, 1860), hold='flag_green', arms=pick('n5', 'hips', 'point_up', 2.4), expr=pick('n5', 'smug', 'kind', 2.4),
                     look=(0.5, -0.4)),
                chompu(at=(980, 1700), scale=0.75, chew=lambda tl, d: 0.0 if tl > T('n5', 0.2, end=True) else 1.0, paper=0.3,
                       bleat=bleat_at('n5', 0.4), face=-1)])

# ================================================================ 5. ticket words
TWR = lambda tl, d: (ROW('PAST TENSE', 'WALKED  WENT') if tl < T('tw2') else ROW('PRESENT TENSE', 'WALK') if tl < T('tw3')
                     else ROW('FUTURE TENSE', 'WILL WALK'))
TWK = lambda tl, d: smooth((tl - (T('tw1', 1.0) if tl < T('tw2') else T('tw2', 0.1) if tl < T('tw3') else T('tw3', 0.1))) / 0.9)
EP.shot('ticket_words', sub='low', lines=['tw1', 'tw2', 'tw3'], pre=0.4, post=1.0, **P, props_back=[STAND],
        flip=TWR, flip_k=TWK, flip_head='TICKET WORDS', music='wise', fade=True,
        sfx=[(at('tw1', 1.0), 'flap'), (at('tw2', 0.1), 'flap'), (at('tw3', 0.1), 'flap')],
        cam=move(FLIP_CU, (800, 700, 2.0)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.4)])

# ================================================================ 6. try it at home
CHART = ['Yesterday I [played].', 'Every day I [play].', 'Tomorrow I [will] [play].']
EP.shot('at_home', lines=['r10', 'b14'], pre=0.4, post=1.2, **P, props_back=[STAND], music='playful',
        flip=ROW('YESTERDAY', 'TODAY', 'TOMORROW'),
        cam=move((540, 1520, 1.15), (540, 1600, 1.3)), sfx=[(at('b14', 0.1), 'toot')],
        props_front=[('poster', 330, 1500, 1.15, dict(title='MY TENSE CHART', w=360, h=230, board=False,
                                                       lines=lambda tl, d: CHART[:max(0, min(3, int((tl - T('r10', 6.0)) / 1.4) + 1))]))],
        actors=[rumi(at=(230, 1740), scale=1.0, arms=pick('r10', 'point_r', 'cheer', -2.0, end=True), wave=1.0, expr='joy',
                     look=(0.6, 0.4)),
                bittu(at=(880, 1760), scale=1.0, hold='whistle', arms=pick('b14', 'down', 'cheer'), wave=1.0, expr='joy',
                      look=(-0.4, 0.3), jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl > T('b14', 0.0) else 0)])

# ================================================================ 7. end
EP.shot('end', lines=['m13a', 'm13b'], pre=0.8, post=3.0, set='endcard', tod='morning', clock=(9, 25), notice_on=False,
        props_back=[STAND], flip=ROW('MIND YOUR', 'WORDS'), flip_head='SHABDPUR JN.', sfx=[(0.4, 'flap')],
        music='wise', cam=move((540, 1000, 1.0), (540, 980, 1.05)),
        actors=[myna(at=(540, 1500), scale=0.75, specs=1.0, look=(0, 0.2))])
