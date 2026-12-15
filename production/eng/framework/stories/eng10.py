"""The Ways of English, Season 1, Episode 10: Rhyme Time on Platform One (rhyme, rhythm and reading a poem aloud).
Season finale, with a Whisker cameo. Script: /mnt/project-files/waysofwise-english/s1e10-rhyme-time-on-platform-one.md"""
import math
from eng.engine import *
import eng.extras  # registers poster/umbrella/tiffin/ticket
from eng.extras import NOTICE_AT
from eng.sets import PROPS
from eng.art import setc

EP = Episode(
    id='eng10', title='Rhyme Time on Platform One', subtitle='The Ways of English · Episode 10',
    nugget="Rhyme is the sound, rhythm is the beat, and together they make words sing.",
    nugget_sub="Rhyming words end with the same sound: train, rain; six, tricks. Rhythm is the beat you can clap.",
    source='', tod='sunset', rain=False, seed=70,
    # From the script's end card and fact checks (secondary sources): Mridang 1 "Picture Time", Mridang 2 "The Crow",
    # Santoor 4 "The Swing", Santoor 5 "The Rainbow". Class 3 is left off: no rhyming exercise confirmed there.
    quotes=[("Class 1 and 2 English · Mridang", "Rhyming words (\"Picture Time\", \"The Crow\")"),
            ("Class 4 and 5 English · Santoor", "Reciting poems, rhyming words (\"The Swing\", \"The Rainbow\")")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True
EP.season_thanks = 'Thank you for travelling with Rumi, Bittu, Nanu, Myna Ma’am and Chompu.'

EP.lines([
    # 1 cold open
    ('b1', 'bittu', "[excited]Attention please! Bittu has written a poem for the evening train!"),
    ('b2', 'bittu', "[sure]The train comes in the evening the goat is eating paper I like my cap it is very big the end!"),
    ('a1', 'aunty', "[question]Was that a poem, beta? [worried]Or the timetable?"),
    ('r1', 'rumi', "[thinking]Your words are nice, Bittu. But a poem should sound like... a song."),
    # 2 attention please
    ('b3', 'bittu', "[excited]Attention please! Today's question is arriving on platform number one!"),
    ('r2', 'rumi', "[curious]What makes a poem sound like a song? [question]And how do we read one aloud?"),
    # 3 word by word
    ('m1', 'myna', "[excited]Did somebody say POEM? [joy]I have waited all season for this! Ahem! Chalo, word by word!"),
    ('m2', 'myna', "[sure]First, rhyming words. Train, rain. Say them slowly. What do you hear at the end?"),
    ('r3', 'rumi', "[thinking]Tr-ain... r-ain... [surprised]They end with the same sound!"),
    ('m3', 'myna', "[proud]Exactly. Rhyming words end with the same sound."),
    ('b4', 'bittu', "[excited]Train, rain, plane, chain, drain... [smug]brain!"),
    ('m4', 'myna', "[question]Now, train and track. Do they rhyme?"),
    ('b5', 'bittu', "[sure]Yes! They both start with \"tr\"!"),
    ('m5', 'myna', "[kind]Good listening, but rhymes live at the end of a word. Train ends with \"ain\", track with \"ack\"."),
    ('b6', 'bittu', "[thinking]Track... back... [joy]snack! Snack rhymes with track!"),
    ('r4', 'rumi', "[excited]Let's write our poem for the 5:40! First line: \"The clock on the tower says twenty to six.\" [question]What rhymes with \"six\"?"),
    ('b7', 'bittu', "[thinking]Six... sticks... bricks... [excited]Tricks! Chompu's tricks!"),
    ('m6', 'myna', "[sure]\"Six\" and \"tricks\" look different, but rhymes go by sound, not by spelling. Your ears decide, not your eyes."),
    ('b8', 'bittu', "[proud]And Chompu the goat, who has one brown ear and eats all the tickets, is up to her tricks!"),
    ('m7', 'myna', "[sarcastic]Ahem! Too many coaches! That line fell off the beat. [joy]Poems have a beat, like a train. That's rhythm. Clap with me. [teacher]The CLOCK on the TOWer says TWENty to SIX."),
    ('r5', 'rumi', "[joy]And CHOMpu the GOAT is UP to her TRICKS."),
    ('b9', 'bittu', "[surprised]Four claps again! It fits!"),
    ('m8', 'myna', "[sure]Last thing: reading it aloud. Flippy?"),
    ('m9', 'myna', "[kind]Slowly, so every word gets a seat. Clearly, so the last passenger hears you. A little pause at the end of each line. And look at your listeners, not your toes."),
    ('n1', 'nanu', "[sarcastic]Your toes are not buying tickets."),
    ('r6', 'rumi', "[joy]Ooh, new word! \"Rhythm.\" Into the wallet!"),
    # 4 the twist
    ('r7', 'rumi', "[shock]Chompu! That was our poem!"),
    ('b10', 'bittu', "[scared]The train is coming, and our poem is inside a goat!"),
    ('m10', 'myna', "[kind]Don't panic. Rhymes are like hooks. Say one line, and the rhyme pulls the next one along. This poem is in your ears."),
    ('n2', 'nanu', "[sure]Everybody, behind the yellow line, please."),
    ('p1', 'rumi', "[sure]The clock on the tower says twenty to six,"),
    ('p2', 'bittu', "[sure]And Chompu the goat is up to her... [worried]her..."),
    ('p3', 'bittu', "[joy]...TRICKS!"),
    ('p4', 'rumi', "[proud]Flippy goes clatter, the bench is green."),
    ('p5', 'bittu', "[proud]It's the smallest station you've ever seen!"),
    ('p6', 'rumi', "[kind]Listen! A whistle comes down the hill."),
    ('p7', 'bittu', "[kind]The birds stop singing. The trees stand still."),
    ('p8', 'rumi', "[excited]Chug-a, chug-a, here comes the train!"),
    ('p9', 'bittu', "[excited]It rolls from Hilltop through sun and rain."),
    ('p10', 'rumi', "[joy]Welcome, passengers, far and near!"),
    ('p11', 'bittu', "[joy]Shabdpur Junction is happy you're here!"),
    ('m11', 'myna', "[surprised]Whisker! The little cat who never hurries, and is somehow never late."),
    ('w1', 'whisker', "[kind]A lovely poem. And you kept the little quiet between the lines. That is where the listening happens."),
    ('b11', 'bittu', "[surprised]Didi, the pause was part of the poem!"),
    ('a2', 'aunty', "[joy]I came early for a train, and I got a poem!"),
    # 5 ticket words
    ('tw1', 'myna', "[teacher]Ticket Words! Rhyme: words rhyme when they end with the same sound, like train and rain, or six and tricks."),
    ('tw2', 'myna', "[teacher]Rhythm: the beat of a poem, the bounce you can clap."),
    ('tw3', 'myna', "[teacher]Recite: to say a poem aloud, slowly and clearly, often from memory."),
    # 6 try it at home
    ('r8', 'rumi', "[excited]Play Rhyme Ping-Pong! Say a word, like \"cat\". The next person says a rhyme, like \"hat\". Keep going until someone gets stuck. [sure]Then write a two-line poem, clap its beat, and recite it at dinner."),
    ('b12', 'bittu', "[proud]Mine is ready! My name is Bittu, I like my food. When I am hungry, I'm in a bad mood!"),
    ('n3', 'nanu', "[sarcastic]That one is a true story."),
    # 7 end
    ('b13', 'bittu', "[announce]Attention please! Season one has reached its last stop. Thank you for travelling with us!"),
    ('m12a', 'myna', "[sure]Rhyme is the sound, rhythm is the beat, and together they make words sing."),
    ('m12b', 'myna', "[kind]Mind your words, and your words will mind you. [sure]This was The Ways of English."),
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


def flip_at(lid, old, new, dt=0.0, end=False, span=1.2):
    """Flippy shows old, then clacks over to new at a line's time."""
    return dict(flip=pick(lid, old, new, dt, end),
                flip_k=lambda tl, d: 1.0 if tl < T(lid, dt, end) else smooth((tl - T(lid, dt, end)) / span))


def frac(lid, k):   # a moment k (0..1) of the way through a line
    return T(lid) + EP.L[lid]['dur'] * k


# ---- the notice board's stand (the handwritten notice is a poster, so the set's own notice is off)
def _stand(ctx, x, y, sc, t=0.0, **k):
    for dx in (80, 250):
        ctx.rectangle(x + dx, y + 210, 12, 140)
    setc(ctx, '#5a3a22')
    ctx.fill()


PROPS['eng10_stand'] = _stand
STAND = ('eng10_stand', NOTICE_AT[0], NOTICE_AT[1], 1.0)
NOTICE = ('poster', NOTICE_AT[0], NOTICE_AT[1], 1.0, dict(title='TODAY:', lines=['A poem for', 'the 5:40!']))
BOARD = [STAND, NOTICE]

# ---- the poem on chart paper (Rumi's handwriting); '[]' marks a goat bite
POEM = ['The clock on the tower says twenty to six,', 'And Chompu the goat is up to her tricks.',
        'Flippy goes clatter, the bench is green.', "It's the smallest station you've ever seen!",
        'Listen! A whistle comes down the hill.', 'The birds stop singing. The trees stand still.',
        'Chug-a, chug-a, here comes the train!', 'It rolls from Hilltop through sun and rain.',
        'Welcome, passengers, far and near!', "Shabdpur Junction is happy you're here!"]


def chart(x, y, sc, n=10, bites=0, tilt=0.0, show=1):
    """The chart paper, top-left at x, y. n: lines written so far; bites: lines bitten out (from the middle)."""
    def lines(tl, d):
        k = int(V(n, tl, d))
        b = int(V(bites, tl, d))
        out = []
        for i, ln in enumerate(POEM[:k]):
            order = [4, 5, 3, 6, 2, 7, 1, 8, 0, 9]   # Chompu bites out of the middle first
            if i in order[:b]:
                ws = ln.split()
                out.append(' '.join(ws[:1] + ['[]'] + ws[3:]) if b < 8 else '[] []')
            else:
                out.append(ln)
        return out
    return ('poster', x, y, sc, dict(title='Twenty to Six', lines=lines, board=False, w=440, h=420, size=17,
                                     tilt=tilt, show=show))


# ---- places on the platform
RUMI_AT, BITTU_AT, AUNTY_AT, NANU_AT = (270, 1872), (540, 1885), (860, 1850), (330, 1860)
GOAT_AT = (1000, 1880)
FLIP_TOP = (930, 514)
TOWER = (250, 578)
P = dict(set='platform', tod='sunset', clock=(5, 25), notice_on=False)
P38 = dict(P, clock=(5, 38))
P40 = dict(P, clock=(5, 40))
KIDS = (430, 1450, 1.35)
FLIP_CU = (800, 690, 1.95)
WHISKER_BENCH = (960, 1566)     # curled up at the end of the green bench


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


def chompu(at=GOAT_AT, scale=0.72, face=-1, **kw):
    return Actor('chompu', 'stand', at=at, scale=scale, face=face, **kw)


def whisker_curl(**kw):
    return Actor('whisker', 'curl', at=WHISKER_BENCH, scale=0.5, **kw)


SUITCASE = ('suitcase', 1060, 1858, 0.7)
ROW = lambda *r: tuple(r)
EVENING = ROW('5:40  HILLTOP', 'ON TIME')


def claps(beats):
    """Arms that clap (hands together) on each beat time (a list of shot-local seconds, or a callable giving one)."""
    def f(tl, d):
        bs = beats() if callable(beats) else beats
        return 'pray' if any(0 <= tl - b < 0.18 for b in bs) else 'book'
    return f


# ================================================================ 1. cold open
EP.shot('open', dur=5.0, **P, flip=EVENING, music='calm', props_back=[STAND, ('poster', NOTICE_AT[0],
        lambda tl, d: NOTICE_AT[1] - 60 * (1 - smooth((tl - 1.2) / 0.8)), 1.0, dict(title='TODAY:', lines=['A poem for', 'the 5:40!'],
                                                                                    a=lambda tl, d: smooth((tl - 0.6) / 0.6)))],
        cam=move((540, 1000, 1.0), (620, 1300, 1.15)), sfx=[(0.3, 'birds'), (1.6, 'thud')],
        actors=[nanu(at=(700, 1700), scale=0.92, arms=lambda tl, d: 'point_up' if tl < 2.2 else 'down', expr='kind', look=(0.6, -0.6),
                     turn=0.4),
                Actor('bittu', 'walk', at=(-120, 1885), to=BITTU_AT, move=(2.0, 4.8), scale=1.15, hold='notice', arms='book',
                      expr='excited', look=(0.6, 0))])
EP.shot('poem_announce', lines=['b1'], pre=0.3, post=0.3, **P, flip=EVENING, music='playful', props_back=BOARD,
        cam=move((560, 1400, 1.2), (540, 1440, 1.32)), sfx=[(0.1, 'toot')],
        actors=[bittu(arms='cheer', hold='notice', wave=1.0, expr='excited', look=(0.0, -0.2),
                      jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)))])
EP.shot('top_speed', lines=['b2'], pre=0.2, post=0.4, **P, flip=EVENING, props_back=BOARD, props_front=[SUITCASE],
        cam=move((640, 1420, 1.15), (560, 1460, 1.4)),
        actors=[bittu(arms='book', hold='notice', expr='proud', look=(0.0, 0.2),
                      lean=lambda tl, d: 0.06 * math.sin(tl * 7), sweat=after('b2', 0, 1, -1.8, 1.0, end=True)),
                aunty(at=(900, 1850), expr='curious', look=(-0.6, -0.1))])
EP.shot('timetable', lines=['a1'], pre=0.2, post=0.4, **P, flip=EVENING, props_back=BOARD, props_front=[SUITCASE],
        cam=move((820, 1420, 1.4), (840, 1440, 1.5)),
        actors=[aunty(at=(900, 1850), arms=pick('a1', 'shrug', 'fan', 1.6), wave=1.0, expr=pick('a1', 'curious', 'worried', 1.6),
                      look=(-0.6, -0.2), turn=-0.2)])
EP.shot('song', lines=['r1'], pre=0.3, post=1.6, **P, flip=EVENING, props_back=BOARD,
        cam=move((420, 1450, 1.3), (540, 1500, 1.35)), sfx=[(at('r1', 0.2, end=True), 'chew'), (at('r1', 0.6, end=True), 'bleat')],
        actors=[rumi(at=(250, 1872), arms='chin', expr='thinking', look=(0.7, -0.2), tilt=0.05),
                bittu(at=(540, 1885), arms='book', hold='notice', expr='curious', look=(-0.6, -0.1)),
                chompu(at=(800, 1880), face=-1, chew=1.0, paper=lambda tl, d: 0.5 if tl > T('r1', 0.2, end=True) else 0.0,
                       bleat=bleat_at('r1', 0.6), head_down=-0.2)])

# ================================================================ 2. attention please
EP.shot('question', lines=['b3', 'r2'], pre=0.4, post=0.8, **P, props_back=BOARD, music='reveal',
        flip=ROW('TODAY\'S QUESTION', 'PLATFORM 1'), flip_k=ramp(0.2, 1.6), sfx=[(0.1, 'toot'), (0.2, 'flap')],
        cam=move((640, 1330, 1.12), (560, 1380, 1.22)),
        actors=[bittu(at=(820, 1512), scale=1.0, hold='whistle', arms=pick('r2', 'point_up', 'hips'), expr='proud',
                      look=(-0.6, -0.2), jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl < 1.2 else 0),
                rumi(at=(420, 1872), arms=pick('r2', 'down', 'chin'), hold='wallet', expr='curious', look=(0.4, -0.6), tilt=0.05)])
EP.shot('title', dur=6.4, **P, props_back=BOARD, music='intro', flip=ROW('RHYME TIME', 'PLATFORM 1'),
        flip_k=ramp(0.6, 2.4), sfx=[(0.6, 'flap')], cam=move((540, 1000, 1.0), (540, 1060, 1.06)),
        actors=[rumi(at=(300, 1872), hold='wallet', expr='curious', look=(0.6, -0.8)),
                bittu(at=(560, 1885), hold='whistle', expr='curious', look=(0.5, -0.8)),
                myna(at=TOWER, look=(0.5, 0.3))])

# ================================================================ 3. word by word
TR = ROW('TRAIN', 'RAIN')
EP.shot('myna_stage', lines=['m1'], pre=1.8, post=0.4, **P, props_back=BOARD, music='playful',
        flip=lambda tl, d: ROW('RHYME TIME', 'PLATFORM 1') if tl < T('m1', 0.2, end=True) else TR,
        flip_k=lambda tl, d: 1.0 if tl < T('m1', 0.2, end=True) else smooth((tl - T('m1', 0.2, end=True)) / 1.0),
        sfx=[(at('m1', 0.2, end=True), 'flap')], cam=move((620, 860, 1.05), (800, 700, 1.4)),
        actors=[Actor('myna', 'fly', at=TOWER, to=FLIP_TOP, move=(0.1, 1.6), scale=0.55,
                      flap=lambda tl, d: 1.0 if tl < 1.65 else 0.0, wing_up=lambda tl, d: 1.0 if tl > 1.7 else 0.0,
                      bow=lambda tl, d: 0.35 if T('m1', 1.6) < tl < T('m1', 3.0) else 0.0)])
EP.shot('rhyme1', sub='low', lines=['m2'], pre=0.3, post=0.4, **P, props_back=BOARD, flip=TR, flip_head='RHYME',
        cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.5)])
