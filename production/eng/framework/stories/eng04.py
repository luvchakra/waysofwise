"""The Ways of English, Season 1, Episode 4: One Goat, Two Goats, Three Sheeps? (singular and plural).
Script: /mnt/project-files/waysofwise-english/s1e04-one-goat-two-goats-three-sheeps.md (modelled on eng01.py)."""
import math
from eng.engine import *
from eng.people import PEOPLE, person
from eng.sets import PROPS
from eng import scisets
import eng.extras  # registers poster/umbrella/tiffin/ticket
from eng.extras import NOTICE_AT

EP = Episode(
    id='eng04', title='One Goat, Two Goats, Three Sheeps?', subtitle='The Ways of English · Episode 4',
    nugget="One is singular, many is plural, and a few odd words make their own rules.",
    nugget_sub="Most words add s: goats. Words ending in s, sh, ch or x add es: benches. Story becomes stories. Sheep stays sheep.",
    source='', tod='morning', rain=False, seed=28,
    quotes=[("Class 3 English · Santoor", "One and many: adding s and es (\"Talking Toys\")"),
            ("Class 3 English · Santoor", "Is and are with one and many (\"Thank God\")")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True

EP.lines([
    # 1 cold open
    ('b1', 'bittu', "[excited]Attention please! On the new poster we have one hill, two goats and three sheeps!"),
    ('a1', 'aunty', "[worried]Three sheeps? Are they coming on the nine fifteen? I booked only one seat!"),
    ('n1', 'nanu', "[sarcastic]Don't worry. Painted sheep don't buy tickets."),
    ('r1', 'rumi', "[thinking]Sheeps... Bittu, that sounds a bit funny, doesn't it?"),
    ('b2', 'bittu', "[question]One goat, two goats. One sheep, two... sheeps? [worried]Why does my mouth feel wrong?"),
    # 2 attention please
    ('b3', 'bittu', "[announce]Attention please! Today's question is arriving on platform number one!"),
    ('r2', 'rumi', "[curious]How do we turn one thing into many? [question]And why won't \"sheep\" behave?"),
    # 3 word by word
    ('m1', 'myna', "[sarcastic]Ahem! Three sheeps? Those sheep look very surprised to hear it."),
    ('b4', 'bittu', "[question]Is \"sheeps\" wrong?"),
    ('m2', 'myna', "[kind]It's a very sensible mistake, young man. Here, English is the one being odd. [teacher]Ahem! Chalo, word by word!"),
    ('m3', 'myna', "[sure]One thing is singular. More than one is plural. And most words simply add a little s. Flippy?"),
    ('r3', 'rumi', "[joy]One ticket, three tickets! Easy!"),
    ('b5', 'bittu', "[proud]One whistle, two whistles!"),
    ('n2', 'nanu', "[sarcastic]One whistle is plenty, Bittu."),
    ('b6', 'bittu', "[excited]One myna, two mynas!"),
    ('m4', 'myna', "[smug]Two mynas? Impossible. There is only one of me."),
    ('m5', 'myna', "[smug]Now try this one. One bench, two..."),
    ('b7', 'bittu', "[thinking]Benchs? Bench-s... benchsss!"),
    ('m6', 'myna', "[kind]Your tongue tripped over the platform. When a word ends in s, sh, ch or x, we add e-s. It gives the word room to breathe. Benches."),
    ('r4', 'rumi', "[excited]One post box, two post boxes!"),
    ('b8', 'bittu', "[excited]One watch, two... watches!"),
    ('m7', 'myna', "[joy]Splendid! Now, words that end in y."),
    ('r5', 'rumi', "[curious]This slip says \"story\". One story, two... storys?"),
    ('m8', 'myna', "[sure]Look at the letter just before the y. In \"story\" it is r, not a vowel. So we change the y to i and add e-s. Stories."),
    ('b9', 'bittu', "[excited]One puppy, two puppies! [question]Nanu, can we get two puppies?"),
    ('n3', 'nanu', "[sarcastic]We already have one goat."),
    ('r6', 'rumi', "[joy]One day my wallet will be full of stories!"),
    ('m9', 'myna', "[smug]And now, the odd ones. The coaches that won't follow any rule at all. Flippy, show them!"),
    ('b10', 'bittu', "[shock]Sheep stays sheep?"),
    ('m10', 'myna', "[sure]One sheep, three sheep, a hundred sheep. \"Sheep\" never changes. [smug]And mouse becomes mice. I count the mice in the Reading Room every night. Two mice. Very well read."),
    ('r7', 'rumi', "[excited]And child becomes children! Bittu and I are two children!"),
    ('b11', 'bittu', "[proud]And Chompu has four foots!"),
    ('m11', 'myna', "[sarcastic]Ahem!"),
    ('b12', 'bittu', "[thinking]...Four feet! Chompu has four feet!"),
    ('a2', 'aunty', "[question]And if I bought one more suitcase? Two... suitcase-es? [worried]Arre, no. One is already too heavy."),
    ('r8', 'rumi', "[kind]Two suitcases, Aunty. Just add s. But please don't buy one."),
    ('b13', 'bittu', "[proud]Attention please! On the new poster we have one hill, two goats and three sheep!"),
    ('m12', 'myna', "[joy]Perfect plural!"),
    ('r9', 'rumi', "[joy]Ooh, new word! \"Plural.\" Into the wallet!"),
    # 4 the twist
    ('n4', 'nanu', "[sarcastic]The train is late. Count something."),
    ('b14', 'bittu', "[thinking]One sheep... two sheep... three sheep..."),
    ('r10', 'rumi', "[surprised]Bittu, look! Now there are only two sheep!"),
    ('b15', 'bittu', "[shock]One sheep!"),
    ('b16', 'bittu', "[disappointed]No sheep."),
    ('r11', 'rumi', "[worried]Two goats... one goat..."),
    ('b17', 'bittu', "[proud]Attention please! The poster has no sheep and no goats. [thinking]And the platform has... one goat. Singular!"),
    ('m13', 'myna', "[smug]One goat, with five painted animals inside her."),
    # 5 ticket words
    ('tw1', 'myna', "[sure]Ticket Words! Singular: just one, like one goat."),
    ('tw2', 'myna', "[teacher]Plural: more than one, like two goats or three benches."),
    ('tw3', 'myna', "[teacher]Odd plurals: words that make their own plural, like mouse and mice, child and children, and sheep and sheep."),
    # 6 try it at home
    ('r12', 'rumi', "[excited]Play One and Many in your kitchen. Pick up one spoon and say \"one spoon\". Then find more and say the plural: \"three spoons\". Try a box, a brush and a glass too. Which ones need e-s?"),
    ('b18', 'bittu', "[joy]I tried biscuits. One biscuit, two biscuits... no biscuits."),
    ('n5', 'nanu', "[sarcastic]Just like the poster."),
    # 7 end
    ('m14a', 'myna', "[sure]One is singular, many is plural, and a few odd words make their own rules."),
    ('m14b', 'myna', "[kind]Mind your words, and your words will mind you. [sure]This was The Ways of English."),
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


def settle(rows_at):
    """flip and flip_k for rows that appear one at a time without the earlier rows flipping again.
    rows_at: [(time_fn, rows), ...] in order; each rows tuple extends the one before."""
    def cur(tl):
        i = 0
        for j, (tf, _) in enumerate(rows_at):
            if tl >= tf(tl):
                i = j
        return i

    def rows(tl, d):
        return rows_at[cur(tl)][1]

    def k(tl, d):
        i = cur(tl)
        tf, r = rows_at[i]
        prev = sum(len(x) for x in rows_at[i - 1][1]) if i > 0 else 0
        frac = prev / max(sum(len(x) for x in r), 1)
        return frac + (1 - frac) * smooth((tl - tf(tl)) / 0.9)
    return rows, k


# ---- new art: Bittu asleep on the bench (counting sheep), and the legs of the stand under the travel poster
def snoozer(ctx, x, y, sc, t=0.0, mouth=0.0, z=1.0, eye=0.05):
    """Bittu lying along the bench; (x, y) = his feet."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-math.pi / 2)
    ctx.translate(-x, -y)
    person(ctx, PEOPLE['bittu'], x, y, sc, t, eye_open=eye, mouth=mouth, expr='kind', arms='pray', smile=0.3, talk_bob=0.0)
    ctx.restore()
    if z > 0.01:
        for k in range(3):
            ph = (t * 0.5 + k / 3) % 1
            scisets._text(ctx, 'z', x - 470 * sc + ph * 120, y - 120 - ph * 200, 40 + ph * 40, '#ffffff',
                          font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)


def stand(ctx, x, y, sc, t=0.0, h=130):
    """Two wooden legs, like the notice stand's, under a board whose bottom edge is at y."""
    for lx in (x + 80, x + 290):
        ctx.rectangle(lx, y, 12, h)
        setc(ctx, '#5a3a22')
        ctx.fill()


PROPS['snoozer'] = snoozer
PROPS['stand'] = stand

# ---- the COME TO HILLTOP travel poster on the notice stand
PW, PH = 400, 280
PICS = ('goat', 'goat', 'sheep', 'sheep', 'sheep')   # eaten from the right: the sheep go first


def POSTER(eaten=0):
    return ('poster', NOTICE_AT[0], NOTICE_AT[1], 1.0,
            dict(title='COME TO HILLTOP!', pics=PICS, eaten=eaten, w=PW, h=PH, paper='#e3f0cf', title_col='#2f7a3a'))


STAND = ('stand', NOTICE_AT[0], NOTICE_AT[1] + PH + 16, 1.0)
WALL = [STAND, POSTER()]

# ---- places on the platform
RUMI_AT, BITTU_AT, AUNTY_AT, NANU_AT = (270, 1872), (540, 1885), (800, 1850), (330, 1860)
GOAT_AT = (1000, 1650)          # Chompu at the poster, facing it
FLIP_TOP = (930, 514)
TOWER = (250, 578)
POSTER_TOP = (960, 1226)
PL = dict(set='platform', tod='morning', notice_on=False)
P = dict(PL, clock=(9, 0))
KIDS = (430, 1450, 1.35)
FLIP_CU = (800, 690, 1.95)
POSTER_CU = (840, 1400, 2.25)
SUITCASE = ('suitcase', 975, 1858, 0.78)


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
BOARD = dict(flip=ROW('9:15  HILLTOP', 'ON TIME'), flip_mood='on_time')
TITLE_ROWS = ROW('ONE GOAT', 'TWO GOATS', 'THREE SHEEPS?')
ONE_MANY = ROW('ONE = SINGULAR', 'MANY = PLURAL')
S_ROWS = ROW('GOAT > GOATS', 'TICKET > TICKETS', 'TRAIN > TRAINS')
ES_ROWS = ROW('BUS > BUSES', 'BRUSH > BRUSHES', 'BENCH > BENCHES', 'BOX > BOXES')
IES_ROWS = ROW('STORY > STORIES', 'PUPPY > PUPPIES', 'CITY > CITIES')
ODD_ROWS = ROW('SHEEP > SHEEP', 'MOUSE > MICE', 'CHILD > CHILDREN', 'FOOT > FEET')

# ================================================================ 1. cold open
EP.shot('open', dur=6.4, **P, **BOARD, music='calm', props_back=[STAND, POSTER()],
        cam=move((560, 1080, 1.0), (700, 1320, 1.2)), sfx=[(0.3, 'birds'), (1.2, 'stamp'), (1.8, 'stamp')],
        actors=[nanu(at=(560, 1780), arms=lambda tl, d: 'up' if tl < 2.2 else 'hips', expr='proud', look=(0.8, -0.6),
                     turn=0.3),
                Actor('chompu', 'walk', at=(1350, 1660), to=GOAT_AT, move=(2.4, 5.8), scale=0.78)])
EP.shot('bittu_poster', lines=['b1'], pre=0.4, post=0.5, **P, **BOARD, props_back=WALL, music='playful',
        cam=move((600, 1380, 1.12), (640, 1420, 1.25)), sfx=[(0.1, 'toot')],
        actors=[chompu(eye=1.0, look=(-1, -0.3)),
                rumi(at=(250, 1872), hold='wallet', expr='curious', look=(0.7, -0.3)),
                bittu(at=(520, 1885), arms='point_up', hold='whistle', expr='proud', look=(0.8, -0.7), turn=0.4)])
EP.shot('one_seat', lines=['a1', 'n1'], pre=0.3, post=0.5, **P, **BOARD, props_back=WALL, props_front=[SUITCASE],
        cam=move((640, 1420, 1.3), (620, 1440, 1.4)),
        actors=[aunty(arms='grip', expr='worried', look=(-0.6, -0.4), turn=-0.2, sweat=after('a1', 0, 1, 1.5, 1.0)),
                nanu(at=(400, 1860), arms=pick('n1', 'down', 'give'), expr=pick('n1', 'kind', 'smug'), look=(0.7, -0.1))])
EP.shot('sheeps', lines=['r1', 'b2'], pre=0.3, post=1.6, **P, **BOARD, props_back=WALL,
        cam=move((480, 1430, 1.3), (640, 1440, 1.35)), sfx=[(at('b2', 0.4, end=True), 'bleat')],
        actors=[rumi(at=(300, 1872), arms='chin', hold='wallet', expr='thinking', look=(0.6, -0.3), tilt=0.05),
                bittu(at=(560, 1885), arms=pick('b2', 'down', 'shrug', 2.5), hold='whistle',
                      expr=pick('b2', 'curious', 'worried', 2.5), look=(-0.6, -0.3)),
                chompu(chew=1.0, eye=0.9, look=(-1, -0.4), bleat=bleat_at('b2'))])

# ================================================================ 2. attention please
EP.shot('question', lines=['b3', 'r2'], pre=0.4, post=0.8, **P, music='reveal', props_back=WALL,
        flip=ROW('TODAY\'S QUESTION', 'PLATFORM 1'), flip_k=ramp(0.2, 1.6), sfx=[(0.1, 'toot'), (0.2, 'flap')],
        cam=move((640, 1330, 1.12), (560, 1380, 1.22)),
        actors=[bittu(at=(820, 1512), scale=1.0, hold='whistle', arms=pick('r2', 'point_up', 'hips'), expr='proud',
                      look=(-0.6, -0.2), jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl < 1.2 else 0),
                rumi(at=(420, 1872), arms=pick('r2', 'down', 'chin'), hold='wallet', expr=pick('r2', 'happy', 'curious'),
                     look=(0.4, -0.6), tilt=0.05)])
EP.shot('title', dur=7.0, **P, music='intro', flip=TITLE_ROWS, props_back=WALL,
        flip_k=ramp(0.6, 2.4), sfx=[(0.6, 'flap')], cam=move((540, 1000, 1.0), (540, 1060, 1.06)),
        actors=[rumi(at=(300, 1872), hold='wallet', expr='curious', look=(0.6, -0.8)),
                bittu(at=(560, 1885), hold='whistle', expr='curious', look=(0.5, -0.8)),
                myna(at=TOWER, look=(0.5, 0.3)),
                chompu(scale=0.7)])

# ================================================================ 3. word by word
EP.shot('myna_lands', lines=['m1'], pre=1.8, post=0.5, **P, music='playful', flip=TITLE_ROWS, props_back=WALL,
        cam=move((560, 1000, 1.0), POSTER_CU),
        actors=[Actor('myna', 'fly', at=TOWER, to=POSTER_TOP, move=(0.1, 1.6), scale=0.55,
                      flap=lambda tl, d: 1.0 if tl < 1.65 else 0.0, look=(-0.3, 0.8), wing_up=pick('m1', 0.0, 0.6, 2.0)),
                chompu(eye=1.0, look=(-1, -0.3))])
EP.shot('wrong', lines=['b4', 'm2'], pre=0.2, post=0.5, **P, flip=TITLE_ROWS, props_back=WALL,
        cam=move((660, 1350, 1.1), (700, 1330, 1.15)),
        actors=[rumi(at=(260, 1872), hold='wallet', expr='curious', look=(0.7, -0.6)),
                bittu(at=(500, 1885), arms='chin', hold='whistle', expr='worried', look=(0.7, -0.6), tilt=0.05),
                myna(at=POSTER_TOP, look=(-0.6, 0.6), specs=after('m2', 0, 1, 3.0, 0.6), bow=pick('m2', 0.3, 0.0, 2.5),
                     wing_up=pick('m2', 0.0, 0.7, 4.5))])
EP.shot('singular', sub='low', lines=['m3'], pre=2.2, post=2.8, **P, props_back=WALL,
        flip=lambda tl, d: TITLE_ROWS if tl < 1.4 else (ONE_MANY if tl < T('m3', 0.3, end=True) else S_ROWS),
        flip_head=lambda tl, d: 'ARRIVALS' if tl < 1.4 else ('ONE AND MANY' if tl < T('m3', 0.3, end=True) else 'ADD S'),
        flip_k=lambda tl, d: 1.0 if tl < 1.4 else smooth((tl - (1.4 if tl < T('m3', 0.3, end=True) else T('m3', 0.3, end=True))) / 1.3),
        sfx=[(1.4, 'flap'), (at('m3', 0.3, end=True), 'flap')],
        cam=move((820, 900, 1.3), FLIP_CU, 0.0, 1.8),
        actors=[Actor('myna', 'fly', at=POSTER_TOP, to=FLIP_TOP, move=(0.0, 1.3), scale=0.55,
                      flap=lambda tl, d: 1.0 if tl < 1.35 else 0.0, specs=1.0, look=(0, 0.6),
                      wing_up=lambda tl, d: 0.7 if tl > T('m3', 0.3) else 0.0)])


EP.shot('tickets', lines=['r3', 'b5', 'n2'], pre=0.3, post=0.5, **P, props_back=WALL, flip=S_ROWS, flip_head='ADD S',
        props_front=[('ticket', 300 + 40 * i, 1380 - 14 * i, 0.5,
                      dict(word='TICKET', ang=-0.35 + 0.25 * i, a=after('r3', 0, 1, 0.5 + 0.4 * i, 0.3),
                           show=lambda tl, d: 1 if tl < T('r3', 0.4, end=True) + 0.6 else 0)) for i in range(3)],
        sfx=[(at('b5', 0.4, end=True), 'toot'), (at('b5', 0.8, end=True), 'toot')],
        cam=move((480, 1420, 1.25), (440, 1440, 1.3)),
        actors=[rumi(at=(280, 1872), arms=pick('r3', 'give', 'cheer', 0.2, end=True), wave=1.0, expr='joy', look=(0.3, -0.3)),
                bittu(at=(560, 1885), arms=pick('b5', 'down', 'point_up'), hold='whistle', expr='proud', look=(0.6, -0.5)),
                nanu(at=(800, 1860), expr=pick('n2', 'tense', 'smug'), arms=pick('n2', 'down', 'hips'), look=(-0.7, -0.1))])
EP.shot('mynas', lines=['b6', 'm4'], pre=0.3, post=0.6, **P, props_back=WALL, flip=S_ROWS, flip_head='ADD S',
        cam=move((600, 1350, 1.1), (760, 900, 1.25), 0.4, 3.0),
        actors=[bittu(at=(560, 1885), arms='point_up', hold='whistle', expr='joy', look=(0.6, -0.9)),
                rumi(at=(280, 1872), hold='wallet', expr='happy', look=(0.6, -0.9)),
                myna(specs=1.0, look=(-0.6, 0.7), wing_up=pick('m4', 0.0, 0.8, 1.5), bow=pick('m4', 0.0, 0.3, 2.6))])
EP.shot('bench', lines=['m5', 'b7', 'm6'], pre=0.3, post=1.8, **P, props_back=WALL,
        flip=lambda tl, d: S_ROWS if tl < T('m6', -0.8, end=True) else ES_ROWS,
        flip_head=lambda tl, d: 'ADD S' if tl < T('m6', -0.8, end=True) else 'ADD ES',
        flip_k=lambda tl, d: 1.0 if tl < T('m6', -0.8, end=True) else smooth((tl - T('m6', -0.8, end=True)) / 1.6),
        sfx=[(at('m6', -0.8, end=True), 'flap'), (at('b7', 1.2), 'pop')],
        cam=move((660, 1200, 1.05), (720, 1000, 1.15), 0.0, 6.0),
        actors=[bittu(at=(560, 1885), arms=pick('b7', 'down', 'cover_eyes', 1.3), hold='whistle',
                      expr=pick('b7', 'curious', 'tense', 1.3), look=(0.6, -0.9),
                      jump=lambda tl, d: 0.3 if T('b7', 1.3) < tl < T('b7', 1.6) else 0.0),
                rumi(at=(280, 1872), hold='wallet', expr='curious', look=(0.6, -0.9)),
                myna(specs=1.0, look=(-0.6, 0.7), wing_up=pick('m6', 0.0, 0.7, 1.8))])
EP.shot('postbox', lines=['r4', 'b8', 'm7'], pre=0.3, post=0.6, **P, props_back=WALL, flip=ES_ROWS, flip_head='ADD ES',
        sfx=[(at('r4', 0.2), 'thud'), (at('r4', 0.8), 'thud'), (at('m7', 0.1), 'ting')],
        cam=move((780, 1400, 1.2), (700, 1420, 1.25)),
        actors=[nanu(at=(420, 1860), expr='kind', look=(0.6, -0.1), arms='hips'),
                bittu(at=(620, 1885), arms=pick('b8', 'down', 'point_l'), hold='whistle', expr='joy',
                      look=(-0.7, -0.2)),
                rumi(at=(890, 1700), scale=1.05, arms=lambda tl, d: 'point_r' if tl < T('r4', 1.2) and int(tl * 4) % 2 else 'down',
                     expr='joy', look=(0.6, -0.2))])
EP.shot('story', lines=['r5', 'm8'], pre=0.3, post=2.0, **P, props_back=WALL,
        flip=lambda tl, d: ES_ROWS if tl < T('m8', -0.8, end=True) else IES_ROWS,
        flip_head=lambda tl, d: 'ADD ES' if tl < T('m8', -0.8, end=True) else 'Y > IES',
        flip_k=lambda tl, d: 1.0 if tl < T('m8', -0.8, end=True) else smooth((tl - T('m8', -0.8, end=True)) / 1.6),
        sfx=[(at('m8', -0.8, end=True), 'flap'), (at('m8', 0.2, end=True), 'flap')],
        cam=move((560, 1250, 1.08), (700, 980, 1.2), 1.0, 7.0),
        actors=[rumi(at=(300, 1872), arms=pick('r5', 'give', 'chin', 2.4), hold='wallet', expr='curious', look=(0.6, -0.8)),
                bittu(at=(580, 1885), hold='whistle', expr='curious', look=(0.6, -0.8)),
                myna(specs=1.0, look=(-0.6, 0.7), wing_up=pick('m8', 0.0, 0.7, 0.4))])
EP.shot('puppies', lines=['b9', 'n3', 'r6'], pre=0.3, post=0.6, **P, props_back=WALL, flip=IES_ROWS, flip_head='Y > IES',
        cam=move((460, 1420, 1.25), (480, 1440, 1.3)), sfx=[(at('n3', 0.3, end=True), 'bleat')],
        actors=[bittu(at=(560, 1885), arms=pick('b9', 'cheer', 'pray', 1.8), wave=1.0, hold='whistle',
                      expr=pick('b9', 'joy', 'curious', 1.8), look=(-0.6, -0.3),
                      jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl < T('b9', 1.6) else 0),
                nanu(at=(260, 1860), expr=pick('n3', 'kind', 'smug'), look=(0.7, -0.1)),
                rumi(at=(820, 1872), hold='wallet', arms=pick('r6', 'down', 'cheer'), wave=1.0, expr='joy', look=(-0.6, -0.4)),
                chompu(at=(1080, 1880), scale=0.7, face=-1, bleat=bleat_at('n3', 0.3), look=(-1, 0))])
ODD_FLIP, ODD_K = settle([(lambda tl: T('m9', -0.4, end=True), ODD_ROWS[:1]),
                          (lambda tl: T('m9', 1.4, end=True), ODD_ROWS[:2]),
                          (lambda tl: T('m9', 3.2, end=True), ODD_ROWS[:3]),
                          (lambda tl: T('m9', 5.0, end=True), ODD_ROWS)])
EP.shot('odd_ones', sub='low', lines=['m9'], pre=0.3, post=6.8, **P, props_back=WALL,
        flip=lambda tl, d: IES_ROWS if tl < T('m9', -0.4, end=True) else ODD_FLIP(tl, d),
        flip_head=lambda tl, d: 'Y > IES' if tl < T('m9', -0.4, end=True) else 'ODD ONES',
        flip_k=lambda tl, d: 1.0 if tl < T('m9', -0.4, end=True) else ODD_K(tl, d),
        sfx=[(at('m9', dt, end=True), 'flap') for dt in (-0.4, 1.4, 3.2, 5.0)],
        cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m9', 0.3, 0.9, -1.4, end=True))])
EP.shot('sheep_stays', lines=['b10', 'm10'], pre=0.3, post=0.6, **P, props_back=WALL, flip=ODD_ROWS, flip_head='ODD ONES',
        cam=move((620, 1150, 1.05), (720, 960, 1.2), 1.4, 9.0),
        actors=[bittu(at=(560, 1885), arms='up', hold='whistle', expr='shock', look=(0.6, -0.9), jump=ease(0, 0.4, 0.3, 0.7)),
                rumi(at=(280, 1872), hold='wallet', expr='curious', look=(0.6, -0.9)),
                myna(specs=1.0, look=(-0.6, 0.7), wing_up=pick('m10', 0.3, 0.8, 4.0),
                     bow=lambda tl, d: 0.3 if tl > T('m10', -1.8, end=True) else 0.0)])
STAMPS = [lambda i=i: T('b12', 0.4 + 0.35 * i, end=True) for i in range(4)]
EP.shot('children', lines=['r7', 'b11', 'm11', 'b12'], pre=0.3, post=2.4, **P, props_back=WALL, flip=ODD_ROWS,
        flip_head='ODD ONES',
        sfx=[(f, 'stamp') for f in STAMPS] + [(at('b12', 1.9, end=True), 'bleat')],
        cam=move((620, 1450, 1.15), (700, 1470, 1.2)),
        actors=[rumi(at=(260, 1872), arms=pick('r7', 'cheer', 'down', 0.0, end=True), wave=1.0, hold='wallet', expr='joy',
                     look=(0.6, -0.3)),
                bittu(at=(520, 1885), arms=pick('m11', 'point_r', 'cover_eyes'), hold='whistle',
                      expr=lambda tl, d: 'proud' if tl < T('m11') else ('tense' if tl < T('b12') else 'joy'),
                      look=(0.6, -0.1)),
                chompu(at=(940, 1880), scale=0.72, face=-1, look=(-1, 0),
                       walk=lambda tl, d: 1.0 if T('b12', 0.3, end=True) < tl < T('b12', 1.8, end=True) else 0.0,
                       bleat=bleat_at('b12', 1.9))])
EP.shot('suitcases', lines=['a2', 'r8'], pre=0.3, post=0.6, **P, props_back=WALL, props_front=[SUITCASE],
        flip=ROW('SUITCASE >', 'SUITCASES'), flip_head='ADD S', flip_k=lambda tl, d: smooth((tl - T('r8', 1.2)) / 1.0),
        sfx=[(at('r8', 1.2), 'flap')], cam=move((700, 1420, 1.25), (660, 1440, 1.3)),
        actors=[aunty(arms=pick('a2', 'grip', 'fan', 3.2), wave=1.0, expr=pick('a2', 'curious', 'worried', 3.2),
                      look=(-0.6, -0.4), turn=-0.2),
                rumi(at=(400, 1872), hold='wallet', arms=pick('r8', 'down', 'give'), expr='kind', look=(0.7, -0.3))])
EP.shot('perfect', lines=['b13', 'm12', 'r9'], pre=0.4, post=0.9, **P, props_back=WALL, music='calm',
        flip=ROW('ONE HILL', 'TWO GOATS', 'THREE SHEEP'), flip_head='ON THE POSTER', flip_k=ramp(0.4, 2.0),
        sfx=[(0.1, 'toot'), (0.4, 'flap'), (at('m12', 0.1), 'ting'), (at('r9', 1.2), 'pop'), (at('r9', 1.4), 'ting')],
        cam=move((640, 1350, 1.1), (560, 1400, 1.2)),
        actors=[bittu(at=(560, 1885), arms=pick('m12', 'point_up', 'cheer'), wave=1.0, hold='whistle', expr='proud',
                      look=(0.7, -0.6), turn=0.3),
                rumi(at=(280, 1872), hold='wallet', arms=pick('r9', 'down', 'give', 1.0), expr='joy', look=(0.5, 0.2)),
                chompu(eye=1.0, look=(-1, -0.3))])

# ================================================================ 4. the twist
EP.shot('late', lines=['n4', 'b14'], pre=1.2, post=1.0, **PL, music='playful', clock=(9, 25),
        flip=ROW('9:15  HILLTOP', 'DELAYED'), flip_mood='delayed', props_back=WALL,
        props_front=[('snoozer', 1010, 1468, 0.62, dict(mouth=lambda tl, d: EP.mouth('bittu', _shot_of('b14').start + tl),
                                                        z=lambda tl, d: 1.0 if tl > T('b14', 0.0, end=True) else 0.0))],
        sfx=[(0.2, 'click'), (0.7, 'click'), (1.2, 'click')],
        cam=move((640, 1350, 1.1), (760, 1450, 1.25)),
        actors=[nanu(at=(380, 1860), arms='hips', expr='smug', look=(0.7, -0.1)),
                chompu(eye=1.0, look=(-1, -0.3))])
EP.shot('chomp1', lines=['r10'], pre=1.6, post=0.4, **PL, clock=(9, 26), props_back=[STAND, POSTER(lambda tl, d: 1 if tl > 1.0 else 0)],
        sfx=[(0.4, 'chew'), (1.0, 'pop')], cam=move(POSTER_CU, (860, 1420, 2.4)),
        actors=[chompu(chew=lambda tl, d: 1.0 if tl > 0.3 else 0.0, head_down=lambda tl, d: 0.3 if 0.5 < tl < 1.1 else 0.0,
                       paper=lambda tl, d: 0.5 if tl > 1.0 else 0.0)])
EP.shot('chomp2', lines=['b15'], pre=1.4, post=0.6, **PL, clock=(9, 26),
        props_back=[STAND, POSTER(lambda tl, d: 2 if tl > 0.8 else 1)],
        sfx=[(0.4, 'chew'), (0.8, 'pop')], cam=move((760, 1450, 1.3), (780, 1460, 1.4)),
        actors=[chompu(chew=1.0, paper=0.5, head_down=lambda tl, d: 0.3 if 0.3 < tl < 0.9 else 0.0),
                bittu(at=(520, 1885), arms='point_r', expr='shock', look=(0.8, -0.3), jump=lambda tl, d: 0.3 if T('b15') < tl < T('b15', 0.4) else 0)])
EP.shot('chomp3', lines=['b16'], pre=1.4, post=0.6, **PL, clock=(9, 27),
        props_back=[STAND, POSTER(lambda tl, d: 3 if tl > 0.8 else 2)],
        sfx=[(0.4, 'chew'), (0.8, 'pop')], cam=move((720, 1450, 1.3), (700, 1470, 1.35)),
        actors=[chompu(chew=1.0, paper=0.5, head_down=lambda tl, d: 0.3 if 0.3 < tl < 0.9 else 0.0),
                bittu(at=(520, 1885), arms='down', expr='worried', look=(0.8, -0.3)),
                rumi(at=(260, 1872), hold='wallet', expr='surprised', look=(0.8, -0.3))])
EP.shot('chomp45', lines=['r11'], pre=1.2, post=1.4, **PL, clock=(9, 28),
        props_back=[STAND, POSTER(lambda tl, d: 3 if tl < 0.8 else (4 if tl < T('r11', 0.4, end=True) else 5))],
        sfx=[(0.4, 'chew'), (0.8, 'pop'), (at('r11', 0.0, end=True), 'chew'), (at('r11', 0.4, end=True), 'pop')],
        cam=move(POSTER_CU, (830, 1400, 2.35)),
        actors=[chompu(chew=1.0, paper=0.5, head_down=lambda tl, d: 0.3 if (0.3 < tl < 0.9 or T('r11', -0.1, end=True) < tl < T('r11', 0.5, end=True)) else 0.0)])
EP.shot('turns', lines=['b17', 'm13'], pre=1.0, post=1.6, **PL, clock=(9, 28), props_back=[STAND, POSTER(5)],
        sfx=[(0.3, 'chew'), (at('m13', 0.4, end=True), 'bleat')],
        cam=move((680, 1400, 1.15), (720, 1420, 1.2)),
        actors=[chompu(face=1, chew=lambda tl, d: 1.0 if tl < T('m13', 0.3, end=True) else 0.0, eye=1.0, look=(1, 0),
                       bleat=bleat_at('m13'), tail=1.5),
                bittu(at=(500, 1885), arms=pick('b17', 'point_up', 'point_r', 4.0), hold='whistle',
                      expr=pick('b17', 'proud', 'thinking', 4.0), look=(0.8, -0.3), turn=0.3),
                rumi(at=(250, 1872), hold='wallet', expr='happy', look=(0.8, -0.2)),
                myna(at=POSTER_TOP, specs=1.0, look=(-0.6, 0.6), wing_up=pick('m13', 0.0, 0.6))])

# ================================================================ 5. ticket words
TW = lambda tl, d: (ROW('SINGULAR') if tl < T('tw2') else ROW('PLURAL') if tl < T('tw3') else ROW('ODD PLURALS'))
TWK = lambda tl, d: smooth((tl - (T('tw1', 1.0) if tl < T('tw2') else T('tw2', 0.1) if tl < T('tw3') else T('tw3', 0.1))) / 0.9)
EP.shot('ticket_words', sub='low', lines=['tw1', 'tw2', 'tw3'], pre=0.4, post=1.0, **P, flip=TW,
        props_back=[STAND, POSTER(5)], flip_k=TWK, flip_head='TICKET WORDS', music='wise', fade=True,
        sfx=[(at('tw1', 1.0), 'flap'), (at('tw2', 0.1), 'flap'), (at('tw3', 0.1), 'flap')],
        cam=move(FLIP_CU, (800, 700, 2.0)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.4)])

# ================================================================ 6. try it at home
EP.shot('at_home', lines=['r12', 'b18', 'n5'], pre=0.4, post=1.2, **P, props_back=[STAND, POSTER(5)], music='playful',
        flip=ROW('ONE SPOON', 'THREE SPOONS'), flip_head='ONE AND MANY', flip_k=lambda tl, d: smooth((tl - T('r12', 3.0)) / 1.2),
        cam=move((540, 1540, 1.2), (540, 1600, 1.3)),
        sfx=[(at('r12', 3.0), 'flap'), (at('b18', 0.4, end=True), 'gulp'), (at('n5', 0.3, end=True), 'bleat')],
        actors=[rumi(at=(250, 1640), scale=1.0, arms=pick('r12', 'give', 'cheer', 6.0), wave=1.0, expr='joy', look=(0.6, 0.6)),
                bittu(at=(560, 1650), scale=1.0, arms=pick('b18', 'down', 'shrug', 2.4), expr=pick('b18', 'joy', 'smug', 2.4),
                      look=(0.3, 0.4)),
                nanu(at=(860, 1660), scale=0.95, expr=pick('n5', 'kind', 'smug'), look=(-0.5, 0.3)),
                chompu(at=(1060, 1700), scale=0.6, face=-1, bleat=bleat_at('n5', 0.3))])

# ================================================================ 7. end
EP.shot('end', lines=['m14a', 'm14b'], pre=0.8, post=3.0, set='endcard', tod='morning', music='wise', notice_on=False,
        clock=(9, 28), flip=ROW('MIND YOUR', 'WORDS'), flip_head='SHABDPUR JN.', sfx=[(0.4, 'flap')],
        cam=move((540, 1000, 1.0), (540, 980, 1.05)),
        actors=[myna(at=(540, 1500), scale=0.75, specs=1.0, look=(0, 0.2))])
