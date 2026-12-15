"""The Ways of English, Season 1, Episode 6: The Tiny, Tired, Terribly Late Train (describing words and opposites).
Guest stars: Tara and Kaalu from The Ways of Superstitions (middle and twist only).
Script: /mnt/project-files/waysofwise-english/s1e06-the-tiny-tired-terribly-late-train.md (modelled on stories/eng01.py)."""
import math
from eng.engine import *
import eng.extras  # registers poster/umbrella/tiffin/ticket
from eng.sets import PROPS
from eng import shabd

EP = Episode(
    id='eng06', title='The Tiny, Tired, Terribly Late Train', subtitle='The Ways of English · Episode 6',
    nugget="A naming word tells us what it is. A describing word helps us see it.",
    nugget_sub="Describing words (adjectives) say what kind, what colour, what size, how many. Many have an opposite: tiny and huge, early and late.",
    source='', tod='morning', rain=False, seed=42,
    # From the script's end card (NCERT checks in its notes): Mridang 2 "Picture Reading" (opposites);
    # Santoor 3 and 4 "Talking Toys", "The Big Laddoo", "The Old Stag" (describing words), "The Tinkling Bells" (opposites).
    quotes=[("Class 2 English · Mridang", "Opposites (\"Picture Reading\")"),
            ("Class 3 and 4 English · Santoor", "Describing words (\"Talking Toys\", \"The Old Stag\") and opposites (\"The Tinkling Bells\")")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True

EP.lines([
    # 1 cold open
    ('b1', 'bittu', "[announce]Attention please! The train is late!"),
    ('a1', 'aunty', "[question]How late? A little bit late? Very late? [worried]Lunchtime late?"),
    ('b2', 'bittu', "[thinking]It's... late. [announce]Attention please! It is a train. And it is late."),
    ('r1', 'rumi', "[sarcastic]Thank you, Bittu. We can all see it isn't here."),
    ('n1', 'nanu', "[sure]The driver sent word. The engine is old and tired, and today it's pulling just one tiny coach. It will be very late."),
    ('b3', 'bittu', "[surprised]A tired engine? A tiny coach? [excited]Didi, I can see it in my head!"),
    # 2 attention please
    ('b4', 'bittu', "[announce]Attention please! Today's question is arriving on platform number one! [disappointed]Unlike the train."),
    ('r2', 'rumi', "[curious]\"Train\" was just a train. Then Nanu said \"tired\" and \"tiny\", and I could see it. [question]What do those words do?"),
    # 3 word by word
    ('m1', 'myna', "[joy]Ahem! Describing words! Grown-ups call them adjectives. [teacher]Ahem! Chalo, word by word!"),
    ('m2', 'myna', "[question]What do you see?"),
    ('b5', 'bittu', "[thinking]A train. Any train. Big? Small? Red? [disappointed]I don't know."),
    ('r3', 'rumi', "[joy]Now it's blue!"),
    ('b6', 'bittu', "[excited]Tiny and blue! Like my toy train!"),
    ('m3', 'myna', "[teacher]\"Train\" is the naming word. \"Tiny\" and \"blue\" tell us more about it. That is what a describing word does."),
    ('m4', 'myna', "[teacher]A describing word answers questions like these. [joy]Let's play I Spy. Describing words only. No names!"),
    ('r4', 'rumi', "[thinking]I spy something tall, red and hungry for letters."),
    ('b7', 'bittu', "[excited]The post box! [smug]My turn. I spy something small, white and fluffy, with one brown ear."),
    ('m5', 'myna', "[kind]A describing word can come after the naming word too. [teacher]The goat is hungry. The train is late."),
    ('n2', 'nanu', "[sarcastic]The train is always late."),
    ('m6', 'myna', "[teacher]Now, many describing words have an opposite: a word that means the other way round. A tiny train..."),
    ('b8', 'bittu', "[joy]A huge suitcase!"),
    ('r5', 'rumi', "[excited]Hot tea, cold water! And Suitcase Aunty is always early..."),
    ('b9', 'bittu', "[joy]...and the train is always late! Opposites!"),
    ('a2', 'aunty', "[disappointed]Twenty years, and we have never once arrived together."),
    ('n3', 'nanu', "[sure]Ten minutes' halt! The engine needs a rest. Passengers, please stay on the platform."),
    ('t1', 'tara', "[curious]Is this Shabdpur Junction? Hi! I'm Tara, and this is Kaalu. We're going up to Hilltop to visit my Nani. [proud]Back home in the city, we test superstitions. We count, to find out if they're true."),
    ('a3', 'aunty', "[scared]Hai! A black cat crossed my path! Bad luck!"),
    ('t2', 'tara', "[question]How do we know?"),
    ('k1', 'kaalu', "[sarcastic]Relax, Aunty. It's just a cat, crossing a platform."),
    ('b10', 'bittu', "[shock]The cat talks!"),
    ('m7', 'myna', "[smug]Everybody talks at this station. [sure]Now, here is a fine naming word: cat. Describe him!"),
    ('r6', 'rumi', "[thinking]Black. And sleek, all smooth and shiny."),
    ('b11', 'bittu', "[excited]Sleepy!"),
    ('t3', 'tara', "[sure]And hungry. He's always hungry."),
    ('k2', 'kaalu', "[smug]Hungry. Finally, somebody understands me."),
    ('r7', 'rumi', "[joy]And clever. Look at those big eyes."),
    ('m8', 'myna', "[proud]Five describing words, one cat. Now I can see him with my eyes shut."),
    ('b12', 'bittu', "[surprised]Look! Sleepy cat... wide-awake cat! Opposites!"),
    ('r8', 'rumi', "[joy]Ooh, new word! \"Adjective.\" Into the wallet!"),
    # 4 the twist
    ('b13', 'bittu', "[announce]Attention please! The tiny, tired, terribly late train is now leaving for Hilltop! [proud]With one curious girl and one black, sleek, sleepy, hungry, clever cat!"),
    ('a4', 'aunty', "[worried]You see? A black cat came, and the train was late! Bad luck!"),
    ('t4', 'tara', "[thinking]But the train was late before Kaalu got off it. [question]Nanu ji, was it late yesterday too?"),
    ('n4', 'nanu', "[sarcastic]Yesterday, the day before, and every day since I got this cap."),
    ('k3', 'kaalu', "[sure]Kaalu's Rule number one. Coincidence is not cause. Count, before you conclude."),
    ('t5', 'tara', "[proud]Black cat: no bad luck. Late train: every single day."),
    ('t6', 'tara', "[shock]My score!"),
    ('m9', 'myna', "[sarcastic]A paper-eating goat. Now that is bad luck."),
    # 5 ticket words
    ('tw1', 'myna', "[teacher]Ticket Words! Describing word, or adjective: a word that tells us more about a naming word, like tiny, blue or hungry."),
    ('tw2', 'myna', "[teacher]Opposite: a word that means the other way round, like hot and cold."),
    ('tw3', 'myna', "[teacher]Sleek: smooth and shiny, like Kaalu's fur."),
    # 6 try it at home
    ('r9', 'rumi', "[excited]Play I Spy at home with describing words only: \"I spy something round, cold and orange.\" Then play Opposites: one person says \"big\", the other says \"small\"."),
    ('b14', 'bittu', "[joy]Full! Empty! That's my tiffin before and after lunch."),
    # 7 end
    ('m10a', 'myna', "[sure]A naming word tells us what it is. A describing word helps us see it."),
    ('m10b', 'myna', "[kind]Mind your words, and your words will mind you. [sure]This was The Ways of English."),
])


# ---- timing helpers (as eng01): times measured from when a line starts or ends, worked out after the voices are made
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


def during(lid, v, dt0=0.0, dt1=0.0, off=0.0):   # v while a line is spoken (from start+dt0 to end+dt1), else off
    return lambda tl, d: v if T(lid, dt0) < tl < T(lid, dt1, end=True) else off


def glide(a, b, lid, dt=0.0, span=1.2, end=False):
    """Camera that holds on a, then glides to b once a line starts (or ends)."""
    return FnCam(lambda tl, d: tuple(lerp(a[i], b[i], smooth((tl - T(lid, dt, end)) / span)) for i in range(3)))


def flips(*steps):
    """Flippy text that changes at line marks: flips((rows0,), (lid, dt, end, rows1), ...) -> (flip, flip_k, sfx)."""
    first, rest = steps[0], steps[1:]

    def cur(tl):
        rows, t0 = first, None
        for lid, dt, end, r in rest:
            if tl >= T(lid, dt, end):
                rows, t0 = r, T(lid, dt, end)
        return rows, t0
    flip = lambda tl, d: cur(tl)[0]
    k = lambda tl, d: 1.0 if cur(tl)[1] is None else smooth((tl - cur(tl)[1]) / 1.0)
    sfx = [(at(lid, dt, end), 'flap') for lid, dt, end, _ in rest]
    return dict(flip=flip, flip_k=k), sfx


# ---- the tiny, tired train: the blue engine with just ONE coach (the set's own train has three).
# Drawn behind the people but over the platform, so it is clipped at the station building and the lamp post and
# notice board are drawn again in front of it, as the set has them.
def tiny_train(ctx, x, y, sc, t=0.0, moving=0.0, notice_dots=True):
    ctx.save()
    ctx.rectangle(390, -400, 1400, 1730)   # behind the station building (x < 390) and above the platform edge
    ctx.clip()
    shabd.blue_train(ctx, x, 1316, 1.0, t, moving=moving, coaches=1)
    ctx.restore()
    # lamp post (as the set draws it)
    ctx.rectangle(468, 880, 14, 470)
    fill_stroke(ctx, '#2a2a30', 3, LINE)
    ctx.move_to(440, 880)
    ctx.line_to(510, 880)
    ctx.line_to(496, 830)
    ctx.line_to(454, 830)
    ctx.close_path()
    fill_stroke(ctx, '#2a2a30', 3, LINE)
    ellipse(ctx, 475, 866, 18, 12)
    setc(ctx, '#fff1b8')
    ctx.fill()
    # the notice board (its paper only; the stand's legs are below the train)
    nx, ny = shabd.SPOT['notice']
    shabd.notice(ctx, nx + 40, ny, 340, 220, dots=notice_dots, t=t)


PROPS['eng06_tiny_train'] = tiny_train


# ---- places on the platform
RUMI_AT, BITTU_AT, AUNTY_AT, NANU_AT = (270, 1872), (540, 1885), (800, 1850), (330, 1860)
ON_BENCH = (820, 1512)
FLIP_TOP = (930, 514)
TOWER = (250, 578)
P = dict(set='platform', tod='morning', clock=(9, 40))
FLIP_CU = (800, 690, 1.95)
SUITCASE = ('suitcase', 975, 1858, 0.78)
GOAT_AT = (1075, 1610)
TRAIN_X = 430                     # engine front when the train has stopped: its one coach is at x 710..1010
DOOR = (860, 1420)                # where passengers step down from the coach
TARA_AT, KAALU_AT = (600, 1860), (760, 1885)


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


def tara(arms='book', expr='curious', look=(-0.5, -0.2), at=TARA_AT, **kw):   # 11, a little taller than Rumi
    return Actor('tara', 'stand', at=at, scale=kw.pop('scale', 0.93), arms=arms, book=kw.pop('book', True), expr=expr,
                 look=look, **kw)


def kaalu(at=KAALU_AT, scale=0.68, **kw):
    return Actor('kaalu', 'sit', at=at, scale=scale, **kw)


PL = lambda *r: tuple(r)
LATE = PL('9:15 TRAIN', 'DELAYED')

# ================================================================ 1. cold open
EP.shot('open', dur=5.0, **P, music='calm', flip=LATE, flip_mood='delayed', sfx=[(0.3, 'birds'), (3.0, 'birds')],
        cam=move((380, 700, 1.6), (560, 1300, 1.05)), props_front=[SUITCASE],
        actors=[aunty(expr='tense', look=(-0.6, -0.6), arms='hips'),
                Actor('bittu', 'walk', at=(380, 1885), to=ON_BENCH, move=(2.6, 4.6), scale=1.05, hold='whistle',
                      expr='proud', look=(0.6, -0.4)),
                rumi(at=(250, 1872), hold='wallet', expr='neutral', look=(0.4, -0.7))])
EP.shot('train_late', lines=['b1', 'a1'], pre=0.3, post=0.5, **P, music='playful', flip=LATE, flip_mood='delayed',
        cam=move((720, 1380, 1.25), (760, 1420, 1.35)), sfx=[(0.1, 'toot')], props_front=[SUITCASE],
        actors=[bittu(at=ON_BENCH, scale=1.0, hold='whistle', arms=pick('a1', 'point_up', 'down'), expr='proud',
                      look=(0.6, -0.6)),
                aunty(arms=pick('a1', 'hips', 'shrug', 1.0), expr=pick('a1', 'tense', 'worried', 2.6), look=(-0.4, -0.6),
                      turn=-0.2)])
EP.shot('just_late', lines=['b2', 'r1'], pre=0.3, post=0.5, **P, flip=LATE, flip_mood='delayed',
        cam=move((620, 1360, 1.2), (560, 1380, 1.25)), props_front=[SUITCASE],
        actors=[bittu(at=ON_BENCH, scale=1.0, hold='whistle', arms=pick('b2', 'chin', 'point_up', 1.4),
                      expr=pick('b2', 'thinking', 'proud', 1.4), look=(0.3, -0.6)),
                rumi(at=(330, 1872), hold='wallet', arms=pick('r1', 'down', 'hips'), expr=pick('r1', 'curious', 'smug'),
                     look=(0.8, -0.4), turn=0.3),
                aunty(expr='worried', look=(-0.6, -0.5))])
EP.shot('driver_word', lines=['n1'], pre=0.4, post=0.5, **P, flip=LATE, flip_mood='delayed',
        cam=move((300, 1300, 1.35), (380, 1380, 1.3)),
        actors=[Actor('nanu', 'walk', at=(220, 1700), to=(330, 1860), move=(0.0, 1.4), scale=1.0, hold='notice',
                      arms='book', expr='kind', look=(0.0, 0.3)),
                rumi(at=(560, 1872), hold='wallet', expr='curious', look=(-0.8, -0.3), turn=-0.3)])
EP.shot('see_it', lines=['b3'], pre=0.2, post=0.6, **P, flip=LATE, flip_mood='delayed',
        cam=move((780, 1330, 1.5), (800, 1300, 1.6)),
        actors=[bittu(at=ON_BENCH, scale=1.0, hold='whistle', arms=pick('b3', 'chin', 'cheer', 1.6), wave=1.0,
                      expr=pick('b3', 'curious', 'joy', 1.6), look=(-0.3, -0.7),
                      jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl > T('b3', 1.6) else 0)])

# ================================================================ 2. attention please
EP.shot('question', lines=['b4', 'r2'], pre=0.4, post=0.8, **P, music='reveal',
        flip=PL('TODAY\'S QUESTION', 'PLATFORM 1'), flip_k=ramp(0.2, 1.6), sfx=[(0.1, 'toot'), (0.2, 'flap')],
        cam=move((640, 1330, 1.12), (560, 1380, 1.22)),
        actors=[bittu(at=ON_BENCH, scale=1.0, hold='whistle', arms=pick('b4', 'point_up', 'down', 2.6),
                      expr=pick('b4', 'proud', 'tense', 2.6), look=pick('b4', (-0.6, -0.2), (-0.9, 0.0), 2.6),
                      jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl < 1.2 else 0),
                rumi(at=(420, 1872), arms=pick('r2', 'down', 'chin', 3.0), hold='wallet', expr=pick('r2', 'happy', 'curious'),
                     look=(0.4, -0.6), tilt=0.05)])
EP.shot('title', dur=7.0, **P, music='intro', flip=PL('THE TINY, TIRED,', 'TERRIBLY LATE', 'TRAIN'),
        flip_k=ramp(0.6, 2.4), sfx=[(0.6, 'flap')], cam=move((540, 1000, 1.0), (540, 1060, 1.06)),
        props_front=[SUITCASE],
        actors=[rumi(at=(300, 1872), hold='wallet', expr='curious', look=(0.6, -0.8)),
                bittu(at=ON_BENCH, scale=1.0, hold='whistle', expr='curious', look=(0.1, -0.8)),
                aunty(expr='neutral', look=(-0.3, -0.7)),
                myna(at=TOWER, look=(0.5, 0.3))])

# ================================================================ 3. word by word
EP.shot('myna_lands', lines=['m1'], pre=1.6, post=0.4, **P, music='playful', flip=PL('THE TINY, TIRED,', 'TERRIBLY LATE', 'TRAIN'),
        cam=move((620, 860, 1.05), (800, 700, 1.4)),
        actors=[Actor('myna', 'fly', at=TOWER, to=FLIP_TOP, move=(0.1, 1.4), scale=0.55,
                      flap=lambda tl, d: 1.0 if tl < 1.45 else 0.0, wing_up=pick('m1', 0.0, 0.7, 2.2), specs=after('m1', 0, 1, 1.8))])
EP.shot('flip_a_train', dur=2.0, **P, flip=PL('A TRAIN'), flip_k=ramp(0.2, 1.4), flip_head='DESCRIBE IT',
        sfx=[(0.2, 'flap')], cam=move((800, 720, 1.8), FLIP_CU), actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.6)])