EP.shot('same_sound', lines=['r3', 'm3'], pre=0.3, post=0.5, **P, props_back=BOARD, flip=ROW('TR AIN', 'R  AIN'),
        flip_k=lambda tl, d: smooth((tl - T('r3', 0.3)) / 1.0), flip_head='SAME END SOUND',
        sfx=[(at('r3', 0.3), 'flap'), (at('m3', 0.1), 'ting')], cam=move((620, 1180, 1.05), (660, 1120, 1.12)),
        actors=[rumi(hold='wallet', arms=pick('r3', 'chin', 'cheer', 2.6), wave=1.0, expr=pick('r3', 'thinking', 'joy', 2.6),
                     look=(0.7, -0.9)),
                bittu(hold='whistle', expr='curious', look=(0.6, -0.9)),
                myna(specs=1.0, look=(-0.7, 0.7), wing_up=pick('m3', 0.0, 0.7))])
EP.shot('brain', lines=['b4'], pre=0.3, post=0.6, **P, props_back=BOARD, flip=ROW('TRAIN', 'RAIN'),
        cam=move((480, 1460, 1.3), (520, 1420, 1.5)),
        actors=[bittu(at=(520, 1885), hold='whistle', arms=pick('b4', 'cheer', 'point_up', -0.8, end=True), wave=1.0,
                      expr=pick('b4', 'excited', 'smug', -0.8, end=True), look=(0.3, -0.4),
                      jump=lambda tl, d: 0.2 * abs(math.sin(tl * 6)) if tl < T('b4', -0.8, end=True) else 0),
                rumi(at=(250, 1872), hold='wallet', expr='happy', look=(0.7, -0.2))])
