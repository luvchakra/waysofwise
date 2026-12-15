"""The Ways of English, Season 1, Episode 2: Chompu Ate the Naming Words (nouns: common and proper).
Script: /mnt/project-files/waysofwise-english/s1e02-chompu-ate-the-naming-words.md (modelled on eng01.py)."""
import math
from eng.engine import *
from eng.engine import CAST
from eng.people import PEOPLE, HATS, HOLDS
from eng.sets import PROPS
from eng import shabd
import eng.extras  # registers poster/umbrella/tiffin/ticket
from eng.extras import NOTICE_AT

EP = Episode(
    id='eng02', title='Chompu Ate the Naming Words', subtitle='The Ways of English · Episode 2',
    nugget="Everything has a name, and that name is a noun.",
    nugget_sub="Common nouns name any one of a kind: girl, station, goat. Proper nouns are special names: Rumi, Shabdpur, Chompu. They start with a capital letter.",
    source='', tod='morning', rain=False, seed=14,
    quotes=[("Class 2 English · Mridang", "Naming people, places and things (\"This is My Town\")"),
            ("Class 4 English · Santoor", "Nouns (\"The Swing\")")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True

EP.lines([
    # 1 cold open
    ('r1', 'rumi', "[proud]My welcome poster for the passengers! Bittu, read it out."),
    ('b1', 'bittu', "[sure]Attention please! Welcome to... blank. Blank the blank sells blank. Blank the blank eats blank. The blank goes to blank."),
    ('a1', 'aunty', "[question]Who sells what? Where? [worried]And which blank goes to which blank?"),
    ('r2', 'rumi', "[shock]Chompu! You ate only the important words!"),
    # 2 attention please
    ('b2', 'bittu', "[announce]Attention please! Today's question is arriving on platform number one!"),
    ('r3', 'rumi', "[curious]What are naming words? [question]And why does nobody understand anything without them?"),
    # 3 word by word
    ('m1', 'myna', "[sarcastic]Ahem! That goat has a very fine taste in words. She has eaten every single noun."),
    ('b3', 'bittu', "[question]What's a noun? Is it tasty?"),
    ('m2', 'myna', "[proud]A noun is a naming word. The word comes from the old Latin word for \"name\". [teacher]Ahem! Chalo, word by word!"),
    ('m3', 'myna', "[sure]Everything you can name is a noun. A person, a place, an animal, or a thing. Let's go on a Noun Hunt!"),
    ('b4', 'bittu', "[excited]Person!"),
    ('n1', 'nanu', "[sarcastic]Thank you, Bittu. I am a person."),
    ('r4', 'rumi', "[joy]Platform! A place!"),
    ('b5', 'bittu', "[excited]Goat! Animal!"),
    ('r5', 'rumi', "[joy]Ticket! Thing! Bench, clock, post box, samosa!"),
    ('b6', 'bittu', "[thinking]Hungry! [question]Is hungry a noun?"),
    ('m4', 'myna', "[kind]Good question. Here's a little test. Can you put \"a\" or \"the\" in front of it? A bench. The clock. A goat."),
    ('b7', 'bittu', "[thinking]A... hungry? [surprised]That sounds funny!"),
    ('m5', 'myna', "[sure]So \"hungry\" isn't a naming word. It tells us how you feel. But \"samosa\"? A samosa. That's a noun."),
    ('b8', 'bittu', "[joy]My favourite noun!"),
    ('m6', 'myna', "[teacher]Now listen carefully. \"Goat\" is a name for every goat in the world. That's a common noun. But there is only one Chompu."),
    ('r6', 'rumi', "[thinking]So \"Chompu\" is her special name."),
    ('m7', 'myna', "[proud]A proper noun! The special name of one person, one place, one animal. And a proper noun always wears a capital letter, like a station master wears his cap."),
    ('b9', 'bittu', "[excited]So I'm a boy, and also a Bittu!"),
    ('m8', 'myna', "[kind]You are a common noun and a proper noun at the same time. Very efficient."),
    ('b10', 'bittu', "[proud]Proper noun. With a capital cap."),
    ('n2', 'nanu', "[sarcastic]Capital cap goes back to the station master, please."),
    ('r7', 'rumi', "[sure]Welcome to Shabdpur Junction! Nanu the station master sells tickets. Chompu the goat eats paper. The train goes to Hilltop."),
    ('a2', 'aunty', "[joy]Ah! Now I know who, what and where!"),
    ('r8', 'rumi', "[joy]Ooh, new word! \"Proper noun.\" Into the wallet!"),
    # 4 the twist
    ('b11', 'bittu', "[smug]Nouns are easy. I bet I can talk without them."),
    ('m9', 'myna', "[smug]Go on, then."),
    ('b12', 'bittu', "[thinking]Nanu, can you give me the... the thing... from the... the place... for my... [worried]my... the round... the thing that you eat with the other thing!"),
    ('n3', 'nanu', "[question]...A paratha? From the tiffin? For your lunch?"),
    ('b13', 'bittu', "[joy]YES! Paratha, tiffin, lunch!"),
    ('m10', 'myna', "[sure]You see? Without nouns, nobody knows what you mean."),
    ('b14', 'bittu', "[shock]Didi! She ate her own name!"),
    ('r9', 'rumi', "[sarcastic]Now she's just \"a goat\"."),
    ('r10', 'rumi', "[kind]Don't worry, Chompu. You'll always be a proper noun. With a capital C."),
    # 5 ticket words
    ('tw1', 'myna', "[teacher]Ticket Words! Noun: a naming word for a person, place, animal or thing."),
    ('tw2', 'myna', "[teacher]Common noun: a name for any one of a kind, like girl, station or goat."),
    ('tw3', 'myna', "[teacher]Proper noun: the special name of one particular person, place or animal, like Rumi, Shabdpur or Chompu. It starts with a capital letter."),
    # 6 try it at home
    ('r11', 'rumi', "[excited]Play Noun Hunt! Set a timer for one minute and write down every noun you can see in your kitchen. Then circle the proper nouns, like your own name or the name of your town, and give each one a capital letter cap."),
    ('b15', 'bittu', "[joy]I found forty! Thirty of them were snacks."),
    # 7 end
    ('m11a', 'myna', "[sure]Everything has a name, and that name is a noun."),
    ('m11b', 'myna', "[kind]Mind your words, and your words will mind you. [sure]This was The Ways of English."),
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
    """Mouth for an actor drawn as a costume variant (e.g. Nanu without his cap) that speaks as `spk`."""
    return lambda tl, d: EP.mouth(spk, next(s for s in EP.shots if s.name == shot).start + tl)


# ---- costume variants for the cap gag: Bittu in Nanu's cap (sliding over his eyes), Nanu bareheaded
def _hat_slid(ctx, P, hx, hy, hr, s, lw, t):
    wob = math.sin(t * 2.3) * 0.06
    shabd._cap(ctx, hx, hy, hr, s, lw, hr * 1.02, hr * 0.66, hy + hr * 0.05, '#22305a', '#c9a24a', tilt=0.1 + wob)


HATS['slid'] = _hat_slid
PEOPLE['bittu_capped'] = dict(PEOPLE['bittu'], cap='slid')
PEOPLE['nanu_bare'] = dict(PEOPLE['nanu'], cap=None)
CAST['bittu_capped'] = dict(CAST['bittu'])
CAST['nanu_bare'] = dict(CAST['nanu'])


# ---- small things held in a hand
def _hold_ticket(ctx, hands, s, lw, t):
    PROPS['ticket'](ctx, hands[1][0] + 10 * s, hands[1][1] - 40 * s, s * 0.55, t, word='TICKET', ang=-0.2)


def _hold_tag(ctx, hands, s, lw, t):
    PROPS['nametag'](ctx, hands[1][0] + 6 * s, hands[1][1] - 10 * s, s * 0.8, t)


def _hold_tiffin(ctx, hands, s, lw, t):
    PROPS['tiffin'](ctx, hands[1][0], hands[1][1] + 60 * s, s * 0.5, t)


def _hold_pencil(ctx, hands, s, lw, t):
    x, y = hands[1]
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.7)
    ctx.rectangle(-6 * s, -70 * s, 12 * s, 70 * s)
    fill_stroke(ctx, '#f2c14e', 2.5 * s, LINE)
    ctx.move_to(-6 * s, -70 * s)
    ctx.line_to(0, -90 * s)
    ctx.line_to(6 * s, -70 * s)
    ctx.close_path()
    fill_stroke(ctx, '#c8302a', 2.5 * s, LINE)
    ctx.restore()


HOLDS.update(ticket2=_hold_ticket, nametag=_hold_tag, tiffin=_hold_tiffin, pencil=_hold_pencil)


# ---- new art: Chompu's paper name tag, and the legs of the notice stand under Rumi's poster
def nametag(ctx, x, y, sc, t=0.0, text='CHOMPU', big=False, string=True, bitten=0.0):
    """A paper name tag on a loop of string; (x, y) = top of the string loop."""
    s = sc
    w, h = (190 if big else 150) * s, 62 * s
    if string:
        ctx.move_to(x - 40 * s, y)
        ctx.curve_to(x - 40 * s, y + 40 * s, x - 10 * s, y + 50 * s, x, y + 56 * s)
        ctx.move_to(x + 40 * s, y)
        ctx.curve_to(x + 40 * s, y + 40 * s, x + 10 * s, y + 50 * s, x, y + 56 * s)
        setc(ctx, '#8a6a4a')
        ctx.set_line_width(3 * s)
        ctx.stroke()
    ctx.rectangle(x - w / 2, y + 56 * s, w * (1 - 0.5 * bitten), h)
    fill_stroke(ctx, '#fbf6e6', 3 * s, LINE)
    from eng import scisets
    scisets._text(ctx, text, x - w * 0.25 * bitten, y + 56 * s + h * 0.72, h * (0.62 if big else 0.5), '#c8302a',
                  font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)


def stand(ctx, x, y, sc, t=0.0, h=150):
    """Two wooden legs, like the notice stand's, under a board whose bottom edge is at y."""
    for lx in (x + 80, x + 250):
        ctx.rectangle(lx, y, 12, h)
        setc(ctx, '#5a3a22')
        ctx.fill()


PROPS['nametag'] = nametag
PROPS['stand'] = stand

# ---- the welcome poster on the notice stand
PW, PH = 400, 260
FULL = ["Welcome to Shabdpur Junction!", "Nanu the station master", "sells tickets.", "Chompu the goat eats paper.",
        "The train goes to Hilltop."]
HOLED = ["Welcome to []!", "[] the []", "sells [].", "[] the [] eats [].", "The [] goes to []."]
FILLED = ["Welcome to [Shabdpur] [Junction]!", "[Nanu] the [station] [master]", "sells [tickets].",
          "[Chompu] the [goat] eats [paper].", "The [train] goes to [Hilltop]."]


def POSTER(lines=HOLED, hi=None):
    return ('poster', NOTICE_AT[0], NOTICE_AT[1], 1.0, dict(lines=lines, hi=hi, w=PW, h=PH, size=27))


STAND = ('stand', NOTICE_AT[0], NOTICE_AT[1] + PH + 16, 1.0)


def mixed(k_of, a=FULL, b=HOLED):
    """Poster lines turning from a to b one line at a time; k_of(tl) = how many lines have turned."""
    return lambda tl, d: [b[i] if i < k_of(tl) else a[i] for i in range(len(a))]


# ---- places on the platform
RUMI_AT, BITTU_AT, AUNTY_AT, NANU_AT = (270, 1872), (540, 1885), (800, 1850), (330, 1860)
GOAT_AT = (1000, 1650)          # Chompu at the poster, facing it
FLIP_TOP = (930, 514)           # Myna Ma'am perched on top of Flippy
TOWER = (250, 578)              # her ledge on the clock tower
POSTER_TOP = (960, 1226)        # her perch on the poster's frame
P = dict(set='platform', tod='morning', notice_on=False)
KIDS = (430, 1450, 1.35)
FLIP_CU = (800, 690, 1.95)      # Flippy close-up
POSTER_CU = (840, 1390, 2.25)
SUITCASE = ('suitcase', 975, 1858, 0.78)


def rumi(arms='down', expr='neutral', look=(0.5, -0.2), at=RUMI_AT, **kw):
    return Actor('rumi', 'stand', at=at, scale=kw.pop('scale', 1.12), arms=arms, expr=expr, look=look, **kw)


def bittu(arms='down', expr='neutral', look=(-0.4, -0.3), at=BITTU_AT, **kw):
    return Actor(kw.pop('char', 'bittu'), 'stand', at=at, scale=kw.pop('scale', 1.15), arms=arms, expr=expr, look=look, **kw)


def aunty(arms='down', expr='neutral', look=(-0.5, -0.1), at=AUNTY_AT, **kw):
    return Actor('aunty', 'stand', at=at, scale=kw.pop('scale', 1.0), arms=arms, expr=expr, look=look, **kw)


def nanu(arms='down', expr='kind', look=(0.5, -0.1), at=NANU_AT, **kw):
    return Actor(kw.pop('char', 'nanu'), 'stand', at=at, scale=kw.pop('scale', 1.0), arms=arms, expr=expr, look=look, **kw)


def myna(at=FLIP_TOP, scale=0.55, **kw):
    return Actor('myna', 'sit', at=at, scale=scale, **kw)


def chompu(at=GOAT_AT, scale=0.78, face=-1, **kw):
    return Actor('chompu', 'stand', at=at, scale=scale, face=face, **kw)


ROW = lambda *r: tuple(r)
ON_TIME = dict(flip=ROW('9:15  HILLTOP', 'ON TIME'), flip_mood='on_time')
HUNT = ROW('PERSON', 'PLACE', 'ANIMAL', 'THING')

# ================================================================ 1. cold open
EP.shot('open', lines=['r1'], pre=2.6, post=0.6, **P, **ON_TIME, music='calm',
        props_back=[STAND, POSTER(FULL)],
        cam=move((560, 1080, 1.0), (680, 1300, 1.2)), sfx=[(0.3, 'birds'), (1.6, 'stamp'), (2.2, 'stamp')],
        actors=[rumi(at=(560, 1760), scale=1.05, arms=pick('r1', 'up', 'point_r', -0.4), expr='proud', look=(0.8, -0.5),
                     turn=0.3),
                bittu(at=(250, 1885), hold='whistle', expr='curious', look=(0.7, -0.5)),
                Actor('chompu', 'walk', at=(1350, 1660), to=GOAT_AT, move=(2.0, 6.0), scale=0.78)])
EP.shot('nibble', dur=4.6, **P, **ON_TIME, cam=move(POSTER_CU, (860, 1410, 2.45)),
        props_back=[STAND, POSTER(mixed(lambda tl: int(max(0, tl - 0.6) / 0.7)))],
        sfx=[(0.5, 'chew'), (1.9, 'chew'), (3.3, 'chew')],
        actors=[chompu(chew=1.0, head_down=-0.1, paper=lambda tl, d: 0.6 if tl > 0.8 else 0.0, eye=0.6)])
EP.shot('bittu_reads', lines=['b1'], pre=0.4, post=0.6, **P, **ON_TIME, music='playful',
        props_back=[STAND, POSTER(HOLED)], props_front=[SUITCASE],
        cam=move((620, 1380, 1.12), (640, 1430, 1.28)), sfx=[(0.1, 'toot')],
        actors=[chompu(chew=1.0, paper=0.4, eye=0.6),
                rumi(at=(250, 1872), arms='hips', expr='proud', look=(0.7, -0.3)),
                bittu(at=(520, 1885), arms='point_up', hold='whistle', expr=pick('b1', 'proud', 'tense', 3.0),
                      look=(0.8, -0.7), turn=0.4,
                      tilt=lambda tl, d: 0.06 * math.sin(tl * 3) if tl > T('b1', 3.0) else 0.0),
                aunty(arms='hips', expr='curious', look=(-0.2, -0.6))])
EP.shot('aunty_blank', lines=['a1'], pre=0.3, post=0.5, **P, **ON_TIME, props_back=[STAND, POSTER(HOLED)],
        cam=move((780, 1420, 1.45), (800, 1440, 1.6)), props_front=[SUITCASE],
        actors=[chompu(chew=1.0, paper=0.4, eye=0.6),
                bittu(at=(520, 1885), hold='whistle', expr='tense', look=(0.6, -0.4)),
                aunty(arms=pick('a1', 'shrug', 'fan', 1.6), wave=1.0, expr=pick('a1', 'curious', 'worried', 1.6),
                      look=(-0.3, -0.5), turn=-0.2)])
EP.shot('ate_words', lines=['r2'], pre=0.3, post=1.6, **P, **ON_TIME, props_back=[STAND, POSTER(HOLED)],
        cam=move((760, 1450, 1.35), (920, 1430, 1.7)), sfx=[(at('r2', 0.4, end=True), 'bleat')],
        actors=[chompu(chew=lambda tl, d: 0.0 if tl > T('r2', 0.3, end=True) else 1.0, paper=0.3,
                       bleat=bleat_at('r2'), eye=0.8, look=(1, 0), face=1),
                rumi(at=(600, 1872), arms='point_r', expr='shock', look=(0.9, -0.5), turn=0.4),
                bittu(at=(360, 1885), hold='whistle', expr='shock', look=(0.9, -0.4))])

# ================================================================ 2. attention please
EP.shot('question', lines=['b2', 'r3'], pre=0.4, post=0.8, **P, music='reveal', props_back=[STAND, POSTER(HOLED)],
        flip=ROW('TODAY\'S QUESTION', 'PLATFORM 1'), flip_k=ramp(0.2, 1.6), sfx=[(0.1, 'toot'), (0.2, 'flap')],
        cam=move((640, 1330, 1.12), (560, 1380, 1.22)),
        actors=[bittu(at=(820, 1512), scale=1.0, hold='whistle', arms=pick('r3', 'point_up', 'hips'), expr='proud',
                      look=(-0.6, -0.2), jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl < 1.2 else 0),
                rumi(at=(420, 1872), arms=pick('r3', 'down', 'chin'), hold='wallet', expr=pick('r3', 'happy', 'curious'),
                     look=(0.4, -0.6), tilt=0.05)])
EP.shot('title', dur=7.0, **P, music='intro', flip=ROW('CHOMPU ATE THE', 'NAMING WORDS'), props_back=[STAND, POSTER(HOLED)],
        flip_k=ramp(0.6, 2.4), sfx=[(0.6, 'flap')], cam=move((540, 1000, 1.0), (540, 1060, 1.06)),
        actors=[rumi(at=(300, 1872), hold='wallet', expr='curious', look=(0.6, -0.8)),
                bittu(at=(560, 1885), hold='whistle', expr='curious', look=(0.5, -0.8)),
                myna(at=TOWER, look=(0.5, 0.3)),
                chompu(scale=0.7, chew=1.0)])

# ================================================================ 3. word by word
TITLE_ROWS = ROW('CHOMPU ATE THE', 'NAMING WORDS')
EP.shot('myna_lands', lines=['m1'], pre=1.8, post=0.5, **P, music='playful', flip=TITLE_ROWS,
        props_back=[STAND, POSTER(HOLED)], cam=move((560, 1000, 1.0), POSTER_CU),
        actors=[Actor('myna', 'fly', at=TOWER, to=POSTER_TOP, move=(0.1, 1.6), scale=0.55,
                      flap=lambda tl, d: 1.0 if tl < 1.65 else 0.0, bow=pick('m1', 0.0, 0.4, 0.2),
                      look=(-0.3, 0.8)),
                chompu(chew=1.0, paper=0.3, eye=0.6)])
EP.shot('tasty', lines=['b3'], pre=0.2, post=0.4, **P, flip=TITLE_ROWS, props_back=[STAND, POSTER(HOLED)],
        cam=fixed(*KIDS),
        actors=[rumi(expr='curious', look=(0.7, -0.6)),
                bittu(arms='chin', hold='whistle', expr='curious', look=(0.7, -0.6), tilt=0.06)])
EP.shot('noun_word', sub='low', lines=['m2'], pre=0.3, post=0.6, **P, flip=TITLE_ROWS, props_back=[STAND, POSTER(HOLED)],
        cam=move((930, 1240, 2.4), (950, 1220, 2.6)),
        actors=[myna(at=POSTER_TOP, specs=after('m2', 0, 1, 0.5, 0.6), look=(-0.5, 0.4),
                     wing_up=lambda tl, d: 0.7 if T('m2', 0.4) < tl < T('m2', 4.0) else (0.9 if tl > T('m2', -2.4, end=True) else 0.0))])
EP.shot('four_signs', sub='low', lines=['m3'], pre=2.0, post=0.6, **P,
        flip=lambda tl, d: TITLE_ROWS if tl < 1.4 else HUNT, flip_k=lambda tl, d: 1.0 if tl < 1.4 else smooth((tl - 1.4) / 1.4),
        flip_head='NOUNS', sfx=[(1.4, 'flap')], props_back=[STAND, POSTER(HOLED)],
        cam=move((820, 900, 1.3), FLIP_CU, 0.0, 1.8),
        actors=[Actor('myna', 'fly', at=POSTER_TOP, to=FLIP_TOP, move=(0.0, 1.3), scale=0.55,
                      flap=lambda tl, d: 1.0 if tl < 1.35 else 0.0, specs=1.0, look=(0, 0.6),
                      wing_up=lambda tl, d: 0.7 if tl > T('m3', 0.3) else 0.0)])
EP.shot('hunt_person', lines=['b4', 'n1'], pre=0.3, post=0.5, **P, flip=HUNT, flip_head='NOUNS',
        props_back=[STAND, POSTER(HOLED)], cam=move((520, 1430, 1.2), (500, 1400, 1.3)),
        actors=[bittu(at=(640, 1885), arms='point_l', hold='whistle', expr='joy', look=(-0.8, -0.4),
                      jump=lambda tl, d: 0.25 * abs(math.sin(tl * 6)) if tl < T('b4', 0.0, end=True) else 0),
                nanu(at=(300, 1860), arms=pick('n1', 'down', 'hips'), expr=pick('n1', 'surprised', 'smug'), look=(0.7, 0.0))])
EP.shot('hunt_place', lines=['r4', 'b5'], pre=0.3, post=1.4, **P, flip=HUNT, flip_head='NOUNS',
        props_back=[STAND, POSTER(HOLED)], cam=move((620, 1450, 1.15), (720, 1450, 1.25)),
        sfx=[(at('r4', 0.1), 'stamp'), (at('b5', 0.4, end=True), 'bleat')],
        actors=[rumi(at=(300, 1872), arms='cheer', wave=1.0, expr='joy', look=(0.3, 0.6),
                     jump=lambda tl, d: 0.3 * abs(math.sin((tl - T('r4')) * 6)) if T('r4') < tl < T('r4', 0.5) else 0,
                     squash=lambda tl, d: 0.6 if T('r4', 0.0) < tl < T('r4', 0.25) else 0.0),
                bittu(at=(560, 1885), arms=pick('b5', 'down', 'point_r'), hold='whistle', expr='joy', look=(0.8, -0.1)),
                chompu(at=(980, 1880), scale=0.72, face=-1, bleat=bleat_at('b5'), look=(-1, 0))])
EP.shot('hunt_thing', lines=['r5'], pre=0.3, post=0.5, **P, flip=HUNT, flip_head='NOUNS',
        props_back=[STAND, POSTER(HOLED)], cam=move((380, 1360, 1.3), (440, 1400, 1.2)),
        actors=[rumi(at=(360, 1872), arms=pick('r5', 'cheer', 'point_r', 1.3), hold=pick('r5', 'ticket2', None, 1.3),
                     expr='joy', look=(0.5, -0.6)),
                bittu(at=(640, 1885), hold='whistle', expr='happy', look=(-0.6, -0.4))])
EP.shot('hungry', lines=['b6', 'm4'], pre=0.3, post=0.6, **P, props_back=[STAND, POSTER(HOLED)],
        flip=pick('m4', HUNT, ROW('A BENCH', 'THE CLOCK', 'A GOAT'), 3.0),
        flip_head=pick('m4', 'NOUNS', 'A OR THE?', 3.0),
        flip_k=lambda tl, d: 1.0 if tl < T('m4', 3.0) else smooth((tl - T('m4', 3.0)) / 1.4),
        sfx=[(at('m4', 3.0), 'flap')], cam=move((640, 1250, 1.05), (720, 960, 1.25), 0.0, 4.0),
        actors=[bittu(at=(520, 1885), arms=pick('b6', 'down', 'chin', 1.2), hold='whistle',
                      expr=pick('b6', 'happy', 'thinking', 1.2), look=(0.6, -0.8), tilt=0.05),
                rumi(at=(260, 1872), hold='wallet', expr='curious', look=(0.6, -0.8)),
                myna(specs=1.0, look=(-0.6, 0.7), wing_up=pick('m4', 0.0, 0.7, 2.0))])
EP.shot('samosa', lines=['b7', 'm5', 'b8'], pre=0.3, post=0.7, **P, props_back=[STAND, POSTER(HOLED)],
        flip=pick('m5', ROW('A HUNGRY?'), ROW('A SAMOSA'), -2.2, end=True), flip_head='A OR THE?',
        flip_k=lambda tl, d: smooth((tl - 0.2) / 1.0) if tl < T('m5', -2.2, end=True) else smooth((tl - T('m5', -2.2, end=True)) / 1.0),
        sfx=[(0.2, 'flap'), (at('m5', -2.2, end=True), 'flap'), (at('b8', 0.1), 'ting')],
        cam=move((620, 1150, 1.05), (560, 1300, 1.1)),
        actors=[bittu(at=(520, 1885), arms=pick('b8', 'shrug', 'cheer'), wave=1.0, hold='whistle',
                      expr=lambda tl, d: 'thinking' if tl < T('b7', 1.0) else ('surprised' if tl < T('b8') else 'joy'),
                      look=(0.6, -0.8), jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl > T('b8') else 0),
                rumi(at=(260, 1872), hold='wallet', expr='happy', look=(0.6, -0.8)),
                myna(specs=1.0, look=(-0.6, 0.7), wing_up=pick('m5', 0.0, 0.6, 1.0))])

# -- common and proper
EP.shot('common', sub='low', lines=['m6'], pre=0.3, post=0.8, **P, props_back=[STAND, POSTER(HOLED)],
        flip=pick('m6', ROW('GOAT'), ROW('CHOMPU'), -1.6, end=True),
        flip_head=pick('m6', 'COMMON NOUN', 'PROPER NOUN', -1.6, end=True),
        flip_k=lambda tl, d: smooth((tl - T('m6', 0.6)) / 0.8) if tl < T('m6', -1.6, end=True) else smooth((tl - T('m6', -1.6, end=True)) / 1.0),
        sfx=[(at('m6', 0.6), 'flap'), (at('m6', -1.6, end=True), 'flap')], cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m6', 0.0, 0.8, -1.6, end=True))])
EP.shot('special', lines=['r6'], pre=0.3, post=0.4, **P, props_back=[STAND, POSTER(HOLED)],
        flip=ROW('CHOMPU'), flip_head='PROPER NOUN', cam=move((820, 1400, 1.3), (860, 1420, 1.4)),
        actors=[rumi(at=(560, 1872), arms='point_r', expr='thinking', look=(0.8, -0.2), turn=0.3),
                chompu(at=(1000, 1880), scale=0.75, face=-1, look=(-1, 0), chew=1.0)])
PAIRS = [ROW('GIRL', 'RUMI'), ROW('STATION', 'SHABDPUR JN.'), ROW('CITY', 'KOLKATA'), ROW('RIVER', 'GANGA')]
PAIR_T = lambda tl: T('m7', -1.0, end=True) + 0.4
EP.shot('proper', sub='low', lines=['m7'], pre=0.3, post=7.0, **P, props_back=[STAND, POSTER(HOLED)],
        flip=lambda tl, d: ROW('CHOMPU') if tl < PAIR_T(tl) else PAIRS[min(3, int((tl - PAIR_T(tl)) / 1.8))],
        flip_head=lambda tl, d: 'PROPER NOUN' if tl < PAIR_T(tl) else 'COMMON  >  PROPER',
        flip_k=lambda tl, d: 1.0 if tl < PAIR_T(tl) else smooth(((tl - PAIR_T(tl)) % 1.8) / 1.0) if tl < PAIR_T(tl) + 7.2 else 1.0,
        sfx=[(lambda i=i: T('m7', -1.0, end=True) + 0.4 + 1.8 * i, 'flap') for i in range(4)],
        cam=move(FLIP_CU, (800, 690, 2.1)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=lambda tl, d: 0.8 if tl > T('m7', -4.5, end=True) else 0.3,
                     bow=lambda tl, d: 0.3 if T('m7', -4.0, end=True) < tl < T('m7', -2.5, end=True) else 0.0)])
EP.shot('both', lines=['b9', 'm8'], pre=0.3, post=0.6, **P, props_back=[STAND, POSTER(HOLED)],
        flip=ROW('BOY', 'BITTU'), flip_head='COMMON  >  PROPER', cam=move((620, 1180, 1.05), (640, 1120, 1.12)),
        actors=[bittu(at=(520, 1885), arms='cheer', wave=1.0, hold='whistle', expr='joy', look=(0.6, -0.8),
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 5)) if tl < T('b9', 0, end=True) else 0),
                rumi(at=(260, 1872), hold='wallet', expr='happy', look=(0.6, -0.6)),
                myna(specs=1.0, look=(-0.7, 0.7), bow=pick('m8', 0.0, 0.3, 2.0))])
EP.shot('cap', lines=['b10', 'n2'], pre=0.6, post=0.8, **P, props_back=[STAND, POSTER(HOLED)],
        flip=ROW('BOY', 'BITTU'), flip_head='COMMON  >  PROPER', sfx=[(0.3, 'pop')],
        cam=move((460, 1420, 1.25), (440, 1440, 1.35)),
        actors=[bittu(char='bittu_capped', at=(560, 1885), arms='hips', expr='proud', look=(-0.4, -0.2), eye=0.3,
                      mouth=lips('bittu', 'cap'), tilt=lambda tl, d: 0.05 * math.sin(tl * 2.5)),
                nanu(char='nanu_bare', at=(260, 1860), arms=pick('n2', 'down', 'give'), expr=pick('n2', 'surprised', 'smug'),
                     look=(0.7, 0.1), mouth=lips('nanu', 'cap'))])
EP.shot('fill_in', dur=4.4, **P, cam=move(POSTER_CU, (820, 1380, 2.35)),
        props_back=[STAND, POSTER(mixed(lambda tl: int(max(0, tl - 0.5) / 0.65), HOLED, FILLED))],
        sfx=[(0.5, 'chalk'), (2.2, 'chalk'), (4.0, 'ting')],
        actors=[rumi(at=(530, 1880), arms='point_r', hold='pencil', expr='happy', look=(0.8, -0.7), turn=0.5)])
EP.shot('reread', lines=['r7', 'a2'], pre=0.3, post=0.6, **P, music='calm',
        props_back=[STAND, ('poster', NOTICE_AT[0], NOTICE_AT[1], 1.0,
                            dict(lines=FILLED, w=PW, h=PH, size=27,
                                 hi=lambda tl, d: None if tl > T('r7', 0.0, end=True) else
                                 [0, 1, 3, 4][min(3, int(max(0, tl - T('r7')) / max(EP.L['r7']['dur'] / 4, 0.1)))]))],
        props_front=[SUITCASE], cam=move((640, 1420, 1.2), (720, 1400, 1.3)),
        actors=[rumi(at=(470, 1872), arms='point_up', hold='pencil', expr='proud', look=(0.8, -0.7), turn=0.3),
                aunty(arms=pick('a2', 'hips', 'cheer'), wave=1.0, expr=pick('a2', 'curious', 'joy'), look=(-0.3, -0.6),
                      jump=lambda tl, d: 0.2 * abs(math.sin(tl * 4)) if tl > T('a2') else 0)])
EP.shot('wallet', lines=['r8'], pre=0.3, post=0.9, **P, props_back=[STAND, POSTER(FILLED)],
        cam=move((420, 1440, 1.3), (380, 1460, 1.4)), sfx=[(at('r8', 1.2), 'pop'), (at('r8', 1.4), 'ting')],
        actors=[rumi(at=(330, 1872), hold='wallet', arms=pick('r8', 'down', 'give', 1.0), expr='joy', look=(0.5, 0.2)),
                bittu(at=(620, 1885), hold='whistle', expr='happy', look=(-0.6, -0.3))])

# ================================================================ 4. the twist
EP.shot('bet', lines=['b11', 'm9'], pre=0.4, post=0.5, **P, **ON_TIME, props_back=[STAND, POSTER(FILLED)], music='playful',
        cam=move((620, 1150, 1.05), (600, 1200, 1.1)),
        actors=[bittu(at=(520, 1885), arms='hips', hold='whistle', expr='smug', look=(0.5, -0.8)),
                rumi(at=(260, 1872), hold='wallet', expr='curious', look=(0.6, -0.6)),
                myna(specs=1.0, look=(-0.7, 0.7), wing_up=pick('m9', 0.0, 0.6))])
EP.shot('no_nouns', lines=['b12'], pre=0.3, post=0.3, **P, **ON_TIME, props_back=[STAND, POSTER(FILLED)],
        cam=move((440, 1420, 1.2), (480, 1360, 1.6)),
        actors=[bittu(at=(560, 1885), expr=pick('b12', 'thinking', 'worried', 5.0), look=(-0.6, -0.3),
                      arms=lambda tl, d: ('shrug', 'up', 'fan', 'grip')[int(tl * 2.2) % 4] if tl > T('b12', 5.0) else
                      ('chin' if tl < T('b12', 2.5) else 'give'),
                      sweat=after('b12', 0, 1, 5.5, 1.0)),
                nanu(at=(260, 1860), expr='curious', look=(0.7, 0.1))])
EP.shot('paratha', lines=['n3', 'b13'], pre=0.2, post=0.6, **P, **ON_TIME, props_back=[STAND, POSTER(FILLED)],
        cam=move((420, 1420, 1.3), (440, 1440, 1.25)), sfx=[(at('b13', 0.1), 'ting')],
        actors=[nanu(at=(260, 1860), arms=pick('n3', 'down', 'give', 1.4), hold=pick('n3', None, 'tiffin', 1.4),
                     expr='curious', look=(0.7, 0.2)),
                bittu(at=(580, 1885), arms=pick('b13', 'grip', 'cheer'), wave=1.0, expr=pick('b13', 'worried', 'joy'),
                      look=(-0.6, -0.3), jump=lambda tl, d: 0.3 * abs(math.sin(tl * 5)) if tl > T('b13') else 0)])
EP.shot('see', lines=['m10'], pre=0.3, post=0.5, **P, props_back=[STAND, POSTER(FILLED)],
        flip=ROW('PARATHA', 'TIFFIN', 'LUNCH'), flip_head='NOUNS', flip_k=ramp(0.1, 1.3), sfx=[(0.1, 'flap')],
        cam=move((820, 760, 1.4), (880, 640, 1.7)),
        actors=[myna(specs=1.0, look=(-0.6, 0.6), wing_up=0.6)])
EP.shot('name_tag', dur=5.6, **P, props_back=[STAND, POSTER(FILLED)],
        cam=move((780, 1560, 1.8), (810, 1580, 2.0)),
        sfx=[(1.6, 'click'), (3.2, 'chew'), (4.4, 'pop')],
        props_front=[('nametag', 885, 1540, 0.62,
                      dict(show=lambda tl, d: 1 if 1.6 < tl < 4.4 else 0,
                           bitten=lambda tl, d: smooth((tl - 3.4) / 0.9)))],
        actors=[rumi(at=(620, 1872), arms=lambda tl, d: 'give' if tl < 1.6 else 'down',
                     hold=lambda tl, d: 'nametag' if tl < 1.6 else None, expr='happy', look=(0.7, 0.4), turn=0.3),
                chompu(at=(960, 1700), face=-1, chew=lambda tl, d: 1.0 if tl > 3.0 else 0.0,
                       head_down=lambda tl, d: 0.5 if 2.6 < tl < 4.2 else 0.0,
                       paper=lambda tl, d: 0.6 if tl > 4.3 else 0.0, eye=0.8)])
EP.shot('own_name', lines=['b14', 'r9'], pre=0.2, post=1.6, **P, props_back=[STAND, POSTER(FILLED)],
        cam=move((700, 1450, 1.3), (740, 1470, 1.4)),
        sfx=[(at('r9', 0.4, end=True), 'bleat')],
        actors=[bittu(at=(380, 1885), arms='point_r', hold='whistle', expr='shock', look=(0.8, -0.2),
                      jump=ease(0, 0.4, 0.05, 0.4)),
                rumi(at=(620, 1872), arms='hips', expr=pick('r9', 'shock', 'smug'), look=(0.7, 0.4), turn=0.3),
                chompu(at=(960, 1700), face=-1, paper=0.4, chew=1.0, bleat=bleat_at('r9'), head_down=0.2, eye=0.5)])
EP.shot('capital_c', lines=['r10'], pre=0.3, post=1.8, **P, props_back=[STAND, POSTER(FILLED)],
        cam=move((760, 1520, 1.5), (800, 1560, 1.75)),
        sfx=[(at('r10', 0.2, end=True), 'click'), (at('r10', 0.6, end=True), 'bleat'), (at('r10', 0.7, end=True), 'ting')],
        props_front=[('nametag', 885, 1540, 0.62, dict(text='CHOMPU', big=True,
                                                       show=lambda tl, d: 1 if tl > T('r10', 0.2, end=True) else 0))],
        actors=[rumi(at=(620, 1872), arms=pick('r10', 'give', 'down', 0.2, end=True),
                     hold=pick('r10', 'nametag', None, 0.2, end=True), expr='kind', look=(0.7, 0.4), turn=0.3),
                chompu(at=(960, 1700), face=-1, eye=1.0, look=(-1, 0), bleat=bleat_at('r10', 0.6),
                       tail=1.5)])

# ================================================================ 5. ticket words
TW = lambda tl, d: (ROW('NOUN') if tl < T('tw2') else ROW('COMMON NOUN') if tl < T('tw3') else ROW('PROPER NOUN'))
TWK = lambda tl, d: smooth((tl - (T('tw1', 1.0) if tl < T('tw2') else T('tw2', 0.1) if tl < T('tw3') else T('tw3', 0.1))) / 0.9)
EP.shot('ticket_words', sub='low', lines=['tw1', 'tw2', 'tw3'], pre=0.4, post=1.0, **P, flip=TW,
        props_back=[STAND, POSTER(FILLED)], flip_k=TWK, flip_head='TICKET WORDS', music='wise', fade=True,
        sfx=[(at('tw1', 1.0), 'flap'), (at('tw2', 0.1), 'flap'), (at('tw3', 0.1), 'flap')],
        cam=move(FLIP_CU, (800, 700, 2.0)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.4)])