EP.shot('a_train', sub='low', lines=['m2'], pre=0.3, post=0.4, **P, flip=PL('A TRAIN'), flip_head='DESCRIBE IT',
        cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.6)])
EP.shot('any_train', lines=['b5'], pre=0.3, post=0.5, **P, flip=PL('A TRAIN'), flip_head='DESCRIBE IT',
        cam=move((640, 1200, 1.1), (600, 1300, 1.25)),
        actors=[rumi(at=(300, 1872), hold='wallet', expr='curious', look=(0.6, -0.9)),
                bittu(at=(560, 1885), hold='whistle', arms=pick('b5', 'chin', 'shrug', 2.6), expr=pick('b5', 'thinking', 'worried', 2.6),
                      look=(0.6, -0.9), tilt=0.06)])
FB, SB = flips(PL('A TRAIN'), ('r3', -0.9, False, PL('A BLUE TRAIN')), ('r3', 0.05, True, PL('A TINY', 'BLUE TRAIN')))
EP.shot('blue_tiny', lines=['r3', 'b6'], pre=1.3, gap=1.3, post=0.6, **P, **FB, flip_head='DESCRIBE IT', sfx=SB,
        cam=move((720, 900, 1.15), (640, 1050, 1.05)),
        actors=[rumi(at=(300, 1872), hold='wallet', arms=pick('r3', 'down', 'point_up'), expr=pick('r3', 'curious', 'joy'),
                     look=(0.6, -0.9)),
                bittu(at=(560, 1885), hold='whistle', arms=pick('b6', 'down', 'cheer'), wave=1.0, expr=pick('b6', 'curious', 'joy'),
                      look=(0.6, -0.9), jump=lambda tl, d: 0.3 * abs(math.sin(tl * 5)) if tl > T('b6') else 0),
                myna(specs=1.0, look=(-0.7, 0.7))])
