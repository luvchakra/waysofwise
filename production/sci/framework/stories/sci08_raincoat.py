"""The Ways of Science, Season 1, Episode 8: A Raincoat for Dabba (materials and their properties).
Script: production/sci/SEASON1.md (2026-12-18)."""
import math
from sci.engine import *
from sci.kit import *

EP = Episode(
    id='sci08', title='A Raincoat for Dabba', subtitle='The Ways of Science · Episode 8',
    nugget="Drip, drop! Would you wear a paper raincoat?",
    nugget_sub='Does water soak in? Does light pass through? Is it hard or soft? Every material is good at something.',
    source='', tod='morning', rain=False, seed=18, title_hold=2.4)   # shorter: the series intro now comes first
bind(EP)
school(EP, ("Class 6 Science · Curiosity", "Chapter 6: Materials Around Us"))
EP.poster_t = 4.0

EP.lines([
    # storybook narration (production/sci/narration/narration.py, the founder 2026-12-19: child story feel, heart to heart)
    ('n1', 'narrator', "[kind]Do you love the first rain of the year? It was the first week of the monsoon in Gulmohar Society. Dark clouds rolled over the rooftops, and Dabba was out in the garden."),
    ('n2', 'narrator', "[curious]Up on the dry kitchen wall, Chipku shook a raindrop off his tail."),
    ('n3', 'narrator', "[excited]Soon the floor was covered with things. Newspaper, a cotton cloth, a plastic sheet, a piece of foil, and some butter paper. Which one would you choose?"),
    ('n4', 'narrator', "[thinking]Dabba looked down at his soggy corner. Staying dry was not enough."),
    ('n5', 'narrator', "[kind]Mili cut, and folded, and taped. Gappu held the tape. Mostly."),
    ('n6', 'narrator', "[thinking]Dabba twirled in his new raincoat. But Gappu was thinking very hard."),
    ('n7', 'narrator', "[kind]You know, people are a bit like materials. Everybody is good at something. Maybe you're good at drawing, or running, or making friends laugh. That's your special job."),
    ('n8', 'narrator', "[kind]Outside, the rain kept falling. And inside, a robot in a raincoat watched it, warm and dry."),
    # cold-open cliffhanger (the founder rule: setup -> GOOD cliffhanger -> intro)
    ('d0', 'dabba', "[scared]Mili... the clouds are coming back. If it rains again tomorrow... will there be any Dabba left?"),
    ('c0', 'chipku', "[curious]A cardboard robot, in the monsoon? [small]Hmm... somebody had better find him a raincoat. Fast."),
    # 1 cold open
    ('m1', 'mili', "[worried]The rain's coming! Dabba, quick, go inside!"),
    ('d1', 'dabba', "[scared]Too late. One drop. Two drops. My corner is going soft. Soggy alert!"),
    ('g1', 'gappu', "[worried]Aai! Dabba is melting!"),
    ('a1', 'aai', "[kind]Cardboard doesn't melt, Gappu. It soaks up water and goes soft. Dry him with a towel."),
    # 2 why
    ('m2', 'mili', "[curious]Question number eight. Why is cardboard so bad in the rain? And what should Dabba's raincoat be made of?"),
    # 3 wall's-eye view
    ('c1', 'chipku', "[joy]Arre! A fashion show AND a science test! Bring everything you've got."),
    ('c2', 'chipku', "[sure]Test one. Put a few drops of water on each one. Which ones drink it up?"),
    ('g2', 'gappu', "[surprised]The newspaper drank it! The cloth drank it too!"),
    ('m3', 'mili', "[joy]But on the plastic and the foil, the water just sits there in little balls."),
    ('d2', 'dabba', "Fact loaded. Newspaper and cloth absorb water. Plastic and foil do not. They are waterproof."),
    ('d3', 'dabba', "[worried]Second requirement. I must be able to see out."),
    ('c3', 'chipku', "Test two. Put the light behind each one."),
    ('m4', 'mili', "[thinking]The light comes clearly through the plastic. The foil blocks it completely."),
    ('c4', 'chipku', "[sure]Plastic sheet: transparent. You can see through it. Foil: opaque. No light gets through. And butter paper is in between. Translucent."),
    ('g3', 'gappu', "[excited]So the plastic! It's waterproof AND see-through!"),
    ('d4', 'dabba', "[joy]Ding! Plastic sheet selected."),
    ('m5', 'mili', "[proud]Ta-da! Dabba's first raincoat."),
    ('d5', 'dabba', "I look like a samosa in a packet. I love it."),
    # 4 the twist
    ('g4', 'gappu', "[question]Then why didn't we make all of Dabba out of plastic?"),
    ('c5', 'chipku', "[smug]Good question. Mili, why did you choose cardboard?"),
    ('m6', 'mili', "[thinking]Because... it was free, it's light, it's easy to cut, and I could draw on it."),
    ('c6', 'chipku', "[sure]Exactly. Every material is good at something. A steel tawa for heat. Glass windows for light. Cotton clothes for summer. Cardboard for robots."),
    ('d6', 'dabba', "[proud]Cardboard: good at robots."),
    ('a2', 'aai', "[kind]And plastic is good at raincoats, but bad for our rivers. So we keep this sheet and use it again and again."),
    # 5 wonder words
    ('d7', 'dabba', "Wonder Words! Material: what a thing is made of. Transparent: you can see clearly through it. Waterproof: it doesn't let water soak in or pass through."),
    # 6 try it at home
    ('m7', 'mili', "[excited]Try it at home! Collect five things: a leaf, paper, a plastic bag, a cloth and a steel spoon. Test each one with water drops, and with light. Make a table in your Why Diary!"),
    ('g5', 'gappu', "[joy]And then go splash in the rain!"),
    # 7 end
    ('c7', 'chipku', "[sure]Choose the material that fits the job. [kind]Stay curious. This was The Ways of Science."),
])

