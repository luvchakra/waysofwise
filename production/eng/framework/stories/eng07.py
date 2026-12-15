"""The Ways of English, Season 1, Episode 7: A Umbrella? An Umbrella! (a, an and the; vowel sounds).
Script: /mnt/project-files/waysofwise-english/s1e07-a-umbrella-an-umbrella.md (modelled on stories/eng01.py).
A monsoon morning: rain streaks are drawn by a small prop in this file, the rain sound comes from rain=True per shot."""
import math, random
from eng.engine import *
import eng.extras  # registers poster/umbrella/tiffin/ticket
from eng.extras import NOTICE_AT, ticket as _ticket_art, umbrella as _umbrella_art
from eng.sets import PROPS

EP = Episode(
    id='eng07', title='A Umbrella? An Umbrella!', subtitle='The Ways of English · Episode 7',
    nugget="Listen, don't look: a vowel sound gets an \"an\".",
    nugget_sub="A goat, a ticket, a uniform. An engine, an umbrella, an hour. \"The\" is for the one we already know.",
    source='', tod='morning', rain=False, seed=49,
    # From the script's end card (NCERT checks in its notes): Mridang 2 "My Bicycle", "Come Back Soon" (a and an words);
    # Santoor 3 "Best Friends" (Let us learn: a and an).
    quotes=[("Class 2 English · Mridang", "Reading \"a\" and \"an\" words, like an ant and an umbrella (\"My Bicycle\", \"Come Back Soon\")"),
            ("Class 3 English · Santoor", "Using \"a\" and \"an\" (\"Best Friends\")")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True

EP.lines([
    # 1 cold open
    ('b1', 'bittu', "[announce]Attention please! Bittu has found a umbrella!"),
    ('a1', 'aunty', "[question]A umbrella? [curious]Is that a special kind of small umbrella?"),
    ('r1', 'rumi', "[thinking]A... umbrella. A-umbrella. [surprised]Bittu, say it fast. My tongue keeps tripping!"),
    ('b2', 'bittu', "[sure]A-umbrella, a-umbrella, a-umbr... [worried]Didi, my mouth is stuck."),
    # 2 attention please
    ('b3', 'bittu', "[announce]Attention please! Today's question is arriving on platform number one!"),
    ('r2', 'rumi', "[curious]When do we say \"a\", and when do we say \"an\"? [question]And where does \"the\" come in?"),
    # 3 word by word
    ('m1', 'myna', "[sarcastic]Ahem! \"A umbrella\"? Two vowel sounds bumping into each other, like two coaches bumping together! [sure]That is why English gave us \"an\". [teacher]Ahem! Chalo, word by word!"),
    ('m2', 'myna', "[teacher]These five letters are vowels. All the other letters are consonants. When the next word starts with a vowel sound, we say \"an\". Otherwise, we say \"a\"."),
    ('r3', 'rumi', "[thinking]So... an umbrella!"),
    ('b4', 'bittu', "[joy]An umbrella! [surprised]Oh! My mouth isn't stuck any more!"),
    ('m3', 'myna', "[joy]Splendid. Let's test it on the station. Point and say!"),
    ('b5', 'bittu', "[excited]A goat!"),
    ('r4', 'rumi', "[sure]An engine! E is a vowel."),
    ('b6', 'bittu', "[sure]A ticket!"),
    ('r5', 'rumi', "[joy]An orange!"),
    ('b7', 'bittu', "[excited]And an idli! [proud]And an appetite!"),
    ('a2', 'aunty', "[proud]And I have an enormous suitcase!"),
    ('m4', 'myna', "[joy]Correct! \"Enormous\" starts with a vowel sound. [kind]Careful now, though. Always look at the very next word. [teacher]An umbrella. But a big umbrella."),
    ('r6', 'rumi', "[surprised]Because \"big\" starts with b! The next word decides!"),
    ('n1', 'nanu', "[sure]The rain has washed some stones onto the line. The train will come in an hour."),
    ('b8', 'bittu', "[smug]Ahem! Nanu! A hour! H is not a vowel!"),
    ('m5', 'myna', "[kind]Ahh, but listen. Say it slowly."),
    ('b9', 'bittu', "[thinking]Hour. Our. [shock]There's no h! It's hiding!"),
    ('m6', 'myna', "[proud]The h in \"hour\" is silent. The word starts with an \"ow\" sound, a vowel sound. So: an hour. [teacher]Listen with your ears, not your eyes."),
    ('b10', 'bittu', "[excited]Then Nanu wears an uniform! U is a vowel!"),
    ('m7', 'myna', "[question]Say it out loud."),
    ('b11', 'bittu', "[thinking]Yoo-niform. Yoo... like \"you\"."),
    ('m8', 'myna', "[teacher]That \"yoo\" starts with a \"y\" sound, and \"y\" is a consonant sound. So: a uniform."),
    ('a3', 'aunty', "[worried]So the letter says one thing and the sound says another? [sarcastic]Just like the notices."),
    ('n2', 'nanu', "[sarcastic]And the timetable."),
    ('r7', 'rumi', "[curious]And \"the\"?"),
    ('m9', 'myna', "[teacher]\"A\" and \"an\" mean any one. \"The\" means a particular one, the one we already know. Bittu found an umbrella, any umbrella. Now we know it: the umbrella is orange."),
    ('m10', 'myna', "[teacher]\"A train\" could be any train in India. \"The nine fifteen train\" is our train."),
    ('r8', 'rumi', "[joy]And there's only one clock tower here, so it's the clock tower! Ooh, new word! \"Vowel sound.\" Into the wallet!"),
    # 4 the twist
    ('b12', 'bittu', "[announce]Attention please! Bittu has found an umbrella! [proud]An old, orange umbrella!"),
    ('a4', 'aunty', "[shock]Orange? Old? [joy]That's not an umbrella. That is THE umbrella! My umbrella! I lost it last monsoon!"),
    ('n3', 'nanu', "[sarcastic]One whole year in my station. She came early to collect it."),
    ('b13', 'bittu', "[proud]Attention please! A boy found an umbrella. The umbrella belongs to Suitcase Aunty. [disappointed]And the boy is still getting wet."),
    ('m11', 'myna', "[smug]A boy, a goat and an umbrella. And the goat gets the dry spot."),
    ('r9', 'rumi', "[sarcastic]Well. We don't need that notice any more."),
    # 5 ticket words
    ('tw1', 'myna', "[teacher]Ticket Words! Vowels: the letters a, e, i, o and u."),
    ('tw2', 'myna', "[teacher]An: the word we use before a vowel sound, like an engine, an umbrella and an hour."),
    ('tw3', 'myna', "[teacher]The: the word we use for a particular one that we already know, like the clock tower."),
    # 6 try it at home
    ('r10', 'rumi', "[excited]Find five things at home and say each one with \"a\" or \"an\": a spoon, an egg, a pillow. Listen to the first sound! Then look at the clock and find a tricky one: an hour."),
    ('b14', 'bittu', "[joy]I found an elephant!"),
    ('r11', 'rumi', "[sarcastic]That's a toy elephant, Bittu."),
    ('b15', 'bittu', "[surprised]Oh! \"Toy\" starts with t! A toy elephant!"),
    # 7 end
    ('m12a', 'myna', "[sure]Listen, don't look: a vowel sound gets an \"an\"."),
    ('m12b', 'myna', "[kind]Mind your words, and your words will mind you. [sure]This was The Ways of English."),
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
    """Flippy text that changes at line marks: flips(rows0, (lid, dt, end, rows1), ...) -> (dict(flip, flip_k), sfx)."""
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


# ---- small props for this episode
def monsoon(ctx, x, y, sc, t=0.0, k=1.0, dry=None):
    """Monsoon rain streaks over the whole platform. dry=(x0, x1, y_top): no rain under an open umbrella."""
    if k <= 0.01:
        return
    rnd = random.Random(7)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for layer, (n, a, w) in enumerate(((150, 0.22, 2.0), (110, 0.32, 3.2))):
        setc(ctx, (0.86, 0.92, 1.0, a * k))
        ctx.set_line_width(w)
        for _ in range(n):
            x0 = rnd.uniform(-300, 1450)
            spd = rnd.uniform(1500, 2100) * (1 + 0.3 * layer)
            y0 = (rnd.uniform(0, 2900) + t * spd) % 2900 - 450
            ln = rnd.uniform(45, 85) * (1 + 0.4 * layer)
            if dry and dry[0] < x0 < dry[1] and y0 + ln > dry[2]:
                continue
            ctx.move_to(x0, y0)
            ctx.line_to(x0 - 0.18 * ln, y0 + ln)
        ctx.stroke()


def notice_stand(ctx, x, y, sc, t=0.0):
    """The notice board's two wooden legs (the set leaves them out when notice_on=False)."""
    nx, ny = NOTICE_AT[0] - 40, NOTICE_AT[1]
    ctx.rectangle(nx + 120, ny + 210, 12, 140)
    ctx.rectangle(nx + 290, ny + 210, 12, 140)
    setc(ctx, '#5a3a22')
    ctx.fill()


def orange(ctx, x, y, sc, t=0.0):
    ellipse(ctx, x, y - 38 * sc, 38 * sc, 36 * sc)
    ctx.set_source(rad_grad(x - 12 * sc, y - 52 * sc, 2, 44 * sc, [(0, '#ffc36a'), (1, '#f0861c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5 * sc)
    ctx.stroke()
    ellipse(ctx, x + 6 * sc, y - 76 * sc, 12 * sc, 6 * sc)
    fill_stroke(ctx, '#3f9a4a', 2.5 * sc, LINE)


class Later:
    """A (t0, t1) pair worked out when drawn, after the voices are timed: Actor(move=Later(lambda: (T(..), T(..))))."""
    def __init__(self, f):
        self.f = f

    def __iter__(self):
        return iter(self.f())

    def __getitem__(self, i):
        return self.f()[i]

    def __len__(self):
        return 2


def dict_show(prop, show):   # the same prop, shown only while show(tl, d) is true
    return prop[:4] + (dict(prop[4] if len(prop) > 4 else {}, show=show),)


PROPS['eng07_rain'] = monsoon
PROPS['eng07_stand'] = notice_stand
PROPS['eng07_orange'] = orange


def _hand_ticket(ctx, hands, s, lw, t):
    _ticket_art(ctx, hands[1][0] + 30 * s, hands[1][1] - 40 * s, 0.42 * s, word='HILLTOP', ang=-0.2)


def _hand_umbrella(ctx, hands, s, lw, t):   # the furled umbrella, held up by its crook
    _umbrella_art(ctx, hands[1][0] + 14 * s, hands[1][1] + 10 * s, 0.62 * s, open=0.0, ang=0.15)


HAND_TICKET = lambda tl, d: _hand_ticket
HAND_UMBRELLA = lambda tl, d: _hand_umbrella

# ---- places on the platform
RUMI_AT, BITTU_AT, AUNTY_AT, NANU_AT = (270, 1872), (540, 1885), (800, 1850), (330, 1860)
FLIP_TOP = (930, 514)
TOWER = (250, 578)
P = dict(set='platform', tod='morning', clock=(9, 5), rain=True, notice_on=False, tint=(0.88, 0.94, 1.04))
FLIP_CU = (800, 690, 1.95)
NOTICE_CU = (820, 1360, 2.3)
SUITCASE = ('suitcase', 975, 1858, 0.78)
GOAT_AT = (1075, 1610)
RAIN = ('eng07_rain', 0, 0, 1.0)
STAND = ('eng07_stand', 0, 0, 1.0)
LEAN = ('umbrella', 1030, 1690, 0.62, dict(open=0.0, ang=0.32))     # leaning against the green bench


def notice(lines=('A UMBRELLA',), show=1):
    """Bittu's paper notice on the board, written big: FOUND: A UMBRELLA (later fixed in red pencil)."""
    return ('poster', NOTICE_AT[0], NOTICE_AT[1], 1.0, dict(title='FOUND:', lines=list(lines), size=46, show=show,
                                                           title_col='#22304a'))


FIXED = ('[AN] UMBRELLA',)


def back(note=None, *more):   # the set's back layer: notice stand, the notice, anything else
    return [STAND, note or notice()] + list(more)


EMPTY = ('poster', NOTICE_AT[0], NOTICE_AT[1], 1.0, dict(lines=[], paper='#7a4c2b'))   # the bare board: the notice is eaten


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


PL = lambda *r: tuple(r)
BOARD = PL('9:15  HILLTOP', 'ON TIME')

# ================================================================ 1. cold open
EP.shot('open', dur=6.0, **P, music='calm', flip=BOARD, cam=move((540, 1000, 1.0), (720, 1360, 1.3)),
        props_back=back(notice(show=lambda tl, d: tl > 4.2), dict_show(LEAN, lambda tl, d: tl < 2.4)),
        props_front=[RAIN], sfx=[(4.2, 'click')],
        actors=[Actor('bittu', 'walk', at=(1000, 1885), to=(650, 1800), move=(2.6, 4.0), scale=1.1, hold='whistle',
                      prop=lambda tl, d: _hand_umbrella if tl > 2.4 else None,
                      expr=lambda tl, d: 'curious' if tl < 2.4 else 'proud', look=(0.6, -0.4))])
EP.shot('found', lines=['b1', 'a1'], pre=0.3, post=0.5, **P, music='playful', flip=BOARD,
        cam=move((640, 1380, 1.25), (700, 1400, 1.35)), sfx=[(0.1, 'toot')],
        props_back=back(), props_front=[SUITCASE, RAIN],
        actors=[bittu(at=(560, 1885), hold='whistle', prop=HAND_UMBRELLA, arms=pick('a1', 'cheer', 'down'), expr='proud',
                      look=(0.6, -0.5)),
                aunty(arms=pick('a1', 'down', 'shrug', 0.8), expr=pick('a1', 'neutral', 'curious'), look=(-0.5, -0.3), turn=-0.2)])
EP.shot('tongue', lines=['r1', 'b2'], pre=0.3, post=1.4, **P, flip=BOARD,
        cam=move((440, 1430, 1.3), (440, 1450, 1.4)), sfx=[(at('b2', 0.4, end=True), 'bleat')],
        props_back=back(), props_front=[RAIN],
        actors=[rumi(at=(280, 1872), hold='wallet', arms=pick('r1', 'chin', 'shrug', 2.6), expr=pick('r1', 'thinking', 'worried', 2.6),
                     look=(0.6, -0.2)),
                bittu(at=(560, 1885), hold='whistle', prop=HAND_UMBRELLA, expr=pick('b2', 'curious', 'tense'),
                      look=(-0.5, -0.3), lean=lambda tl, d: 0.06 * math.sin(tl * 9) if T('b2') < tl < T('b2', 2.6) else 0,
                      sweat=after('b2', 0, 1, 2.4)),
                chompu(at=(820, 1700), scale=0.7, face=-1, look=(-1, -0.2), eye=0.9,
                       bleat=lambda tl, d: 0.9 if T('b2', 0.4, end=True) < tl < T('b2', 1.2, end=True) else 0.0)])
EP.shot('sniff', dur=2.6, **P, flip=BOARD, cam=move(NOTICE_CU, (840, 1380, 2.5)), props_back=back(), props_front=[RAIN],
        sfx=[(0.6, 'chew')],
        actors=[chompu(at=(1075, 1610), head_down=-0.2, chew=lambda tl, d: 0.5 if tl > 0.6 else 0.0, eye=0.7)])

# ================================================================ 2. attention please
EP.shot('question', lines=['b3', 'r2'], pre=0.4, post=0.8, **P, music='reveal',
        flip=PL('TODAY\'S QUESTION', 'PLATFORM 1'), flip_k=ramp(0.2, 1.6), sfx=[(0.1, 'toot'), (0.2, 'flap')],
        cam=move((640, 1330, 1.12), (560, 1380, 1.22)), props_back=back(), props_front=[RAIN],
        actors=[bittu(at=(820, 1512), scale=1.0, hold='whistle', arms=pick('r2', 'point_up', 'hips'), expr='proud',
                      look=(-0.6, -0.2), jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl < 1.2 else 0),
                rumi(at=(420, 1872), arms=pick('r2', 'down', 'chin'), hold='wallet', expr=pick('r2', 'happy', 'curious'),
                     look=(0.4, -0.6), tilt=0.05)])
EP.shot('title', dur=7.0, **P, music='intro', flip=PL('A UMBRELLA?', 'AN UMBRELLA!'),
        flip_k=ramp(0.6, 2.4), sfx=[(0.6, 'flap')], cam=move((540, 1000, 1.0), (540, 1060, 1.06)),
        props_back=back(), props_front=[RAIN],
        actors=[rumi(at=(300, 1872), hold='wallet', expr='curious', look=(0.6, -0.8)),
                bittu(at=(560, 1885), hold='whistle', prop=HAND_UMBRELLA, expr='curious', look=(0.5, -0.8)),
                myna(at=TOWER, look=(0.5, 0.3))])

# ================================================================ 3. word by word
EP.shot('myna_lands', lines=['m1'], pre=1.6, post=0.4, **P, music='playful', flip=PL('A UMBRELLA?', 'AN UMBRELLA!'),
        cam=move((620, 860, 1.05), (800, 700, 1.4)), props_back=back(), props_front=[RAIN],
        actors=[Actor('myna', 'fly', at=TOWER, to=FLIP_TOP, move=(0.1, 1.4), scale=0.55,
                      flap=lambda tl, d: 1.0 if tl < 1.45 else (0.8 if tl < 2.2 else 0.0),   # lands and shakes off the rain
                      wing_up=lambda tl, d: 0.7 if T('m1', 3.0) < tl else 0.0, specs=after('m1', 0, 1, 2.0))])
FV, SV = flips(PL('A UMBRELLA?', 'AN UMBRELLA!'), ('m2', -0.2, False, PL('A  E  I  O  U')))
EP.shot('vowels', sub='low', lines=['m2'], pre=0.9, post=0.6, **P, **FV, flip_head='VOWELS', sfx=SV,
        cam=move(FLIP_CU, (800, 700, 2.05)), props_back=back(), props_front=[RAIN],
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m2', 0.3, 0.8, 3.0))])
EP.shot('unstuck', lines=['r3', 'b4', 'm3'], pre=0.3, post=0.6, **P, flip=PL('A  E  I  O  U'), flip_head='VOWELS',
        cam=move((620, 1180, 1.05), (640, 1120, 1.12)), props_back=back(), props_front=[RAIN],
        sfx=[(at('b4', 0.2), 'ting')],
        actors=[rumi(at=(300, 1872), hold='wallet', arms=pick('r3', 'chin', 'point_up', 0.6), expr=pick('r3', 'thinking', 'joy', 0.6),
                     look=(0.6, -0.9)),
                bittu(at=(560, 1885), hold='whistle', prop=HAND_UMBRELLA, arms=pick('b4', 'down', 'cheer'), wave=1.0,
                      expr=pick('b4', 'curious', 'joy'), look=(0.6, -0.9),
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 5)) if T('b4', 1.0) < tl < T('m3') else 0),
                myna(specs=1.0, look=(-0.7, 0.7), wing_up=during('m3', 0.9))])
# -- Point and say: each one lands on Flippy as it is said
PNS = [PL('A GOAT'), PL('A GOAT', 'AN ENGINE'), PL('A GOAT', 'AN ENGINE', 'A TICKET'),
       PL('A GOAT', 'AN ENGINE', 'AN ORANGE', 'A TICKET')]
FP, SP = flips(PL('POINT AND SAY!'), ('b5', 0.1, True, PNS[0]), ('r4', 0.6, False, PNS[1]), ('b6', 0.1, True, PNS[2]),
               ('r5', 0.1, True, PNS[3]))
TIFFIN_OPEN = lambda tl, d: smooth((tl - T('r5', -0.8)) / 0.5)
EP.shot('point_say', lines=['b5', 'r4', 'b6', 'r5', 'b7'], pre=0.4, post=0.6, **P, **FP, flip_head='POINT AND SAY',
        sfx=SP + [(at('r5', -0.8), 'pop')],
        cam=move((560, 1260, 1.05), (560, 1300, 1.1)),
        props_back=back(), props_front=[('toy_train', 120, 1905, 0.5, dict(words=('', ''), coaches=2, van_dot=False)),
                                        ('tiffin', 700, 1905, 0.5, dict(open=TIFFIN_OPEN)),
                                        ('eng07_orange', 700, 1805, 0.55, dict(show=lambda tl, d: tl > T('r5', -0.5))),
                                        RAIN],
        actors=[chompu(at=(1000, 1720), scale=0.66, face=-1, eye=0.9, look=(-1, 0)),
                rumi(at=(330, 1872), hold='wallet',
                     arms=lambda tl, d: 'point_l' if T('r4') < tl < T('b6') else ('give' if T('r5', -1.0) < tl < T('b7') else 'down'),
                     expr='joy', look=lambda tl, d: (-0.6, 0.5) if tl < T('b6') else (0.6, 0.5)),
                bittu(at=(560, 1885), hold='whistle',
                      prop=lambda tl, d: _hand_ticket if T('b6', -0.6) < tl < T('r5') else None,
                      arms=lambda tl, d: 'point_r' if tl < T('r4') else ('cheer' if T('b6', -0.6) < tl < T('r5') else
                                                                       ('chin' if tl > T('b7') else 'down')),
                      expr=lambda tl, d: 'joy' if tl < T('b7', 1.4) else 'proud', look=(0.6, 0.0),
                      jump=lambda tl, d: 0.2 * abs(math.sin(tl * 6)) if T('b7') < tl < T('b7', 1.4) else 0)])
FU, SU = flips(PNS[3], ('m4', -2.6, True, PL('AN UMBRELLA', 'A BIG UMBRELLA')))
EP.shot('enormous', lines=['a2', 'm4'], pre=0.3, post=0.6, **P, **FU, flip_head='THE NEXT WORD', sfx=SU,
        cam=glide((820, 1420, 1.45), (800, 700, 1.95), 'a2', 0.3, 1.2, end=True), props_back=back(),
        props_front=[SUITCASE, RAIN],
        actors=[aunty(arms=pick('a2', 'down', ((0.12, 0.08), (1.1, -0.9))), expr='proud', look=(0.2, -0.3)),
                myna(specs=1.0, look=(0, 0.6), wing_up=pick('m4', 0.3, 0.9, 1.6))])
EP.shot('next_word', lines=['r6'], pre=0.3, post=0.5, **P, flip=PL('AN UMBRELLA', 'A BIG UMBRELLA'), flip_head='THE NEXT WORD',
        cam=move((440, 1430, 1.3), (420, 1440, 1.4)), props_back=back(), props_front=[RAIN],
        actors=[rumi(at=(300, 1872), hold='wallet', arms='point_up', expr=pick('r6', 'shock', 'joy', 1.4),
                     look=(0.7, -0.8)),
                bittu(at=(560, 1885), hold='whistle', prop=HAND_UMBRELLA, expr='curious', look=(-0.6, -0.3))])
# -- an hour, a uniform
EP.shot('an_hour', lines=['n1'], pre=0.4, post=0.4, **P, flip=PL('AN UMBRELLA', 'A BIG UMBRELLA'), flip_head='THE NEXT WORD',
        cam=move((320, 1300, 1.3), (360, 1380, 1.3)), props_back=back(), props_front=[RAIN],
        actors=[Actor('nanu', 'walk', at=(225, 1560), to=(330, 1860), move=(0.0, 1.6), scale=1.0, expr='kind', look=(0.5, -0.1)),
                rumi(at=(600, 1872), hold='wallet', expr='curious', look=(-0.8, -0.3), turn=-0.3)])
EP.shot('a_hour', lines=['b8', 'm5'], pre=0.3, post=0.5, **P, flip=PL('AN UMBRELLA', 'A BIG UMBRELLA'), flip_head='THE NEXT WORD',
        cam=move((440, 1400, 1.2), (460, 1380, 1.25)), props_back=back(), props_front=[RAIN],
        actors=[nanu(at=(240, 1860), expr=pick('m5', 'curious', 'smug'), look=(0.6, -0.1)),
                bittu(at=(540, 1885), hold='whistle', prop=HAND_UMBRELLA, arms=pick('b8', 'down', 'point_l'), expr='smug',
                      look=(-0.7, -0.4), turn=-0.3),
                myna(look=(-0.6, 0.6), specs=1.0)])
EP.shot('hiding', lines=['b9'], pre=0.3, post=0.6, **P, flip=PL('AN UMBRELLA', 'A BIG UMBRELLA'), flip_head='THE NEXT WORD',
        cam=move((560, 1500, 1.6), (560, 1480, 1.85)), props_back=back(), props_front=[RAIN],
        actors=[bittu(at=(560, 1885), hold='whistle', prop=HAND_UMBRELLA, arms=pick('b9', 'chin', 'up', 2.0),
                      expr=pick('b9', 'thinking', 'shock', 2.0), look=(0.0, -0.6),
                      jump=lambda tl, d: 0.3 if T('b9', 2.0) < tl < T('b9', 2.5) else 0)])
FH, SH = flips(PL('AN UMBRELLA', 'A BIG UMBRELLA'), ('m6', 1.6, False, PL('AN HOUR')))
EP.shot('silent_h', sub='low', lines=['m6'], pre=0.3, post=0.6, **P, **FH, flip_head='LISTEN!', sfx=SH,
        cam=move(FLIP_CU, (800, 700, 2.05)), props_back=back(), props_front=[RAIN],
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m6', 0.3, 0.9, 4.0))])
EP.shot('uniform', lines=['b10', 'm7', 'b11'], pre=0.3, post=0.5, **P, flip=PL('AN HOUR'), flip_head='LISTEN!',
        cam=move((420, 1380, 1.2), (440, 1400, 1.3)), props_back=back(), props_front=[RAIN],
        actors=[nanu(at=(240, 1860), arms=pick('b10', 'down', 'hips'), expr=pick('b10', 'kind', 'smug'), look=(0.6, -0.1)),
                bittu(at=(540, 1885), hold='whistle', prop=HAND_UMBRELLA, arms=pick('b11', 'point_l', 'chin'),
                      expr=pick('b11', 'joy', 'thinking'), look=(-0.7, -0.4), turn=-0.2),
                myna(look=(-0.6, 0.6), specs=1.0)])
FN, SN = flips(PL('AN HOUR'), ('m8', -0.6, True, PL('AN HOUR', 'A UNIFORM')))
EP.shot('y_sound', sub='low', lines=['m8'], pre=0.3, post=0.8, **P, **FN, flip_head='LISTEN!', sfx=SN,
        cam=move(FLIP_CU, (800, 700, 2.05)), props_back=back(), props_front=[RAIN],
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.7)])
EP.shot('notices', lines=['a3', 'n2'], pre=0.3, post=0.5, **P, flip=PL('AN HOUR', 'A UNIFORM'), flip_head='LISTEN!',
        cam=move((560, 1360, 1.05), (560, 1380, 1.1)), props_back=back(), props_front=[SUITCASE, RAIN],
        actors=[nanu(at=(240, 1860), expr=pick('n2', 'kind', 'smug'), look=(0.6, -0.2)),
                aunty(arms=pick('a3', 'shrug', 'hips', 2.6), expr=pick('a3', 'worried', 'smug', 2.6), look=(-0.5, -0.2))])
# -- the
FT, ST = flips(PL('AN HOUR', 'A UNIFORM'), ('m10', -0.2, False, PL('A TRAIN', 'THE 9:15 TRAIN')))
EP.shot('the', lines=['r7', 'm9'], pre=0.3, post=0.5, **P, flip=PL('AN HOUR', 'A UNIFORM'), flip_head='A, AN, THE',
        cam=glide((440, 1420, 1.3), (760, 1460, 1.4), 'r7', 0.2, 1.0, end=True), props_back=back(), props_front=[RAIN],
        actors=[rumi(at=(320, 1872), hold='wallet', arms=pick('r7', 'chin', 'down', 0.3, end=True), expr='curious', look=(0.7, -0.8)),
                bittu(at=(720, 1885), hold='whistle', prop=HAND_UMBRELLA, arms=pick('m9', 'down', 'cheer', -2.5, end=True),
                      expr='happy', look=(-0.4, -0.6))])
EP.shot('our_train', sub='low', lines=['m10'], pre=0.3, post=0.6, **P, **FT, flip_head='A, AN, THE', sfx=ST,
        cam=move(FLIP_CU, (800, 700, 2.05)), props_back=back(), props_front=[RAIN],
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.6)])
EP.shot('wallet', lines=['r8'], pre=0.3, post=0.9, **P, flip=PL('A TRAIN', 'THE 9:15 TRAIN'), flip_head='A, AN, THE',
        cam=move((380, 1300, 1.05), (420, 1440, 1.35)), props_back=back(), props_front=[RAIN],
        sfx=[(at('r8', -1.2, end=True), 'pop'), (at('r8', -1.0, end=True), 'ting')],
        actors=[rumi(at=(320, 1872), hold='wallet', arms=pick('r8', 'point_up', 'give', -2.0, end=True), expr='joy',
                     look=pick('r8', (-0.6, -0.9), (0.5, 0.2), -2.0, end=True))])
WRITTEN = lambda tl, d: 1.0 if tl > 1.8 else 0.0
EP.shot('fix_notice', dur=3.4, **P, flip=PL('A TRAIN', 'THE 9:15 TRAIN'), flip_head='A, AN, THE',
        cam=move((830, 1360, 2.3), (820, 1350, 2.4)), sfx=[(0.4, 'chalk'), (1.8, 'ting')],
        props_back=[STAND, notice(show=lambda tl, d: tl <= 1.8), notice(FIXED, show=lambda tl, d: tl > 1.8)],
        props_front=[RAIN],
        actors=[rumi(at=(540, 1872), arms='point_up', expr='happy', look=(0.6, -0.9), turn=0.5)])
FIXD = notice(FIXED)

# ================================================================ 4. the twist
EP.shot('reannounce', lines=['b12'], pre=0.3, post=0.3, **P, music='calm', flip=PL('A TRAIN', 'THE 9:15 TRAIN'),
        flip_head='A, AN, THE', cam=move((620, 1400, 1.25), (660, 1420, 1.35)), sfx=[(0.1, 'toot')],
        props_back=back(FIXD), props_front=[SUITCASE, RAIN],
        actors=[bittu(at=(560, 1885), hold='whistle', prop=HAND_UMBRELLA, arms='cheer', expr='proud', look=(0.6, -0.5)),
                aunty(expr=pick('b12', 'neutral', 'curious', 2.0), look=(-0.6, -0.1))])
OPENED = lambda tl, d: smooth((tl - T('n3', 0.3, end=True)) / 0.4)
EP.shot('the_umbrella', lines=['a4', 'n3'], pre=0.2, post=1.0, **P, music='playful', flip=BOARD,
        cam=move((680, 1400, 1.2), (640, 1300, 1.05)), props_back=back(FIXD),
        sfx=[(at('n3', 0.3, end=True), 'whoosh')],
        props_front=[SUITCASE, ('umbrella', 690, 1560, 1.0, dict(open=OPENED, show=lambda tl, d: tl > T('a4', 2.0))), RAIN],
        actors=[bittu(at=(470, 1885), hold='whistle', prop=lambda tl, d: _hand_umbrella if tl < T('a4', 2.0) else None,
                      expr=pick('a4', 'proud', 'shock', 2.0), look=(0.7, -0.4), arms=pick('a4', 'cheer', 'shrug', 2.0)),
                aunty(at=(760, 1850), arms=pick('a4', 'shrug', ((0.12, 0.08), (1.4, -1.0)), 2.0), expr=pick('a4', 'shock', 'joy', 1.4),
                      look=(-0.6, -0.3), jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if T('a4', 2.0) < tl < T('a4', 0, end=True) else 0),
                nanu(at=(240, 1860), expr=pick('n3', 'kind', 'smug'), look=(0.7, -0.1))])
# everyone squeezes under the open umbrella; Bittu is left out in the rain; Chompu takes the last dry spot
UMB = ('umbrella', 560, 1440, 1.75, dict(open=1.0))
DRY = (560 - 400, 560 + 400, 760)
SQUEEZE = dict(props_back=back(FIXD, UMB), cam=move((560, 1300, 1.0), (560, 1340, 1.05)))
EP.shot('squeeze', lines=['b13'], pre=0.4, post=1.6, **P, flip=BOARD, **SQUEEZE,
        sfx=[(at('b13', 0.3, end=True), 'footsteps'), (at('b13', 1.0, end=True), 'bleat')],
        props_front=[('suitcase', 800, 1858, 0.6), ('eng07_rain', 0, 0, 1.0, dict(dry=DRY))],
        actors=[rumi(at=(230, 1872), scale=1.0, hold='wallet', expr='happy', look=(0.5, -0.3)),
                nanu(at=(400, 1860), scale=0.95, expr='kind', look=(0.6, -0.2)),
                aunty(at=(590, 1850), scale=0.95, arms=((0.12, 0.08), (2.75, -0.15)), expr='joy', look=(-0.3, -0.3)),
                Actor('chompu', 'walk', at=(1250, 1760), to=(940, 1760), move=Later(lambda: (T('b13', 0.1, end=True), T('b13', 1.0, end=True))),
                      scale=0.62),
                bittu(at=(1010, 1885), scale=1.05, hold='whistle', arms=pick('b13', 'cheer', 'down', -2.4, end=True),
                      expr=pick('b13', 'proud', 'worried', -2.4, end=True), look=(-0.7, -0.4),
                      sweat=after('b13', 0, 1, -2.4, 1.0, end=True)),
                myna(at=(560, 905), scale=0.5, look=(0.4, 0.6))])
EP.shot('dry_spot', lines=['m11'], pre=0.3, post=0.6, **P, flip=BOARD, **SQUEEZE,
        props_front=[('suitcase', 800, 1858, 0.6), ('eng07_rain', 0, 0, 1.0, dict(dry=DRY))],
        actors=[rumi(at=(230, 1872), scale=1.0, hold='wallet', expr='happy', look=(0.5, -0.3)),
                nanu(at=(400, 1860), scale=0.95, expr='smug', look=(0.6, -0.2)),
                aunty(at=(590, 1850), scale=0.95, arms=((0.12, 0.08), (2.75, -0.15)), expr='happy', look=(0.3, -0.3)),
                chompu(at=(940, 1760), scale=0.62, face=-1, eye=0.5, look=(-1, 0)),
                bittu(at=(1010, 1885), scale=1.05, hold='whistle', arms='hips', expr='tense', look=(-0.7, -0.4), sweat=1.0),
                myna(at=(560, 905), scale=0.5, look=(0.3, 0.6), wing_up=0.5, specs=1.0)])
EP.shot('eat_notice', dur=3.2, **P, flip=BOARD, cam=move(NOTICE_CU, (840, 1380, 2.5)),
        sfx=[(0.5, 'chew'), (1.6, 'chew')],
        props_back=[STAND, notice(FIXED, show=lambda tl, d: tl < 1.6),
                    dict_show(EMPTY, lambda tl, d: tl >= 1.6)],
        props_front=[RAIN],
        actors=[chompu(at=(1075, 1610), chew=1.0, head_down=-0.2, paper=lambda tl, d: 0.8 if tl > 1.6 else 0.0, eye=0.6)])
EP.shot('no_notice', lines=['r9'], pre=0.3, post=0.8, **P, flip=BOARD, **dict(SQUEEZE, props_back=back(EMPTY, UMB)),
        props_front=[('suitcase', 800, 1858, 0.6), ('eng07_rain', 0, 0, 1.0, dict(dry=DRY))],
        actors=[rumi(at=(230, 1872), scale=1.0, hold='wallet', arms='hips', expr='smug', look=(0.8, -0.1)),
                nanu(at=(400, 1860), scale=0.95, expr='kind', look=(0.6, -0.2)),
                aunty(at=(590, 1850), scale=0.95, arms=((0.12, 0.08), (2.75, -0.15)), expr='happy', look=(0.3, -0.3)),
                chompu(at=(940, 1760), scale=0.62, face=-1, chew=1.0, paper=0.6, eye=0.5),
                bittu(at=(1010, 1885), scale=1.05, hold='whistle', expr='worried', look=(-0.7, -0.4), sweat=1.0),
                myna(at=(560, 905), scale=0.5, look=(-0.5, 0.6), specs=1.0)])

# ================================================================ 5. ticket words
TIX = ['VOWELS', 'AN', 'THE']
EP.shot('tickets', dur=3.2, **P, flip=BOARD, fade=True, music='wise', props_back=back(EMPTY),
        cam=move((240, 1080, 2.0), (250, 1110, 2.2)), sfx=[(0.4 + 0.8 * i, 'click') for i in range(3)],
        props_front=[('ticket', 225, (lambda i: lambda tl, d: lerp(1080, 1180 + 62 * i, smooth((tl - 0.4 - 0.8 * i) / 0.5)))(i),
                      0.42, dict(word=w, ang=-0.04 + 0.04 * i, a=(lambda i: lambda tl, d: smooth((tl - 0.4 - 0.8 * i) / 0.25))(i)))
                     for i, w in enumerate(TIX)] + [RAIN])
TW = lambda tl, d: (PL('VOWELS', 'A  E  I  O  U') if tl < T('tw2') else PL('AN') if tl < T('tw3') else PL('THE'))
TWK = lambda tl, d: smooth((tl - (T('tw1', 1.0) if tl < T('tw2') else T('tw2', 0.1) if tl < T('tw3') else T('tw3', 0.1))) / 0.9)
EP.shot('ticket_words', sub='low', lines=['tw1', 'tw2', 'tw3'], pre=0.4, post=1.0, **P, flip=TW, flip_k=TWK,
        flip_head='TICKET WORDS', props_front=[RAIN],
        sfx=[(at('tw1', 1.0), 'flap'), (at('tw2', 0.1), 'flap'), (at('tw3', 0.1), 'flap')],
        cam=move(FLIP_CU, (800, 700, 2.0)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.4)])

# ================================================================ 6. try it at home
EP.shot('at_home', lines=['r10', 'b14', 'r11', 'b15'], pre=0.4, post=1.2, **P, music='playful',
        flip=PL('A SPOON', 'AN EGG', 'A PILLOW', 'AN HOUR'), flip_head='AT HOME',
        cam=move((540, 1420, 1.2), (560, 1460, 1.28)), props_front=[RAIN],
        sfx=[(at('b14', 0.2), 'ting'), (at('b15', 0.2), 'pop')],
        actors=[rumi(at=(250, 1640), scale=1.0, hold='wallet',
                     arms=lambda tl, d: 'point_up' if T('r10', -3.4, end=True) < tl < T('b14') else ('hips' if tl > T('r11') else 'give'),
                     expr=pick('r11', 'joy', 'smug'), look=(0.6, 0.4)),
                bittu(at=(560, 1650), scale=1.0, hold='whistle', arms=pick('b14', 'down', 'cheer'), wave=1.0,
                      expr=lambda tl, d: 'joy' if tl < T('r11') else ('worried' if tl < T('b15', 0.6) else 'joy'), look=(-0.5, 0.2),
                      jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if T('b14') < tl < T('r11') or tl > T('b15', 1.0) else 0),
                chompu(at=(1000, 1720), scale=0.6, face=-1, look=(-1, 0.3), eye=0.8)])

# ================================================================ 7. end
EP.shot('end', lines=['m12a', 'm12b'], pre=0.8, post=3.0, set='endcard', tod='morning', music='wise', notice_on=False,
        flip=PL('LISTEN,', 'DON\'T LOOK'), flip_head='SHABDPUR JN.', sfx=[(0.4, 'flap')],
        cam=move((540, 1000, 1.0), (540, 980, 1.05)),
        actors=[myna(at=(540, 1500), scale=0.75, specs=1.0, look=(0, 0.2))])