TRACK = ROW('TRAIN', 'TRACK', 'X')
EP.shot('track', sub='low', lines=['m4'], pre=0.9, post=0.4, **P, props_back=BOARD, flip=TRACK, flip_head='RHYME?',
        flip_k=ramp(0.1, 1.2), flip_mood='delayed', sfx=[(0.1, 'flap')], cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.5)])
EP.shot('start_tr', lines=['b5', 'm5'], pre=0.3, post=0.5, **P, props_back=BOARD, flip=TRACK, flip_head='RHYME?', flip_mood='delayed',
        cam=move((620, 1180, 1.05), (660, 1120, 1.12)),
        actors=[rumi(hold='wallet', expr='curious', look=(0.7, -0.9)),
                bittu(hold='whistle', arms=pick('m5', 'point_up', 'down'), expr=pick('m5', 'proud', 'curious'), look=(0.6, -0.9)),
                myna(specs=1.0, look=(-0.7, 0.7), wing_up=pick('m5', 0.0, 0.6))])
SNACK = ROW('TRACK', 'BACK', 'SNACK')
EP.shot('snack', lines=['b6'], pre=0.3, post=0.6, **P, props_back=BOARD, **flip_at('b6', TRACK, SNACK, -0.6, end=True),
        flip_head=pick('b6', 'RHYME?', 'RHYMES!', -0.6, end=True), flip_mood=pick('b6', 'delayed', 'on_time', -0.6, end=True),
        sfx=[(at('b6', -0.6, end=True), 'flap')], cam=move((480, 1440, 1.3), (480, 1420, 1.4)),
        actors=[bittu(at=(520, 1885), hold='whistle', arms=pick('b6', 'chin', 'cheer', 1.8), wave=1.0,
                      expr=pick('b6', 'thinking', 'joy', 1.8), look=(0.3, -0.4))])