FQ, SQ = flips(PL('A TINY', 'BLUE TRAIN'), ('m3', 0.3, True, PL('WHAT KIND?', 'WHAT COLOUR?', 'WHAT SIZE?', 'HOW MANY?')))
EP.shot('naming_word', sub='low', lines=['m3', 'm4'], pre=0.3, post=0.6, **P, **FQ, flip_head='DESCRIBE IT',
        sfx=SQ + [(at('m3', 1.4), 'ting')], cam=move(FLIP_CU, (800, 700, 2.0)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m3', 0.3, 0.8, 0.3, end=True),
                     flap=lambda tl, d: 0.3 if tl > T('m4', 2.6) else 0.0)])
# -- I Spy
EP.shot('i_spy', lines=['r4', 'b7'], pre=0.3, post=0.4, **P, flip=PL('I SPY...'), flip_head='DESCRIBE IT',
        sfx=[(0.1, 'flap')], flip_k=ramp(0.1, 1.0),
        cam=glide((560, 1340, 1.15), (700, 1420, 1.1), 'b7', 0.6),
        actors=[rumi(at=(300, 1872), hold='wallet', arms='chin', expr=pick('b7', 'thinking', 'joy'), look=(0.8, -0.3), turn=0.3),
                bittu(at=(520, 1885), hold='whistle', arms=pick('b7', 'down', 'point_r', 0.1), expr=pick('b7', 'curious', 'joy'),
                      look=(0.9, -0.2), turn=0.3, jump=lambda tl, d: 0.3 if T('b7') < tl < T('b7', 0.5) else 0.0)])