T_ = dict(set='table')
TR = dict(set='terrace', tod='morning', board=0.0)
GREY = (0.82, 0.86, 0.95)

# ================================================================ 1. cold open: rain on the terrace
EP.shot('clouds', lines=['n1', 'm1', 'd1'], pre=0.8, post=0.4, music='twist', **TR, tint=GREY, cam=move((540, 1200, 1.0), (640, 1400, 1.3)),
        sfx=[(at('m1', -0.2), 'tap'), (at('d1'), 'tap'), (at('d1', 1.2), 'tap')],
        props_back=[('cloud', 360, 300, 1.3, dict(dark=0.7)), ('cloud', 820, 380, 1.1, dict(dark=0.8))],
        props_front=[('rain', 0, 0, 1.0, dict(k=lambda tl, d: smooth((tl - T('d1')) / 2.0)))],
        actors=[mili(at=(260, 1790), scale=1.0, arms='up', expr='worried', look=(0.7, -0.2)),
                dabba(at=(720, 1780), scale=0.66, eyes=pick('d1', 'normal', 'wide'), look=(-0.4, -0.7),
                      tilt=lambda tl, d: 0.08 * smooth((tl - T('d1', 2.4)) / 1.0))])
EP.shot('soggy', lines=['g1', 'a1'], pre=0.3, post=0.5, **K, sfx=[(at('g1', end=True), 'slide_down')], cam=move((680, 1420, 1.25), (700, 1440, 1.35)),
        actors=[aai(at=(940, 1872), look=(-0.8, 0.2), arms=pick('a1', 'cover_eyes', 'down')),
                dabba(at=(720, 1880), eyes='droop', tilt=0.1, look=(-0.4, 0.5)),
                gappu(at=(480, 1885), arms='up', expr='worried', look=(0.8, -0.1), shake=0.3)])

# cliffhanger: Dabba, droopy, looks out at the clouds; then a voice from the wall, and silence
EP.shot('cliffhanger', lines=['d0', 'c0'], pre=0.3, post=0.9, **K, music='none',
        sfx=[(0.1, 'tap'), (at('c0', -0.2), 'tiptoe'), (at('c0', end=True), 'slide_down')],
        cam=move((700, 1480, 1.35), (720, 1500, 1.5)),
        actors=[dabba(at=(720, 1880), eyes='droop', tilt=0.1, look=(-0.6, -0.5)),
                mili(at=(420, 1872), expr='worried', arms='down', look=(0.8, 0.1))])
