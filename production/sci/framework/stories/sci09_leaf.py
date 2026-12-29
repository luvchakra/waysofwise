"""The Ways of Science, Season 1, Episode 9: What Can a Leaf Tell You? (herbs, shrubs and trees; leaf veins and roots).
Script: production/sci/SEASON1.md (2026-12-18)."""
import math
from sci.engine import *
from sci.kit import *

EP = Episode(
    id='sci09', title='What Can a Leaf Tell You?', subtitle='The Ways of Science · Episode 9',
    nugget="Peek at the leaf, and guess what's underground!",
    nugget_sub='Herbs, shrubs and trees. Net-like veins go with a taproot; parallel veins go with fibrous roots.',
    source='', tod='morning', rain=False, seed=19, title_hold=2.4)   # shorter: the series intro now comes first
bind(EP)
school(EP, ("Class 6 Science · Curiosity", "Chapter 2: Diversity in the Living World"))
EP.poster_t = 4.0

EP.lines([
    # storybook narration (production/sci/narration/narration.py, the founder 2026-12-19)
    ('n1', 'narrator', "[kind]Have you ever looked closely at a garden? The Gulmohar Society garden was full of green. Green bushes, green grass, green trees. And Mili had a clipboard."),
    ('n2', 'narrator', "[curious]High in the branches of the old gulmohar tree, somebody was on holiday."),
    ('n3', 'narrator', "[kind]Chipku scampered down the trunk, and led them along the garden path."),
    ('n4', 'narrator', "[thinking]But stems were only the beginning."),
    ('n5', 'narrator', "[smug]Chipku puffed up his chest. He was about to do something no lizard had ever done before. Do you think he can?"),
    ('n6', 'narrator', "[excited]Very gently, with a little trowel, they loosened the soil, and pulled."),
    ('n7', 'narrator', "[kind]Gappu looked around the garden. Suddenly, it wasn't just green any more."),
    ('n8', 'narrator', "[kind]Every plant has a family. And so do you. Your family, your friends, your neighbours. When you know where you come from, you know a lot about who you are."),
    ('n9', 'narrator', "[joy]Now, little scientist, shall we go on a leaf hunt?"),
    # 1 cold open
    ('m1', 'mili', "[excited]Society garden survey! Gappu, Dabba, we're making a list of every plant in Gulmohar Society."),
    ('g1', 'gappu', "[disappointed]But there are hundreds. And they're all just... green."),
    ('d1', 'dabba', "Scanning. Green. Green. Green. Red flower. Green."),
    # cold-open cliffhanger (rule: setup -> GOOD cliffhanger -> intro), Chipku unseen up in the gulmohar tree
    ('c0', 'chipku', "[smug]Just green, they say? [curious]Hmm... one little leaf is about to tell them a secret. A secret buried deep under the ground."),
    # 2 why
    ('m2', 'mili', "[curious]Question number nine. Why do scientists sort plants into groups? And how do they do it?"),
    # 3 wall's-eye view
    ('c1', 'chipku', "[joy]Arre! I live on this gulmohar tree every summer. My holiday home! Let me give you the tour."),
    ('c2', 'chipku', "[sure]First, look at the stem. A small plant with a soft, green stem, like this dhaniya or the grass? A herb."),
    ('c3', 'chipku', "A bushy plant with lots of hard, woody branches starting near the ground, like this gudhal? A shrub."),
    ('c4', 'chipku', "[proud]And one thick, woody trunk, with branches high up? A tree. Like my holiday home."),
    ('d2', 'dabba', "Fact loaded. Herb. Shrub. Tree. Sorted by the stem."),
    ('g2', 'gappu', "[proud]Easy! I'm a herb. Small and soft."),
    ('m3', 'mili', "[smug]You're a shrub. Look at your bushy hair."),
    ('c5', 'chipku', "Now look closer, at a leaf. Hold a gudhal leaf up to the sun."),
    ('m4', 'mili', "[wonder]The veins make a net! Like a map of tiny roads."),
    ('c6', 'chipku', "[sure]A net of veins. That's called reticulate venation. Now look at a blade of grass."),
    ('g3', 'gappu', "[surprised]These veins go straight! Side by side, like railway tracks!"),
    ('d3', 'dabba', "Parallel venation. The veins run side by side."),
    # 4 the twist
    ('c7', 'chipku', "[smug]Now, a magic trick. Without digging, I'll tell you what the roots look like."),
    ('c8', 'chipku', "[sure]Net veins? One big main root going deep, with small ones coming out of it. A taproot. Parallel veins? A bunch of thin roots, all about the same. Fibrous roots."),
    ('g4', 'gappu', "[sure]I don't believe you. Let's check!"),
    ('m5', 'mili', "[surprised]Look at the grass! A bushy beard of roots!"),
    ('g5', 'gappu', "[shock]And the dhaniya has one long, carrot-y root! He's right!"),
    ('d4', 'dabba', "Fact loaded. The leaf gives a clue about the root. Scientists love clues."),
    ('m6', 'mili', "[thinking]So that's why scientists put plants in groups. Once you know the group, you already know a lot about the plant."),
    ('c9', 'chipku', "[kind]It's like knowing someone's family. Meet one cousin, and you can guess a lot about the rest."),
    # 5 wonder words
    ('d5', 'dabba', "Wonder Words! Herb, shrub, tree: plants grouped by their stems. Venation: the pattern of veins on a leaf. Taproot: one main root. Fibrous roots: many thin roots, all alike."),
    # 6 try it at home
    ('m7', 'mili', "[excited]Try it at home! Collect five leaves. Put each one under paper and rub a crayon on top. Net veins or parallel? Guess the root, and stick them in your Why Diary!"),
    ('a1', 'aai', "[kind]Pick up fallen leaves, please. Let the plants keep theirs."),
    # 7 end
    ('c10', 'chipku', "[sure]Look at the leaf, and you can guess the root. [kind]Stay curious. This was The Ways of Science."),
])