EP.shot('spy_chompu', dur=3.0, **P, flip=PL('I SPY...'), flip_head='DESCRIBE IT', sfx=[(0.3, 'chew'), (1.8, 'chew'), (2.2, 'bleat')],
        cam=move((980, 1420, 1.6), (1000, 1450, 1.8)),
        actors=[chompu(at=(980, 1660), chew=1.0, paper=0.8, eye=0.7, look=(-1, 0),
                       bleat=lambda tl, d: 0.9 if 2.2 < tl < 2.9 else 0.0)])
EP.shot('after_noun', lines=['m5', 'n2'], pre=0.3, post=0.5, **P, flip=PL('THE GOAT', 'IS HUNGRY.'), flip_k=ramp(0.2, 1.2),
        flip_head='DESCRIBE IT', sfx=[(0.2, 'flap')],
        cam=glide((800, 720, 1.7), (520, 1400, 1.2), 'm5', 0.2, 1.2, end=True),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.5),
                nanu(at=(300, 1860), expr=pick('n2', 'kind', 'smug'), look=(0.6, -0.5)),
                rumi(at=(560, 1872), hold='wallet', expr='happy', look=(-0.6, -0.2))])
FO, SO = flips(PL('THE TRAIN', 'IS LATE.'), ('b8', 0.4, True, PL('TINY - HUGE', 'HOT - COLD', 'EARLY - LATE')))
EP.shot('opposites', lines=['m6', 'b8'], pre=0.3, post=0.9, **P, **FO, flip_head='OPPOSITES', sfx=SO,
        cam=glide((800, 700, 1.85), (720, 1360, 1.25), 'm6', 0.0, 1.2, end=True), props_front=[SUITCASE],
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.6),
                bittu(at=(560, 1885), hold='whistle', arms=pick('b8', 'down', 'point_r'), expr=pick('b8', 'curious', 'joy'),
                      look=(0.8, -0.1), turn=0.3),
                aunty(expr='curious', look=(-0.5, -0.1))])