series_intro()

# ================================================================ 2. episode title, then why?
EP.shot('title', dur=4.3, music='intro', **K, cam=move((540, 1120, 1.0), (540, 1220, 1.08)),
        actors=[dabba(eyes='droop', tilt=0.06, look=(-0.3, -0.4)), gappu(expr='worried', look=(0.2, -0.8)),
                mili(arms='book', book=True, expr='curious', look=(0.2, -0.8))])
diary('diary', 'm2', ('Q8. Why is cardboard bad', 'in the rain? What should', "Dabba's raincoat be?"), 'umbrella')

# ================================================================ 3. testing materials
EP.shot('chipku_in', lines=['n2', 'c1'], pre=1.2, post=0.4, music='reveal', **K, sfx=[(0.3, 'tap'), (0.6, 'tap')],
        cam=move((860, 420, 2.0), ON_CH, 0, 1.4),
        actors=[Actor('chipku', 'wall', at=(860, 300), to=CH, move=(0.2, 1.2), scale=0.62, walk=ease(1, 0, 1.0, 1.3),
                      look=(0, 0.5), smile=0.7, brows=0.4)])
EP.shot('drops', lines=['n3', 'c2', 'g2', 'm3', 'd2'], pre=0.3, post=0.4, **T_, cam=fixed(540, 1040, 1.15), music='playful',
        sfx=[(at('c2', 0.3, end=True), 'drips'), (at('d2'), 'ding')],
        props_back=[('swatches', 540, 1190, 1.0, dict(drops=lambda tl, d: smooth((tl - T('c2', 0.2, end=True)) / 0.6),
                                                      soak=lambda tl, d: smooth((tl - T('g2')) / 1.2)))],
        actors=[chipku_t(smile=0.6), gappu_t(expr=pick('m3', 'shock', 'curious'), arms=pick('m3', 'up', 'down'), scale=1.6, at=(980, 2120))])
EP.shot('light', lines=['n4', 'd3', 'c3', 'm4', 'c4'], pre=0.3, post=0.4, set='table', music='none', light=0.25, cam=fixed(540, 1040, 1.15),
        sfx=[(at('c3', end=True), 'click')],
        props_back=[('swatches', 540, 1190, 1.0, dict(lit=lambda tl, d: smooth((tl - T('c3', end=True)) / 0.5)))],
        actors=[chipku_t(smile=0.6), mili_t(expr=pick('m4', 'curious', 'thinking'), arms='chin', scale=1.6, at=(110, 2120))])
screen('choose', ['g3', 'd4'], mode='checks', eyes='happy', sfx=[(at('d4'), 'ding'), (at('d4', 0.6), 'sparkle')],
       checks=lambda tl, d: checks('RAINCOAT TEST', [('Newspaper: soaks, blocks light', 0), ('Cloth: soaks, blocks light', 0),
                                                     ('Foil: waterproof, blocks light', 0.5), ('Plastic: waterproof, see-through', 1)],
                                   focus=3 if tl > T('d4') else None))
EP.shot('tada', lines=['n5', 'm5', 'd5'], pre=0.4, post=0.6, **K, cam=move((600, 1400, 1.22), (660, 1460, 1.34)), music='triumph',
        sfx=[(at('m5', -0.3), 'whoosh'), (at('m5', 0.3), 'tada'), (at('d5', 0.1), 'ding'), (at('d5', end=True), 'boing')],
        props_front=[('raincoat', 835, 1880, 0.8, dict(k=lambda tl, d: smooth((tl - T('m5', -0.4)) / 0.6)))],
        actors=[dabba(eyes=pick('d5', 'normal', 'happy'), look=(-0.6, -0.3), arms=pick('d5', 'down', 'up')),
                gappu(at=(600, 1885), arms='cheer', expr='joy', look=(0.7, -0.3), jump=bounce(0.2, 6)),
                mili(at=(360, 1872), arms='hips', expr='proud', look=(0.7, -0.2))])