EP.shot('chart_out', lines=['r4'], pre=0.3, post=0.4, **P, props_back=BOARD, flip=SNACK, flip_head='RHYMES!',
        props_front=[chart(640, 1440, 0.8, n=lambda tl, d: 1 if tl > T('r4', 2.4) else 0)],
        cam=move((620, 1450, 1.2), (680, 1480, 1.3)), sfx=[(1.0, 'whoosh'), (at('r4', 2.4), 'chalk')],
        actors=[rumi(at=(450, 1872), arms=pick('r4', 'give', 'point_r', 2.4), expr='excited', look=(0.6, 0.4)),
                bittu(at=(260, 1885), hold='whistle', expr='curious', look=(0.6, 0.0))])
SIX = ROW('SIX', 'TRICKS')
EP.shot('tricks', lines=['b7'], pre=0.3, post=0.8, **P, props_back=BOARD, **flip_at('b7', SNACK, SIX, -0.4, end=True),
        flip_head='RHYMES!', props_front=[chart(640, 1440, 0.8, n=1)],
        sfx=[(at('b7', 1.0), 'chew'), (at('b7', -0.4, end=True), 'flap')], cam=move((560, 1450, 1.2), (600, 1440, 1.28)),
        actors=[bittu(at=(320, 1885), hold='whistle', arms=pick('b7', 'chin', 'point_r', 3.0), expr=pick('b7', 'thinking', 'excited', 3.0),
                      look=(0.6, -0.2), turn=0.3),
                chompu(at=(1000, 1880), chew=1.0, paper=0.5, head_down=0.1)])