EP.shot('early_late', lines=['r5', 'b9', 'a2'], pre=0.3, post=0.6, **P, flip=PL('TINY - HUGE', 'HOT - COLD', 'EARLY - LATE'),
        flip_head='OPPOSITES', cam=move((560, 1240, 1.05), (600, 1300, 1.12)), props_front=[SUITCASE],
        actors=[rumi(at=(300, 1872), hold='wallet', arms=pick('r5', 'cheer', 'point_r', 2.2), wave=1.0, expr='joy', look=(0.6, -0.5)),
                bittu(at=(530, 1885), hold='whistle', arms=pick('b9', 'down', 'cheer'), wave=1.0, expr='joy', look=(0.6, -0.5),
                      jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if T('b9') < tl < T('a2') else 0),
                aunty(arms=pick('a2', 'down', 'shrug'), expr=pick('a2', 'happy', 'worried'), look=(-0.4, -0.2))])

# -- the tiny, tired train creeps in
ARRIVE = lambda tl, d: lerp(1350, TRAIN_X, smooth(min(tl / 5.8, 1.0)))
EP.shot('train_in', dur=6.6, **P, flip=PL('9:15 TRAIN', 'ARRIVING'), flip_mood='on_time', flip_k=ramp(0.6, 2.0),
        sfx=[(0.0, 'chug'), (0.6, 'flap'), (2.8, 'horn'), (5.9, 'whistle')],
        cam=move((680, 1100, 1.05), (640, 1180, 1.1)),
        props_back=[('eng06_tiny_train', ARRIVE, 1316, 1.0, dict(moving=lambda tl, d: 1.0 - smooth(tl / 5.8)))],
        props_front=[SUITCASE],
        actors=[rumi(at=(250, 1872), hold='wallet', expr='joy', look=(0.6, -0.4)),
                bittu(at=(470, 1885), hold='whistle', expr='joy', arms='cheer', wave=1.0, look=(0.6, -0.4),
                      jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl > 4.6 else 0),
                aunty(expr=lambda tl, d: 'joy' if tl > 3.6 else 'curious', look=(-0.2, -0.6))])
STOPPED = dict(props_back=[('eng06_tiny_train', TRAIN_X, 1316, 1.0, dict(moving=0.0))])
IN = dict(STOPPED, flip=PL('9:15 TRAIN', 'ARRIVED'))
EP.shot('halt', lines=['n3'], pre=0.3, post=0.3, **P, **IN, cam=move((520, 1300, 1.2), (480, 1340, 1.3)),
        actors=[nanu(at=(330, 1860), hold='flag_green', arms=((0.12, 0.08), (2.3, 0.2)), expr='proud', look=(0.6, -0.2)),
                rumi(at=(120, 1872), hold='wallet', expr='curious', look=(0.6, -0.4))])
# -- guest stars step down (the on-screen introduction)
EP.shot('guests', dur=4.0, **P, **IN, card='Kaalu and Tara, from The Ways of Superstitions', music='reveal',
        cam=move((700, 1150, 1.0), (680, 1180, 1.05)), sfx=[(0.3, 'footsteps'), (1.4, 'meow')],
        actors=[Actor('tara', 'walk', at=DOOR, to=TARA_AT, move=(0.2, 2.6), scale=0.93, arms='book', book=True, expr='curious',
                      look=(-0.4, -0.2)),
                Actor('kaalu', 'walk', at=(DOOR[0] + 90, DOOR[1] + 20), to=KAALU_AT, move=(0.8, 3.2), scale=0.68)])
EP.shot('hi_tara', lines=['t1'], pre=0.2, post=0.4, **P, **IN, cam=move((620, 1440, 1.4), (600, 1460, 1.5)),
        actors=[tara(arms=pick('t1', 'wave', 'book', 2.2), wave=1.0, expr=pick('t1', 'curious', 'proud', 6.0), look=(-0.6, -0.1)),
                kaalu(look=(-0.4, 0), smile=0.3),
                rumi(at=(300, 1872), hold='wallet', expr='curious', look=(0.7, -0.2), turn=0.3)])
EP.shot('crossing', dur=2.8, **P, flip=IN['flip'], cam=move((800, 1440, 1.2), (860, 1460, 1.3)), sfx=[(0.2, 'footsteps')],
        props_back=IN['props_back'] + [SUITCASE],
        actors=[aunty(at=(900, 1850), expr='curious', look=(-0.6, 0.5)),
                tara(arms='book', expr='neutral', look=(0.7, -0.2), turn=0.2),
                Actor('kaalu', 'walk', at=(520, 1905), to=(1180, 1905), move=(0.0, 2.6), scale=0.7)])
