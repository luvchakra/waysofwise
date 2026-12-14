"""The Ways of Superstitions, Season 1, Episode 2: Achoo! Journey Cancelled (sneezing before a journey)."""
import math
from wos.engine import *

EP = Episode(
    id='wos02', title='Achoo! Journey Cancelled', subtitle='The Ways of Superstitions · Episode 2',
    nugget="Your nose is cleaning house, not reading the future.",
    nugget_sub="Kaalu's Rule #2. Cover your sneeze, and go.",
    source='', tod='morning', rain=False, seed=12,
    quotes=[("About 1 in 4 people sneeze when they step into bright light.", "Photic sneeze reflex (ACHOO syndrome)"),
            ("A sneeze cloud can travel up to about 8 metres.", "L. Bourouiba, MIT, sneeze and cough cloud studies")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu_wed', "[excited]Chalo, chalo! Shaadi time! [scared]Aaa... aaa... [shock]AAA-CHOO!"),
    ('d1', 'dadi_wed', "[sarcastic]Haaye Ram. [sure]Sit. Everyone, sit."),
    ('p2', 'pappu_wed', "[upset]A sneeze before a journey? Arre baap re! Something bad will happen! [sure]Tested over generations!"),
    ('t1', 'tara_wed', "[curious]Hmm... Chacha? [question]How do we know?"),
    ('k1', 'kaalu', "[sarcastic]They waited ten whole minutes. [neutral]Then Pappu Chacha stepped out into the sunshine..."),
    ('p3', 'pappu_wed', "[shock]AAA-CHOO! [shock]AAA-CHOO! [upset]Arre... AAA-CHOO!"),
    ('k2', 'kaalu', "[sarcastic]At this rate, the wedding will be over before they leave."),
    ('k3', 'kaalu', "A sneeze is your nose's emergency cleaning system."),
    ('k4', 'kaalu', "Dust. Pollen. Pepper. Cold air. [excited]The nerves inside your nose sound the alarm... and WHOOSH! Out it goes."),
    ('k5', 'kaalu', "[surprised]And about one in four people sneeze when they step into bright light!"),
    ('k6', 'kaalu', "It's called the photic sneeze reflex. The nerves for the eyes and the nose run close together... [sarcastic]and sometimes the wires get crossed."),
    ('k7', 'kaalu', "Pappu Chacha isn't cursed. [sure]He's wired."),
    ('k8', 'kaalu', "[scared]Now here's the scary part. And it's real."),
    ('k9', 'kaalu', "A sneeze cloud can travel several metres. [disappointed]Right onto the laddoos. [sure]So the real rule is: cover your sneeze."),
    ('d2', 'dadi', "[kind]Arre beta, in the old days, a sneeze could mean a fever was coming."),
    ('d3', 'dadi', "And a journey meant days on the road, with no doctor. [sure]So waiting a little made sense."),
    ('k10', 'kaalu', "Many cultures had sneeze beliefs. [surprised]Some even thought your soul could slip out! [sure]That's why people say bless you."),
    ('k11', 'kaalu', "[sarcastic]By this logic, nobody in Dadi's house would ever leave."),
    ('p4', 'pappu', "[shock]AAA-CHOO!"),
    ('t2', 'tara', "[shock]Achoo!"),
    ('k12', 'kaalu', "Kaalu's Rule number two. Your nose is cleaning house, not reading the future."),
    ('k13', 'kaalu', "Cover it... [sure]and go. [neutral]This was The Ways of Superstitions."),
])

FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))   # board draws in step with the lines
SNEEZE = lambda every, amp=0.3: (lambda tl, d: amp * max(0.0, math.sin(tl / every * 2 * math.pi)) ** 6)
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))

# ---- title: the house door, morning
EP.shot('title', dur=6.6, set='courtyard', cam=move((540, 1200, 1.0), (560, 1260, 1.12)), music='intro',
        sfx=[(0.3, 'birds')], actors=[Actor('kaalu', 'sit', at=(300, 1700), scale=0.8, eye=0.6, smile=0.3, look=(0.6, -0.2))])

# ---- cold open: dressed for the wedding, Pappu sneezes at the door; everyone freezes
EP.shot('door', lines=['p1', 'd1'], pre=0.5, post=0.6, set='courtyard', music='playful',
        cam=move((560, 1300, 1.05), (600, 1340, 1.2), shake=lambda tl, d: 0.5 if 3.0 < tl < 3.5 else 0),
        actors=[Actor('pappu_wed', 'stand', at=(780, 1890), scale=1.0, arms=lambda tl, d: 'cheer' if tl < 2.0 else 'chin',
                      expr=lambda tl, d: 'joy' if tl < 2.0 else ('tense' if tl < 3.0 else 'shock'),
                      jump=lambda tl, d: 0.35 if 3.0 < tl < 3.4 else 0, eye=lambda tl, d: 0.05 if 2.2 < tl < 3.1 else 1.0,
                      look=(-0.3, 0.2), turn=-0.2),
                Actor('dadi_wed', 'stand', at=(470, 1880), scale=0.97, arms='pray', expr=lambda tl, d: 'kind' if tl < 3.2 else 'worried',
                      look=(0.7, -0.2), turn=0.3),
                Actor('tara_wed', 'stand', at=(230, 1950), scale=0.95, front=True, arms=lambda tl, d: 'wave' if tl < 3.0 else 'cover_eyes',
                      expr=lambda tl, d: 'happy' if tl < 3.0 else 'shock', look=(0.7, -0.3), turn=0.3)])

