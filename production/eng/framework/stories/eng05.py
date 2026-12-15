"""The Ways of English, Season 1, Episode 5: Bittu, Bittu, Bittu! (pronouns: I, you, he, she, it, we, they).
Script: /mnt/project-files/waysofwise-english/s1e05-bittu-bittu-bittu.md (modelled on stories/eng01.py)."""
import math
from eng.engine import *
import eng.extras  # registers poster/umbrella/tiffin/ticket

EP = Episode(
    id='eng05', title='Bittu, Bittu, Bittu!', subtitle='The Ways of English · Episode 5',
    nugget="Say the name once, then let a pronoun take its place.",
    nugget_sub="I, you, he, she, it, we and they stand in for names. Say the name first, then the pronoun follows.",
    source='', tod='morning', rain=False, seed=35,
    # From the script's end card (NCERT checks in its notes): Mridang 2 "The Crow" (Let us write: I, we, she),
    # Santoor 3 "Paper Boats" (Let us learn: he and she in place of names). Class 4 not confirmed, so not named.
    quotes=[("Class 2 English · Mridang", "I, we and she in sentences (\"The Crow\")"),
            ("Class 3 English · Santoor", "He and she in place of names (\"Paper Boats\")")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True

EP.lines([
    # 1 cold open
    ('b1', 'bittu', "[excited]Attention please! Bittu is on platform number one. Bittu is very hungry. Bittu has a biscuit. Bittu is going to eat the biscuit. Bittu—"),
    ('b2', 'bittu', "[shock]Attention please! Chompu has eaten Bittu's biscuit! Bittu is sad! Bittu is... Bittu, Bittu, Bittu!"),
    ('n1', 'nanu', "[sarcastic]How many Bittus are on my platform? I can see only one. [thinking]It sounds like ten."),
    # 2 attention please
    ('b3', 'bittu', "[announce]Attention please! Today's question is arriving on platform number one!"),
    ('r1', 'rumi', "[curious]How can we talk about someone without saying their name again and again? [question]And again?"),
    # 3 word by word
    ('m1', 'myna', "[sarcastic]Ahem! I have heard \"Bittu\" eleven times, and it isn't even nine o'clock."),
    ('b4', 'bittu', "[question]But I am Bittu! How else can I say it?"),
    ('m2', 'myna', "[joy]You just did! \"I am Bittu.\" That little word \"I\" is a pronoun. [teacher]Ahem! Chalo, word by word!"),
    ('m3', 'myna', "[teacher]A pronoun is a word that takes the place of a name. Pro-noun: for a noun. It's like a relief guard who climbs onto the train so the tired guard can rest."),
    ('r2', 'rumi', "[thinking]So the name gets a rest, and \"he\" does the work."),
    ('m4', 'myna', "[kind]Exactly. Say the name once. After that, a pronoun can take its place. [teacher]Now, pronouns are pointing words. [joy]Let's play Point and Say!"),
    ('m5', 'myna', "[teacher]\"I\" is for yourself. Point to yourself."),
    ('b5', 'bittu', "[proud]I am Bittu!"),
    ('r3', 'rumi', "[joy]I am Rumi!"),
    ('m6', 'myna', "[teacher]\"You\" is for the one you are talking to."),
    ('r4', 'rumi', "[kind]You are my little brother."),
    ('b6', 'bittu', "[smug]You are my bossy didi."),
    ('m7', 'myna', "[teacher]\"He\" is for a boy or a man."),
    ('r5', 'rumi', "[joy]He is our Nanu!"),
    ('n2', 'nanu', "[sarcastic]He would also like his tea."),
    ('m8', 'myna', "[teacher]\"She\" is for a girl or a woman."),
    ('b7', 'bittu', "[excited]She is always early!"),
    ('r6', 'rumi', "[joy]And she has a very big suitcase!"),
    ('m9', 'myna', "[teacher]\"It\" is for a thing."),
    ('r7', 'rumi', "[neutral]It is nearly nine o'clock."),
    ('b8', 'bittu', "[excited]It is very loud!"),
    ('n3', 'nanu', "[sarcastic]It is very loud."),
    ('m10', 'myna', "[teacher]\"We\" is for me and others together."),
    ('r8', 'rumi', "[joy]We are on the platform!"),
    ('b9', 'bittu', "[excited]We are on the platform!"),
    ('m11', 'myna', "[teacher]And \"they\" is for other people or things, more than one."),
    ('b10', 'bittu', "[proud]They are waiting for the train!"),
    ('m12', 'myna', "[proud]Seven little words, and you never have to say \"Bittu, Bittu, Bittu\" again."),
    ('r9', 'rumi', "[joy]Ooh, new word! \"Pronoun.\" Into the wallet!"),
    ('b11', 'bittu', "[announce]Attention please! Bittu is on platform number one. He is very hungry. He had a biscuit. It is gone."),
    ('n4', 'nanu', "[kind]Ah. Now I hear only one Bittu."),
    ('m13', 'myna', "[kind]Much better. The name comes first, and the pronoun follows."),
    # 4 the twist
    ('b12', 'bittu', "[excited]Attention please! It is here! It is going there! They should get on it! We hope they like it!"),
    ('a1', 'aunty', "[shock]What is here? Going where? [question]Who should get on what?"),
    ('m14', 'myna', "[sarcastic]Ahem! Now nobody knows who anybody is."),
    ('b13', 'bittu', "[surprised]Oh! The name first!"),
    ('b14', 'bittu', "[announce]Attention please. The nine fifteen train has arrived. It is going to Hilltop. Passengers, you may get on now. We wish you a happy journey!"),
    ('a2', 'aunty', "[joy]Passengers! That's me! I am a passenger!"),
    ('n5', 'nanu', "[sure]Not you, Chompu. You stay on the platform."),
    ('b15', 'bittu', "[smug]Attention please. Chompu is staying. And so am I."),
    # 5 ticket words
    ('tw1', 'myna', "[teacher]Ticket Words! Pronoun: a word that takes the place of a name, like \"he\" for Bittu."),
    ('tw2', 'myna', "[teacher]I, you, we: I is the one speaking, you is the one we speak to, and we is me and others together."),
    ('tw3', 'myna', "[teacher]He, she, it, they: words for someone or something else we are talking about."),
    # 6 try it at home
    ('r10', 'rumi', "[excited]Tell a one-minute story about your family. Say each person's name only once. After that, use he, she, it, we or they."),
    ('b16', 'bittu', "[joy]I told a story about our tiffin box. [sure]It was a short story. [sarcastic]It was empty."),
    # 7 end
    ('m15a', 'myna', "[sure]Say the name once, then let a pronoun take its place."),
    ('m15b', 'myna', "[kind]Mind your words, and your words will mind you. [sure]This was The Ways of English."),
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


def flipk(lid, dt=0.0, end=False, span=1.0):   # Flippy settles on new text after a line's mark
    return lambda tl, d: smooth((tl - T(lid, dt, end)) / span)


# ---- places on the platform
RUMI_AT, BITTU_AT, AUNTY_AT, NANU_AT = (270, 1872), (540, 1885), (800, 1850), (330, 1860)
ON_BENCH = (820, 1512)          # Bittu standing on the green bench
BENCH_BACK = (700, 1494)        # Myna Ma'am on the back of the bench
FLIP_TOP = (930, 514)           # Myna Ma'am perched on top of Flippy
TOWER = (250, 578)              # her ledge on the clock tower
P = dict(set='platform', tod='morning', clock=(8, 50))
KIDS = (430, 1450, 1.35)
FLIP_CU = (800, 690, 1.95)
GROUP = (540, 1390, 1.0)        # the whole platform: Flippy above, everyone below
# Point and Say line-up
G_NANU, G_RUMI, G_BITTU, G_AUNTY = (110, 1845), (330, 1872), (540, 1885), (790, 1850)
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


def chompu(at=(1075, 1610), scale=0.78, face=-1, **kw):
    return Actor('chompu', 'stand', at=at, scale=scale, face=face, **kw)


# ---- Bittu's biscuit (held in his screen-left hand; drawn by person()'s prop hook)
def _biscuit(ctx, hands, s, lw, t):
    x, y = hands[0][0] - 4 * s, hands[0][1] + 4 * s
    ellipse(ctx, x, y, 30 * s, 30 * s)
    fill_stroke(ctx, '#e3b064', lw * 0.7)
    setc(ctx, '#a8722e')
    for dx, dy in ((-12, -10), (10, -12), (0, 4), (-10, 14), (12, 10)):
        ellipse(ctx, x + dx * s, y + dy * s, 3.5 * s, 3.5 * s)
        ctx.fill()


def biscuit_until(lid, dt=0.0, end=False):   # person(prop=...) takes a draw function; Actor animates it via (tl, d)
    return lambda tl, d: _biscuit if tl < T(lid, dt, end) else None


SELF = ((0.12, 0.08), (0.42, -2.25))      # a hand on one's own chest: "I"
HUG_R = ((0.12, 0.08), (1.25, -0.2))      # Rumi's arm round Bittu (Bittu stands to her right)
HUG_B = ((1.35, -0.35), (0.12, 0.08))     # Bittu's arm up round Rumi
BOTH_OUT = ((1.5, 0.05), (1.5, 0.05))     # pointing both ways: "they"
PL = lambda *r: tuple(r)

# ================================================================ 1. cold open
EP.shot('open', dur=5.0, **P, music='calm', flip=PL('9:15  HILLTOP', 'ON TIME'), sfx=[(0.3, 'birds'), (2.6, 'birds')],
        cam=move((540, 1060, 1.0), (680, 1260, 1.15)),
        actors=[bittu(at=ON_BENCH, scale=1.0, hold='whistle', prop=biscuit_until('b1', 99), arms=((0.55, -0.6), (0.12, 0.08)),
                      expr='happy', look=(-0.4, 0.2))])
EP.shot('bittu_reads', lines=['b1'], pre=0.4, post=0.2, **P, music='playful', flip=PL('9:15  HILLTOP', 'ON TIME'),
        cam=move((720, 1300, 1.3), (700, 1340, 1.45)), sfx=[(0.1, 'toot'), (at('b1', -0.5, end=True), 'chew')],
        actors=[Actor('chompu', 'walk', at=(-160, 1650), to=(640, 1516), move=(0.6, 5.5), scale=0.72),
                bittu(at=ON_BENCH, scale=1.0, hold='whistle', prop=biscuit_until('b1', -0.5, end=True),
                      arms=((0.55, -0.6), (2.7, 0.05)), expr='proud', look=(0.6, -0.6), turn=0.2,
                      lean=lambda tl, d: 0.05 * math.sin(tl * 4))])
EP.shot('biscuit_gone', lines=['b2'], pre=0.3, post=0.4, **P, flip=PL('9:15  HILLTOP', 'ON TIME'),
        cam=move((720, 1320, 1.5), (740, 1300, 1.7), shake=lambda tl, d: 0.5 if tl < 0.8 else 0),
        sfx=[(0.2, 'chew'), (1.6, 'chew')],
        actors=[chompu(at=(640, 1516), scale=0.72, face=1, chew=1.0, paper=0.25, eye=0.6, look=(1, 0)),
                bittu(at=ON_BENCH, scale=1.0, hold='whistle', arms=pick('b2', 'down', 'up', 2.6),
                      expr=pick('b2', 'shock', 'worried', 2.6), look=(-0.8, 0.3), turn=-0.2,
                      jump=lambda tl, d: 0.2 * abs(math.sin(tl * 6)) if tl > T('b2', 3.5) else 0.0)])
EP.shot('how_many', lines=['n1'], pre=0.3, post=1.5, **P, flip=PL('9:15  HILLTOP', 'ON TIME'),
        cam=move((560, 1380, 1.12), (600, 1400, 1.2)), sfx=[(at('n1', 0.3, end=True), 'bleat')],
        actors=[Actor('nanu', 'walk', at=(-120, 1860), to=(380, 1860), move=(0.0, 2.2), scale=1.0, expr='curious',
                      look=lambda tl, d: (math.sin(tl * 1.8) * 0.8, -0.2),
                      arms=pick('n1', 'down', 'shrug', 2.6)),
                bittu(at=ON_BENCH, scale=1.0, hold='whistle', expr='worried', look=(-0.6, 0.2)),
                chompu(at=(640, 1516), scale=0.72, face=1, chew=lambda tl, d: 0.0 if tl > T('n1', 0.2, end=True) else 1.0,
                       bleat=lambda tl, d: 0.9 if T('n1', 0.3, end=True) < tl < T('n1', 1.1, end=True) else 0.0, eye=0.8)])

# ================================================================ 2. attention please
EP.shot('question', lines=['b3', 'r1'], pre=0.4, post=0.8, **P, music='reveal',
        flip=PL('TODAY\'S QUESTION', 'PLATFORM 1'), flip_k=ramp(0.2, 1.6), sfx=[(0.1, 'toot'), (0.2, 'flap')],
        cam=move((640, 1330, 1.12), (560, 1380, 1.22)),
        actors=[bittu(at=ON_BENCH, scale=1.0, hold='whistle', arms=pick('r1', 'point_up', 'hips'), expr='proud',
                      look=(-0.6, -0.2), jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl < 1.2 else 0),
                rumi(at=(420, 1872), arms=pick('r1', 'down', 'chin'), hold='wallet', expr=pick('r1', 'happy', 'curious'),
                     look=(0.4, -0.6), tilt=0.05)])
EP.shot('title', dur=7.0, **P, music='intro', flip=PL('BITTU, BITTU,', 'BITTU!'),
        flip_k=ramp(0.6, 2.4), sfx=[(0.6, 'flap')], cam=move((540, 1000, 1.0), (540, 1060, 1.06)),
        actors=[rumi(at=(300, 1872), hold='wallet', expr='curious', look=(0.6, -0.8)),
                bittu(at=ON_BENCH, scale=1.0, hold='whistle', expr='curious', look=(0.1, -0.8)),
                myna(at=TOWER, look=(0.5, 0.3))])

# ================================================================ 3. word by word
EP.shot('myna_lands', lines=['m1'], pre=1.6, post=0.4, **P, music='playful', flip=PL('BITTU, BITTU,', 'BITTU!'),
        cam=move((480, 1050, 1.0), (660, 1380, 1.3)),
        actors=[Actor('myna', 'fly', at=TOWER, to=BENCH_BACK, move=(0.1, 1.5), scale=0.5,
                      flap=lambda tl, d: 1.0 if tl < 1.55 else 0.0, wing_up=pick('m1', 0.0, 0.7, 0.4)),
                bittu(at=ON_BENCH, scale=1.0, hold='whistle', expr=pick('m1', 'curious', 'shock', 0.3), look=(-0.8, 0.3)),
                rumi(at=(420, 1872), hold='wallet', expr='curious', look=(0.7, -0.3))])
EP.shot('i_am_bittu', lines=['b4', 'm2'], pre=0.3, post=0.5, **P, flip=PL('BITTU, BITTU,', 'BITTU!'),
        cam=move((700, 1340, 1.5), (720, 1330, 1.6)),
        actors=[bittu(at=ON_BENCH, scale=1.0, hold='whistle', arms=pick('b4', SELF, 'shrug', 1.2),
                      expr=pick('m2', 'curious', 'joy', 0.5), look=(-0.8, 0.3)),
                myna(at=BENCH_BACK, scale=0.5, face=1, look=(0.5, -0.4), wing_up=pick('m2', 0.0, 0.8, 0.6), specs=1.0)])
EP.shot('hop_up', dur=2.6, **P, flip=PL('BITTU IS HUNGRY.'), flip_k=ramp(1.0, 2.4), sfx=[(1.0, 'flap')],
        cam=move((720, 1200, 1.2), (800, 760, 1.7)),
        actors=[Actor('myna', 'fly', at=BENCH_BACK, to=FLIP_TOP, move=(0.0, 1.2), scale=0.5,
                      flap=lambda tl, d: 1.0 if tl < 1.25 else 0.0),
                bittu(at=ON_BENCH, scale=1.0, hold='whistle', expr='curious', look=(0.5, -0.9))])
EP.shot('relief_guard', sub='low', lines=['m3'], pre=0.3, post=1.6, **P, flip=lambda tl, d:
        PL('BITTU IS HUNGRY.') if tl < T('m3', 0.3, end=True) else PL('HE IS HUNGRY.'),
        flip_k=lambda tl, d: 1.0 if tl < T('m3', 0.3, end=True) else smooth((tl - T('m3', 0.3, end=True)) / 1.0),
        flip_head='PRONOUN', sfx=[(at('m3', 0.3, end=True), 'flap'), (at('m3', 1.1, end=True), 'ting')],
        cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m3', 0.0, 0.7, 0.3, end=True))])
EP.shot('name_rests', lines=['r2', 'm4'], pre=0.3, post=0.6, **P, flip=PL('HE IS HUNGRY.'), flip_head='PRONOUN',
        cam=move((620, 1160, 1.05), (640, 1120, 1.12)),
        actors=[rumi(arms=pick('r2', 'chin', 'cheer', 1.0, end=True), hold='wallet', wave=1.0,
                     expr=pick('r2', 'thinking', 'joy', 0.5, end=True), look=(0.7, -0.9)),
                bittu(at=(560, 1885), hold='whistle', expr=pick('m4', 'curious', 'joy', -1.6, end=True), look=(0.6, -0.9),
                      jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl > T('m4', -1.6, end=True) else 0),
                myna(specs=1.0, look=(-0.7, 0.7), wing_up=pick('m4', 0.3, 1.0, -1.6, end=True))])


# -- Point and Say: Myna Ma'am puts each pronoun on Flippy, then the camera drops to the pointing
def pns(name, lines, rows, actors, flip_from=(), sfx=(), post=0.7, to=GROUP, after_lid=None, props=()):
    m = lines[0]
    EP.shot(name, sub='low', lines=lines, pre=0.3, post=post, **P, flip_head='POINT AND SAY', props_front=list(props),
            flip=lambda tl, d: flip_from if tl < T(m, 0.3) else rows,
            flip_k=lambda tl, d: 1.0 if tl < T(m, 0.3) else smooth((tl - T(m, 0.3)) / 1.1),
            sfx=[(at(m, 0.3), 'flap')] + list(sfx),
            cam=glide((800, 740, 1.65), to, after_lid or m, 0.1, 1.3, end=True),
            actors=[myna(specs=1.0, look=(-0.3, 0.6), wing_up=during(m, 0.8, 0, 0, 0.2))] + actors)


ROWS = [PL('I'), PL('I  YOU'), PL('I  YOU', 'HE'), PL('I  YOU', 'HE  SHE'), PL('I  YOU', 'HE  SHE  IT'),
        PL('I  YOU', 'HE  SHE  IT', 'WE'), PL('I  YOU', 'HE  SHE  IT', 'WE  THEY')]
EP.shot('pns_flippy', dur=2.6, **P, flip=PL('POINT', 'AND SAY!'), flip_k=ramp(0.2, 1.6), flip_head='POINT AND SAY',
        sfx=[(0.2, 'flap')], cam=move((800, 700, 1.8), (800, 720, 1.7)),
        actors=[myna(specs=1.0, look=(0, 0.6), flap=0.3, wing_up=0.8)])
pns('pns_i', ['m5', 'b5', 'r3'], ROWS[0], flip_from=PL('POINT', 'AND SAY!'), to=(430, 1420, 1.3),
    actors=[rumi(at=(300, 1872), hold='wallet', arms=pick('r3', 'down', SELF), expr=pick('r3', 'curious', 'joy'), look=(0.5, -0.3)),
            bittu(at=(560, 1885), hold='whistle', arms=pick('b5', 'down', SELF), expr=pick('b5', 'curious', 'proud'),
                  look=(-0.3, -0.3), jump=lambda tl, d: 0.2 * abs(math.sin(tl * 6)) if T('b5') < tl < T('b5', 0, end=True) else 0)])
pns('pns_you', ['m6', 'r4', 'b6'], ROWS[1], flip_from=ROWS[0], to=(440, 1430, 1.35),
    actors=[rumi(at=(320, 1872), hold='wallet', arms=pick('r4', 'down', 'point_r'), expr=pick('b6', 'kind', 'shock'),
                 look=(0.8, 0.2), turn=0.3),
            bittu(at=(570, 1885), hold='whistle', arms=pick('b6', 'down', 'point_l'), expr=pick('b6', 'happy', 'smug'),
                  look=(-0.8, -0.3), turn=-0.3)])
pns('pns_he', ['m7', 'r5', 'n2'], ROWS[2], flip_from=ROWS[1], to=(330, 1420, 1.3),
    actors=[nanu(at=G_NANU, expr=pick('n2', 'curious', 'smug'), look=(0.6, -0.1)),
            rumi(at=G_RUMI, hold='wallet', arms=pick('r5', 'down', 'point_l'), expr='joy', look=(-0.8, -0.3), turn=-0.3),
            bittu(at=G_BITTU, hold='whistle', expr='happy', look=(-0.8, -0.3))])
pns('pns_she', ['m8', 'b7', 'r6'], ROWS[3], flip_from=ROWS[2], to=(700, 1430, 1.25),
    sfx=[(at('b7', 0.3, end=True), 'pop')],
    actors=[rumi(at=(360, 1872), hold='wallet', arms=pick('r6', 'down', 'point_r'), expr='joy', look=(0.8, 0.1)),
            bittu(at=(560, 1885), hold='whistle', arms=pick('b7', 'down', 'point_r'), expr='joy', look=(0.8, -0.3)),
            aunty(at=G_AUNTY, arms=pick('b7', 'down', ((0.12, 0.08), (1.1, -2.2)), 0.2, end=True),
                  expr=pick('b7', 'curious', 'proud', 0.2, end=True), look=(-0.5, -0.1)),
            ], post=0.8, props=[SUITCASE])
pns('pns_it', ['m9', 'r7', 'b8', 'n3'], ROWS[4], flip_from=ROWS[3], to=(420, 1300, 1.1),
    sfx=[(at('b8', 0.15, end=True), 'toot'), (at('b8', 0.4, end=True), 'toot')],
    actors=[nanu(at=(140, 1850), expr=pick('n3', 'kind', 'tense'), look=(0.7, -0.1),
                 arms=pick('n3', 'down', ((0.12, 0.08), (0.4, -2.85)), -0.6)),
            rumi(at=(370, 1872), hold='wallet', arms=pick('r7', 'down', 'point_up'), expr='happy', look=(-0.6, -0.9), turn=-0.4),
            bittu(at=(600, 1885), hold='whistle', arms=pick('b8', 'down', 'cheer'), wave=0.0,
                  expr=pick('b8', 'curious', 'joy'), look=(0.2, -0.6),
                  jump=lambda tl, d: 0.3 if T('b8', 0.1, end=True) < tl < T('b8', 0.6, end=True) else 0)])
pns('pns_we', ['m10', 'r8', 'b9'], ROWS[5], flip_from=ROWS[4], to=(440, 1430, 1.35),
    actors=[rumi(at=(370, 1872), hold='wallet', arms=pick('r8', 'down', HUG_R, -0.4), expr='joy', look=(0.4, -0.2), turn=0.2),
            bittu(at=(560, 1885), hold='whistle', arms=pick('r8', 'down', HUG_B, -0.4), expr='joy', look=(-0.4, -0.3),
                  jump=lambda tl, d: 0.2 * abs(math.sin(tl * 6)) if tl > T('b9') else 0)])
pns('pns_they', ['m11', 'b10'], ROWS[6], flip_from=ROWS[5], to=(480, 1380, 1.05),
    actors=[nanu(at=G_NANU, expr='kind', look=(0.6, -0.1)),
            rumi(at=G_RUMI, hold='wallet', expr='happy', look=(0.6, -0.3)),
            bittu(at=G_BITTU, hold='whistle', arms=pick('b10', 'down', BOTH_OUT), expr='proud', look=(0.0, -0.3)),
            aunty(at=G_AUNTY, expr='happy', look=(-0.5, -0.1))], props=[SUITCASE])
EP.shot('seven_words', sub='low', lines=['m12'], pre=0.3, post=0.8, **P, flip=ROWS[6], flip_head='PRONOUNS',
        sfx=[(0.2, 'flap'), (at('m12', 0.3, end=True), 'ting')], flip_k=ramp(0.2, 1.4),
        cam=move(FLIP_CU, (800, 690, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.7, bow=pick('m12', 0.0, 0.3, 0.2, end=True))])
EP.shot('wallet', lines=['r9'], pre=0.3, post=0.9, **P, flip=ROWS[6], flip_head='PRONOUNS',
        cam=move((420, 1440, 1.35), (380, 1460, 1.45)), sfx=[(at('r9', 1.2), 'pop'), (at('r9', 1.4), 'ting')],
        actors=[rumi(at=(320, 1872), hold='wallet', arms=pick('r9', 'down', 'give', 1.0), expr='joy', look=(0.5, 0.2)),
                bittu(at=(570, 1885), hold='whistle', expr='happy', look=(-0.6, -0.3))])
EP.shot('rewrite', dur=3.2, **P, flip=ROWS[6], flip_head='PRONOUNS', cam=move((480, 1420, 1.4), (520, 1400, 1.5)),
        sfx=[(0.4, 'chalk')],
        actors=[rumi(at=(360, 1872), arms='book', hold='notice', expr='thinking', look=(0.2, 0.5), tilt=0.05),
                bittu(at=(600, 1885), hold='whistle', expr='curious', look=(-0.6, 0.0))])
EP.shot('reannounce', sub='low', lines=['b11', 'n4', 'm13'], pre=0.3, post=0.7, **P, music='calm', flip=ROWS[6], flip_head='PRONOUNS',
        cam=glide((600, 1340, 1.3), (560, 1200, 1.05), 'b11', 0.2, 1.4, end=True), sfx=[(0.1, 'toot')],
        actors=[bittu(at=ON_BENCH, scale=1.0, arms='book', hold='notice', expr='proud', look=(0.0, 0.2)),
                rumi(at=(360, 1872), hold='wallet', expr='happy', look=(0.6, -0.5)),
                nanu(at=(140, 1850), expr=pick('n4', 'kind', 'happy'), look=(0.7, -0.2)),
                myna(look=(-0.5, 0.6), specs=1.0, wing_up=during('m13', 0.6))])

# ================================================================ 4. the twist
TRAIN = dict(train_x=lambda tl, d: lerp(1300, 420, smooth(min(tl / 4.6, 1.0))), train_moving=lambda tl, d: 1.0 - smooth(tl / 4.6))
EP.shot('train_in', dur=5.6, **P, **TRAIN, music='playful', flip=PL('9:15  HILLTOP', 'ARRIVING'),
        flip_k=ramp(0.4, 1.8), sfx=[(0.0, 'chug'), (0.4, 'flap'), (2.2, 'horn'), (4.8, 'whistle')],
        cam=move((640, 1150, 1.0), (560, 1250, 1.1)),
        props_front=[SUITCASE],
        actors=[bittu(at=(470, 1885), hold='whistle', expr='joy', arms='cheer', wave=1.0, look=(0.6, -0.4),
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 5))),
                nanu(at=(240, 1860), hold='flag_green', arms=((0.12, 0.08), (2.3, 0.2)), expr='proud', look=(0.4, -0.2)),
                aunty(at=AUNTY_AT, expr='joy', look=(-0.4, -0.4))])
TRAIN_IN = dict(train_x=420, train_moving=0.0, flip=PL('9:15  HILLTOP', 'ARRIVED'))
EP.shot('card', dur=2.8, **P, **TRAIN_IN, cam=move((420, 1420, 1.3), (440, 1440, 1.4)),
        actors=[nanu(at=(240, 1860), arms='give', hold='notice', expr='kind', look=(0.7, 0.3), turn=0.3),
                bittu(at=(470, 1885), arms='down', hold='whistle', expr='happy',
                      look=(-0.7, -0.3), turn=-0.2)])
EP.shot('pronoun_mad', lines=['b12'], pre=0.2, post=0.3, **P, **TRAIN_IN,
        cam=move((560, 1380, 1.2), (540, 1340, 1.35)),
        props_front=[SUITCASE],
        actors=[bittu(at=(470, 1885), hold='whistle', arms=lambda tl, d: ['point_r', 'point_up', 'point_l', 'cheer'][int(tl / 1.4) % 4],
                      expr='joy', look=(0.3, -0.6), jump=lambda tl, d: 0.15 * abs(math.sin(tl * 5))),
                nanu(at=(240, 1860), hold='notice', arms='give', expr='worried', look=(0.7, -0.1)),
                aunty(at=AUNTY_AT, expr=pick('b12', 'curious', 'worried', 2.0), look=(-0.6, -0.2))])
EP.shot('who_what', lines=['a1'], pre=0.2, post=0.4, **P, **TRAIN_IN,
        cam=move((780, 1420, 1.45), (800, 1440, 1.6)), props_front=[SUITCASE],
        actors=[aunty(arms=pick('a1', 'shrug', 'fan', 1.8), wave=1.0, expr=pick('a1', 'shock', 'worried', 1.8),
                      look=(-0.4, -0.4), turn=-0.2),
                bittu(at=(470, 1885), hold='whistle', expr='happy', look=(0.6, -0.4))])
EP.shot('nobody', sub='low', lines=['m14', 'b13'], pre=0.3, post=0.5, **P, **TRAIN_IN,
        cam=glide((860, 640, 1.7), (480, 1420, 1.3), 'm14', 0.2, 1.1, end=True),
        actors=[myna(specs=1.0, look=(-0.6, 0.6), wing_up=0.6),
                bittu(at=(470, 1885), hold='whistle', arms=pick('b13', 'down', 'up'), expr=pick('b13', 'happy', 'shock'),
                      look=(0.6, -0.6), jump=lambda tl, d: 0.3 if T('b13') < tl < T('b13', 0.5) else 0),
                nanu(at=(240, 1860), hold='notice', arms='give', expr='kind', look=(0.7, -0.1))])
EP.shot('real_announce', lines=['b14'], pre=0.4, post=0.4, **P, **TRAIN_IN, music='calm',
        cam=move((540, 1380, 1.2), (520, 1420, 1.35)), sfx=[(0.2, 'toot')], props_front=[SUITCASE],
        actors=[bittu(at=(470, 1885), arms='book', hold='notice', expr='proud', look=(0.0, 0.2)),
                nanu(at=(240, 1860), expr='proud', look=(0.7, 0.2)),
                aunty(at=AUNTY_AT, expr='happy', look=(-0.5, -0.2))])
# Suitcase Aunty hurries off to the train, her suitcase with her
A_GO = lambda: T('a2', -0.3, end=True)   # she sets off just before her line ends
AX = lambda tl, d: lerp(800, 1350, min(max((tl - A_GO()) / 2.4, 0.0), 1.0))
EP.shot('passenger', lines=['a2'], pre=0.2, post=2.2, **P, **TRAIN_IN, music='playful',
        cam=move((780, 1420, 1.3), (860, 1380, 1.15)),
        props_front=[('suitcase', lambda tl, d: AX(tl, d) + 175, 1858, 0.78)],
        actors=[Actor('aunty', 'walk', at=AUNTY_AT, to=(1350, 1850), move=Later(lambda: (A_GO(), A_GO() + 2.4)), scale=1.0,
                      arms=pick('a2', 'cheer', ((0.12, 0.08), (0.6, -0.5)), -0.3, end=True), wave=1.0, expr='joy',
                      look=(0.5, -0.3), jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl < A_GO() else 0)])
EP.shot('not_you', lines=['n5', 'b15'], pre=0.2, post=0.6, **P, **TRAIN_IN,
        cam=move((560, 1420, 1.15), (520, 1440, 1.25)),
        sfx=[(at('n5', 0.4, end=True), 'bleat')],
        actors=[Actor('chompu', 'walk', at=(1200, 1700), to=(760, 1640), move=(0.0, 1.6), scale=0.7),
                nanu(at=(560, 1860), hold='flag_red', arms=((0.12, 0.08), (2.6, 0.2)), expr='tense', look=(0.8, 0.3), turn=0.3),
                bittu(at=(250, 1885), hold='whistle', arms=pick('b15', 'down', 'point_up'), expr=pick('b15', 'happy', 'smug'),
                      look=(0.6, -0.3))])
EP.shots[-1].actors[0].kw.update(bleat=lambda tl, d: 0.9 if T('n5', 0.4, end=True) < tl < T('n5', 1.3, end=True) else 0.0,
                                  eye=lambda tl, d: 0.55 if tl > T('n5', 0.3, end=True) else 1.0)

# ================================================================ 5. ticket words
TIX = [('PRONOUN', 'tw1'), ('I YOU WE', 'tw2'), ('HE SHE IT THEY', 'tw3')]
EP.shot('tickets', dur=3.6, **P, **TRAIN_IN, music='wise', fade=True, cam=move((240, 1080, 2.0), (250, 1110, 2.2)),
        sfx=[(0.4 + 0.9 * i, 'click') for i in range(3)],
        props_front=[('ticket', 225, (lambda i: lambda tl, d: lerp(1080, 1180 + 62 * i, smooth((tl - 0.4 - 0.9 * i) / 0.5)))(i),
                      0.42, dict(word=w, ang=-0.04 + 0.04 * i, a=(lambda i: lambda tl, d: smooth((tl - 0.4 - 0.9 * i) / 0.25))(i)))
                     for i, (w, _) in enumerate(TIX)])
TW = lambda tl, d: (PL('PRONOUN') if tl < T('tw2') else PL('I  YOU  WE') if tl < T('tw3') else PL('HE SHE IT THEY'))
TWK = lambda tl, d: smooth((tl - (T('tw1', 1.0) if tl < T('tw2') else T('tw2', 0.1) if tl < T('tw3') else T('tw3', 0.1))) / 0.9)
EP.shot('ticket_words', sub='low', lines=['tw1', 'tw2', 'tw3'], pre=0.4, post=1.0, **P, **dict(TRAIN_IN, flip=TW),
        flip_k=TWK, flip_head='TICKET WORDS',
        sfx=[(at('tw1', 1.0), 'flap'), (at('tw2', 0.1), 'flap'), (at('tw3', 0.1), 'flap')],
        cam=move(FLIP_CU, (800, 700, 2.0)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.4)])

# ================================================================ 6. try it at home
EP.shot('at_home', lines=['r10', 'b16'], pre=0.4, post=1.2, **P, music='playful',
        cam=move((540, 1420, 1.2), (560, 1460, 1.28)), sfx=[(at('b16', 0.4), 'pop')],
        props_front=[('tiffin', 820, 1900, 0.62, dict(open=lambda tl, d: smooth((tl - T('b16', 0.3)) / 0.5)))],
        actors=[rumi(at=(250, 1640), scale=1.0, hold='wallet', arms=pick('r10', 'give', 'cheer', 5.0), wave=1.0, expr='joy',
                     look=(0.6, 0.6)),
                bittu(at=(560, 1650), scale=1.0, hold='whistle', arms=pick('b16', 'down', 'point_r', 2.5),
                      expr=pick('b16', 'happy', 'smug', 2.5), look=(0.5, 0.4)),
                chompu(at=(1000, 1720), scale=0.6, face=-1, look=(-1, 0.3), eye=0.8)])

# ================================================================ 7. end
EP.shot('end', lines=['m15a', 'm15b'], pre=0.8, post=3.0, set='endcard', tod='morning', music='wise', train_x=420,
        flip=PL('NAME ONCE,', 'THEN A PRONOUN'), flip_head='SHABDPUR JN.', sfx=[(0.4, 'flap')],
        cam=move((540, 1000, 1.0), (540, 980, 1.05)),
        actors=[myna(at=(540, 1500), scale=0.75, specs=1.0, look=(0, 0.2))])
