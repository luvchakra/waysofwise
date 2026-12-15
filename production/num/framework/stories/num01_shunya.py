"""The Ways of Numbers, Season 1, Episode 1: Shunya Is Not Nothing (place value and zero).
Script: /mnt/project-files/waysofwise-maths/s1e01-shunya-is-not-nothing.md (Kunal approved, 2026-12-15)."""
import math
from num.engine import *

EP = Episode(
    id='num01', title='Shunya Is Not Nothing', subtitle='The Ways of Numbers · Episode 1',
    nugget="A zero in the right place can turn one into a hundred.",
    nugget_sub="Ten digits, 0 to 9. What a digit is worth depends on its house: ones, tens or hundreds.",
    source='', tod='morning', rain=False, seed=21,
    quotes=[("Class 3 Maths · Maths Mela", "Chapter 6: House of Hundreds - I"),
            ("Class 4 Maths · Maths Mela", "Chapter 4: Thousands Around Us")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True

EP.lines([
    # 1 cold open
    ('b1', 'babloo', "[proud]Dadi said, tidy the rate board. So I'm rubbing out all these useless round things."),
    ('gi1', 'gilli', "[excited]Sugar for five rupees! A bat for five rupees! I'm buying everything!"),
    ('n1', 'noor', "[shock]Babloo! What did you DO?"),
    ('b2', 'babloo', "[question]I only rubbed out the zeros. Zero means nothing. So nothing changed!"),
    ('d1', 'dadi_n', "[sure]BABLOO! Who is selling my bats for five rupees?"),
    ('b3', 'babloo', "[sure]Mujhe maths nahi, cricket chahiye!"),
    # 2 aaj ka sawaal
    ('n2', 'noor', "[curious]Today's question. If zero means nothing... [question]why did rubbing it out change everything?"),
    # 3 shunya se shuru
    ('s1', 'shunya', "[sarcastic]Useless round thing? USELESS round thing?"),
    ('b4', 'babloo', "[scared]Noor! Dadi's khata is talking!"),
    ('s2', 'shunya', "[proud]Not the khata. Me. Shunya. Zero. I've kept the accounts of this shop for fifty years. [smug]Main kuch nahi... par mere bina kuch nahi! I'm nothing, but nothing works without me."),
    ('n3', 'noor', "[joy]Shunya, can you help us fix the board?"),
    ('s3', 'shunya', "[sure]First, let's understand it. Chalo, Shunya se shuru!"),
    ('s4', 'shunya', "Gilli, count your peanuts."),
    ('gi2', 'gilli', "[excited]One, two, three, four, five, six, seven, eight, nine... [worried]I've run out of numbers!"),
    ('s5', 'shunya', "[kind]Exactly. There are only ten digits, zero to nine. So when you reach ten, you don't need a new digit. You make a group."),
    ('n4', 'noor', "[thinking]Ten loose peanuts make one packet of ten."),
    ('s6', 'shunya', "So we write a one in the tens house, for one packet. [question]And how many loose peanuts are left over?"),
    ('gi3', 'gilli', "[disappointed]None."),
    ('s7', 'shunya', "[proud]So who sits in the ones house? Me! One, zero. Ten. Without me, it's just one. One lonely peanut."),
    ('gi4', 'gilli', "[scared]Don't say lonely. Peanuts have feelings."),
    ('n5', 'noor', "[excited]Let's count it out with Dadi's toffees! One packet has ten toffees. And one box has ten packets."),
    ('b5', 'babloo', "[question]Ten packets of ten... so one box is a hundred toffees?"),
    ('s8', 'shunya', "[joy]Correct! A one in the hundreds house, and me in the other two. One, zero, zero. A hundred."),
    ('n6', 'noor', "[curious]One box. No packets. Five loose toffees."),
    ('s9', 'shunya', "And how do we write \"no packets\"? With me! One, zero, five. A hundred and five."),
    ('b6', 'babloo', "[thinking]And if I rub you out..."),
    ('n7', 'noor', "[shock]It's fifteen! Ninety toffees just disappeared!"),
    ('gi5', 'gilli', "[scared]Somebody check my tin!"),
    ('s10', 'shunya', "[sure]That's my job. I hold the empty place, so every other digit stays in its right house. The same five can mean five, fifty, or five hundred. It depends where it sits."),
    ('b7', 'babloo', "[surprised]So zero is like a guard. He keeps everyone in their seat."),
    ('s11', 'shunya', "[proud]And I'm a desi star. Mathematicians in India wrote numbers with place value and zero, and almost fourteen hundred years ago, Brahmagupta wrote down the rules for doing sums with me. My name travelled too. Shunya became \"sifr\" in Arabic, and later \"zero\"."),
    ('b8', 'babloo', "[surprised]So you're older than Dadi?"),
    ('d2', 'dadi_n', "[sarcastic]Careful, Babloo."),
    # 4 the twist
    ('b9', 'babloo', "[proud]Yesterday I scored ten runs!"),
    ('n8', 'noor', "[sarcastic]One run? Wah, champion."),
    ('b10', 'babloo', "[worried]Wait! Wait! Ten! Shunya, come back!"),
    ('s12', 'shunya', "[smug]Oh, now you need me?"),
    ('b11', 'babloo', "[excited]And one day I'll hit a century. One, zero, zero. Two Shunyas!"),
    ('gi6', 'gilli', "[question]And last week, when Babloo got out on the very first ball..."),
    ('b12', 'babloo', "[disappointed]That was a duck. Zero runs."),
    ('s13', 'shunya', "[sarcastic]Excuse me. I am NOT a duck. [kind]But even a duck tells you something. Exactly how many runs: none."),
    ('d3', 'dadi_n', "[kind]Sorry, everybody. Sugar is fifty again."),
    ('b13', 'babloo', "[kind]Sorry, Shunya. You're my favourite number."),
    ('s14', 'shunya', "[joy]Main kuch nahi... par mere bina kuch nahi!"),
    # 5 number words
    ('s15', 'shunya', "Number Words! Digit: one of the ten symbols, zero to nine, that build every number. Place value: what a digit is worth, because of the house it sits in: ones, tens or hundreds. Placeholder: a zero that keeps a place empty, so a hundred and five doesn't turn into fifteen."),
    # 6 try it at home
    ('n9', 'noor', "[excited]Take three cups and write Hundreds, Tens and Ones on them. A bean in the Hundreds cup is worth a hundred, in Tens it's worth ten, in Ones it's worth one. Make a hundred and five, then a hundred and fifty, then fifteen. Watch what the empty cup does!"),
    ('gi7', 'gilli', "[joy]Or use peanuts. And then eat the ones house."),
    # 7 syllabus
    ('s16', 'shunya', "[sure]A zero in the right place can turn one into a hundred. [kind]Remember, everything starts from Shunya. This was The Ways of Numbers."),
])


# ---- timing helpers: times measured from when a line starts or ends, worked out after the voices are made
def _shot_of(lid):
    return next(s for s in EP.shots if lid in s.line_ids)


def T(lid, dt=0.0, end=False):
    l = EP.L[lid]
    return l['at'] - _shot_of(lid).start + dt + (l['dur'] if end else 0)


def F(lid, f):   # a fraction of the way through a line
    return T(lid) + EP.L[lid]['dur'] * f


def after(lid, a, b, dt=0.0, span=0.5, end=False):
    return lambda tl, d: lerp(a, b, smooth((tl - T(lid, dt, end)) / span))


def pick(lid, a, b, dt=0.0, end=False):
    return lambda tl, d: a if tl < T(lid, dt, end) else b


def at(lid, dt=0.0, end=False):   # an sfx time
    return lambda: T(lid, dt, end)


def over(lid, a, b):   # eased across the whole line
    return lambda tl, d: lerp(a, b, smooth((tl - T(lid)) / max(EP.L[lid]['dur'], 0.1)))


# ---- places in Ek Number Kirana Store
BAB_CRATE = (300, 1650)       # Babloo standing on a crate at the board
BAB_AT, NOOR_AT = (330, 1880), (600, 1872)
TIN = (990, 560)              # Gilli's tin on the top shelf
SHUNYA_AT = (800, 930)        # above Dadi's khata on the counter
S = dict(set='shop')
WIDE = (540, 1060, 1.0)
KIDS = (460, 1440, 1.35)
ON_TIN = (980, 470, 2.4)
ON_SH = (800, 980, 1.9)
CRATE = [('stool', 300, 1650, 1.0)]


def noor(arms='down', expr='neutral', look=(0.5, -0.2), at=NOOR_AT, **kw):
    kw.setdefault('turn', 0.2)
    return Actor('noor', 'stand', at=at, scale=1.15, arms=arms, expr=expr, look=look, **kw)


def babloo(arms='down', expr='neutral', look=(0.4, -0.3), at=BAB_AT, **kw):
    kw.setdefault('turn', 0.2)
    return Actor('babloo', 'stand', at=at, scale=1.12, arms=arms, expr=expr, look=look, **kw)


def gilli(pose='tin', at=TIN, scale=0.8, **kw):
    kw.setdefault('look', (-0.4, 0.3))
    return Actor('gilli', pose, at=at, scale=scale, **kw)


def shunya(at=SHUNYA_AT, scale=1.0, **kw):
    kw.setdefault('look', (-0.3, 0.3))
    return Actor('shunya', 'float', at=at, scale=scale, **kw)


def dadi(at=(900, 1872), **kw):
    kw.setdefault('look', (-0.6, -0.1))
    kw.setdefault('turn', -0.3)
    return Actor('dadi_n', 'stand', at=at, scale=1.08, **kw)


def counting(lid, upto=9, f0=0.02, f1=0.72):
    """How many peanuts Gilli has counted, as she says one ... nine."""
    def k(tl, d):
        if tl < T(lid):
            return 0
        f = (tl - T(lid)) / max(EP.L[lid]['dur'], 0.1)
        return int(min(upto, max(0, (f - f0) / (f1 - f0) * upto + 1)))
    return k


# ================================================================ 1. cold open
EP.shot('wipe', lines=['b1'], pre=0.9, post=0.4, music='playful', **S, props_back=CRATE,
        cam=move((540, 1060, 1.0), (430, 1040, 1.2)), sfx=[(0.3, 'birds'), (at('b1', 0.2, end=True), 'whoosh')],
        actors=[gilli(eye=0.6, look=(-0.6, 0.6)),
                babloo(at=BAB_CRATE, arms='wipe', hold='duster', wave=1.0, expr='proud', look=(-0.4, -0.8), turn=-0.3),
                noor(at=(720, 1872), expr='curious', look=(-0.7, -0.5), turn=-0.3)])
EP.shot('wiped', dur=2.6, set='board', zeros=lambda tl, d: 1 - smooth((tl - 0.3) / 1.9),
        cam=move((540, 960, 1.0), (540, 960, 1.05)), sfx=[(0.3, 'whoosh'), (1.0, 'whoosh'), (1.7, 'whoosh')])
EP.shot('buy', lines=['gi1'], pre=0.2, post=0.3, **S, zeros=0.0, cam=move(ON_TIN, (990, 480, 2.6)),
        actors=[gilli(look=(-0.4, 0.4), smile=1.0, jump=lambda tl, d: 0.25 * abs(math.sin(tl * 6)), tail=1.0)])
EP.shot('crowd', dur=3.4, set='lane_n', board_zeros=0.0, crowd=lambda tl, d: smooth((tl - 0.2) / 2.6),
        cam=move((540, 1200, 1.0), (440, 1240, 1.08)), sfx=[(0.2, 'footsteps'), (1.2, 'footsteps')])
EP.shot('what', lines=['n1', 'b2'], pre=0.2, post=0.4, **S, zeros=0.0, props_back=CRATE, cam=move(KIDS, (480, 1380, 1.28)),
        actors=[babloo(at=BAB_CRATE, arms=pick('b2', 'wipe', 'shrug'), hold=pick('b2', 'duster', None), expr=pick('b2', 'curious', 'happy'),
                       look=(0.7, 0.2), turn=0.3),
                noor(arms=pick('b2', 'up', 'hips'), expr=pick('b2', 'shock', 'angry'), look=(-0.8, -0.6), turn=-0.3,
                     jump=after('n1', 0.25, 0, 0, 0.5))])
EP.shot('shout', lines=['d1', 'b3'], pre=0.2, post=0.5, **S, zeros=0.0, props_back=CRATE,
        cam=move((480, 1300, 1.2), (440, 1380, 1.35), shake=lambda tl, d: 1.0 if T('d1') < tl < T('d1', 1.0) else 0),
        actors=[gilli(eye=1.2, scared=1.0, look=(-0.6, 0.6)),
                babloo(at=BAB_CRATE, arms=pick('b3', 'cover_eyes', 'cheer'), hold=pick('b3', None, 'ball'),
                       expr=pick('b3', 'shock', 'joy'), look=(0.7, 0.0), shake=pick('b3', 0.4, 0.0),
                       jump=lambda tl, d: 0.25 * abs(math.sin(tl * 6)) if tl > T('b3') else 0),
                noor(expr='worried', look=(0.9, -0.4), turn=0.4)])

# ================================================================ 2. aaj ka sawaal
EP.shot('sawaal', lines=['n2'], pre=0.5, post=1.2, set='board', zeros=0.0, music='calm', fade=True,
        sawaal=lambda tl, d: smooth((tl - 0.3) / max(T('n2', end=True) - 0.3, 0.1)),
        cam=move((540, 1020, 1.0), (540, 1120, 1.12)), sfx=[(0.5, 'chalk'), (2.6, 'chalk'), (4.8, 'chalk')])
EP.shot('title', dur=6.8, music='intro', **S, zeros=0.0, sawaal=1.0, props_back=CRATE, cam=move(WIDE, (540, 1180, 1.06)),
        actors=[gilli(look=(-0.5, 0.5)),
                babloo(at=BAB_CRATE, expr='curious', look=(0.6, 0.3), turn=0.3),
                noor(hold='chalk', arms='write', expr='curious', look=(-0.7, -0.6), turn=-0.3)])

# ================================================================ 3. shunya se shuru
EP.shot('khata', lines=['s1'], pre=1.8, post=0.4, music='reveal', **S, zeros=0.0, sawaal=1.0,
        khata_open=lambda tl, d: smooth((tl - 0.2) / 0.8), khata_glow=lambda tl, d: smooth((tl - 0.6) / 0.8),
        cam=move((800, 1100, 1.6), ON_SH, 0, 1.8), sfx=[(0.2, 'shutter'), (0.9, 'ding'), (1.2, 'whoosh')],
        actors=[shunya(at=(800, 930), alpha=lambda tl, d: smooth((tl - 0.9) / 0.6),
                       scale=lambda tl, d: lerp(0.3, 1.0, smooth((tl - 0.9) / 0.9)), frown=0.9, brows=-1.0,
                       arms='hips', look=(-0.6, 0.4))])
EP.shot('talking', lines=['b4'], pre=0.1, post=0.4, **S, zeros=0.0, sawaal=1.0, khata_open=1.0, khata_glow=1.0,
        props_back=CRATE, cam=move((540, 1260, 1.05), (520, 1300, 1.12)),
        actors=[shunya(frown=0.6, brows=-0.6, arms='hips', look=(-0.8, 0.5)),
                babloo(at=BAB_CRATE, arms='cover_eyes', expr='shock', look=(0.8, -0.3), shake=0.4, turn=0.4),
                noor(expr='shock', arms='up', look=(0.7, -0.6), turn=0.4)])
EP.shot('me', lines=['s2'], pre=0.2, post=0.5, **S, zeros=0.0, sawaal=1.0, khata_open=1.0, khata_glow=1.0,
        cam=move(ON_SH, (800, 960, 2.1)), sfx=[(0.3, 'ting')],
        actors=[shunya(smile=lambda tl, d: 0.9 if tl > F('s2', 0.45) else 0.6, brows=0.2,
                       arms=lambda tl, d: 'present' if tl > F('s2', 0.45) else 'point_l', look=(-0.4, 0.1))])
EP.shot('help', lines=['n3', 's3'], pre=0.2, post=0.6, **S, zeros=0.0, sawaal=1.0, khata_open=1.0, khata_glow=1.0,
        props_back=CRATE, cam=move((560, 1240, 1.02), (620, 1100, 1.1)), sfx=[(at('s3', 0.2, end=True), 'whoosh')],
        actors=[gilli(look=(-0.6, 0.5), smile=0.8),
                shunya(smile=0.8, arms=pick('s3', 'down', 'up', 1.6), look=(-0.7, 0.5)),
                babloo(at=BAB_CRATE, expr='curious', look=(0.9, -0.3), turn=0.4),
                noor(arms='hips', expr='joy', look=(0.6, -0.6), turn=0.4)])

# ---- the place-value houses: Shunya's glow
G = dict(set='glow')
SH_G = (540, 330)   # Shunya floats above the houses
GILLI_G = (985, 1900)


def g_shunya(**kw):
    kw.setdefault('look', (0, 0.6))
    return shunya(at=SH_G, scale=0.85, **kw)


EP.shot('count', lines=['s4', 'gi2'], pre=0.6, post=0.4, **G, music='playful', houses=lambda tl, d: smooth(tl / 1.4),
        digits=lambda tl, d: '  ' + (str(counting('gi2')(tl, d)) if counting('gi2')(tl, d) else ' '),
        dk=lambda tl, d: (1, 1, 1), under=lambda tl, d: ((), (), ('peanut', counting('gi2')(tl, d))),
        cam=move((540, 1000, 1.0), (560, 1040, 1.05)), sfx=[(0.1, 'whoosh'), (0.7, 'ding')],
        actors=[g_shunya(arms='present', smile=0.7),
                gilli('sit', at=GILLI_G, scale=0.9, paws=pick('gi2', 'chest', 'count'), nut=pick('gi2', 0, 1, -0.6, end=True),
                      look=(-0.8, -0.3), brows=pick('gi2', 0.0, 1.0, -1.4, end=True))])
EP.shot('group', lines=['s5'], pre=0.2, post=0.4, **G, digits='  9', under=((), (), ('peanut', 9)),
        cam=move((540, 960, 1.0), (540, 900, 1.06)),
        actors=[g_shunya(arms=lambda tl, d: 'present' if tl > F('s5', 0.7) else 'point_up', smile=0.7),
                gilli('sit', at=GILLI_G, scale=0.9, paws='count', nut=1, look=(-0.6, -0.5), brows=0.6)])
EP.shot('packet', lines=['n4', 's6', 'gi3'], pre=0.2, post=0.3, **G,
        digits=lambda tl, d: '   ' if tl < T('s6') else ' 1 ',
        dk=lambda tl, d: (1, smooth((tl - T('s6', 0.8)) / 0.5), 1),
        under=lambda tl, d: ((), (), ('peanut', 9)) if tl < T('n4', 0.6) else ((), ('pnpacket', 1), ()),
        cam=fixed(540, 960, 1.0), sfx=[(at('n4', 0.6), 'pop'), (at('s6', 0.8), 'ding')],
        actors=[g_shunya(arms=pick('s6', 'down', 'point_l', 0.4), smile=0.6),
                gilli('sit', at=GILLI_G, scale=0.9, paws='chest', nut=0, look=(-0.6, -0.5),
                      brows=pick('gi3', 0.0, 1.0), smile=pick('gi3', 0.5, -0.2))])
EP.shot('ten', lines=['s7', 'gi4'], pre=0.2, post=0.5, **G,
        digits=' 10', dk=lambda tl, d: (1, 1, smooth((tl - F('s7', 0.2)) / 0.4) * (0.15 if F('s7', 0.62) < tl < F('s7', 0.92) else 1)),
        under=((), ('pnpacket', 1), ()), cam=move((540, 960, 1.0), (640, 900, 1.1)),
        sfx=[(lambda: F('s7', 0.2), 'ting')],
        actors=[g_shunya(arms=pick('s7', 'down', 'present', 0.5), smile=0.9),
                gilli('sit', at=GILLI_G, scale=0.9, paws='up', nut=0, look=(-0.6, -0.6), scared=pick('gi4', 0, 1),
                      brows=pick('gi4', 0, 1), smile=pick('gi4', 0.4, -0.3))])
EP.shot('toffees', lines=['n5', 'b5'], pre=0.3, post=0.3, **S, zeros=0.0, sawaal=1.0, khata_open=1.0, khata_glow=0.6,
        cam=move((560, 1300, 1.15), (520, 1320, 1.25)),
        actors=[shunya(smile=0.7, look=(-0.7, 0.6), arms='hips'),
                babloo(at=(320, 1880), arms=pick('b5', 'down', 'chin'), expr=pick('b5', 'curious', 'thinking'), look=(0.7, -0.4)),
                noor(arms=pick('n5', 'down', 'hold_up', 0.8), hold=pick('n5', None, 'packet_box', 0.8), expr='joy',
                     look=(-0.6, -0.2), turn=-0.2)])
EP.shot('hundred', lines=['s8'], pre=0.3, post=0.4, **G,
        digits='100', dk=lambda tl, d: (smooth((tl - F('s8', 0.15)) / 0.4), smooth((tl - F('s8', 0.32)) / 0.4),
                                        smooth((tl - F('s8', 0.40)) / 0.4)),
        under=((('box', 1)), (), ()), cam=move((540, 980, 1.0), (540, 960, 1.04)),
        sfx=[(lambda: F('s8', 0.15), 'ding'), (lambda: F('s8', 0.32), 'ting'), (lambda: F('s8', 0.40), 'ting')],
        actors=[g_shunya(arms='up', smile=1.0, wave=0.6)])
EP.shot('onefive', lines=['n6', 's9'], pre=0.3, post=0.6, **G,
        digits=lambda tl, d: '1 5' if tl < F('s9', 0.38) else '105',
        dk=lambda tl, d: (1, smooth((tl - F('s9', 0.38)) / 0.4), 1),
        under=(('box', 1), (), ('toffee', 5)), cam=move((540, 980, 1.0), (540, 960, 1.05)),
        sfx=[(lambda: F('s9', 0.38), 'ting')],
        actors=[g_shunya(arms=lambda tl, d: 'point_up' if tl > F('s9', 0.38) else 'shrug', smile=0.8)])
# Babloo rubs Shunya out: the tens house vanishes and the number squashes to 15
EP.shot('squash', lines=['b6', 'n7', 'gi5'], pre=0.2, post=0.4, **G, music='tension',
        digits='105', squash=lambda tl, d: smooth((tl - T('b6', 0.2, end=True)) / 0.9),
        under=lambda tl, d: (('box', 1), (), ('toffee', 5)) if tl < T('b6', 0.2, end=True) else ((), (), ()),
        number='15', number_k=lambda tl, d: smooth((tl - T('b6', 1.0, end=True)) / 0.5), number_col='#ff9f6b',
        cam=move((540, 980, 1.0), (540, 1060, 1.08)), sfx=[(at('b6', 0.2, end=True), 'whoosh'), (at('b6', 1.0, end=True), 'boing')],
        actors=[g_shunya(alpha=lambda tl, d: 1 - smooth((tl - T('b6', 0.1, end=True)) / 0.5), arms='cover', frown=0.5, brows=0.8),
                gilli('sit', at=GILLI_G, scale=0.9, paws='up', scared=pick('gi5', 0, 1), shake=pick('gi5', 0, 1),
                      look=(-0.5, -0.6), brows=1.0, smile=-0.3)])
EP.shot('guard_job', lines=['s10'], pre=0.3, post=0.4, **G, music='playful',
        digits=lambda tl, d: '105' if tl < F('s10', 0.52) else ('  5' if tl < F('s10', 0.62) else (' 50' if tl < F('s10', 0.71) else '500')),
        squash=lambda tl, d: 1 - smooth(tl / 0.8), number='', cam=move((540, 960, 1.0), (540, 940, 1.04)),
        sfx=[(0.1, 'ding'), (lambda: F('s10', 0.52), 'pop'), (lambda: F('s10', 0.62), 'pop'), (lambda: F('s10', 0.71), 'pop')],
        actors=[g_shunya(alpha=lambda tl, d: smooth(tl / 0.5), arms=lambda tl, d: 'present' if tl < F('s10', 0.5) else 'point_r',
                         smile=0.7)])
EP.shot('guard', lines=['b7'], pre=0.2, post=0.3, **S, zeros=0.0, sawaal=1.0, khata_open=1.0, khata_glow=0.6,
        cam=move((520, 1300, 1.15), (480, 1360, 1.25)),
        actors=[shunya(smile=0.9, look=(-0.8, 0.6), arms='hips'),
                babloo(at=(320, 1880), arms='hips', expr='proud', look=(0.6, -0.5)),
                noor(expr='happy', look=(-0.6, -0.2), turn=-0.2)])
EP.shot('desi', lines=['s11'], pre=0.3, post=0.6, **G, music='wise', houses=lambda tl, d: 1 - smooth(tl / 0.8),
        digits='105',
        number=lambda tl, d: ('628 CE' if tl < F('s11', 0.70) else ('शून्य' if tl < F('s11', 0.85) else
                              ('sifr' if tl < F('s11', 0.95) else 'zero'))),
        number_k=lambda tl, d: smooth((tl - F('s11', 0.42)) / 0.5) * 1.0, number_y=1180, number_size=170,
        number_col='#ffe9a0', cam=move((540, 900, 1.0), (540, 960, 1.06)),
        sfx=[(lambda: F('s11', 0.42), 'ting'), (lambda: F('s11', 0.70), 'ting'), (lambda: F('s11', 0.85), 'ting'),
             (lambda: F('s11', 0.95), 'ting')],
        actors=[shunya(at=(540, 620), scale=1.5, arms=lambda tl, d: 'present' if tl < F('s11', 0.6) else 'wave', wave=0.5,
                       smile=0.9, look=(0, 0.3))])
EP.shot('older', lines=['b8', 'd2'], pre=0.2, post=0.6, **S, zeros=0.0, sawaal=1.0, khata_open=1.0, khata_glow=0.6,
        cam=move((620, 1320, 1.1), (660, 1340, 1.15)),
        actors=[shunya(smile=0.6, look=(-0.7, 0.6), arms='hips'),
                babloo(at=(320, 1880), arms='point_r', expr=pick('d2', 'curious', 'shock'), look=(0.8, -0.4)),
                noor(at=(560, 1872), arms=pick('d2', 'down', 'cover_eyes'), expr='joy', look=(0.6, -0.2), turn=0.2),
                Actor('dadi_n', 'walk', at=(1260, 1872), to=(880, 1872), move=(0.0, 1.6), scale=1.08, arms='hips',
                      expr=pick('d2', 'smug', 'angry'), look=(-0.8, -0.1), turn=-0.3)])

# ================================================================ 4. the twist: Babloo's runs
L_ = dict(set='lane_n', board_zeros=0.0)
BAB_L, NOOR_L = (500, 1880), (260, 1875)
EP.shot('runs', lines=['b9', 'n8'], pre=0.6, post=0.3, **L_, music='playful', fade=True,
        slate=lambda tl, d: '1' if tl > T('b9', 0.5, end=True) - 0.6 else '',
        cam=move((540, 1200, 1.0), (560, 1300, 1.12)), sfx=[(0.2, 'birds'), (at('b9', -0.6, end=True), 'chalk')],
        actors=[babloo(at=BAB_L, hold='chalk', arms=pick('n8', 'write', 'down'), expr='proud', look=(0.8, -0.4), turn=0.4),
                noor(at=NOOR_L, arms=pick('n8', 'down', 'hips'), expr=pick('n8', 'curious', 'smug'), look=(0.8, -0.2), turn=0.3)])
EP.shot('wait', lines=['b10', 's12'], pre=0.2, post=0.4, **L_,
        slate=lambda tl, d: '1' if tl < F('b10', 0.4) else '10', cam=move((560, 1260, 1.08), (640, 1200, 1.12)),
        sfx=[(lambda: F('b10', 0.35), 'chalk'), (at('s12', -0.6), 'whoosh')],
        actors=[shunya(at=(820, 950), alpha=lambda tl, d: smooth((tl - T('s12', -0.6)) / 0.5),
                       scale=0.9, smile=0.6, frown=0, brows=-0.3, arms='hips', look=(-0.8, 0.5)),
                babloo(at=BAB_L, hold='chalk', arms=lambda tl, d: 'write' if tl < F('b10', 0.6) else 'both_up',
                       expr='worried', look=(0.8, -0.4), turn=0.4),
                noor(at=NOOR_L, arms='hips', expr='smug', look=(0.8, -0.2), turn=0.3)])
EP.shot('century', lines=['b11'], pre=0.2, post=0.4, **L_,
        slate=lambda tl, d: '10' if tl < F('b11', 0.5) else '100', cam=move((600, 1240, 1.1), (640, 1240, 1.16)),
        sfx=[(lambda: F('b11', 0.5), 'chalk')],
        actors=[shunya(at=(820, 950), scale=0.9, smile=1.0, arms='up', look=(-0.6, 0.6)),
                babloo(at=BAB_L, hold='ball', arms='cheer', expr='joy', look=(0.7, -0.6), turn=0.3,
                       jump=lambda tl, d: 0.25 * abs(math.sin(tl * 6))),
                noor(at=NOOR_L, arms='clap', expr='happy', look=(0.8, -0.2), turn=0.3)])
EP.shot('duck', lines=['gi6', 'b12', 's13'], pre=0.2, post=0.5, **L_,
        slate=lambda tl, d: '100' if tl < T('b12', 0.3) else '0', cam=move((620, 1240, 1.1), (700, 1150, 1.2)),
        sfx=[(at('b12', 0.3), 'chalk')],
        actors=[gilli('sit', at=(1000, 1150), scale=0.8, look=(-0.8, 0.3), smile=0.8, tail=1.0),
                shunya(at=(820, 950), scale=0.9, frown=pick('s13', 0.0, 0.7), brows=pick('s13', 0.0, -0.8),
                       smile=lambda tl, d: 0.9 if tl > F('s13', 0.45) else 0.4, arms=pick('s13', 'hips', 'point_l'), look=(-0.6, 0.5)),
                babloo(at=BAB_L, arms=pick('b12', 'cheer', 'down'), expr=pick('b12', 'happy', 'worried'), look=(0.7, -0.5), turn=0.3),
                noor(at=NOOR_L, arms='hips', expr='joy', look=(0.8, -0.2), turn=0.3)])
EP.shot('chalk_back', dur=2.6, **S, zeros=lambda tl, d: smooth((tl - 0.3) / 1.9), props_back=CRATE,
        cam=move((420, 1000, 1.25), (420, 980, 1.3)), sfx=[(0.3, 'chalk'), (1.4, 'chalk')],
        actors=[babloo(at=BAB_CRATE, arms='write', hold='chalk', expr='kind', look=(-0.4, -0.8), turn=-0.3)])
EP.shot('sorry', lines=['d3'], pre=0.2, post=0.6, set='lane_n', board_zeros=1.0, slate='0', music='sad',
        groan=lambda tl, d: smooth((tl - 0.1) / max(T('d3', end=True) + 0.4, 1)),
        cam=move((540, 1250, 1.0), (560, 1300, 1.06)), sfx=[(0.2, 'footsteps')],
        actors=[dadi(at=(260, 1872), arms='give', expr='kind', look=(0.8, -0.1), turn=0.4)])
EP.shot('favourite', lines=['b13', 's14'], pre=0.3, post=1.0, **S, zeros=1.0, sawaal=1.0, khata_open=1.0, khata_glow=0.6,
        music='finale', props_back=CRATE, cam=move((560, 1240, 1.1), (680, 1060, 1.2)), sfx=[(at('s14', 0.1), 'ting')],
        actors=[gilli(look=(-0.6, 0.6), smile=1.0, tail=1.0),
                shunya(smile=1.0, arms=pick('s14', 'hips', 'up'), wave=0.4, look=(-0.7, 0.6)),
                babloo(at=BAB_CRATE, arms='wave', expr='kind', look=(0.8, -0.2), turn=0.4, wave=0.6),
                noor(expr='joy', look=(0.6, -0.6), turn=0.4, arms='clap')])

# ================================================================ 5. number words
EP.shot('words', lines=['s15'], pre=0.4, post=1.4, **G, mode='words', music='playful',
        words=lambda tl, d: min(3.0, max(0.0, (tl - T('s15', 1.0)) / max(EP.L['s15']['dur'] - 1.4, 1) * 3.0 + 0.3)),
        cam=fixed(540, 960, 1.0),
        sfx=[(at('s15', 1.2), 'ding'), (lambda: T('s15', 1.2) + (EP.L['s15']['dur'] - 1.4) / 3, 'ding'),
             (lambda: T('s15', 1.2) + (EP.L['s15']['dur'] - 1.4) * 2 / 3, 'ding')],
        actors=[shunya(at=(540, 330), scale=0.85, smile=0.8, arms='present', look=(0, 0.6))])

# ================================================================ 6. try it at home
EP.shot('try', lines=['n9', 'gi7'], pre=0.4, post=0.8, **G, fade=True,
        digits=lambda tl, d: '105' if tl < F('n9', 0.62) else ('150' if tl < F('n9', 0.74) else ' 15'),
        dk=lambda tl, d: (1, 1, 1) if tl < F('n9', 0.74) else (0, 1, 1),
        houses=lambda tl, d: smooth((tl - F('n9', 0.1)) / 0.8),
        cam=move((540, 980, 1.0), (540, 1000, 1.04)),
        sfx=[(lambda: F('n9', 0.5), 'pop'), (lambda: F('n9', 0.62), 'pop'), (lambda: F('n9', 0.74), 'pop')],
        actors=[gilli('sit', at=GILLI_G, scale=0.9, paws='chest', nut=pick('gi7', 0, 1), smile=1.0, look=(-0.6, -0.5),
                      cheeks=pick('gi7', 0, 1, 1.2))])

# ================================================================ 7. end card in the lane at sunset
EP.shot('end', lines=['s16'], pre=0.8, post=3.0, set='lane_n', tod='sunset', board_zeros=1.0, slate='100', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[shunya(at=(540, 1420), scale=1.1, smile=0.9, arms='wave', wave=0.4, look=(0, 0.3)),
                gilli('sit', at=(1000, 1150), scale=0.8, look=(-0.8, 0.3), smile=0.9)])