EP.shot('black_cat', lines=['a3', 't2'], pre=0.2, post=0.4, **P, flip=IN['flip'],
        cam=move((860, 1460, 1.3), (880, 1470, 1.35)), props_back=IN['props_back'] + [SUITCASE],
        actors=[aunty(at=(900, 1850), arms='cover_eyes', expr='shock', look=(-0.4, 0.4),
                      jump=lambda tl, d: 0.3 if tl < 0.4 else 0),
                tara(arms='book', expr=pick('t2', 'neutral', 'curious'), look=(0.7, -0.2), turn=0.2),
                kaalu(at=(1150, 1900), look=(-0.8, -0.3), smile=0.3, eye=0.8)])
EP.shot('just_a_cat', lines=['k1', 'b10'], pre=0.3, post=0.4, **P, **IN, cam=glide((1000, 1700, 2.0), (760, 1560, 1.35), 'k1', 0.2, 0.9, end=True),
        actors=[kaalu(at=(1000, 1890), look=(-0.6, -0.4), smile=0.4, eye=0.75),
                bittu(at=(560, 1885), hold='whistle', arms=pick('b10', 'down', 'cover_eyes'), expr=pick('b10', 'curious', 'shock'),
                      look=(0.8, 0.2), jump=lambda tl, d: 0.4 if T('b10') < tl < T('b10', 0.4) else 0)])
EP.shot('describe_him', lines=['m7'], pre=0.3, post=0.4, **P, **IN, cam=move((860, 620, 1.7), (900, 560, 1.95)),
        actors=[myna(specs=1.0, look=(-0.5, 0.6), wing_up=pick('m7', 0.0, 0.8, 1.6), bow=pick('m7', 0.0, 0.2, 0.0, end=True))])
# five describing words, each lands on Flippy as it is said
CATW = [PL('BLACK,'), PL('BLACK, SLEEK,'), PL('BLACK, SLEEK,', 'SLEEPY,'), PL('BLACK, SLEEK,', 'SLEEPY, HUNGRY,'),
        PL('BLACK, SLEEK,', 'SLEEPY, HUNGRY,', 'CLEVER CAT')]
FC, SC = flips(PL('CAT'), ('r6', 0.2, False, CATW[0]), ('r6', 1.4, False, CATW[1]), ('b11', 0.0, False, CATW[2]),
               ('t3', 0.4, False, CATW[3]), ('r7', 0.5, False, CATW[4]))
EP.shot('describe', lines=['r6', 'b11', 't3', 'k2', 'r7'], pre=0.3, post=0.6, **P, **dict(IN, **FC), flip_head='DESCRIBE IT',
        sfx=SC + [(at('b11', -0.6), 'gulp')],
        cam=move((560, 1240, 1.05), (560, 1300, 1.1)),
        actors=[rumi(at=(240, 1872), hold='wallet', arms=pick('r7', 'chin', 'point_r'), expr=pick('r7', 'thinking', 'joy'),
                     look=(0.7, 0.4)),
                bittu(at=(440, 1885), hold='whistle', arms=pick('b11', 'down', 'point_r', -0.2), expr='joy', look=(0.6, 0.5)),
                tara(at=(820, 1860), arms=pick('t3', 'book', 'book_point'), expr=pick('t3', 'happy', 'kind'), look=(-0.6, 0.4)),
                kaalu(at=(620, 1890), mouth=lambda tl, d: 1.0 if T('b11', -0.9) < tl < T('b11', -0.1) else 0.0,
                      eye=lambda tl, d: 0.2 if T('b11', -0.9) < tl < T('k2') else 0.85, smile=pick('k2', 0.0, 0.5),
                      look=(0.0, -0.3))])
EP.shot('eyes_shut', lines=['m8'], pre=0.3, post=0.6, sub='low', **P, **STOPPED, flip=CATW[4], flip_head='DESCRIBE IT',
        cam=move(FLIP_CU, (800, 700, 2.05)), sfx=[(at('m8', 0.3, end=True), 'ting')],
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.5, eye=lambda tl, d: 0.05 if tl > T('m8', -2.0, end=True) else 1.0)])
# Nanu's tiffin: fish curry, and the sleepy cat is suddenly wide awake
OPEN = lambda tl, d: smooth((tl - 0.6) / 0.6)
EP.shot('tiffin', dur=3.0, **P, **STOPPED, flip=CATW[4], flip_head='DESCRIBE IT', sfx=[(0.6, 'pop'), (1.6, 'ting')],
        cam=move((620, 1600, 1.7), (660, 1650, 1.9)),
        props_front=[('tiffin', 590, 1760, 0.55, dict(open=OPEN))],
        actors=[nanu(at=(440, 1860), arms='give', expr='happy', look=(0.6, 0.6)),
                kaalu(at=(820, 1885), look=(-0.8, -0.1), eye=lambda tl, d: 0.3 if tl < 1.5 else 1.35, smile=0.2,
                      hop=lambda tl, d: 0.4 if 1.5 < tl < 1.8 else 0.0)])
EP.shot('wide_awake', lines=['b12', 'r8'], pre=0.3, post=0.9, **P, **STOPPED, flip=PL('SLEEPY', 'WIDE AWAKE'), flip_head='OPPOSITES',
        flip_k=ramp(0.3, 1.3), sfx=[(0.3, 'flap'), (at('r8', 1.2), 'pop'), (at('r8', 1.4), 'ting')],
        cam=move((480, 1420, 1.3), (440, 1460, 1.4)),
        props_front=[('tiffin', 470, 1760, 0.55, dict(open=1.0))],
        actors=[bittu(at=(260, 1885), hold='whistle', arms=pick('r8', 'point_r', 'down'), expr='joy', look=(0.7, 0.3)),
                rumi(at=(120, 1872), hold='wallet', arms=pick('r8', 'down', 'give', 1.0), expr='joy', look=(0.6, 0.2)),
                kaalu(at=(620, 1885), look=(-0.6, 0.3), eye=1.35, smile=0.5)])