# ---- everyone squeezed on the charpai, waiting
EP.shot('wait', lines=['p2', 't1', 'k1'], pre=0.4, post=0.6, set='courtyard', music='tension',
        cam=move((480, 1300, 1.05), (440, 1320, 1.18)), sfx=[(0.2, 'tap'), (4.0, 'tap')],
        props_front=[('charpai', 460, 1520, 1.0)],
        actors=[Actor('pappu_wed', 'sit', at=(560, 1820), scale=1.0, arms='fan', wave=1.0, expr='worried', look=(-0.5, 0.0), sweat=1.0, turn=-0.2),
                Actor('dadi_wed', 'sit', at=(330, 1830), scale=0.95, arms='pray', expr='kind', look=(0.6, 0.0), turn=0.25),
                Actor('tara_wed', 'stand', at=(860, 1930), scale=0.95, front=True, arms='book', book=True, expr='curious',
                      look=(-0.8, -0.3), turn=-0.35, tilt=0.06)])

# ---- the sunshine sneeze loop
EP.shot('sun', lines=['p3', 'k2'], pre=0.5, post=0.5, set='lane', card='Departure attempt #4', music='playful',
        cam=fixed(540, 1180, 1.0), sfx=[(0.2, 'birds')],
        actors=[Actor('pappu_wed', 'walk', at=(380, 1720), to=(560, 1720), move=(0.0, 1.0), scale=0.9, arms='chin',
                      expr='shock', jump=SNEEZE(1.2, 0.35), eye=lambda tl, d: 0.1 if (tl % 1.2) < 0.4 else 1.0, look=(0, -0.6))])

# ---- Kaalu's Lab
EP.shot('lab_nose', lines=['k3', 'k4'], pre=1.0, post=1.2, board='nose', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_sun', lines=['k5', 'k6', 'k7'], pre=0.4, post=1.2, board='sun', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_cloud', lines=['k8', 'k9'], pre=0.4, post=1.2, board='cloud', k=FILL, sfx=[(0.5, 'chalk')], music='tension',
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi explains
EP.shot('dadi', lines=['d2', 'd3'], pre=0.6, post=0.6, set='courtyard', music='calm', fade=True,
        cam=move((440, 1250, 1.1), (400, 1230, 1.3)),
        props_front=[('charpai', 400, 1500, 1.0), ('peas', 400, 1505, 1.0)],
        actors=[Actor('dadi', 'sit', at=(400, 1816), scale=1.0, arms='shell', expr='kind', look=(0.5, -0.1), turn=0.25),
                Actor('tara', 'stand', at=(800, 1880), scale=0.95, arms='book', book=True, expr='curious', look=(-0.8, -0.3), turn=-0.3)])
EP.shot('lab_bless', lines=['k10'], pre=0.5, post=1.2, board='bless', k=FILL, flash=0.3, music='playful',
        sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- punchline: Dadi's tadka, and the whole house sneezes
EP.shot('tadka', lines=['k11', 'p4', 't2'], pre=0.5, post=0.8, set='courtyard', music='finale',
        cam=move((540, 1300, 1.05), (540, 1330, 1.15), shake=lambda tl, d: 0.4 if tl > d - 3.0 else 0),
        props_front=[('stove', 560, 1560, 0.9)],
        actors=[Actor('dadi', 'stand', at=(560, 1880), scale=0.97, arms='give', expr='happy', look=(0, 0.4)),
                Actor('pappu', 'stand', at=(860, 1890), scale=1.0, arms='chin', expr=lambda tl, d: 'neutral' if tl < d - 3.2 else 'shock',
                      jump=lambda tl, d: 0.3 if d - 3.2 < tl < d - 2.8 else 0, look=(-0.6, 0.0), turn=-0.3),
                Actor('tara', 'stand', at=(230, 1950), scale=0.95, front=True, arms='cover_eyes', expr=lambda tl, d: 'curious' if tl < d - 2.0 else 'shock',
                      jump=lambda tl, d: 0.25 if d - 2.0 < tl < d - 1.6 else 0, look=(0.7, -0.3), turn=0.3),
                Actor('kaalu', 'sit', at=(95, 1700), scale=0.7, eye=0.6, smile=0.3, look=(0.4, -0.3))])

# ---- Kaalu's Rule
EP.shot('end', lines=['k12', 'k13'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