EP.shot('by_sound', sub='low', lines=['m6'], pre=0.3, post=0.5, **P, props_back=BOARD, flip=ROW('SIX', 'TRICKS'),
        flip_head='SAME END SOUND', cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m6', 0.3, 0.9, 3.0))])
EP.shot('too_long', lines=['b8'], pre=0.2, post=0.3, **P, props_back=BOARD, flip=SIX, flip_head='SAME END SOUND',
        props_front=[chart(640, 1440, 0.8, n=1)], cam=move((480, 1430, 1.25), (500, 1400, 1.5)),
        actors=[bittu(at=(420, 1885), hold='whistle', arms='book', expr='proud', look=(0.0, 0.2),
                      lean=lambda tl, d: 0.06 * math.sin(tl * 7), sweat=after('b8', 0, 1, -1.6, 0.8, end=True))])
BEAT = ROW('THE CLOCK ON THE', 'TOWER SAYS', 'TWENTY TO SIX')
M7_BEATS = lambda: [frac('m7', k) for k in (0.66, 0.76, 0.86, 0.96)]
R5_BEATS = lambda: [frac('r5', k) for k in (0.12, 0.38, 0.62, 0.88)]
EP.shot('rhythm', sub='low', lines=['m7'], pre=0.3, post=0.6, **P, props_back=BOARD, flip_head='RHYTHM',
        **flip_at('m7', SIX, BEAT, 0.1), flip_wobble=lambda tl, d: 1.0 if any(0 <= tl - b < 0.25 for b in M7_BEATS()) else 0.0,
        sfx=[(at('m7', 0.1), 'flap')] + [((lambda k: lambda: frac('m7', k))(k), 'pop') for k in (0.66, 0.76, 0.86, 0.96)],
        cam=move((780, 900, 1.25), (700, 1120, 1.05)),
        actors=[myna(specs=1.0, look=(-0.4, 0.7), wing_up=lambda tl, d: 0.9 if any(0 <= tl - b < 0.2 for b in M7_BEATS()) else 0.3),
                rumi(at=(300, 1872), arms=claps(M7_BEATS), expr='happy', look=(0.6, -0.9)),
                bittu(at=(560, 1885), arms=claps(M7_BEATS), expr='happy', look=(0.5, -0.9))])
EP.shot('four_claps', lines=['r5', 'b9'], pre=0.3, post=0.6, **P, props_back=BOARD, flip_head='RHYTHM',
        flip=ROW('AND CHOMPU THE', 'GOAT IS UP TO', 'HER TRICKS'), flip_k=ramp(0.1, 1.0),
        sfx=[(0.1, 'flap')] + [((lambda k: lambda: frac('r5', k))(k), 'pop') for k in (0.12, 0.38, 0.62, 0.88)]
            + [((lambda k: lambda: frac('r5', k) + 0.05)(k), 'stamp') for k in (0.12, 0.38, 0.62, 0.88)],
        cam=move((560, 1440, 1.15), (600, 1460, 1.22)),
        actors=[rumi(at=(260, 1872), arms=claps(R5_BEATS), expr='joy', look=(0.6, -0.2)),
                bittu(at=(520, 1885), arms=lambda tl, d: 'cheer' if tl > T('b9') else claps(R5_BEATS)(tl, d), wave=1.0,
                      expr=pick('b9', 'happy', 'joy'), look=(0.3, -0.3),
                      jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl > T('b9') else 0),
                chompu(at=(860, 1880), face=-1,
                       head_down=lambda tl, d: -0.2 if any(0 <= tl - b < 0.15 for b in R5_BEATS()) else 0.0)])
TIPS = ROW('READ IT ALOUD:', 'SLOWLY', 'CLEARLY', 'PAUSE AT THE END')
EP.shot('aloud', sub='low', lines=['m8', 'm9'], pre=0.3, post=0.5, **P, props_back=BOARD, flip_head='RECITE',
        **flip_at('m8', BEAT, TIPS, 0.1, end=True, span=1.8), sfx=[(at('m8', 0.1, end=True), 'flap')],
        cam=move(FLIP_CU, (800, 710, 1.95)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m9', 0.3, 0.8, 1.0))])
EP.shot('toes', lines=['n1', 'r6'], pre=0.2, post=0.9, **P, props_back=BOARD, flip=TIPS, flip_head='RECITE',
        props_front=[chart(640, 1440, 0.8, n=lambda tl, d: min(10, 2 + int(tl / 0.8)))],
        sfx=[(0.3, 'chalk'), (at('r6', 1.2), 'pop'), (at('r6', 1.4), 'ting')], cam=move((540, 1440, 1.15), (560, 1460, 1.22)),
        actors=[nanu(at=(240, 1860), arms='hips', expr='smug', look=(0.7, 0.4)),
                rumi(at=(480, 1872), hold='wallet', arms=pick('r6', 'point_r', 'give', 1.0), expr='joy', look=(0.6, 0.4))])

# ================================================================ 4. the twist (5:38)
EP.shot('finished', dur=4.6, **P38, props_back=BOARD, music='tension', flip=ROW('5:40  HILLTOP', 'ARRIVING'),
        flip_k=ramp(0.2, 1.2), sfx=[(0.2, 'flap'), (1.0, 'horn'), (2.6, 'chew'), (3.4, 'chew')],
        props_front=[chart(lambda tl, d: 520, lambda tl, d: lerp(1440, 1330, smooth((tl - 0.6) / 0.6)), 0.8,
                           bites=lambda tl, d: min(10, int(max(0, tl - 2.4) / 0.25)))],
        cam=move((620, 1150, 1.0), (680, 1440, 1.35)),
        actors=[rumi(at=(450, 1872), arms='up', expr='proud', look=(0.6, -0.6)),
                Actor('chompu', 'walk', at=(1200, 1880), to=(860, 1880), move=(0.4, 2.2), scale=0.72, face=-1, head_down=-0.4,
                      look=(-1, -1)),
                bittu(at=(240, 1885), hold='whistle', expr='happy', look=(0.6, -0.4))])
GONE_POEM = [STAND, NOTICE]
EP.shot('our_poem', lines=['r7'], pre=0.2, post=1.4, **P38, props_back=GONE_POEM, flip=ROW('5:40  HILLTOP', 'ARRIVING'),
        props_front=[chart(520, 1330, 0.8, bites=10, show=lambda tl, d: tl < T('r7', 0.3, end=True))],
        sfx=[(at('r7', 0.1, end=True), 'gulp'), (at('r7', 0.6, end=True), 'bleat')],
        cam=move((620, 1460, 1.3), (660, 1480, 1.4)),
        actors=[rumi(at=(450, 1872), arms='up', expr='shock', look=(0.7, -0.2)),
                chompu(at=(860, 1880), chew=1.0, paper=0.6, bleat=bleat_at('r7', 0.6), eye=0.7)])
EP.shot('inside_goat', lines=['b10'], pre=0.2, post=0.4, **P38, props_back=GONE_POEM, flip=ROW('5:40  HILLTOP', 'ARRIVING'),
        cam=move((420, 1440, 1.35), (400, 1420, 1.5), shake=lambda tl, d: 0.4 if tl < 1.0 else 0),
        sfx=[(0.3, 'horn')],
        actors=[bittu(at=(400, 1885), arms='cover_eyes', expr='shock', look=(0.6, -0.4), jump=ease(0, 0.4, 0.05, 0.35))])
EP.shot('hooks', sub='low', lines=['m10'], pre=0.3, post=0.4, **P38, props_back=GONE_POEM, flip=ROW('5:40  HILLTOP', 'ARRIVING'),
        music='calm', cam=move((800, 720, 1.6), (820, 660, 1.9)),
        actors=[myna(specs=1.0, look=(-0.6, 0.6), wing_up=pick('m10', 0.3, 0.8, 3.0))])
EP.shot('yellow_line', lines=['n2'], pre=0.2, post=0.6, **P38, props_back=GONE_POEM, flip=ROW('5:40  HILLTOP', 'ARRIVING'),
        cam=move((640, 1300, 1.05), (600, 1400, 1.12)), sfx=[(0.1, 'whistle')],
        actors=[nanu(at=(880, 1860), hold='flag_green', arms=((0.12, 0.08), (2.0, 0.3)), expr='sure', look=(-0.6, -0.2)),
                Actor('rumi', 'walk', at=(450, 1760), to=(330, 1872), move=(0.6, 2.2), scale=1.12, expr='sure', look=(0.6, -0.4)),
                Actor('bittu', 'walk', at=(700, 1760), to=(600, 1885), move=(0.6, 2.2), scale=1.15, expr='sure', look=(-0.6, -0.4)),
                chompu(at=(1000, 1880))])
# -- the recital: Rumi and Bittu in front of the bench, well behind the yellow line
DUO = lambda **k: [rumi(at=(330, 1872), arms=k.get('ra', 'down'), expr=k.get('re', 'happy'), look=(0.3, -0.6)),
                   bittu(at=(600, 1885), arms=k.get('ba', 'down'), expr=k.get('be', 'happy'), look=(-0.2, -0.6))]
EP.shot('recite1', lines=['p1', 'p2'], pre=0.6, post=0.1, **P38, props_back=GONE_POEM, flip=ROW('5:40  HILLTOP', 'ARRIVING'),
        music='finale', cam=move((470, 1440, 1.25), (470, 1460, 1.32)),
        actors=[rumi(at=(330, 1872), arms='book', expr='sure', look=(0.3, -0.6)),
                bittu(at=(600, 1885), arms=pick('p2', 'down', 'chin', 2.0), expr=pick('p2', 'sure', 'worried', 2.0), look=(-0.2, -0.6),
                      sweat=after('p2', 0, 1, 2.0, 0.6))])
EP.shot('mehhh', dur=1.6, **P38, props_back=GONE_POEM, flip=ROW('5:40  HILLTOP', 'ARRIVING'), sfx=[(0.2, 'bleat')],
        cam=fixed(940, 1640, 2.0),
        actors=[chompu(at=(1000, 1880), bleat=lambda tl, d: 0.9 if 0.2 < tl < 1.1 else 0.0, eye=1.0)])
EP.shot('recite2', lines=['p3', 'p4', 'p5'], pre=0.1, post=0.3, **P38, props_back=GONE_POEM,
        flip=ROW('5:40  HILLTOP', 'ARRIVING'), flip_wobble=lambda tl, d: 1.0 if T('p4', 0.8) < tl < T('p4', 1.6) else 0.0,
        sfx=[(at('p4', 0.9), 'flap')], cam=move((470, 1440, 1.25), (520, 1300, 1.08)),
        actors=[rumi(at=(330, 1872), arms=pick('p4', 'down', 'point_up', 0.6), expr='proud', look=(0.3, -0.6)),
                bittu(at=(600, 1885), arms=pick('p3', 'cheer', 'down', 0.2, end=True), wave=1.0, expr=pick('p3', 'joy', 'proud', 0.2, end=True),
                      look=(-0.2, -0.6), jump=lambda tl, d: 0.3 * abs(math.sin(tl * 6)) if tl < T('p3', end=True) else 0)])
EP.shot('recite3', lines=['p6', 'p7'], pre=0.3, post=0.6, **P38, props_back=GONE_POEM, flip=ROW('5:40  HILLTOP', 'ARRIVING'),
        cam=move((620, 1250, 1.05), (540, 1380, 1.18)), sfx=[(at('p6', 0.8), 'whistle')],
        actors=[rumi(at=(330, 1872), arms='point_l', expr='kind', look=(-0.4, -0.8)),
                bittu(at=(600, 1885), arms='down', expr='kind', look=(-0.4, -0.8))])
TRAIN = lambda lid: dict(train_x=lambda tl, d: lerp(1300, 420, smooth(min(max(tl - T(lid, -0.6), 0) / 4.2, 1.0))),
                         train_moving=lambda tl, d: 1.0 - smooth(max(tl - T(lid, -0.6), 0) / 4.2))
EP.shot('train_in', lines=['p8', 'p9'], pre=0.6, post=0.8, **P40, props_back=GONE_POEM, **TRAIN('p8'),
        flip=ROW('5:40  HILLTOP', 'ARRIVED'), flip_k=lambda tl, d: smooth((tl - T('p9', end=True)) / 1.0),
        sfx=[(at('p8', -0.6), 'chug'), (at('p8', 1.6), 'horn'), (at('p9', end=True), 'flap')],
        cam=move((620, 1200, 1.0), (560, 1300, 1.08)),
        actors=[rumi(at=(330, 1872), arms=pick('p9', 'cheer', 'down'), wave=1.0, expr='joy', look=(0.6, -0.4)),
                bittu(at=(600, 1885), arms=pick('p9', 'down', 'cheer'), wave=1.0, expr='joy', look=(0.6, -0.4))])
IN = dict(train_x=420, train_moving=0.0, flip=ROW('5:40  HILLTOP', 'ARRIVED'))
EP.shot('welcome', lines=['p10', 'p11'], pre=0.3, post=1.6, **P40, props_back=GONE_POEM, **IN,
        sfx=[(at('p11', 0.3, end=True), 'tap')], cam=move((520, 1380, 1.15), (560, 1300, 1.05)),
        actors=[rumi(at=(330, 1872), arms=pick('p10', 'wave', 'up'), wave=1.0, expr='joy', look=(0.3, -0.6)),
                bittu(at=(600, 1885), arms=pick('p11', 'down', 'cheer'), wave=1.0, expr='joy', look=(-0.2, -0.6)),
                aunty(at=(900, 1850), arms=lambda tl, d: 'pray' if tl > T('p11', 0.3, end=True) and int(tl * 6) % 2 else 'book',
                      expr='joy', look=(-0.6, -0.2)),
                nanu(at=(120, 1860), arms=lambda tl, d: 'pray' if tl > T('p11', 0.3, end=True) and int(tl * 6) % 2 else 'book',
                     expr='proud', look=(0.6, -0.2))])
# -- the crossover: Whisker steps off the train last, with an introduction caption for new viewers
EP.shot('whisker_steps', dur=4.8, **P40, props_back=GONE_POEM, **IN, sub='low',
        card='Whisker, from the Whisker series on Ways of Wise', sfx=[(0.6, 'footsteps'), (3.6, 'meow')],
        cam=move((430, 1440, 1.6), (820, 1620, 1.8), t0=2.6, t1=4.4),   # the card sits over the blue engine, clear of the notice
        actors=[Actor('whisker', 'walk', at=(520, 1420), to=(860, 1800), move=(0.6, 4.2), then='sit', scale=0.62)])
EP.shot('whisker_intro', lines=['m11'], pre=0.3, post=0.4, **P40, props_back=GONE_POEM, **IN,
        cam=move((780, 1200, 1.1), (800, 1240, 1.15)),
        actors=[myna(specs=1.0, look=(-0.3, 0.8), wing_up=pick('m11', 1.0, 0.4, 1.2), flap=pick('m11', 0.4, 0.0, 1.0)),
                Actor('whisker', 'sit', at=(860, 1800), scale=0.62, look=(0.3, -0.6)),
                bittu(at=(600, 1885), expr='curious', look=(0.8, -0.2))])
EP.shot('whisker_line', lines=['w1'], pre=0.3, post=0.8, **P40, props_back=GONE_POEM, **IN,
        cam=move((860, 1660, 2.3), (860, 1670, 2.45)),
        actors=[Actor('whisker', 'sit', at=(860, 1800), scale=0.62, look=(-0.4, -0.2),
                      eye=lambda tl, d: 0.55 if T('w1', 3.0) < tl < T('w1', 5.0) else 1.0)])
EP.shot('pause_part', lines=['b11'], pre=0.3, post=0.6, **P40, props_back=GONE_POEM, **IN,
        cam=move((540, 1460, 1.3), (560, 1480, 1.38)),
        actors=[rumi(at=(330, 1872), expr='happy', look=(0.6, -0.1)),
                bittu(at=(600, 1885), arms='fan', expr='curious', look=(-0.6, -0.2)),
                Actor('whisker', 'walk', at=(860, 1800), to=(1000, 1660), move=(0.3, 2.2), then='curl', scale=0.55)])
EP.shot('got_poem', lines=['a2'], pre=0.3, post=1.8, **P40, props_back=GONE_POEM, **IN, props_front=[SUITCASE],
        sfx=[(at('a2', 0.5, end=True), 'chew')], cam=move((860, 1480, 1.35), (840, 1440, 1.25)),
        actors=[whisker_curl(),
                aunty(at=(760, 1850), arms='cheer', wave=1.0, expr='joy', look=(-0.3, -0.4)),
                chompu(at=(1040, 1880), chew=1.0, paper=0.5)])

# ================================================================ 5. ticket words
TWR = lambda tl, d: (ROW('RHYME', 'TRAIN  RAIN') if tl < T('tw2') else ROW('RHYTHM', 'CLAP THE BEAT') if tl < T('tw3')
                     else ROW('RECITE', 'SAY IT ALOUD'))
TWK = lambda tl, d: smooth((tl - (T('tw1', 1.0) if tl < T('tw2') else T('tw2', 0.1) if tl < T('tw3') else T('tw3', 0.1))) / 0.9)
EP.shot('ticket_words', sub='low', lines=['tw1', 'tw2', 'tw3'], pre=0.4, post=1.0, **P40, props_back=GONE_POEM, **dict(IN, flip=TWR),
        flip_k=TWK, flip_head='TICKET WORDS', music='wise', fade=True,
        sfx=[(at('tw1', 1.0), 'flap'), (at('tw2', 0.1), 'flap'), (at('tw3', 0.1), 'flap')],
        cam=move(FLIP_CU, (800, 700, 2.0)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.4)])

# ================================================================ 6. try it at home
EP.shot('at_home', lines=['r8', 'b12', 'n3'], pre=0.4, post=1.2, **P40, props_back=GONE_POEM, music='playful',
        flip=ROW('CAT  HAT', 'BAT  MAT'), flip_k=lambda tl, d: smooth((tl - T('r8', 3.0)) / 1.2),
        sfx=[(at('r8', 3.0), 'flap')], cam=move((540, 1440, 1.12), (560, 1480, 1.2)),
        actors=[rumi(at=(250, 1872), arms=pick('r8', 'give', 'cheer', 5.0), wave=1.0, expr='joy', look=(0.6, -0.2)),
                bittu(at=(540, 1885), hold='whistle', arms=pick('b12', 'down', 'point_up'), expr=pick('b12', 'happy', 'proud'),
                      look=(0.3, -0.2)),
                nanu(at=(840, 1860), scale=0.95, expr=pick('n3', 'kind', 'smug'), look=(-0.5, -0.1)),
                whisker_curl()])

# ================================================================ 7. end (season finale)
EP.shot('end', lines=['b13', 'm12a', 'm12b'], pre=0.8, post=3.0, set='endcard', tod='sunset', clock=(5, 45), notice_on=False,
        props_back=GONE_POEM, train_x=420, flip=ROW('MIND YOUR', 'WORDS'), flip_head='SHABDPUR JN.', sfx=[(0.4, 'flap'), (0.6, 'toot')],
        music='wise', cam=move((540, 1000, 1.0), (540, 980, 1.05)),
        actors=[myna(at=(540, 1500), scale=0.75, specs=1.0, look=(0, 0.2)),
                bittu(at=(780, 1885), scale=1.0, hold='whistle', arms=pick('m12a', 'cheer', 'down'), wave=1.0, expr='proud',
                      look=(-0.6, -0.4))])
