"""The Ways of English, Season 1, Episode 9: Let's Eat, Nanu! (punctuation: comma, question mark, exclamation mark).
Script: /mnt/project-files/waysofwise-english/s1e09-lets-eat-nanu.md"""
import math
import cairo
from eng.engine import *
import eng.extras  # registers poster/umbrella/tiffin/ticket
from eng.sets import PROPS
from eng.art import setc, ellipse, fill_stroke, LINE
from eng import scisets

EP = Episode(
    id='eng09', title="Let's Eat, Nanu!", subtitle='The Ways of English · Episode 9',
    nugget="Phew! One tiny comma saved Nanu from lunch.",
    nugget_sub="Comma: a short pause, in a list and before a name. Question mark: asks. Exclamation mark: a big feeling.",
    source='', tod='morning', rain=False, seed=63,
    # From the script's end card and fact checks: Santoor Grade 5 "What a Tank!" (exclamatory sentences) and
    # "Glass Bangles" (comma, question mark, full stop); the Grade 4 line names the book and the skill only.
    quotes=[("Class 4 English · Santoor", "Asking questions, with a question mark"),
            ("Class 5 English · Santoor", "Exclamations (\"What a Tank!\") and commas (\"Glass Bangles\")")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True

EP.lines([
    # 1 cold open
    ('r1', 'rumi', "[kind]Bittu, lunch is ready. Call Nanu. I wrote it down for you."),
    ('b1', 'bittu', "[announce]Attention please! Attention please! LET'S EAT NANU!"),
    ('a1', 'aunty', "[shock]Eat the station master? [worried]Then who will sell the tickets?"),
    ('n1', 'nanu', "[sarcastic]I am not on today's menu, Bittu."),
    ('r2', 'rumi', "[surprised]Bittu, I didn't write that! [question]Where's my comma?"),
    # 2 attention please
    ('b2', 'bittu', "[excited]Attention please! Today's question is arriving on platform number one!"),
    ('r3', 'rumi', "[curious]How can one tiny mark change a whole sentence? [question]And what are all those little marks for?"),
    # 3 word by word
    ('m1', 'myna', "[sarcastic]Ahem! Eating your own Nanu? On my platform? Shocking manners."),
    ('b3', 'bittu', "[worried]I only read what was on the card!"),
    ('m2', 'myna', "[kind]And you read it perfectly, Bittu. The card was missing something. [teacher]These little marks are called punctuation. They tell us how to read. Ahem! Chalo, word by word!"),
    ('m3', 'myna', "[question]Read it. Who is having lunch?"),
    ('r4', 'rumi', "[thinking]It sounds like... somebody is going to eat Nanu."),
    ('m4', 'myna', "[sure]Now read it again, with a little pause where the comma sits."),
    ('b4', 'bittu', "[thinking]Let's eat... [joy]Nanu! Oh! Now I'm talking TO Nanu! I'm calling him for lunch!"),
    ('m5', 'myna', "[proud]Exactly. When you talk to someone and say their name, put a comma before the name. [teacher]A comma is a short pause, like a train slowing down at a tiny halt, then going on."),
    ('n2', 'nanu', "[sarcastic]Thank you, comma. I owe you a cup of tea."),
    ('r5', 'rumi', "[joy]Ooh, new word! \"Comma.\" Into the wallet!"),
    ('m6', 'myna', "[sure]A comma has another job too. It sits between the things in a list. Rumi, what's in the tiffin?"),
    ('r6', 'rumi', "[sure]Roti, dal, rice and pickle."),
    ('m7', 'myna', "[kind]A comma after each thing, and \"and\" before the last one. Without commas, it's one very strange dish."),
    ('b5', 'bittu', "[thinking]Roti-dal-rice-and-pickle. [joy]Actually, that sounds tasty."),
    ('m8', 'myna', "[smug]Next mark. Bittu, ask Nanu something."),
    ('b6', 'bittu', "[question]Nanu, is the train late?"),
    ('m9', 'myna', "[sure]A sentence that asks ends with a question mark. See the curly hook on top? It's waiting to catch an answer."),
    ('n3', 'nanu', "[sarcastic]And the answer is always yes."),
    ('m10', 'myna', "[excited]Last mark. Somebody, give me a big feeling!"),
    ('a2', 'aunty', "[disappointed]Oh no! My samosa!"),
    ('m11', 'myna', "[joy]That's it! Surprise, joy, fear, a loud call. [teacher]A big feeling gets an exclamation mark: a straight line with a dot under it, like somebody jumping up and down."),
    ('r7', 'rumi', "[curious]Can the same words get different marks?"),
    ('m12', 'myna', "[question]Bittu, read both."),
    ('b7', 'bittu', "[neutral]It is here. [excited]It is HERE!"),
    ('m13', 'myna', "[smug]The same words. The marks tell you how to say them."),
    ('b8', 'bittu', "[announce]Attention please! Let's eat, Nanu!"),
    ('n4', 'nanu', "[joy]Now THAT is an announcement I like."),
    ('a3', 'aunty', "[joy]Oh! He's eating the lunch! He's not being the lunch!"),
    # 4 the twist
    ('n5', 'nanu', "[kind]Arre, don't look so sad. Let's eat, Chompu."),
    ('m14', 'myna', "[proud]Did you hear that little pause before her name? A spoken comma! Nanu is talking to Chompu. She's invited."),
    ('b9', 'bittu', "[excited]Attention please! Chompu is coming to lunch!"),
    ('r8', 'rumi', "[shock]Chompu! The food goes ON the plate!"),
    ('b10', 'bittu', "[shock]Didi! She ate the comma again!"),
    ('m15', 'myna', "[sarcastic]Ahem! That goat keeps eating the one mark that keeps everybody safe."),
    ('n6', 'nanu', "[smug]There. A comma too big for any goat."),
    # 5 ticket words
    ('tw1', 'myna', "[teacher]Ticket Words! Comma: a short pause. It goes between the things in a list, and before the name of the person you are talking to."),
    ('tw2', 'myna', "[teacher]Question mark: it ends a sentence that asks."),
    ('tw3', 'myna', "[teacher]Exclamation mark: it ends a sentence with a big feeling, like surprise or joy."),
    # 6 try it at home
    ('r9', 'rumi', "[excited]Make three cards: a full stop, a question mark and an exclamation mark. Say a sentence, like \"We are going to the park\", and hold up a card. [joy]With the exclamation mark, say it with a big feeling! [sure]With the question mark, turn it into a question: \"Are we going to the park?\""),
    ('b11', 'bittu', "[joy]And at dinner time, write a card: \"Let's eat, Papa!\" Don't forget the comma!"),
    ('n7', 'nanu', "[sarcastic]Papa will thank you."),
    # 7 end
    ('m16a', 'myna', "[sure]One tiny comma can save your Nanu."),
    ('m16b', 'myna', "[kind]Mind your words, and your words will mind you. [sure]This was The Ways of English."),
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


# ---- small props for this episode: Rumi's lunch card, paper plates, Aunty's samosa, Nanu's giant comma
INK, RED = '#22304a', '#c8302a'


def _card(ctx, x, y, sc, t=0.0, comma=1.0, bite=0.0, red=0.0, ang=0.0):
    """Rumi's paper card 'Let's eat, Nanu!' centred on x, y. comma 0..1 shows the comma; bite 0..1 a goat bite
    out of the top edge just above it; red > 0 draws the comma back in big red pencil."""
    s = sc
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.push_group()
    w, h = 230 * s, 110 * s
    ctx.rectangle(-w / 2, -h / 2, w, h)
    fill_stroke(ctx, '#fbf6e6', 3 * s, LINE)
    size = 36 * s
    x0 = -w / 2 + 16 * s
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    a_w = ctx.text_extents("Let's eat").x_advance
    scisets._text(ctx, "Let's eat", x0, 12 * s, size, INK, font='Kalam', anchor='l', weight=cairo.FONT_WEIGHT_BOLD)
    cx = x0 + a_w + 2 * s
    if red > 0:
        scisets._text(ctx, ',', cx + 6 * s, 14 * s, size * 1.9, RED, font='Kalam', anchor='l', weight=cairo.FONT_WEIGHT_BOLD)
    elif comma > 0.01:
        scisets._text(ctx, ',', cx, 12 * s, size, hexc(INK, comma), font='Kalam', anchor='l', weight=cairo.FONT_WEIGHT_BOLD)
    scisets._text(ctx, 'Nanu!', cx + 22 * s, 12 * s, size, INK, font='Kalam', anchor='l', weight=cairo.FONT_WEIGHT_BOLD)
    if bite > 0.01:   # a round bite out of the card's bottom edge, under the comma
        ctx.set_operator(cairo.OPERATOR_CLEAR)
        for k, dx in enumerate((-10, 8)):
            ellipse(ctx, cx + dx * s, h / 2, 20 * s * bite, 26 * s * bite)
            ctx.fill()
        ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.pop_group_to_source()
    ctx.paint()
    ctx.restore()


def _plate(ctx, x, y, sc, t=0.0, food=1.0, bitten=0.0):
    """A paper plate seen from the front-top (centre x, y), with a roti and a little dal."""
    s = sc
    if bitten >= 0.99:
        return
    ctx.save()
    ctx.translate(x, y)
    ellipse(ctx, 0, 0, 62 * s, 22 * s)
    fill_stroke(ctx, '#ffffff', 3 * s, LINE)
    if food > 0.01:
        ellipse(ctx, -14 * s, -4 * s, 30 * s, 11 * s)
        fill_stroke(ctx, '#e8c27a', 2.5 * s, LINE)
        ellipse(ctx, 24 * s, -2 * s, 14 * s, 7 * s)
        fill_stroke(ctx, '#e0a02a', 2.5 * s, LINE)
    ctx.restore()


def _samosa(ctx, x, y, sc, t=0.0, bag=1.0):
    """Aunty's samosa on the floor in its little paper bag (bottom centre x, y)."""
    s = sc
    if bag > 0.01:
        ctx.rectangle(x - 40 * s, y - 50 * s, 80 * s, 50 * s)
        fill_stroke(ctx, '#d8c49c', 3 * s, LINE)
    ctx.move_to(x - 34 * s, y - 40 * s)
    ctx.line_to(x + 34 * s, y - 40 * s)
    ctx.line_to(x, y - 96 * s)
    ctx.close_path()
    fill_stroke(ctx, '#e3a447', 3 * s, LINE)


def _big_comma(ctx, x, y, sc, t=0.0, a=1.0):
    """Nanu's huge pencil comma on the front of the tiffin (centre x, y)."""
    if a <= 0.01:
        return
    scisets._text(ctx, ',', x, y + 40 * sc, 190 * sc, hexc(RED, a), font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)


PROPS['eng09_card'] = _card
PROPS['eng09_plate'] = _plate
PROPS['eng09_samosa'] = _samosa
PROPS['eng09_comma'] = _big_comma

# ---- places on the platform
RUMI_AT, BITTU_AT, AUNTY_AT, NANU_AT = (270, 1872), (540, 1885), (860, 1850), (330, 1860)
FLIP_TOP = (930, 514)
TOWER = (250, 578)
P = dict(set='platform', tod='morning', clock=(1, 0), notice_on=False)   # no notice today: the bench holds the tiffin
KIDS = (430, 1450, 1.35)
FLIP_CU = (800, 690, 1.95)
TIFFIN_AT = (720, 1585, 1.0)          # on the green bench
TIFFIN_TOP = (720, 1360)              # Myna Ma'am perched on the tiffin's handle
TIFFIN = ('tiffin', *TIFFIN_AT)
BENCH_CU = (760, 1430, 1.7)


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


def chompu(at=(1000, 1880), scale=0.72, face=-1, **kw):
    return Actor('chompu', 'stand', at=at, scale=scale, face=face, **kw)


def card_on(who_at, sc=1.15, **k):
    """Rumi's card held in front of Bittu's chest (Bittu with arms='book')."""
    return ('eng09_card', who_at[0] + 12, who_at[1] - 248 * sc / 1.15, sc * 0.95, k)


SUITCASE = ('suitcase', 1060, 1858, 0.7)
ROW = lambda *r: tuple(r)
LUNCH = ROW('LUNCH TIME', 'NEXT TRAIN 2:30')

# ================================================================ 1. cold open
EP.shot('open', dur=4.6, **P, flip=LUNCH, music='calm', props_back=[TIFFIN],
        cam=move((540, 1000, 1.0), (640, 1350, 1.2)), sfx=[(0.3, 'birds'), (2.2, 'birds')],
        actors=[nanu(at=(240, 1700), scale=0.9, arms='book', expr='neutral', look=(-0.4, 0.3)),
                rumi(at=(560, 1872), arms='give', expr='happy', look=(0.6, -0.2), hold='wallet')])
EP.shot('lunch_card', lines=['r1'], pre=0.3, post=0.6, **P, flip=LUNCH, props_back=[TIFFIN],
        cam=move((640, 1450, 1.25), (600, 1470, 1.35)),
        props_front=[('eng09_card', lambda tl, d: lerp(560, 482, smooth((tl - T('r1', 0.4, end=True)) / 0.5)), 1610, 1.05,
                      dict())],
        actors=[rumi(at=(700, 1872), arms='give', expr='kind', look=(-0.7, 0.1)),
                bittu(at=(470, 1885), arms=pick('r1', 'down', 'book', 0.4, end=True), expr='happy', look=(0.6, -0.2))])
EP.shot('nibble', dur=3.0, **P, flip=LUNCH, cam=move((520, 1560, 2.0), (500, 1580, 2.3)),
        props_front=[card_on((470, 1885), bite=lambda tl, d: smooth((tl - 1.0) / 0.4),
                             comma=lambda tl, d: 1.0 if tl < 1.2 else 0.0)],
        sfx=[(0.6, 'chew'), (1.2, 'pop')],
        actors=[bittu(at=(470, 1885), arms='book', expr='proud', look=(0.0, -0.6)),
                chompu(at=(700, 1880), scale=0.72, face=-1, chew=1.0, head_down=-0.3,
                       paper=lambda tl, d: 0.4 if tl > 1.2 else 0.0)])
EP.shot('eat_nanu', lines=['b1'], pre=0.3, post=1.6, **P, flip=LUNCH, music='playful', props_back=[TIFFIN],
        props_front=[card_on((470, 1885), comma=0.0, bite=1.0), SUITCASE], sfx=[(0.1, 'toot'), (at('b1', 0.3, end=True), 'thud')],
        cam=move((560, 1420, 1.15), (640, 1420, 1.2)),
        actors=[bittu(at=(470, 1885), arms='book', expr='proud', look=(0.0, -0.4), lean=lambda tl, d: 0.04 * math.sin(tl * 5)),
                aunty(at=(960, 1850), arms=pick('b1', 'give', 'up', 0.2, end=True), expr=pick('b1', 'happy', 'shock', 0.2, end=True),
                      look=(-0.6, -0.2)),
                chompu(at=(720, 1880), scale=0.7, face=1, eye=0.7,
                       look=lambda tl, d: (1, 0) if tl > T('b1', 0.4, end=True) else (0, 0))])
EP.shot('slow_look', dur=2.2, **P, flip=LUNCH, cam=move((640, 1520, 1.7), (660, 1540, 1.85)),
        actors=[chompu(at=(780, 1880), scale=0.7, face=-1, eye=lambda tl, d: 0.55, look=(-1, -0.3)),
                nanu(at=(500, 1860), arms='book', expr='tense', look=(0.6, 0.6))])
EP.shot('menu', lines=['a1', 'n1'], pre=0.2, post=0.5, **P, flip=LUNCH, props_front=[SUITCASE, ('eng09_samosa', 880, 1880, 0.8)],
        sfx=[(0.1, 'pop')], cam=move((640, 1400, 1.15), (560, 1420, 1.25)),
        actors=[aunty(at=(960, 1850), arms=pick('a1', 'up', 'fan', 1.6), wave=1.0, expr=pick('a1', 'shock', 'worried', 1.6),
                      look=(-0.6, -0.2)),
                nanu(at=(380, 1860), arms=pick('n1', 'down', 'pray'), expr=pick('n1', 'tense', 'smug'), look=(0.6, -0.2))])
EP.shot('comma_gone', lines=['r2'], pre=0.3, post=1.4, **P, flip=LUNCH, props_back=[TIFFIN],
        props_front=[card_on((470, 1885), comma=0.0, bite=1.0)], sfx=[(at('r2', 0.4, end=True), 'bleat')],
        cam=move((520, 1450, 1.3), (560, 1480, 1.4)),
        actors=[rumi(at=(250, 1872), arms='point_r', expr='shock', look=(0.7, -0.1)),
                bittu(at=(470, 1885), arms='book', expr='worried', look=(-0.6, -0.4)),
                chompu(at=(760, 1880), scale=0.7, face=-1, chew=1.0, paper=0.3, bleat=bleat_at('r2', 0.4))])

# ================================================================ 2. attention please
EP.shot('question', lines=['b2', 'r3'], pre=0.4, post=0.8, **P, music='reveal', props_back=[TIFFIN],
        flip=ROW('TODAY\'S QUESTION', 'PLATFORM 1'), flip_k=ramp(0.2, 1.6), sfx=[(0.1, 'toot'), (0.2, 'flap')],
        cam=move((640, 1330, 1.12), (560, 1380, 1.22)),
        actors=[bittu(at=(860, 1512), scale=1.0, hold='whistle', arms=pick('r3', 'point_up', 'hips'), expr='proud',
                      look=(-0.6, -0.2), jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl < 1.2 else 0),
                rumi(at=(420, 1872), arms=pick('r3', 'down', 'chin'), hold='wallet', expr='curious', look=(0.4, -0.6), tilt=0.05)])
EP.shot('title', dur=6.4, **P, music='intro', props_back=[TIFFIN], flip=ROW("LET'S EAT,", 'NANU!'),
        flip_k=ramp(0.6, 2.4), sfx=[(0.6, 'flap')], cam=move((540, 1000, 1.0), (540, 1060, 1.06)),
        actors=[rumi(at=(300, 1872), hold='wallet', expr='curious', look=(0.6, -0.8)),
                bittu(at=(560, 1885), hold='whistle', expr='curious', look=(0.5, -0.8)),
                myna(at=TOWER, look=(0.5, 0.3))])

# ================================================================ 3. word by word
NOCOMMA = ROW("LET'S EAT NANU!")
COMMA = ROW("LET'S EAT, NANU!")
EP.shot('myna_lands', lines=['m1'], pre=1.8, post=0.4, **P, music='playful', props_back=[TIFFIN], flip=LUNCH,
        cam=move((560, 1000, 1.0), BENCH_CU),
        actors=[Actor('myna', 'fly', at=TOWER, to=TIFFIN_TOP, move=(0.1, 1.6), scale=0.5,
                      flap=lambda tl, d: 1.0 if tl < 1.65 else 0.0, wing_up=pick('m1', 0.0, 0.6, 2.4))])
EP.shot('missing', lines=['b3', 'm2'], pre=0.3, post=0.6, **P, props_back=[TIFFIN], flip=LUNCH,
        props_front=[card_on((470, 1885), comma=0.0, bite=1.0)], cam=move((600, 1450, 1.2), (620, 1420, 1.25)),
        actors=[bittu(at=(470, 1885), arms='book', expr=pick('m2', 'worried', 'happy'), look=(0.7, -0.6)),
                myna(at=TIFFIN_TOP, scale=0.5, specs=after('m2', 0, 1, 3.0, 0.6), look=(-0.7, 0.4),
                     wing_up=pick('m2', 0.0, 0.7, 5.0))])
EP.shot('flippy_eat', sub='low', lines=['m3', 'r4'], pre=0.5, post=0.6, **P, flip=NOCOMMA, flip_k=ramp(0.1, 1.3),
        sfx=[(0.1, 'flap')], cam=move((700, 820, 1.35), (640, 1000, 1.15)),
        actors=[myna(specs=1.0, look=(-0.4, 0.7)),
                rumi(at=(300, 1872), arms=pick('r4', 'down', 'chin'), hold='wallet', expr='thinking', look=(0.6, -0.9), tilt=0.06),
                bittu(at=(560, 1885), expr='curious', look=(0.5, -0.9))])
EP.shot('comma_in', sub='low', lines=['m4'], pre=0.9, post=0.5, **P, flip=lambda tl, d: NOCOMMA if tl < 0.4 else COMMA,
        flip_k=1.0, flip_wobble=lambda tl, d: 1.0 if 0.4 < tl < 0.9 else 0.0,
        sfx=[(0.4, 'click'), (0.45, 'thud')], cam=move((800, 690, 2.2), (800, 690, 1.95)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.5)])
EP.shot('to_nanu', lines=['b4'], pre=0.3, post=0.5, **P, flip=COMMA, cam=move((560, 1420, 1.2), (500, 1440, 1.3)),
        actors=[bittu(at=(580, 1885), arms=pick('b4', 'chin', 'point_l', 1.5), expr=pick('b4', 'thinking', 'joy', 1.5),
                      look=(-0.7, -0.2), jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl > T('b4', 1.6) else 0),
                nanu(at=(290, 1860), expr=pick('b4', 'neutral', 'happy', 2.0), look=(0.6, -0.1))])
EP.shot('halt', sub='low', lines=['m5'], pre=0.3, post=0.5, **P, flip=COMMA, flip_head='COMMA',
        cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m5', 0.6, 0.2, 4.5))])
EP.shot('tea', lines=['n2', 'r5'], pre=0.3, post=0.9, **P, flip=COMMA, flip_head='COMMA',
        cam=move((380, 1450, 1.3), (420, 1460, 1.38)), sfx=[(at('r5', 1.2), 'pop'), (at('r5', 1.4), 'ting')],
        actors=[nanu(at=(240, 1860), arms=pick('n2', 'pray', 'down', 0.0, end=True), expr='smug', look=(0.6, -0.9)),
                rumi(at=(560, 1872), hold='wallet', arms=pick('r5', 'down', 'give', 1.0), expr='joy', look=(-0.4, 0.2))])
LIST = ROW('ROTI, DAL, RICE', 'AND PICKLE.')
EP.shot('tiffin_q', lines=['m6', 'r6'], pre=0.3, post=1.0, **P, props_back=[TIFFIN],
        **flip_at('r6', COMMA, LIST, 0.1), flip_head=pick('r6', 'COMMA', 'A LIST', 0.1), sfx=[(at('r6', 0.1), 'flap')],
        cam=move((640, 1450, 1.25), (680, 1430, 1.3)),
        actors=[myna(at=TIFFIN_TOP, scale=0.5, specs=1.0, look=(-0.7, 0.4), wing_up=pick('m6', 0.0, 0.6, 3.0)),
                rumi(at=(440, 1872), arms=pick('r6', 'down', 'point_r'), expr=pick('r6', 'curious', 'happy'), look=(0.7, -0.3))])
EP.shot('list', sub='low', lines=['m7'], pre=0.3, post=0.6, **P, flip=LIST, flip_head='A LIST',
        cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.5)])
EP.shot('tasty', lines=['b5', 'm8'], pre=0.3, post=0.5, **P, flip=LIST, flip_head='A LIST', props_back=[TIFFIN],
        cam=move((600, 1440, 1.25), (640, 1420, 1.3)),
        actors=[bittu(at=(470, 1885), arms=pick('b5', 'chin', 'cheer', 2.2), wave=1.0, expr=pick('b5', 'thinking', 'joy', 2.2),
                      look=(0.6, -0.4)),
                myna(at=TIFFIN_TOP, scale=0.5, specs=1.0, look=(-0.7, 0.4), bow=pick('m8', 0.0, 0.2))])
ASK = ROW('IS THE TRAIN', 'LATE?')
EP.shot('ask', lines=['b6'], pre=0.3, post=1.0, **P, **flip_at('b6', LIST, ASK, 0.1, end=True),
        flip_head=pick('b6', 'A LIST', 'A QUESTION', 0.1, end=True), sfx=[(at('b6', 0.1, end=True), 'flap')],
        cam=move((440, 1430, 1.3), (420, 1440, 1.38)),
        actors=[bittu(at=(560, 1885), arms='point_l', expr='curious', look=(-0.7, -0.4), tilt=0.06),
                nanu(at=(240, 1860), arms='book', expr='neutral', look=(0.6, -0.1))])
EP.shot('hook', sub='low', lines=['m9'], pre=0.3, post=0.4, **P, flip=ASK, flip_head='A QUESTION',
        cam=move(FLIP_CU, (880, 740, 2.4)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m9', 0.3, 0.9, 2.5))])
EP.shot('always_yes', lines=['n3', 'm10'], pre=0.2, post=0.4, **P, flip=ASK, flip_head='A QUESTION',
        cam=move((380, 1450, 1.3), (520, 1300, 1.1)),
        actors=[nanu(at=(240, 1860), arms='hips', expr='smug', look=(0.6, -0.4)),
                bittu(at=(560, 1885), expr='happy', look=(-0.6, -0.3)),
                myna(specs=1.0, look=(-0.6, 0.6), wing_up=pick('m10', 0.0, 1.0), flap=pick('m10', 0.0, 0.3))])
EP.shot('samosa', lines=['a2'], pre=0.0, post=1.0, **P, flip=ASK, flip_head='A QUESTION',
        props_front=[SUITCASE, ('eng09_samosa', 860, 1880, 0.8, dict(bag=0.0))],
        sfx=[(0.0, 'pop'), (at('a2', 0.0, end=True), 'chew')], cam=move((860, 1500, 1.45), (840, 1520, 1.6)),
        actors=[aunty(at=(960, 1850), arms='shrug', expr='worried', look=(-0.4, 0.9)),
                chompu(at=(700, 1880), scale=0.7, face=1, chew=1.0, paper=0.6, head_down=0.3)])
EXCL = ROW('IT IS HERE.', 'IT IS HERE!')
EP.shot('big_feeling', sub='low', lines=['m11', 'r7'], pre=0.3, post=0.8, **P,
        **flip_at('r7', ROW('OH NO!', 'MY SAMOSA!'), EXCL, 0.2, end=True),
        flip_head=pick('r7', 'A BIG FEELING', 'SAME WORDS', 0.2, end=True), sfx=[(0.2, 'flap'), (at('r7', 0.2, end=True), 'flap')],
        cam=move(FLIP_CU, (800, 760, 1.6)),
        actors=[myna(specs=1.0, look=(0, 0.6), hop=lambda tl, d: (tl * 1.6) % 1.0 if T('m11', 6.5) < tl < T('m11', end=True) else 0.0,
                     wing_up=0.6),
                rumi(at=(560, 1872), hold='wallet', arms=pick('r7', 'down', 'chin'), expr='curious', look=(0.6, -0.9))])
EP.shot('read_both', lines=['m12', 'b7', 'm13'], pre=0.3, post=0.6, **P, flip=EXCL, flip_head='SAME WORDS',
        cam=move((640, 1150, 1.05), (620, 1180, 1.1)),
        actors=[bittu(at=(520, 1885), arms=pick('b7', 'down', 'cheer', 1.0), wave=1.0, expr=pick('b7', 'neutral', 'joy', 1.0),
                      look=(0.6, -0.9), jump=lambda tl, d: 0.3 * abs(math.sin(tl * 6)) if T('b7', 1.0) < tl < T('b7', end=True) else 0),
                rumi(at=(280, 1872), hold='wallet', expr='happy', look=(0.7, -0.9)),
                myna(specs=1.0, look=(-0.7, 0.7), wing_up=pick('m13', 0.0, 0.6))])
EP.shot('draw_comma', dur=3.0, **P, flip=EXCL, cam=move((520, 1560, 2.0), (500, 1580, 2.2)), sfx=[(0.5, 'chalk'), (1.8, 'ting')],
        props_front=[card_on((470, 1885), comma=0.0, bite=1.0, red=lambda tl, d: 1.0 if tl > 1.6 else 0.0)],
        actors=[bittu(at=(470, 1885), arms='book', expr='happy', look=(0.0, -0.6)),
                rumi(at=(700, 1872), arms='point_l', expr='happy', look=(-0.7, 0.4))])
EP.shot('announce', lines=['b8', 'n4', 'a3'], pre=0.3, post=0.8, **P, flip=COMMA, flip_k=ramp(0.0, 1.0), music='calm',
        props_back=[TIFFIN], props_front=[card_on((470, 1885), bite=1.0, red=1.0), SUITCASE],
        sfx=[(0.0, 'flap'), (0.2, 'toot')], cam=move((600, 1400, 1.12), (660, 1420, 1.2)),
        actors=[bittu(at=(470, 1885), arms='book', expr='proud', look=(0.0, -0.4)),
                nanu(at=(240, 1860), arms=pick('n4', 'down', 'cheer'), wave=1.0, expr='joy', look=(0.6, -0.2)),
                aunty(at=(960, 1850), arms=pick('a3', 'down', 'cheer'), wave=1.0, expr='joy', look=(-0.6, -0.2),
                      jump=lambda tl, d: 0.2 * abs(math.sin(tl * 4)) if tl > T('a3') else 0)])

# ================================================================ 4. the twist
PLATES = lambda gone=0.0, food=1.0: [('eng09_plate', 640, 1500, 0.9, dict(food=food)),
                                     ('eng09_plate', 900, 1500, 0.9, dict(bitten=gone, food=food))]
EP.shot('lunch', dur=3.6, **P, flip=COMMA, music='playful', props_back=[TIFFIN, *PLATES()],
        cam=move((640, 1350, 1.1), (680, 1400, 1.2)), sfx=[(0.6, 'pop')],
        actors=[rumi(at=(250, 1872), expr='joy', look=(0.6, -0.4)),
                bittu(at=(480, 1885), expr='joy', look=(0.6, -0.4)),
                nanu(at=(780, 1860), expr='happy', look=(-0.4, -0.3)),
                Actor('chompu', 'walk', at=(1300, 1880), to=(1010, 1880), move=(0.8, 3.0), scale=0.72, face=-1,
                      eye=0.6, look=(-1, -0.6))])
EP.shot('invite', lines=['n5', 'm14'], pre=0.3, post=0.6, **P, flip=COMMA, props_back=[TIFFIN, *PLATES()],
        cam=move((860, 1500, 1.45), (820, 1460, 1.35)),
        actors=[nanu(at=(780, 1860), arms=pick('n5', 'give', 'down', 0.0, end=True), expr='kind', look=(0.7, 0.3), turn=0.3),
                chompu(at=(1010, 1880), scale=0.72, face=-1, eye=lambda tl, d: 0.6 if tl < T('n5', 1.8) else 1.1,
                       tail=pick('n5', 0.2, 1.5, 1.8), look=(-1, -0.6)),
                myna(at=TIFFIN_TOP, scale=0.5, specs=1.0, look=(0.6, 0.5), wing_up=0.6)])
EP.shot('coming', lines=['b9'], pre=0.3, post=0.5, **P, flip=ROW('CHOMPU IS', 'COMING TO LUNCH!'), flip_k=ramp(0.2, 1.6),
        props_back=[TIFFIN, *PLATES()], sfx=[(0.1, 'toot'), (0.2, 'flap')], cam=move((560, 1380, 1.15), (540, 1400, 1.25)),
        actors=[bittu(at=(480, 1885), hold='whistle', arms='cheer', wave=1.0, expr='joy', look=(0.3, -0.4),
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 5))),
                rumi(at=(250, 1872), expr='happy', look=(0.6, -0.3))])
EP.shot('plate_gone', dur=3.2, **P, flip=ROW('CHOMPU IS', 'COMING TO LUNCH!'),
        props_back=[TIFFIN, *PLATES(gone=lambda tl, d: 1.0 if tl > 1.8 else 0.0)],
        sfx=[(0.6, 'chew'), (1.6, 'chew'), (2.4, 'gulp')], cam=move((900, 1540, 1.9), (920, 1560, 2.1)),
        actors=[chompu(at=(1010, 1700), scale=0.72, face=-1, chew=1.0, head_down=-0.2,
                       paper=lambda tl, d: 0.6 if 0.6 < tl < 2.4 else 0.0)])
EP.shot('on_plate', lines=['r8'], pre=0.2, post=0.4, **P, flip=ROW('CHOMPU IS', 'COMING TO LUNCH!'),
        props_back=[TIFFIN, *PLATES(gone=1.0)], props_front=[card_on((480, 1885), bite=1.0, red=1.0)],
        cam=move((600, 1420, 1.2), (580, 1440, 1.25)),
        actors=[rumi(at=(250, 1872), arms='up', expr='shock', look=(0.7, -0.2)),
                bittu(at=(480, 1885), arms='book', expr='shock', look=(0.6, -0.2)),
                chompu(at=(820, 1880), scale=0.72, face=-1, chew=1.0, look=(-1, -0.5))])
EP.shot('card_gone', dur=2.6, **P, flip=ROW('CHOMPU IS', 'COMING TO LUNCH!'), cam=move((580, 1600, 1.9), (580, 1620, 2.1)),
        props_front=[('eng09_card', lambda tl, d: lerp(492, 720, smooth((tl - 0.5) / 0.6)), lambda tl, d: lerp(1637, 1700, smooth((tl - 0.5) / 0.6)),
                      lambda tl, d: 1.1 * (1 - smooth((tl - 1.2) / 0.8)), dict(bite=1.0, red=1.0, ang=lambda tl, d: 0.3 * smooth((tl - 0.5) / 0.6)))],
        sfx=[(0.5, 'chew'), (1.4, 'chew'), (2.1, 'gulp')],
        actors=[bittu(at=(480, 1885), arms=lambda tl, d: 'book' if tl < 0.5 else 'shrug', expr='shock', look=(0.7, 0.2)),
                chompu(at=(820, 1880), scale=0.72, face=-1, chew=1.0, paper=lambda tl, d: 0.6 if tl > 0.6 else 0.0)])
EP.shot('again', lines=['b10', 'm15'], pre=0.2, post=0.6, **P, flip=ROW('COMMA', 'MISSING!'), flip_mood='cancelled',
        flip_k=ramp(0.1, 1.0), props_back=[TIFFIN, *PLATES(gone=1.0)], sfx=[(0.1, 'flap')],
        cam=move((600, 1420, 1.2), (660, 1420, 1.25)),
        actors=[bittu(at=(480, 1885), arms='point_r', expr='shock', look=(0.7, -0.2)),
                chompu(at=(820, 1880), scale=0.72, face=-1, chew=1.0, paper=0.3),
                myna(at=TIFFIN_TOP, scale=0.5, specs=1.0, look=(0.6, 0.5), wing_up=pick('m15', 0.0, 0.7))])
EP.shot('too_big', lines=['n6'], pre=1.8, post=1.6, **P, flip=ROW('COMMA', 'MISSING!'), flip_mood='cancelled',
        props_back=[TIFFIN, ('eng09_comma', 720, 1430, 0.8, dict(a=lambda tl, d: smooth((tl - 0.4) / 1.2)))],
        sfx=[(0.3, 'chalk'), (1.5, 'ting'), (at('n6', 0.4, end=True), 'bleat')],
        cam=move((680, 1480, 1.3), (720, 1440, 1.45)),
        actors=[nanu(at=(450, 1860), arms=pick('n6', 'point_r', 'hips', -0.3), expr='smug', look=(0.6, 0.2), turn=0.3),
                chompu(at=(980, 1880), scale=0.72, face=-1, chew=0.0, bleat=bleat_at('n6', 0.4), eye=0.6, look=(-1, -0.5))])

# ================================================================ 5. ticket words
TWR = lambda tl, d: (ROW('COMMA', ',') if tl < T('tw2') else ROW('QUESTION MARK', '?') if tl < T('tw3')
                     else ROW('EXCLAMATION', 'MARK', '!'))
TWK = lambda tl, d: smooth((tl - (T('tw1', 1.0) if tl < T('tw2') else T('tw2', 0.1) if tl < T('tw3') else T('tw3', 0.1))) / 0.9)
EP.shot('ticket_words', sub='low', lines=['tw1', 'tw2', 'tw3'], pre=0.4, post=1.0, **P, flip=TWR, flip_k=TWK,
        flip_head='TICKET WORDS', music='wise', fade=True,
        sfx=[(at('tw1', 1.0), 'flap'), (at('tw2', 0.1), 'flap'), (at('tw3', 0.1), 'flap')],
        cam=move(FLIP_CU, (800, 700, 2.0)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.4)])

# ================================================================ 6. try it at home
MARKS = lambda tl, d: [smooth((tl - T('r9', 1.0 + 1.0 * i)) / 0.3) for i in range(3)]
EP.shot('at_home', lines=['r9', 'b11', 'n7'], pre=0.4, post=1.0, **P, music='playful', flip=ROW('.  ?  !'),
        props_back=[TIFFIN, ('eng09_comma', 720, 1430, 0.8)],
        props_front=[('ticket', 300 + 240 * i, 1990, 0.75, dict(word=w, ang=(i - 1) * 0.08, a=(lambda i: lambda tl, d: MARKS(tl, d)[i])(i)))
                     for i, w in enumerate(('.', '?', '!'))],
        cam=move((540, 1500, 1.12), (540, 1560, 1.22)), sfx=[(at('b11', 0.1), 'toot')],
        actors=[rumi(at=(230, 1872), arms=pick('r9', 'give', 'cheer', 6.0), wave=1.0, expr='joy', look=(0.6, -0.2)),
                bittu(at=(560, 1885), hold='whistle', arms=pick('b11', 'down', 'point_up'), expr='joy', look=(0.3, -0.2)),
                nanu(at=(880, 1860), scale=0.95, expr=pick('n7', 'kind', 'smug'), look=(-0.5, -0.1))])

# ================================================================ 7. end
EP.shot('end', lines=['m16a', 'm16b'], pre=0.8, post=3.0, set='endcard', tod='morning', clock=(1, 30), notice_on=False, music='wise',
        props_back=[TIFFIN, ('eng09_comma', 720, 1430, 0.8)],
        flip=ROW('MIND YOUR', 'WORDS'), flip_head='SHABDPUR JN.', sfx=[(0.4, 'flap')],
        cam=move((540, 1000, 1.0), (540, 980, 1.05)),
        actors=[myna(at=(540, 1500), scale=0.75, specs=1.0, look=(0, 0.2))])