G = dict(set='garden', tod='morning')
G_WIDE = (540, 1250, 1.0)
CH_TREE = (880, 1050)        # Chipku on the gulmohar trunk


def kid(name, x, **kw):
    kw.setdefault('look', (0.5, -0.2))
    fn = {'mili': mili, 'gappu': gappu}[name]
    return fn(at=(x, kw.pop('y', 1820)), scale=kw.pop('scale', 1.0), **kw)


def chipku_tree(**kw):
    kw.setdefault('look', (-0.3, 0.6))
    return chipku(at=kw.pop('at', CH_TREE), scale=kw.pop('scale', 0.5), **kw)


# ================================================================ 1. cold open in the society garden
EP.shot('survey', lines=['n1', 'm1', 'g1', 'd1'], pre=0.9, post=0.4, music='playful', **G, cam=move(G_WIDE, (520, 1350, 1.12)),
        sfx=[(at('g1', end=True), 'wahwah'), (at('d1'), 'blip')],
        actors=[kid('mili', 360, arms='book', book=True, expr='joy', look=(0.6, -0.2)),
                kid('gappu', 600, arms=pick('g1', 'down', 'shrug'), expr=pick('g1', 'happy', 'worried'), look=(-0.4, -0.2)),
                dabba(at=(780, 1830), scale=0.66, eyes=pick('d1', 'normal', 'wide', 3.0), look=lambda tl, d: (math.sin(tl * 2) * 0.8, -0.3))])

# cliffhanger: the camera drifts up into the gulmohar tree, where somebody unseen has been listening
EP.shot('cliffhanger', lines=['c0'], pre=0.4, post=0.9, **G, music='none', sfx=[(0.2, 'tiptoe'), (at('c0', end=True), 'slide_down')],
        cam=move((700, 1150, 1.3), (860, 820, 1.9)), actors=[])
series_intro()

# ================================================================ 2. episode title, then why?
EP.shot('title', dur=4.3, music='intro', **G, cam=move((540, 1150, 1.0), (540, 1230, 1.08)),
        actors=[kid('mili', 300, arms='book', book=True, expr='curious', look=(0.4, -0.8)), kid('gappu', 520, expr='curious', look=(0.4, -0.8)),
                dabba(at=(700, 1830), scale=0.66, look=(0.3, -0.6))])