# ================================================================ 4. the twist
AT_DOOR = dict(TARA=(720, 1770), KAALU=(850, 1785), AUNTY=(1000, 1800))   # waiting by the coach, in front of the bench
DOOR_IN = dict(IN, flip=PL('9:15 TRAIN', 'TO HILLTOP'))
EP.shot('boarding', dur=3.2, **P, **DOOR_IN, music='playful', cam=move((760, 1340, 1.2), (780, 1360, 1.25)),
        sfx=[(0.4, 'footsteps'), (1.8, 'thud')],
        props_front=[('suitcase', lambda tl, d: lerp(1100, 960, smooth(tl / 1.8)), lambda tl, d: lerp(1858, 1480, smooth((tl - 1.2) / 1.2)),
                      lambda tl, d: lerp(0.78, 0.55, smooth((tl - 1.2) / 1.2)))],
        actors=[Actor('tara', 'walk', at=TARA_AT, to=AT_DOOR['TARA'], move=(0.0, 1.6), scale=0.88, arms='book', book=True,
                      expr='happy', look=(0.3, -0.3)),
                Actor('kaalu', 'walk', at=KAALU_AT, to=AT_DOOR['KAALU'], move=(0.3, 1.8), scale=0.62),
                Actor('aunty', 'walk', at=(1240, 1850), to=AT_DOOR['AUNTY'], move=(0.0, 2.6), scale=0.92, arms='grip', expr='tense',
                      look=(-0.4, -0.3))])
EP.shot('leaving', lines=['b13'], pre=0.3, post=0.4, **P, **DOOR_IN, cam=move((560, 1380, 1.15), (540, 1340, 1.25)),
        sfx=[(0.1, 'toot')],
        actors=[tara(at=AT_DOOR['TARA'], scale=0.88, expr='happy', look=(-0.6, 0.2)),
                kaalu(at=AT_DOOR['KAALU'], scale=0.62, look=(-0.6, 0.2), eye=0.8),
                aunty(at=AT_DOOR['AUNTY'], scale=0.92, expr='tense', look=(-0.6, 0.2)),
                bittu(at=(330, 1885), arms='book', hold='notice', expr='proud', look=(0.0, 0.2)),
                nanu(at=(120, 1860), expr='kind', look=(0.6, -0.1))])
EP.shot('bad_luck', lines=['a4', 't4'], pre=0.2, post=0.4, **P, **DOOR_IN,
        cam=glide((1000, 1240, 1.6), (860, 1250, 1.55), 'a4', 0.2, 1.0, end=True),
        actors=[tara(at=AT_DOOR['TARA'], scale=0.88, arms=pick('t4', 'book', 'book_point', 1.5), expr=pick('t4', 'curious', 'thinking'),
                     look=(0.6, 0.0), turn=0.2),
                kaalu(at=AT_DOOR['KAALU'], scale=0.62, look=(0.6, -0.4), eye=0.6, smile=0.3),
                aunty(at=AT_DOOR['AUNTY'], scale=0.92, arms=pick('a4', 'point_l', 'hips', 0.2, end=True), expr='worried',
                      look=(-0.8, 0.1), turn=-0.3)])
EP.shot('every_day', lines=['n4'], pre=0.2, post=0.5, **P, **DOOR_IN, cam=move((300, 1380, 1.4), (320, 1360, 1.5)),
        actors=[nanu(at=(300, 1860), arms=pick('n4', 'down', ((0.12, 0.08), (2.4, -1.6)), 2.6), expr='smug', look=(0.7, -0.4),
                     turn=0.3)])
EP.shot('rule_one', lines=['k3', 't5'], pre=0.3, post=0.3, **P, **DOOR_IN, music='wise',
        cam=glide((900, 1380, 2.1), (830, 1320, 1.75), 'k3', 0.2, 1.0, end=True),
        actors=[tara(at=AT_DOOR['TARA'], scale=0.88, arms='book', expr=pick('t5', 'happy', 'proud'), look=(0.2, 0.6), tilt=0.05),
                kaalu(at=AT_DOOR['KAALU'], scale=0.62, look=(-0.2, -0.2), smile=0.5, eye=0.85,
                      paw_raise=during('k3', 0.7, 0.5))])
EP.shot('nibble', dur=2.4, **P, **DOOR_IN, cam=move((720, 1400, 1.7), (720, 1420, 1.85)),
        sfx=[(0.6, 'chew'), (1.5, 'pop')],
        actors=[tara(at=AT_DOOR['TARA'], scale=0.88, arms='book', expr='happy', look=(0.2, 0.6), tilt=0.05),
                Actor('chompu', 'walk', at=(380, 1660), to=(610, 1516), move=(0.0, 1.0), scale=0.62,
                      chew=1.0, paper=lambda tl, d: 0.8 if tl > 1.5 else 0.0, head_down=-0.3)])
EP.shot('page_gone', lines=['t6'], pre=0.2, post=4.5, **P, **DOOR_IN,
        cam=move((720, 1420, 1.85), (720, 1430, 1.95), shake=lambda tl, d: 0.5 if T('t6') < tl < T('t6', 0.8) else 0),
        sfx=[(at('t6', 0.4, end=True), 'bleat')],
        actors=[tara(at=AT_DOOR['TARA'], scale=0.88, arms='book', expr='shock', look=(-0.2, 0.6),
                     jump=lambda tl, d: 0.3 if tl < T('t6', 0.4) else 0),
                chompu(at=(610, 1516), scale=0.62, face=1, chew=1.0, paper=0.8, head_down=-0.3,
                       bleat=lambda tl, d: 0.9 if T('t6', 0.4, end=True) < tl < T('t6', 1.2, end=True) else 0.0)])