# ================================================================ 6. try it at home
EP.shot('at_home', lines=['r11', 'b15'], pre=0.4, post=1.2, **P, props_back=[STAND, POSTER(FILLED)], music='playful',
        cam=move((540, 1540, 1.2), (540, 1600, 1.3)), sfx=[(at('b15', 0.1), 'toot'), (at('b15', 0.5, end=True), 'bleat')],
        actors=[rumi(at=(260, 1640), scale=1.0, arms=pick('r11', 'chin', 'cheer', 6.0), hold='pencil', wave=1.0,
                     expr='joy', look=(0.6, 0.6)),
                bittu(at=(580, 1650), scale=1.0, hold='whistle', arms=pick('b15', 'down', 'cheer'), wave=1.0, expr='joy',
                      look=(0.3, 0.4)),
                chompu(at=(980, 1700), scale=0.6, face=-1, bleat=bleat_at('b15', 0.5))])

# ================================================================ 7. end
EP.shot('end', lines=['m11a', 'm11b'], pre=0.8, post=3.0, set='endcard', tod='morning', music='wise', notice_on=False,
        flip=ROW('MIND YOUR', 'WORDS'), flip_head='SHABDPUR JN.', sfx=[(0.4, 'flap')],
        cam=move((540, 1000, 1.0), (540, 980, 1.05)),
        actors=[myna(at=(540, 1500), scale=0.75, specs=1.0, look=(0, 0.2))])