diary('diary', 'm2', ('Q9. Why do scientists', 'sort plants into groups?', 'And how?'), 'leaf')

# ================================================================ 3. the garden tour
EP.shot('chipku_in', lines=['n2', 'c1'], pre=1.2, post=0.4, music='reveal', **G, sfx=[(0.3, 'tap'), (0.6, 'tap')],
        cam=move((880, 820, 2.0), (870, 1060, 2.1), 0, 1.4),
        actors=[Actor('chipku', 'wall', at=(880, 760), to=CH_TREE, move=(0.2, 1.2), scale=0.5, walk=ease(1, 0, 1.0, 1.3),
                      look=(0, 0.5), smile=0.7, brows=0.4)])
EP.shot('herb', lines=['n3', 'c2'], pre=0.3, post=0.4, **G, cam=move((520, 1560, 2.0), (520, 1600, 2.1)),
        actors=[chipku(at=(640, 1580), scale=0.4, ang=-0.3, smile=0.6, look=(-0.6, 0.0))])
EP.shot('shrub', lines=['c3'], pre=0.3, post=0.4, **G, cam=move((220, 1360, 1.6), (220, 1380, 1.7)),
        actors=[chipku(at=(420, 1420), scale=0.4, ang=-0.2, smile=0.6, look=(-0.6, 0.0))])
EP.shot('tree', lines=['c4'], pre=0.3, post=0.5, **G, cam=move((870, 1300, 1.4), (860, 700, 1.0)),
        actors=[chipku_tree(smile=0.8, brows=0.2)])
screen('stems', ['d2'], mode='checks', sfx=[(at('d2'), 'ding')],
       checks=lambda tl, d: checks('SORTED BY THE STEM', [('Herb', 'soft green stem'), ('Shrub', 'many woody stems'),
                                                          ('Tree', 'one thick trunk')],
                                   k=max(0, (tl - T('d2', 1.0)) / 0.8)))
EP.shot('bushy', lines=['g2', 'm3'], pre=0.2, post=0.5, **G, sfx=[(at('m3', end=True), 'slide_down')], cam=move((480, 1450, 1.3), (480, 1470, 1.4)),
        actors=[kid('mili', 340, arms=pick('m3', 'down', 'point_r'), expr=pick('m3', 'happy', 'smug'), look=(0.6, -0.2)),
                kid('gappu', 600, arms='hips', expr=pick('m3', 'proud', 'angry'), look=(-0.6, -0.2))])
EP.shot('net', lines=['n4', 'c5', 'm4'], pre=0.3, post=0.5, set='garden', tod='morning', cam=fixed(540, 760, 1.0), music='calm',
        props_front=[('leaf', 540, 720, 1.1, dict(kind='net', lit=lambda tl, d: smooth((tl - T('c5', end=True)) / 0.8)))],
        actors=[chipku_tree(smile=0.6)])
EP.shot('grass', lines=['c6', 'g3', 'd3'], pre=0.3, post=0.5, set='garden', tod='morning', cam=fixed(540, 760, 1.0),
        props_front=[('leaf', lambda tl, d: 540 if tl > T('c6', 3.4) else 1600, 720, 1.1, dict(kind='grass', lit=0.6)),
                     ('leaf', lambda tl, d: 540 if tl <= T('c6', 3.4) else -600, 720, 1.1, dict(kind='net', lit=1.0))],
        sfx=[(at('c6', 3.4), 'whoosh'), (at('g3'), 'sparkle'), (at('d3'), 'ding')],
        actors=[chipku_tree(smile=0.6)])

# ================================================================ 4. the twist: the leaf tells the root
EP.shot('trick', lines=['n5', 'c7', 'c8'], pre=0.3, post=0.4, **G, cam=move((870, 1080, 2.2), (860, 1060, 2.4)), music='none',
        sfx=[(at('c7', end=True), 'tiptoe')],
        actors=[chipku_tree(smile=pick('c8', 0.9, 0.6), brows=pick('c8', -0.4, 0.1), wave=pick('c8', 1.0, 0.0))])
