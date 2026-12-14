"""The Ways of Superstitions, Season 1, Episode 1: The Cat Who Ruined Everything (black cat superstition)."""
import math
from wos.engine import *

S = SPOTS
EP = Episode(
    id='wos01', title='The Cat Who Ruined Everything', subtitle='The Ways of Superstitions · Episode 1',
    nugget="Coincidence is not cause. Count before you conclude.",
    nugget_sub="Kaalu's Rule #1. Don't just believe. Don't just disbelieve. Test.",
    source='', tod='morning', rain=False, seed=7,
    quotes=[("We remember the hits and forget the misses.", "Confirmation bias, cognitive psychology"),
            ("In Japan and parts of Britain, a black cat brings good luck.", "Black cat folklore around the world")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu', "[shock]Arre baap re! [upset]Nahi, nahi, nahi! [angry]Kaali billi!"),
    ('k1', 'kaalu', "Hi. I'm Kaalu. Black cat. [sarcastic]Professional bad luck."),
    ('k2a', 'kaalu', "I was crossing the road to get fish. Pappu Chacha was going to the bank."),
    ('k2b', 'kaalu', "[thinking]He took a three kilometre detour... reached late... [disappointed]and the bank was closed."),
    ('k3', 'kaalu', "[sarcastic]Guess who got blamed."),
    ('p2', 'pappu', "[angry]Uff! That cat ruined my whole day! [sure]Arre bhai, it's tested over generations!"),
    ('t1', 'tara', "[curious]Hmm... Chacha? [question]How do we know?"),
    ('k4', 'kaalu', "Tara kept score. For one whole week."),
    ('k5', 'kaalu', "Bad things happened on cat days. Bad things happened on no-cat days. [sarcastic]Shocking, I know. [sure]Same amount."),
    ('t2', 'tara', "[excited]Look! Tuesday. Flat tyre! [surprised]And Kaalu wasn't even there!"),
    ('k6a', 'kaalu', "[curious]Why? Your brain is a pattern machine. [neutral]It remembers the one time a cat crossed and things went wrong..."),
    ('k6b', 'kaalu', "[thinking]...and forgets the ninety-nine times nothing happened. [sure]Scientists call it confirmation bias."),
    ('k7', 'kaalu', "And notice what actually made him late. [sarcastic]Not me. [sure]The detour."),
    ('d1a', 'dadi', "[kind]Arre beta, earlier there were no streetlights."),
    ('d1b', 'dadi', "[scared]Two glowing eyes on a dark road? A snake! A jackal! A thief! [kind]So stopping was smart."),
    ('k8', 'kaalu', "And in old Europe, black cats were called witches' pets. [surprised]In Japan, black cats are lucky! [sarcastic]Same cat. Different PR team."),
    ('k9', 'kaalu', "Next morning, I crossed again."),
    ('p3', 'pappu', "[scared]Hey Bhagwan... don't look... don't look... [excited]Chalo, straight to the bank!"),
    ('k10', 'kaalu', "Loan approved. And for the first time in history... [joy]I got paid!"),
    ('t3', 'tara', "[joy]Yay! Chacha, you did it!"),
    ('p4', 'pappu', "[joy]Arre wah! Thank you, Kaalu-ji!"),
    ('k11', 'kaalu', "Kaalu's Rule number one. Coincidence is not cause. [sure]Count, before you conclude."),
    ('k12', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

ROAD_CAT = (540, 1600)
K_ROAD = lambda **k: Actor('kaalu', 'sit', at=ROAD_CAT, **k)
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)

# ---- title: Gully No. 7 in the morning, Kaalu sitting in the middle of the road
EP.shot('title', dur=6.6, set='lane', cam=move((540, 1250, 1.05), (540, 1420, 1.35)), music='intro',
        sfx=[(0.3, 'birds'), (3.0, 'birds')], actors=[K_ROAD(look=(0, 0.2), eye=0.7, smile=0.2)])

# ---- cold open: the scooter screeches to a stop
EP.shot('scooter_in', lines=['p1'], pre=1.3, post=0.3, set='lane', music='playful',
        cam=move((540, 1300, 1.25), (540, 1330, 1.45), 0, 1.4, shake=ease(0.0, 0.6, 1.0, 1.3)),
        sfx=[(0.0, 'scooter'), (1.0, 'screech')],
        actors=[Actor('pappu', 'scooter', at=(540, 1090), to=(540, 1330), move=(0, 1.2), moving=1.0, light=0.6,
                      expr=lambda tl, d: 'neutral' if tl < 1.1 else 'shock', arms='grip', jump=ease(0, 0.25, 1.0, 1.3),
                      look=(0, 0.6), sweat=ease(0, 1, 1.2, 1.6)),
                Actor('kaalu', 'lick', at=ROAD_CAT)])
EP.shot('reverse', dur=1.7, set='lane', cam=fixed(540, 1330, 1.45), sfx=[(0.1, 'reverse')],
        actors=[Actor('pappu', 'scooter', at=(540, 1330), to=(540, 1000), move=(0.2, 1.4), moving=1.0,
                      expr='shock', arms='up', look=(0, 0.6), sweat=1.0),
                K_ROAD(look=(0, -0.5), eye=0.55)])

# ---- meet Kaalu
EP.shot('meet', lines=['k1'], pre=0.3, post=0.6, set='lane',
        cam=move(frame_on(ROAD_CAT, 'kaalu', zoom=2.8), frame_on(ROAD_CAT, 'kaalu', zoom=3.1)),
        actors=[K_ROAD(eye=0.55, smile=0.35, look=(0, 0), tilt=ease(0, 0.08, 1.5, 2.5))])

# ---- the bank was closed
EP.shot('bank_closed', lines=['k2a', 'k2b'], pre=0.3, post=0.6, set='bank', is_open=False, clock=(4, 10),
        cam=move((540, 1150, 1.0), (480, 1250, 1.2)), sfx=[(9.8, 'thud')],
        actors=[Actor('pappu', 'walk', at=(-200, 1880), to=(270, 1880), move=(0, 3.5), scale=1.0, hold='files',
                      arms=((0.12, 0.08), (0.55, -1.2)), expr=lambda tl, d: 'neutral' if tl < 9.6 else 'shock',
                      sweat=1.0, look=(0.8, -0.6), turn=0.4, jump=ease(0, 0.3, 9.6, 9.9))])

# ---- the blame, at the store
PAPPU_SHOP = (560, 1700)
EP.shot('blamed', lines=['k3'], pre=0.4, post=0.6, set='store', music='tension',
        cam=fixed(540, 1080, 1.05), sfx=[(0.1, 'shutter')],
        actors=[Actor('pappu', 'stand', at=PAPPU_SHOP, scale=1.0, arms='fan', wave=1.0, expr='angry', look=(0.9, 0.2),
                      sweat=1.0, turn=0.5),
                Actor('kaalu', 'sit', at=(880, 1330), scale=0.75, eye=0.6, smile=0.3, look=(-0.8, 0))])
EP.shot('rant', lines=['p2'], pre=0.2, post=0.4, set='store',
        cam=move((620, 1150, 1.35), (620, 1150, 1.5), shake=0.25),
        actors=[Actor('pappu', 'stand', at=PAPPU_SHOP, scale=1.0, arms=lambda tl, d: 'point_r' if tl < 2.8 else 'up',
                      expr='angry', look=(0.9, 0.1), turn=0.3, jump=lambda tl, d: 0.15 * abs(math.sin(tl * 6)) if tl > 2.8 else 0),
                Actor('kaalu', 'sit', at=(880, 1330), scale=0.75, eye=0.5, smile=0.2, look=(-0.8, 0))])
EP.shot('tara_asks', lines=['t1'], pre=0.5, post=0.8, set='store', music='reveal',
        cam=move((420, 1250, 1.15), (330, 1300, 1.3)),
        actors=[Actor('pappu', 'stand', at=PAPPU_SHOP, scale=1.0, arms='hips', expr='tense', look=(-0.8, 0.3), turn=-0.4),
                Actor('kaalu', 'sit', at=(880, 1330), scale=0.75, eye=0.8, smile=0.5, look=(-0.8, 0.2)),
                Actor('tara', 'stand', at=(250, 1960), scale=1.05, front=True, arms='book', book=True, expr='curious',
                      look=(0.7, -0.4), turn=0.35, tilt=0.06)])

# ---- Kaalu's Lab
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
EP.shot('lab_tally', lines=['k4', 'k5', 't2'], pre=1.0, post=1.2, board='tally', k=ease(0, 1, 0.6, 13.0), flash=0.35,
        music='playful', sfx=[(0.05, 'ting'), (1.2, 'chalk'), (4.5, 'chalk'), (9.0, 'chalk')], **LAB,
        actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_brain', lines=['k6a', 'k6b'], pre=0.4, post=1.2, board='brain', k=ease(0, 1, 0.3, 11.0), sfx=[(0.5, 'chalk'), (6.5, 'pop')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_map', lines=['k7'], pre=0.4, post=1.4, board='map', k=ease(0, 1, 0.2, 5.5), sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi remembers
EP.shot('dadi', lines=['d1a'], pre=0.6, post=0.5, set='courtyard', music='calm', fade=True,
        cam=move((440, 1250, 1.1), (400, 1230, 1.3)),
        props_front=[('charpai', 400, 1500, 1.0), ('peas', 400, 1505, 1.0)],
        actors=[Actor('dadi', 'sit', at=(400, 1816), scale=1.0, arms='shell', expr='kind', look=(0.5, -0.1), turn=0.25),
                Actor('tara', 'stand', at=(800, 1880), scale=0.95, arms='book', book=True, expr='curious', look=(-0.8, -0.3),
                      turn=-0.3)])
EP.shot('flashback', lines=['d1b'], pre=0.8, post=1.0, set='flash', tint=(1.05, 0.9, 0.7), fade=True, music='tension',
        cam=move((540, 1150, 1.0), (760, 1380, 1.5)), traveller=1.0, eyes=ease(0, 1, 0.6, 1.4), sfx=[(1.0, 'meow')])
EP.shot('lab_world', lines=['k8'], pre=0.5, post=1.2, board='world', k=ease(0, 1, 0.2, 7.5), flash=0.3, music='playful',
        sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- next morning: he rides straight on
EP.shot('next_morning', lines=['k9'], pre=0.6, post=0.6, set='lane', card='Next morning...', fade=True, music='intro',
        cam=fixed(540, 1380, 1.3), sfx=[(0.2, 'birds')],
        actors=[Actor('kaalu', 'walk', at=(150, 1600), to=(540, 1600), move=(0.5, 3.4), scale=0.69)])
EP.shot('brave', lines=['p3'], pre=0.4, post=0.6, set='lane', music='tension',
        cam=move((540, 1250, 1.6), (540, 1420, 1.25)), sfx=[(0.0, 'scooter')],
        actors=[K_ROAD(look=(0, -0.6), eye=0.8, smile=0.4),
                Actor('pappu', 'scooter', at=(540, 1080), to=(540, 1380), move=(0, 4.0), moving=1.0, light=0.6, arms='grip',
                      expr=lambda tl, d: 'tense' if tl < 3.0 else 'joy', eye=lambda tl, d: 0.05 if tl < 3.0 else 1.0)])
EP.shot('approved', lines=['k10', 't3'], pre=0.4, post=0.6, set='bank', is_open=True, clock=(11, 0), music='finale',
        cam=move((540, 1300, 1.0), (540, 1350, 1.15)), sfx=[(0.3, 'stamp'), (1.2, 'boing')],
        actors=[Actor('pappu', 'stand', at=(420, 1880), scale=1.0, hold='paper', arms=((0.12, 0.08), (2.4, 0.4)), expr='joy',
                      jump=lambda tl, d: 0.4 * abs(math.sin(tl * 4.2)) if 1.0 < tl < 3.3 else 0, look=(0.3, -0.5)),
                Actor('tara', 'stand', at=(830, 1890), scale=0.95, arms='cheer', wave=1.0, expr='joy', look=(-0.7, -0.3), turn=-0.3)])
EP.shot('paid', lines=['p4'], pre=0.3, post=1.6, set='store', counter=False, sfx=[(1.6, 'meow')],
        cam=move((560, 1420, 1.1), (600, 1480, 1.22)),
        actors=[Actor('pappu', 'stand', at=(420, 1900), scale=1.05, arms='give', hold='fish', expr='happy', look=(0.6, 0.6), turn=0.3),
                Actor('kaalu', 'sit', at=(790, 1880), scale=1.0, look=(-0.6, -0.7), smile=ease(0.2, 1.0, 0.6, 1.4),
                      eye=ease(0.8, 0.0, 1.2, 1.6))])

# ---- Kaalu's Rule
EP.shot('end', lines=['k11', 'k12'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