# ================================================================ 4. the twist: why cardboard?
EP.shot('why_card', lines=['n6', 'g4', 'c5', 'm6'], pre=0.3, post=0.3, **K, cam=move((480, 1200, 1.0), (520, 1120, 1.1)),
        props_front=[('raincoat', 835, 1880, 0.8)],
        actors=[chipku(smile=pick('c5', 0.4, 0.8)), dabba(eyes='happy', look=(-0.4, -0.6)),
                gappu(at=(480, 1885), expr='curious', arms='chin', look=(0.4, -0.9)),
                mili(at=(220, 1872), expr=pick('m6', 'curious', 'thinking'), arms=pick('m6', 'down', 'chin'), look=(0.6, -0.6))])
screen('good_at', ['c6'], mode='checks', music='playful',
       checks=lambda tl, d: checks('EVERY MATERIAL IS GOOD AT...', [('Steel tawa', 'heat'), ('Glass window', 'light'),
                                                                    ('Cotton clothes', 'summer'), ('Cardboard', 'robots!')],
                                   k=max(0, (tl - T('c6', 2.6)) / 1.5)))
EP.shot('robots', lines=['d6', 'a2'], pre=0.3, post=0.6, **K, sfx=[(at('d6', end=True), 'slide_up')], cam=move((620, 1300, 1.1), (640, 1340, 1.18)),
        props_front=[('raincoat', 760, 1885, 0.8)],
        actors=[aai(at=(920, 1872), arms=pick('a2', 'down', 'point_up', 3.0), look=(-0.7, -0.1)),
                dabba(at=(760, 1885), eyes='happy', arms=pick('a2', 'up', 'down'), look=(-0.5, -0.4)),
                gappu(at=(520, 1890), expr='happy', look=(0.6, -0.3)),
                mili(at=(300, 1880), expr='kind', look=(0.6, -0.2))])

# ================================================================ 5-7
words('d7', [('MATERIAL', 'what a thing is made of'), ('TRANSPARENT', 'you can see clearly through it'),
             ('WATERPROOF', "water can't soak in or pass through")])
EP.shot('try', lines=['n8', 'm7', 'g5'], pre=0.4, post=0.8, **TR, tint=GREY, fade=True, cam=move((540, 1250, 1.0), (560, 1320, 1.1)),
        props_back=[('cloud', 360, 300, 1.3, dict(dark=0.5)), ('puddle', 600, 1700, 1.0, dict(k=1.0))],
        props_front=[('raincoat', 860, 1790, 0.66), ('rain', 0, 0, 1.0, dict(k=0.5))],
        actors=[dabba(at=(860, 1790), scale=0.66, eyes='happy', look=(-0.5, -0.3)),
                gappu(at=(560, 1800), scale=1.0, arms=pick('g5', 'down', 'cheer'), expr='joy', look=(0.6, -0.3),
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 6)) if tl > T('g5') else 0),
                mili(at=(230, 1790), scale=1.0, arms='book', book=True, expr='happy', look=(0.6, 0.2))])
EP.shot('end', lines=['n7', 'c7'], pre=0.8, post=3.0, set='terrace', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[chipku(at=(250, 1480), scale=0.75, ang=0.0, smile=0.6, look=(0.4, 0.2))])

# ================================================================ big on-screen lists (rows appear as they are said)
EP.board(['drops', 'light'], 'Raincoat tests', [
    ('d2', 'absorb', 'Paper, cloth: soak it up'),
    ('d2', 'waterproof', 'Plastic, foil: waterproof'),
    ('c4', 'transparent', 'Plastic: see-through'),
    ('c4', 'opaque', 'Foil: no light gets in'),
    ('c4', 'Translucent', 'Butter paper: in between'),
])
EP.board(['try'], 'Try it at home!', [
    ('m7', 'Collect', 'Collect five things'),
    ('m7', 'water drops', 'Water drop test'),
    ('m7', 'with light', 'Light test'),
    ('m7', 'Make a table', 'Make a table'),
])
