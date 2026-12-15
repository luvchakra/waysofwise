"""The Ways of Money, Season 1, Episode 1: The Great Kulfi Swap (barter, and why money works).
Script: /mnt/project-files/waysofwise-money/s1e01-the-great-kulfi-swap.md (Kunal asked for it to be made, 2026-12-15)."""
import math
from mon.engine import *

EP = Episode(
    id='mon01', title='The Great Kulfi Swap', subtitle='The Ways of Money · Episode 1',
    nugget="Money is money because everybody agrees to take it.",
    nugget_sub="Swapping only works when both people want each other's things. Money is the giant yes that everybody accepts.",
    source='', tod='morning', rain=False, seed=31,
    quotes=[("NFO Grades 1-2 handbook", "What is Money?"),
            ("SCO International Finance Olympiad, Grade 1", "Introduction to Money and Value"),
            ("School: money in your maths book", "Classes 1 to 3")])
EP.source_head = 'Find this in your Olympiad and school books'
EP.syllabus = True

EP.lines([
    # 1 cold open: the Sunday haat
    ('m1', 'monty', "[excited]Kulfi Bhaiya! One mango kulfi, please!"),
    ('k1', 'kulfi', "[kind]Twenty rupees, champion."),
    ('m2', 'monty', "[proud]I'll pay with... this! It has real wheels!"),
    ('k2', 'kulfi', "[sarcastic]A car? While I play with your car, my kulfi melts."),
    ('m3', 'monty', "[worried]Then... Gopal Bhaiya! Do you want my car? I'll swap it for bananas, and then I'll swap the bananas for kulfi!"),
    ('g1', 'gopal', "[kind]Sorry, beta. I have a hundred bananas. I don't need a car."),
    ('k3', 'kulfi', "[sure]And I don't need bananas."),
    ('i1', 'ira', "[sure]Monty, you need money for kulfi."),
    ('m4', 'monty', "[disappointed]Money is boring! Why can't I just swap? [upset]Mujhe chahiye! Abhi!"),
    # 2 paise ki paheli
    ('i2', 'ira', "[curious]Today's riddle. Why can't we just swap things? [question]Why do we need money at all?"),
    # 3 sikka uchhalo
    ('c1', 'chavanni', "[smug]Arre, arre! So much noise about a kulfi!"),
    ('m5', 'monty', "[scared]Ira! Nani's gullak is talking!"),
    ('c2', 'chavanni', "[proud]Not the gullak. Me. Chavanni. Twenty-five paise. Born in nineteen eighty-eight. I've been in a sabziwala's pocket, a temple's donation box, a bride's purse and a bus conductor's bag. Twice."),
    ('m6', 'monty', "[question]Twenty-five paise? You can't buy anything!"),
    ('c3', 'chavanni', "[sarcastic]Ab main chalti nahi... [proud]par sab jaanti hoon! I'm not in use any more, but I know everything. Chalo, sikka uchhalo!"),
    ('c4', 'chavanni', "Long, long ago, there was no money. People swapped. That's called barter. The farmer gave rice, and the potter gave him a pot."),
    ('i3', 'ira', "[thinking]That sounds easy."),
    ('c5', 'chavanni', "[kind]Easy... when both people want what the other one has. [curious]Now. This man has a cow. He wants a pair of shoes."),
    ('m7', 'monty', "[excited]So he swaps the cow for the shoes!"),
    ('c6', 'chavanni', "[question]One cow for one pair of shoes? A cow is worth a LOT of shoes. So how does the shoemaker give change? Half a cow?"),
    ('m8', 'monty', "[shock]HALF a cow?"),
    ('d1', 'dheeru', "[thinking]I'll... take... the... slow... half."),
    ('i4', 'ira', "[disgusted]Dheeru! Nobody is cutting the cow."),
    ('c7', 'chavanni', "[sure]Exactly. Barter has two big problems. One: the other person must want your thing, like Kulfi Bhaiya and your car. Two: you can't break a cow into small pieces."),
    ('i5', 'ira', "[curious]So what did people do?"),
    ('c8', 'chavanni', "[proud]They agreed on one thing that everybody would accept. In different places it was grain, or salt, or little shells called cowries. In India, people used cowrie shells for a very long time. Then metal coins. And now..."),
    ('c9', 'chavanni', "...rupees! The farmer sells his rice for rupees. Then he buys shoes with rupees. Nobody needs to want anybody's cow."),
    ('m9', 'monty', "[thinking]So money is like a swap that everybody says yes to."),
    ('c10', 'chavanni', "[joy]Wah, Monty! That's it. Money is something everybody agrees to accept. And rupees come in small pieces, so you can pay twenty for a kulfi and get change."),
    ('i6', 'ira', "[surprised]So money isn't boring. Money is a giant yes!"),
    ('d2', 'dheeru', "[smug]I... said... yes... to... a... leaf... once."),
    # 4 the twist
    ('m10', 'monty', "[proud]Kulfi Bhaiya! Real money this time! A coin!"),
    ('k4', 'kulfi', "[surprised]A chavanni? Beta, twenty-five paise coins stopped being money in twenty eleven. Nobody takes those now."),
    ('m11', 'monty', "[question]But she's a real coin! She's metal! She has a rhino!"),
    ('c11', 'chavanni', "[kind]See, Monty? I'm the same coin I always was. But the day everybody stopped accepting me, I stopped being money. Money only works when everybody agrees."),
    ('m12', 'monty', "[disappointed]So you're just a very shiny button."),
    ('c12', 'chavanni', "[sarcastic]A very WISE shiny button, thank you."),
    ('m13', 'monty', "[shock]He didn't even ask if you have bananas!"),
    ('mu1', 'mumma', "[sarcastic]That's the point of money, Monty."),
    ('m14', 'monty', "[joy]Thank you, Mumma! Money is the best yes in the world."),
    # 5 money words
    ('c13', 'chavanni', "Money Words! Barter: swapping one thing for another thing, without money. Money: something everybody agrees to accept when we buy and sell. Rupee: the money of India. And this is its sign."),
    # 6 try it at home
    ('i7', 'ira', "[excited]Play the swap game! Give everyone in your family three things from home. Try to get a biscuit from someone just by swapping. Then play again, but this time everyone gets ten buttons to use as money. Which game is faster?"),
    ('m15', 'monty', "[joy]And whoever gets the biscuit shares it with me."),
    # 7 olympiad card
    ('c14', 'chavanni', "[sure]Money is money because everybody agrees to take it. [kind]Count it, save it, grow it. This was The Ways of Money."),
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


def hop(tl, d):
    return 0.22 * abs(math.sin(tl * 6))


# ---- places at the Sunday haat
H = dict(set='haat')
KB_AT = (985, 1875)        # Kulfi Bhaiya, by his cart's handle
MON_AT = (480, 1880)
IRA_AT = (200, 1875)
GOP_AT = (330, 1590)       # Gopal Bhaiya, by his banana cart at the back
WIDE = (540, 1180, 1.0)


def monty(arms='down', expr='neutral', look=(0.6, -0.3), at=MON_AT, **kw):
    kw.setdefault('turn', 0.25)
    return Actor('monty', 'stand', at=at, scale=1.12, arms=arms, expr=expr, look=look, **kw)


def ira(arms='down', expr='neutral', look=(0.5, -0.2), at=IRA_AT, **kw):
    kw.setdefault('turn', 0.2)
    return Actor('ira', 'stand', at=at, scale=1.12, arms=arms, expr=expr, look=look, **kw)


def kulfi(arms='down', expr='kind', look=(-0.7, 0.1), at=KB_AT, **kw):
    kw.setdefault('turn', -0.3)
    return Actor('kulfi', 'stand', at=at, scale=1.05, arms=arms, expr=expr, look=look, **kw)


def gopal(arms='down', expr='kind', look=(0.5, 0.1), **kw):
    kw.setdefault('turn', 0.2)
    return Actor('gopal', 'stand', at=GOP_AT, scale=0.78, arms=arms, expr=expr, look=look, **kw)


def chavanni(at=(470, 988), scale=0.9, **kw):
    kw.setdefault('look', (0.2, 0.4))
    return Actor('chavanni', 'float', at=at, scale=scale, **kw)


def dheeru(**kw):
    kw.setdefault('look', (-0.5, 0.2))
    return Actor('dheeru', 'sit', at=(850, 1432), scale=0.6, face=-1, **kw)


# ================================================================ 1. cold open: the Sunday haat
EP.shot('open', lines=['m1'], pre=1.8, post=0.3, music='playful', **H, bell=lambda tl, d: 1.0 if 0.3 < tl < 1.3 else 0.0,
        cam=move(WIDE, (640, 1300, 1.12)), sfx=[(0.2, 'birds'), (0.3, 'bell'), (0.5, 'footsteps')],
        actors=[kulfi(arms='hips', expr='happy'),
                Actor('monty', 'walk', at=(-120, 1880), to=MON_AT, move=(0.2, 1.6), scale=1.12, arms='hold_up', hold='car',
                      expr='joy', look=(0.7, -0.4), turn=0.3)])
EP.shot('twenty', lines=['k1', 'm2'], pre=0.2, post=0.4, **H, cam=move((700, 1360, 1.2), (660, 1380, 1.28)),
        actors=[kulfi(arms=pick('k1', 'hips', 'offer', 0.2), expr='kind', flip_arms=True),
                monty(arms=pick('m2', 'down', 'coin_up', 0.6), hold='car', expr=pick('m2', 'happy', 'proud'),
                      jump=after('m2', 0.0, 0.0, 0.6))])
EP.shot('melts', lines=['k2'], pre=0.2, post=0.4, **H, cam=move((900, 1340, 1.6), (920, 1320, 1.75)),
        actors=[kulfi(arms='hips', expr='smug', look=(-0.8, 0.3))])
EP.shot('gopal', lines=['m3', 'g1', 'k3'], pre=0.2, post=0.4, **H, cam=move((560, 1420, 1.25), (440, 1440, 1.35)),
        actors=[gopal(arms=pick('g1', 'down', 'shrug'), expr=pick('g1', 'curious', 'kind'), look=(0.7, 0.3)),
                kulfi(arms=pick('k3', 'hips', 'shrug'), expr='smug'),
                monty(arms=lambda tl, d: 'coin_up' if tl < F('m3', 0.6) else 'point_l', hold='car', expr='worried',
                      look=(-0.8, -0.4), turn=-0.2)])
EP.shot('ira', lines=['i1', 'm4'], pre=1.2, post=0.6, **H, cam=move((420, 1380, 1.15), (380, 1420, 1.25)),
        sfx=[(0.2, 'footsteps')],
        actors=[Actor('ira', 'walk', at=(-120, 1875), to=IRA_AT, move=(0.0, 1.2), scale=1.12, arms='down', hold='diary',
                      expr='kind', look=(0.7, -0.1), turn=0.3),
                monty(hold='car', arms=pick('m4', 'down', 'both_up', 0.5), expr=pick('m4', 'curious', 'angry'),
                      look=(-0.8, -0.2), turn=-0.3, jump=lambda tl, d: hop(tl, d) if tl > F('m4', 0.55) else 0)])

# ================================================================ 2. paise ki paheli
EP.shot('paheli', lines=['i2'], pre=0.5, post=1.2, set='fridge', music='calm', fade=True,
        pk=lambda tl, d: smooth((tl - 0.3) / max(T('i2', end=True) - 0.3, 0.1)),
        cam=move((560, 1000, 1.05), (560, 1060, 1.12)), sfx=[(0.5, 'chalk'), (2.6, 'chalk'), (4.8, 'chalk')],
        actors=[ira(at=(890, 1880), arms='write', hold='marker', expr='curious', look=(-0.8, -0.5), turn=-0.3)])
EP.shot('title', dur=6.4, music='intro', set='fridge', pk=1.0, cam=move((540, 1020, 1.0), (540, 1100, 1.05)),
        actors=[ira(at=(890, 1880), hold='diary', expr='thinking', look=(-0.6, -0.4), turn=-0.3, arms='chin')])

# ================================================================ 3. sikka uchhalo: the children's room
R = dict(set='room')
SHELF_C = (470, 988)                  # Chavanni standing on the shelf
MON_R, IRA_R = (560, 1880), (200, 1880)
ON_SHELF = (430, 1040, 1.9)
DHEERU_CAM = (840, 1380, 2.6)
EP.shot('rattle', dur=2.4, **R, music='reveal', rattle=lambda tl, d: 1.0 if 0.2 < tl < 2.0 else 0.0,
        cam=move((340, 1000, 2.0), (360, 1000, 2.1)), sfx=[(0.3, 'ting'), (0.7, 'ting'), (1.1, 'ting'), (1.5, 'ting')])
EP.shot('rollout', lines=['c1'], pre=1.6, post=0.4, **R, cam=move((360, 1000, 2.0), ON_SHELF, 0, 1.6),
        sfx=[(0.1, 'pop'), (0.3, 'whir')],
        actors=[Actor('chavanni', 'float', at=(300, 932), to=SHELF_C, move=(0.1, 1.4), scale=0.9, bob=0,
                      roll=lambda tl, d: smooth(min(1, max(0, (tl - 0.1) / 1.3))) * 6.0,
                      dy=lambda tl, d: -math.sin(min(1, max(0, (tl - 0.1) / 1.3)) * math.pi) * 30,
                      smile=0.9, arms='hips', look=(-0.6, 0.5), brows=-0.3)])
EP.shot('talking', lines=['m5'], pre=0.1, post=0.4, **R, cam=move((420, 1300, 1.05), (440, 1320, 1.12)),
        actors=[chavanni(arms='hips', smile=0.8, look=(0.3, 0.6)),
                monty(at=MON_R, arms='cover_eyes', expr='shock', look=(-0.6, -0.8), shake=0.4, turn=-0.2),
                ira(at=IRA_R, expr='shock', arms='up', look=(0.6, -0.7), turn=0.3)])
EP.shot('me', lines=['c2'], pre=0.2, post=0.5, **R, cam=move(ON_SHELF, (460, 1010, 2.2)), sfx=[(0.3, 'ting')],
        actors=[chavanni(smile=lambda tl, d: 0.9 if tl > F('c2', 0.3) else 0.6,
                         arms=lambda tl, d: 'present' if tl < F('c2', 0.3) else ('point_up' if tl < F('c2', 0.55) else 'wave'),
                         wave=0.4, look=(0.3, 0.3))])
EP.shot('cantbuy', lines=['m6'], pre=0.2, post=0.3, **R, cam=move((480, 1320, 1.15), (500, 1340, 1.2)),
        actors=[chavanni(arms='hips', frown=0.5, brows=-0.6),
                monty(at=MON_R, arms='shrug', expr='curious', look=(-0.6, -0.8), turn=-0.2),
                ira(at=IRA_R, expr='curious', look=(0.6, -0.7), turn=0.3, hold='diary')])
FLIP = lambda tl, d: smooth(min(1, max(0, (tl - T('c3', 0.15, end=True)) / 1.2)))
EP.shot('uchhalo', lines=['c3'], pre=0.2, post=1.6, **R, cam=move(ON_SHELF, (500, 900, 1.5), 0, None),
        sfx=[(at('c3', 0.15, end=True), 'whoosh'), (at('c3', 0.4, end=True), 'whir')],
        actors=[chavanni(smile=lambda tl, d: 0.9 if tl > F('c3', 0.35) else 0.3, frown=lambda tl, d: 0.4 if tl < F('c3', 0.35) else 0,
                         arms=lambda tl, d: 'cover' if tl < F('c3', 0.35) else ('present' if tl < F('c3', 0.8) else 'up'),
                         spin=lambda tl, d: FLIP(tl, d) * 4.0, dy=lambda tl, d: -FLIP(tl, d) * 420,
                         dx=lambda tl, d: FLIP(tl, d) * 70, glow=FLIP, sparkle=FLIP)])

# ---- Chavanni's glow
G = dict(set='chakkar')
CH_G = (540, 330)


def g_chav(**kw):
    kw.setdefault('look', (0, 0.6))
    kw.setdefault('glow', 1.0)
    kw.setdefault('sparkle', 1.0)
    return chavanni(at=CH_G, scale=0.85, **kw)


EP.shot('barter', lines=['c4', 'i3'], pre=0.6, post=0.4, **G, music='wise', mode='barter',
        figures=lambda tl, d: smooth(tl / 1.0), swap=lambda tl, d: smooth((tl - F('c4', 0.72)) / 1.6),
        cam=move((540, 1300, 1.0), (540, 1380, 1.08)), sfx=[(0.1, 'whoosh'), (lambda: F('c4', 0.72), 'whoosh')],
        actors=[g_chav(arms='present', smile=0.7, spin=lambda tl, d: max(0, 1 - tl / 0.8) * 2)])
EP.shot('cow', lines=['c5', 'm7', 'c6'], pre=0.3, post=0.3, **G, mode='cow',
        figures=lambda tl, d: smooth((tl - F('c5', 0.45)) / 0.8),
        bubble=lambda tl, d: smooth((tl - F('c5', 0.85)) / 0.6), half=lambda tl, d: smooth((tl - F('c6', 0.82)) / 0.8),
        cam=move((540, 1300, 1.0), (440, 1400, 1.1)),
        sfx=[(lambda: F('c5', 0.45), 'whoosh'), (lambda: F('c5', 0.85), 'pop'), (lambda: F('c6', 0.82), 'boing')],
        actors=[g_chav(arms=lambda tl, d: 'shrug' if tl > F('c6', 0.4) else 'present', smile=0.6,
                       brows=lambda tl, d: 0.6 if tl > F('c6', 0.4) else 0)])
EP.shot('half', lines=['m8'], pre=0.1, post=0.3, **R, cam=fixed(500, 1320, 1.2),
        actors=[monty(at=MON_R, arms='up', expr='shock', look=(-0.4, -0.8), turn=-0.2,
                      jump=lambda tl, d: 0.25 * smooth(min(1, tl / 0.3)) * (1 - smooth(max(0, (tl - 0.5) / 0.3))))])
EP.shot('dheeru', lines=['d1'], pre=2.2, post=0.6, **R, music='playful', cam=move((840, 1400, 2.4), DHEERU_CAM),
        actors=[dheeru(out=lambda tl, d: smooth(tl / 2.2), eye=0.9, smile=0.4)])
EP.shot('nobody', lines=['i4'], pre=0.1, post=0.4, **R, cam=move((520, 1340, 1.05), (560, 1360, 1.1)),
        actors=[dheeru(out=1.0, smile=0.5),
                chavanni(arms='cover', smile=0.9),
                monty(at=MON_R, arms='down', expr='joy', look=(0.8, -0.2), turn=0.3),
                ira(at=IRA_R, arms='hips', expr='angry', look=(1.0, -0.3), turn=0.4)])
EP.shot('problems', lines=['c7', 'i5'], pre=0.2, post=0.4, **G, mode='cow', half=1.0,
        cam=move((540, 900, 1.0), (540, 960, 1.04)),
        sfx=[(lambda: F('c7', 0.3), 'ding'), (lambda: F('c7', 0.72), 'ding')],
        actors=[g_chav(arms=lambda tl, d: 'point_up' if F('c7', 0.28) < tl < F('c7', 0.7) else 'present', smile=0.6)])
EP.shot('history', lines=['c8', 'c9'], pre=0.3, post=0.5, **G, mode='history',
        stage=lambda tl, d: (0 if tl < F('c8', 0.45) else min(1.0, (tl - F('c8', 0.45)) / 0.6))
        + (0 if tl < F('c8', 0.86) else min(1.0, (tl - F('c8', 0.86)) / 0.6))
        + (0 if tl < T('c9', 0.0) else min(1.0, (tl - T('c9')) / 0.6)),
        cam=move((540, 1100, 1.0), (540, 1200, 1.06)),
        sfx=[(lambda: F('c8', 0.45), 'ting'), (lambda: F('c8', 0.86), 'ting'), (at('c9'), 'ding')],
        actors=[g_chav(arms=lambda tl, d: 'up' if tl > T('c9') else 'present', smile=0.8,
                       spin=lambda tl, d: smooth(min(1, max(0, (tl - T('c9')) / 0.8))) * 2)])
EP.shot('sayyes', lines=['m9', 'c10'], pre=0.2, post=0.4, **R, cam=move((470, 1180, 1.25), ON_SHELF, None, None),
        sfx=[(at('c10'), 'ting')],
        actors=[chavanni(arms=pick('c10', 'hips', 'up'), smile=pick('c10', 0.7, 1.0), wave=0.3),
                monty(at=MON_R, arms=pick('m9', 'down', 'chin', 0.1), expr=pick('c10', 'thinking', 'joy'),
                      look=(-0.6, -0.8), turn=-0.2),
                ira(at=IRA_R, expr='happy', look=(0.6, -0.7), turn=0.3, hold='diary')])
EP.shot('giantyes', lines=['i6'], pre=0.2, post=0.3, **R, cam=move((380, 1350, 1.2), (330, 1380, 1.3)),
        actors=[ira(at=IRA_R, arms='both_up', expr='joy', look=(0.7, -0.6), turn=0.3, jump=after('i6', 0.0, 0.0)),
                monty(at=MON_R, expr='happy', look=(-0.8, -0.2), turn=-0.3)])
EP.shot('leaf', lines=['d2'], pre=0.3, post=0.9, **R, cam=move(DHEERU_CAM, (850, 1370, 2.8)),
        actors=[dheeru(out=1.0, smile=0.8, lids=0.55)])

# ================================================================ 4. the twist
MON_T = (520, 1880)
COIN_UP = (680, 1345)       # Chavanni held up high in Monty's hand
EP.shot('realmoney', lines=['m10'], pre=1.0, post=0.3, **H, music='playful', fade=True, cam=move(WIDE, (680, 1320, 1.15)),
        sfx=[(0.2, 'footsteps')],
        actors=[kulfi(arms='hips', expr='curious'),
                Actor('monty', 'walk', at=(-120, 1880), to=MON_T, move=(0.0, 1.0), scale=1.12, arms='coin_up',
                      expr='proud', look=(0.6, -0.4), turn=0.3),
                Actor('chavanni', 'float', at=(-120 + 160, 1345), to=COIN_UP, move=(0.0, 1.0), scale=0.5, bob=0.3,
                      arms='hips', smile=0.6, look=(0.7, 0.2))])
EP.shot('stopped', lines=['k4'], pre=0.2, post=0.4, **H, music='tension', cam=move((860, 1330, 1.45), (880, 1320, 1.55)),
        actors=[Actor('chavanni', 'float', at=COIN_UP, scale=0.5, arms='cover', frown=0.4, look=(0.7, 0)),
                kulfi(arms=pick('k4', 'shrug', 'shrug'), expr='curious', look=(-0.8, 0.0))])
EP.shot('rhino', lines=['m11'], pre=0.2, post=0.3, **H, cam=move((600, 1380, 1.3), (620, 1360, 1.38)),
        actors=[Actor('chavanni', 'float', at=COIN_UP, scale=0.5, spin=lambda tl, d: 0.5 if F('m11', 0.7) < tl < F('m11', 0.98) else 0.0,
                      arms='down', look=(-0.6, 0.4)),
                monty(at=MON_T, arms='coin_up', expr='worried', look=(0.7, -0.4), turn=0.3)])
EP.shot('agree', lines=['c11'], pre=0.3, post=0.5, **H, music='sad', cam=move((660, 1380, 1.8), (680, 1360, 2.0)),
        actors=[Actor('chavanni', 'float', at=COIN_UP, scale=0.5, arms=lambda tl, d: 'present' if tl < F('c11', 0.6) else 'chin',
                      smile=0.5, look=(-0.7, 0.5)),
                monty(at=MON_T, arms='coin_up', expr='worried', look=(0.6, -0.6), turn=0.3)])
EP.shot('button', lines=['m12', 'c12'], pre=0.2, post=0.4, **H, cam=move((600, 1380, 1.35), (640, 1360, 1.4)),
        actors=[Actor('chavanni', 'float', at=COIN_UP, scale=0.5, arms=pick('c12', 'down', 'hips'),
                      frown=pick('c12', 0.0, 0.3), brows=pick('c12', 0.0, -0.7), look=(-0.6, 0.5)),
                monty(at=MON_T, arms='coin_up', expr='worried', look=(0.7, -0.5), turn=0.3)])
EP.shot('mumma', dur=4.2, **H, music='playful', cam=move((660, 1320, 1.12), (720, 1300, 1.16)),
        sfx=[(0.1, 'footsteps'), (2.7, 'bell')], bell=lambda tl, d: 1.0 if 2.6 < tl < 3.4 else 0.0,
        actors=[kulfi(arms=lambda tl, d: 'down' if tl < 2.3 else 'offer', expr='happy', flip_arms=True),
                Actor('mumma', 'walk', at=(-160, 1880), to=(700, 1880), move=(0.2, 2.2), scale=1.05,
                      arms=lambda tl, d: 'down' if tl < 2.0 else 'give', hold='bag_note', expr='kind', look=(0.7, 0.0), turn=0.3),
                monty(at=(330, 1880), arms='down', expr='curious', look=(0.8, -0.3), turn=0.3)])
EP.shot('bananas', lines=['m13', 'mu1'], pre=0.2, post=0.4, **H, cam=move((540, 1360, 1.15), (560, 1340, 1.2)),
        actors=[Actor('chavanni', 'float', at=(250, 1250), scale=0.5, arms='hips', smile=0.9, look=(0.7, 0.4)),
                monty(at=(330, 1880), arms=pick('m13', 'both_up', 'both_up'), hold='kulfi', expr='shock', look=(0.8, -0.4)),
                Actor('mumma', 'stand', at=(700, 1880), scale=1.05, arms=pick('mu1', 'down', 'hips'), hold='bag',
                      expr=pick('mu1', 'kind', 'smug'), look=(-0.7, -0.1), turn=-0.3),
                kulfi(arms='hips', expr='happy')])
EP.shot('bestyes', lines=['m14'], pre=0.2, post=1.2, **H, music='finale', cam=move((420, 1380, 1.3), (400, 1400, 1.4)),
        sfx=[(at('m14', 0.2, end=True), 'gulp')],
        actors=[Actor('chavanni', 'float', at=(250, 1250), scale=0.5, arms='up', smile=1.0, wave=0.5, look=(0.6, 0.4)),
                monty(at=(330, 1880), arms=lambda tl, d: 'chin' if tl > T('m14', 0.0, end=True) else 'wave', hold='kulfi',
                      expr='joy', look=(0.8, -0.3), turn=0.3, wave=0.5)])

# ================================================================ 5. money words
EP.shot('words', lines=['c13'], pre=0.4, post=1.6, **G, mode='words', music='playful', fade=True,
        words=lambda tl, d: min(3.0, max(0.0, (tl - T('c13', 1.0)) / max(EP.L['c13']['dur'] - 1.4, 1) * 3.0 + 0.3)),
        cam=fixed(540, 960, 1.0),
        sfx=[(at('c13', 1.2), 'ting'), (lambda: T('c13', 1.2) + (EP.L['c13']['dur'] - 1.4) / 3, 'ting'),
             (lambda: T('c13', 1.2) + (EP.L['c13']['dur'] - 1.4) * 2 / 3, 'ting')],
        actors=[g_chav(arms='present', smile=0.8, spin=lambda tl, d: tl * 0.25)])

# ================================================================ 6. try it at home
EP.shot('try', lines=['i7', 'm15'], pre=0.4, post=0.8, **R, fade=True, cam=move((400, 1340, 1.08), (420, 1300, 1.14)),
        props_back=[('car', 820, 1800, 0.9)],
        actors=[chavanni(arms='hips', smile=0.9),
                ira(at=IRA_R, arms=lambda tl, d: 'up' if tl < F('i7', 0.15) else ('give' if tl < F('i7', 0.8) else 'hips'),
                    hold='diary', expr='joy', look=(0.6, -0.3), turn=0.3),
                monty(at=MON_R, arms=pick('m15', 'down', 'cheer'), expr=pick('m15', 'curious', 'joy'), look=(-0.7, -0.3),
                      turn=-0.2, jump=lambda tl, d: hop(tl, d) if tl > T('m15') else 0)])

# ================================================================ 7. end card at the haat, at sunset
EP.shot('end', lines=['c14'], pre=0.8, post=3.0, **H, tod='sunset', sky_tod='sunset', music='wise', cam=move((540, 1060, 1.0), (540, 1000, 1.06)),
        sfx=[(0.4, 'ting')],
        actors=[chavanni(at=(560, 1420), scale=1.2, smile=0.9, arms='wave', wave=0.4, glow=0.6, look=(0, 0.3)),
                monty(at=(250, 1880), arms='chin', hold='kulfi', expr='joy', look=(0.6, -0.4), turn=0.3)])