EP.shot('check', lines=['g4'], pre=0.2, post=0.3, **G, music='playful', cam=move((480, 1450, 1.3), (500, 1500, 1.4)),
        actors=[kid('mili', 340, expr='curious', look=(0.6, -0.2)),
                kid('gappu', 600, arms='fist', expr='smug', look=(0.6, -0.6), jump=bounce(0.15, 6, 0, 1.0))])
EP.shot('pull', lines=['n6', 'm5', 'g5'], pre=0.6, post=0.5, set='garden', tod='morning', cam=fixed(540, 820, 1.0),
        sfx=[(at('m5', -0.3), 'pop'), (at('g5', -0.4), 'pop'), (at('g5', end=True), 'tada')],
        props_front=[('roots', 300, 620, 1.3, dict(kind='fibrous', k=lambda tl, d: smooth((tl - T('m5', -0.3)) / 1.2))),
                     ('roots', 780, 620, 1.3, dict(kind='tap', k=lambda tl, d: smooth((tl - T('g5', -0.4)) / 1.2)))])
screen('clue', ['d4'], mode=pick('d4', 'eyes', 'big', 0.5), eyes='happy', big=('THE LEAF', 'A CLUE!', 'net veins: taproot. parallel veins: fibrous'),
       sfx=[(at('d4', 0.5), 'ding')])
EP.shot('family', lines=['n7', 'm6', 'c9'], pre=0.3, post=0.6, **G, cam=move((640, 1300, 1.05), (700, 1250, 1.15)),
        actors=[chipku_tree(smile=0.8, brows=0.2),
                kid('mili', 380, arms='chin', expr='thinking', look=(0.7, -0.6)),
                kid('gappu', 580, hold='leaf_grass', arms='give', expr='happy', look=(0.6, -0.6))])

# ================================================================ 5-7
words('d5', [('HERB, SHRUB, TREE', 'plants grouped by their stems'), ('VENATION', 'the pattern of veins on a leaf'),
             ('TAPROOT', 'one main root'), ('FIBROUS ROOTS', 'many thin roots, all alike')])
EP.shot('try', lines=['n9', 'm7', 'a1'], pre=0.4, post=0.8, **G, fade=True, cam=move((540, 1300, 1.0), (560, 1350, 1.08)),
        actors=[aai(at=(860, 1820), scale=1.0, arms=pick('a1', 'down', 'point_up'), look=(-0.7, -0.1)),
                dabba(at=(680, 1830), scale=0.66, eyes='happy', look=(-0.5, -0.4)),
                kid('gappu', 500, hold='leaf_net', arms='give', expr='happy', look=(0.6, -0.3)),
                kid('mili', 280, arms='book', book=True, expr='happy', look=(0.6, 0.2))])

# ================================================================ 7. end card on the terrace (heart line, then Chipku's nugget)
EP.shot('end', lines=['n8', 'c10'], pre=0.8, post=3.0, set='terrace', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[chipku(at=(250, 1480), scale=0.75, ang=0.0, smile=0.6, look=(0.4, 0.2))])

# ================================================================ big on-screen lists (rows appear as they are said)
EP.board(['herb', 'shrub', 'tree'], 'Sorted by the stem', [
    ('c2', 'A herb', 'Herb: soft green stem'),
    ('c3', 'A shrub', 'Shrub: many woody stems'),
    ('c4', 'A tree', 'Tree: one thick trunk'),
])
EP.board(['trick', 'check'], 'The leaf tells the root', [
    ('c8', 'Net veins', 'Net veins: taproot'),
    ('c8', 'Parallel veins', 'Parallel veins: fibrous roots'),
])
EP.board(['try'], 'Try it at home!', [
    ('m7', 'Collect', 'Collect five leaves'),
    ('m7', 'crayon', 'Rub a crayon on top'),
    ('m7', 'Net veins', 'Net or parallel?'),
    ('m7', 'Guess', 'Guess the root'),
])
