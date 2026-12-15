"""The Ways of Superstitions, Season 1, Episode 4: Nails After Dark (never cut your nails after sunset)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wos.engine import *
from wos import hindi
from ep04_lines import LINES, NEW_WORDS
hindi.WORDS.update(NEW_WORDS)

EP = Episode(
    id='wos04', title='Nails After Dark', subtitle='The Ways of Superstitions · Episode 4',
    nugget="Ask why a rule began. If the reason is gone, the rule can retire.",
    nugget_sub="Kaalu's Rule #4.",
    source='', tod='night', rain=False, seed=14)
EP.lines(LINES)
import ep04_sets as S04

EP.quotes = [("Your nail plate is made of keratin, the same protein as hair. It has no nerves, so cutting it doesn't hurt.",
              "Nail anatomy: the nail plate is dead, hardened keratin"),
             ("India announced that its last villages were connected to electricity in April 2018.",
              "Government of India, village electrification (DDUGJY)")]
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

WARM = (1.03, 0.98, 0.9)          # living room under a warm bulb
SEPIA = (1.1, 0.88, 0.64)         # Dadi's memory
FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
K_SHELF = lambda **k: Actor('kaalu', 'sit', at=(215, 1058), scale=0.55, **k)   # Kaalu on top of the cabinet


def hold(fn):
    """person(prop=...) takes a drawing function; the engine would call a bare callable as a keyframe."""
    return lambda tl, d: fn


def in_hand(**kw):
    return hold(lambda ctx, hands, s, lw, t: S04.clipper(ctx, hands[1][0], hands[1][1] - 6 * s, 0.75 * s / 1.26, ang=-0.5, **kw))


TARA_CLIP = hold(lambda ctx, hands, s, lw, t: S04.clipper(ctx, hands[1][0] + 10, hands[1][1] - 10, 0.8, ang=-0.3,
                                                          open_=max(0.0, math.sin(t * 5.2)) ** 8))
TRAY = hold(lambda ctx, hands, s, lw, t: S04.tray(ctx, (hands[0][0] + hands[1][0]) / 2, hands[0][1] + 8, 0.9, t))
BLADE = hold(lambda ctx, hands, s, lw, t: (poly(ctx, [(hands[1][0] - 4, hands[1][1] - 10), (hands[1][0] + 46, hands[1][1] - 34),
                                                      (hands[1][0] + 50, hands[1][1] - 24), (hands[1][0] + 2, hands[1][1])]),
                                           fill_stroke(ctx, '#d8dde2', 3, LINE)))
DROP = 1.25   # when Pappu lets go of the tray in the cold open


def tray_fall(ctx, tl, tg, d):
    k = max(0.0, (tl - DROP) / 1.3)   # slow-motion fall
    if tl < DROP:
        return
    kk = min(k, 1.0)
    y = lerp(1382, 1860, kk ** 2)
    S04.tray(ctx, 900 - 40 * kk, y, 0.9, tg, ang=kk * 2.6 if k < 1 else 0.15, cups=0)
    S04.flying_cups(ctx, 900, 1370, min(k, 0.9), tg)
    S04.puddle(ctx, 860, 1880, smooth((tl - DROP - 1.3) / 0.6))


# ---- title: night, the living room. Tara clips her nails, Kaalu watches from the cabinet
EP.shot('title', dur=6.6, set='home', tint=WARM, cam=move((560, 1250, 1.05), (600, 1350, 1.22)), music='intro',
        sfx=[(0.2, 'crickets'), (2.2, 'clip'), (3.4, 'clip'), (4.6, 'clip'), (5.8, 'clip')],
        actors=[Actor('tara', 'sit', at=(640, 1800), scale=0.95, arms='book', prop=TARA_CLIP, expr='happy', look=(0.1, 0.5), tilt=0.05),
                K_SHELF(eye=0.6, smile=0.3, look=(0.7, 0.3))])

# ---- cold open: Pappu walks in with chai, hears the click, drops the tray in slow motion
EP.shot('chai', lines=['p1', 't1'], pre=1.6, post=0.8, set='home', tint=WARM, music='playful',
        cam=move((660, 1300, 1.0), (680, 1340, 1.1), shake=lambda tl, d: 0.6 if DROP + 1.2 < tl < DROP + 1.7 else 0),
        sfx=[(0.9, 'clip'), (DROP + 1.3, 'clang')], fx=tray_fall,
        actors=[Actor('tara', 'sit', at=(520, 1800), scale=0.95, arms=lambda tl, d: 'book' if tl < 2.8 else 'shrug', prop=lambda tl, d: TARA_CLIP(tl, d) if tl < 2.8 else None,
                      expr=lambda tl, d: 'happy' if tl < 2.0 else ('shock' if tl < 4.0 else 'curious'), look=(0.7, -0.1), turn=0.25),
                Actor('pappu', 'walk', at=(1350, 1900), to=(900, 1900), move=(0, 1.1), scale=1.0, front=True,
                      arms=lambda tl, d: 'book' if tl < DROP else ('up' if tl < 3.2 else 'point_l'),
                      prop=lambda tl, d: TRAY(tl, d) if tl < DROP else None,
                      expr=lambda tl, d: 'happy' if tl < 1.0 else 'shock', jump=lambda tl, d: 0.3 if 1.0 < tl < 1.4 else 0,
                      look=(-0.6, 0.1), turn=-0.3, sweat=lambda tl, d: 1.0 if tl > 1.5 else 0.0),
                K_SHELF(eye=0.7, smile=0.2, look=(0.8, 0.4))])

# ---- the mess, and Kaalu says hello
EP.shot('mess', lines=['k1'], pre=0.3, post=0.6, set='home', tint=WARM, music='playful',
        cam=move((600, 1450, 1.05), (420, 1280, 1.3)), props_back=[('puddle', 860, 1880, 1.0)],
        props_front=[('tray', 820, 1880, 0.9, {'cups': 0})],
        actors=[Actor('pappu', 'stand', at=(900, 1900), scale=1.0, front=True, arms='up', expr='shock', look=(-0.2, 0.6), sweat=1.0, turn=-0.2),
                K_SHELF(eye=0.8, smile=0.4, look=(0.0, 0.1))])

# ---- the belief: Pappu confiscates the clipper and locks it in the drawer
EP.shot('lock', lines=['p2'], pre=0.4, post=1.0, set='home', tint=WARM, music='tension',
        locked=ease(0, 1, 4.6, 5.0), drawer=lambda tl, d: smooth((tl - 2.0) / 0.5) * (1 - smooth((tl - 3.4) / 0.4)),
        cam=move((560, 1320, 1.05), (520, 1300, 1.1)), sfx=[(2.0, 'whoosh'), (3.8, 'thud'), (4.6, 'lock')],
        props_back=[('puddle', 860, 1880, 1.0)],
        actors=[Actor('tara', 'sit', at=(910, 1800), scale=0.95, arms='shrug', expr='curious', look=(-0.7, -0.2), turn=-0.2),
                Actor('pappu', 'walk', at=(820, 1900), to=(560, 1900), move=(0.3, 1.8), scale=1.0, front=True,
                      arms=lambda tl, d: 'give' if tl < 2.0 else ('point_l' if tl < 4.2 else 'hips'),
                      prop=lambda tl, d: in_hand()(tl, d) if tl < 2.6 else None, flip_arms=False,
                      expr=lambda tl, d: 'angry' if tl < 4.6 else 'proud', look=(-0.8, 0.1), turn=-0.3),
                K_SHELF(eye=0.6, smile=0.3, look=(0.8, 0.5))])

# ---- Tara asks; Dadi steps in
EP.shot('ask', lines=['t2', 'd1'], pre=0.5, post=0.8, set='home', tint=WARM, music='reveal', locked=1.0,
        cam=move((560, 1300, 1.05), (560, 1320, 1.12)),
        actors=[Actor('pappu', 'stand', at=(250, 1910), scale=1.0, front=True, arms='hips', expr='smug', look=(0.7, -0.1), turn=0.3),
                Actor('tara', 'sit', at=(640, 1800), scale=0.95, arms='book', book=True, expr='curious', look=(-0.6, -0.3), turn=-0.2, tilt=0.06),
                Actor('dadi', 'walk', at=(1250, 1910), to=(890, 1910), move=(1.2, 3.4), scale=0.97, front=True, arms='pray',
                      expr='kind', look=(-0.7, -0.1), turn=-0.3)])

# ---- Dadi's flashback (sepia): one lantern, a blade, clippings everywhere
EP.shot('village', lines=['d2'], pre=0.8, post=0.5, set='village', tint=SEPIA, fade=True, music='calm',
        card="Dadi's village, long ago", cam=move((620, 1150, 1.0), (640, 1250, 1.18)),
        props_front=[('charpai', 430, 1500, 1.0), ('thali', 300, 1508, 0.8)],
        actors=[Actor('pappu', 'sit', at=(430, 1816), scale=0.95, arms='book', prop=BLADE, expr='tense', eye=0.55, look=(0.2, 0.6), lean=0.05)])
EP.shot('blade', lines=['d3'], pre=0.3, post=0.4, set='village', tint=SEPIA, music='tension',
        cam=move((460, 1350, 1.5), (440, 1340, 1.7), shake=lambda tl, d: 0.5 if d - 2.0 < tl < d - 1.5 else 0),
        props_front=[('charpai', 430, 1500, 1.0), ('thali', 300, 1508, 0.8)],
        actors=[Actor('pappu', 'sit', at=(430, 1816), scale=0.95, arms=lambda tl, d: 'book' if tl < d - 2.0 else 'up', prop=lambda tl, d: BLADE(tl, d) if tl < d - 2.0 else None,
                      expr=lambda tl, d: 'tense' if tl < d - 2.0 else 'shock', eye=lambda tl, d: 0.5 if tl < d - 2.0 else 1.0,
                      jump=lambda tl, d: 0.25 if d - 2.0 < tl < d - 1.6 else 0, sweat=lambda tl, d: 1.0 if tl > d - 2.0 else 0, look=(0.2, 0.6))])


def flying_bits(ctx, tl, tg, d):
    """Clippings ping off the blade: into the rice, onto the floor."""
    for i in range(9):
        t0 = 0.4 + i * 0.45
        u = (tl - t0) / 0.7
        if u < 0:
            continue
        u = min(u, 1.0)
        tx, ty = [(300, 1500), (720, 1880), (880, 1900), (260, 1498), (600, 1930), (340, 1502), (960, 1880), (520, 1900), (800, 1940)][i]
        x, y = lerp(462, tx, u), lerp(1290, ty, u) - 180 * math.sin(u * math.pi)
        S04.clipping(ctx, x, y, 1.4, i + u * 6)


EP.shot('bits', lines=['d4'], pre=0.4, post=0.8, set='village', tint=SEPIA, music='calm', fx=flying_bits,
        cam=move((600, 1300, 1.1), (640, 1340, 1.2)), sfx=[(0.4, 'clip'), (1.3, 'clip'), (2.2, 'clip'), (3.1, 'clip')],
        props_front=[('charpai', 430, 1500, 1.0), ('thali', 300, 1508, 0.8, {'bits': ease(0, 1, 0.5, 4.0)})],
        actors=[Actor('pappu', 'sit', at=(430, 1816), scale=0.95, arms='book', prop=BLADE, expr='tense', eye=0.55, look=(0.2, 0.6)),
                Actor('tara', 'walk', at=(1250, 1960), to=(760, 1960), move=(1.5, 3.4), scale=0.9, front=True,
                      arms=lambda tl, d: 'relax' if tl < 3.6 else 'up', expr=lambda tl, d: 'happy' if tl < 3.6 else 'shock',
                      jump=lambda tl, d: 0.35 if 3.6 < tl < 4.1 else 0, look=(-0.5, 0.2), turn=-0.3)])

# ---- Kaalu's Lab: a safety rule, plus fear
STAMP_K = lambda tl, d: (0.25 * smooth((tl - 0.3) / 0.8) if tl < 1.1 else
                         0.25 + 0.75 * min(1.0, (tl - 1.1) / max(d * 0.82 - 1.1, 0.5)))
EP.shot('lab_stamp', lines=['k2', 'k3'], pre=1.0, post=1.2, board='stamp', k=STAMP_K, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (0.85, 'stamp'), (2.0, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6), look=(-0.6, -0.4))])
EP.shot('lab_nail', lines=['k4', 'k5'], pre=0.5, post=1.2, board='nail', k=FILL, flash=0.3,
        sfx=[(0.05, 'ting'), (0.5, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_bulb', lines=['k6'], pre=0.4, post=1.4, board='bulb', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- punchline: the drawer is unlocked, the clipper goes back... and then Tuesday
EP.shot('giveback', lines=['p3', 't3'], pre=0.6, post=0.6, set='home', tint=WARM, music='finale', bulb=1.0,
        locked=ease(1, 0, 0.3, 0.6), drawer=lambda tl, d: smooth((tl - 0.6) / 0.4) * (1 - smooth((tl - 1.6) / 0.4)),
        cam=move((560, 1320, 1.05), (600, 1330, 1.12)), sfx=[(0.3, 'lock')],
        actors=[Actor('tara', 'sit', at=(780, 1800), scale=0.95, arms=lambda tl, d: 'relax' if tl < d - 2.0 else 'cheer', wave=1.0,
                      expr=lambda tl, d: 'curious' if tl < d - 2.0 else 'joy', look=(-0.7, -0.2), turn=-0.2),
                Actor('pappu', 'walk', at=(640, 1900), to=(450, 1910), move=(1.6, 2.8), scale=1.0, front=True,
                      arms=lambda tl, d: 'point_l' if tl < 1.6 else 'give', prop=lambda tl, d: in_hand()(tl, d) if tl > 1.6 else None,
                      expr='worried', look=(0.6, 0.0), turn=0.2),
                Actor('dadi', 'stand', at=(1010, 1910), scale=0.97, front=True, arms='pray', expr='happy', look=(-0.6, -0.1), turn=-0.3),
                K_SHELF(eye=0.8, smile=0.5, look=(0.8, 0.4))])
EP.shot('tuesday', lines=['p4', 'k7'], pre=0.3, post=1.0, set='home', tint=WARM, music='playful',
        cam=move((540, 1350, 1.1), (200, 1010, 2.0), t0=2.6, t1=3.6), sfx=[(3.3, 'boing')],
        actors=[Actor('tara', 'sit', at=(780, 1800), scale=0.95, arms='book', prop=TARA_CLIP, expr='happy', look=(-0.2, 0.5)),
                Actor('pappu', 'stand', at=(520, 1910), scale=1.0, front=True, arms='chin', expr='thinking', look=(0.4, -0.5), turn=0.2, tilt=0.08),
                Actor('dadi', 'stand', at=(1010, 1910), scale=0.97, front=True, arms='shell', expr='smug', look=(-0.6, -0.1), turn=-0.3),
                K_SHELF(eye=lambda tl, d: 0.6 if tl < 3.2 else 1.0, smile=0.4, look=lambda tl, d: (0.8, 0.4) if tl < 3.2 else (0.0, 0.0))])

# ---- Kaalu's Rule, on the water tank at night
EP.shot('end', lines=['k8', 'k9'], pre=0.8, post=3.0, set='rooftop', tod='night', tint=(0.86, 0.88, 1.0), music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting'), (0.6, 'crickets')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