EP.shot('bad_luck_goat', lines=['m9'], pre=0.3, post=0.6, **P, **DOOR_IN, cam=move((860, 620, 1.7), (880, 600, 1.85)),
        actors=[myna(specs=1.0, look=(-0.5, 0.6), wing_up=0.4)])
LEAVE = lambda tl, d: lerp(TRAIN_X, -900, smooth(min(max(tl - 1.6, 0) / 6.0, 1.0)) ** 1.4)
EP.shot('train_out', dur=7.2, **P, flip=lambda tl, d: PL('ON TIME?') if tl < 5.0 else PL('LATE.'),
        flip_k=lambda tl, d: smooth((tl - 0.3) / 1.2) if tl < 5.0 else smooth((tl - 5.0) / 1.4),
        flip_mood=lambda tl, d: 'on_time' if tl < 5.0 else 'delayed', flip_wobble=lambda tl, d: 1.0 if tl > 5.2 else 0.0,
        sfx=[(0.0, 'whistle'), (0.3, 'flap'), (1.6, 'chug'), (5.0, 'flap')],
        cam=move((620, 1200, 1.05), (640, 900, 1.25)),
        props_back=[('eng06_tiny_train', LEAVE, 1316, 1.0, dict(moving=lambda tl, d: smooth((tl - 1.6) / 1.5)))],
        actors=[nanu(at=(330, 1860), hold='flag_green', arms=((0.12, 0.08), (2.5, 0.3)), expr='kind', look=(0.6, -0.3)),
                bittu(at=(560, 1885), hold='whistle', arms='wave', wave=1.0, expr='happy', look=(0.6, -0.4)),
                rumi(at=(760, 1872), hold='wallet', arms='wave', wave=1.0, expr='happy', look=(-0.3, -0.4)),
                chompu(at=(1000, 1700), scale=0.65, chew=1.0, paper=0.4, eye=0.7)])

# ================================================================ 5. ticket words
TIX = ['ADJECTIVE', 'OPPOSITE', 'SLEEK']
EP.shot('tickets', dur=3.0, **P, flip=PL('LATE.'), flip_mood='delayed', fade=True, music='wise',
        cam=move((240, 1080, 2.0), (250, 1110, 2.2)), sfx=[(0.4 + 0.9 * i, 'click') for i in range(3)],
        props_front=[('ticket', 225, (lambda i: lambda tl, d: lerp(1080, 1180 + 62 * i, smooth((tl - 0.4 - 0.9 * i) / 0.5)))(i),
                      0.42, dict(word=w, ang=-0.04 + 0.04 * i, a=(lambda i: lambda tl, d: smooth((tl - 0.4 - 0.9 * i) / 0.25))(i)))
                     for i, w in enumerate(TIX)])
TW = lambda tl, d: (PL('DESCRIBING WORD', 'ADJECTIVE') if tl < T('tw2') else PL('OPPOSITE') if tl < T('tw3') else PL('SLEEK'))
TWK = lambda tl, d: smooth((tl - (T('tw1', 1.0) if tl < T('tw2') else T('tw2', 0.1) if tl < T('tw3') else T('tw3', 0.1))) / 0.9)
EP.shot('ticket_words', sub='low', lines=['tw1', 'tw2', 'tw3'], pre=0.4, post=1.0, **P, flip=TW, flip_k=TWK,
        flip_head='TICKET WORDS',
        sfx=[(at('tw1', 1.0), 'flap'), (at('tw2', 0.1), 'flap'), (at('tw3', 0.1), 'flap')],
        cam=move(FLIP_CU, (800, 700, 2.0)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.4)])

# ================================================================ 6. try it at home
EP.shot('at_home', lines=['r9', 'b14'], pre=0.4, post=1.2, **P, music='playful', flip=PL('BIG - SMALL', 'FULL - EMPTY'),
        flip_head='OPPOSITES', cam=move((540, 1420, 1.2), (560, 1460, 1.28)), sfx=[(at('b14', 0.2), 'pop')],
        props_front=[('tiffin', 820, 1900, 0.62, dict(open=lambda tl, d: smooth((tl - T('b14', 0.2)) / 0.5)))],
        actors=[rumi(at=(250, 1640), scale=1.0, hold='wallet', arms=pick('r9', 'give', 'cheer', 6.0), wave=1.0, expr='joy',
                     look=(0.6, 0.6)),
                bittu(at=(560, 1650), scale=1.0, hold='whistle', arms=pick('b14', 'down', 'point_r', 1.2),
                      expr=pick('b14', 'happy', 'smug', 1.8), look=(0.5, 0.4)),
                chompu(at=(1000, 1720), scale=0.6, face=-1, look=(-1, 0.3), eye=0.8)])

# ================================================================ 7. end
EP.shot('end', lines=['m10a', 'm10b'], pre=0.8, post=3.0, set='endcard', tod='morning', music='wise',
        flip=PL('A DESCRIBING', 'WORD HELPS US', 'SEE IT'), flip_head='SHABDPUR JN.', sfx=[(0.4, 'flap')],
        cam=move((540, 1000, 1.0), (540, 980, 1.05)),
        actors=[myna(at=(540, 1500), scale=0.75, specs=1.0, look=(0, 0.2))])
