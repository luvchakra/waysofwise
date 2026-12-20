"""The Ways of Computers S1 E9 "Hardware or Software?" in the blocky Blockpur look.

Same shot format as story_cmp01.py. Props, gags and sounds for this episode are in ep_cmp09.py.
Cold open (real shop): Kabir presses the power button, the fan spins and the lights come on but the screen stays
black; Chutki pokes it harder; the bug board (Bug #9); the case is opened (a card of its parts beside the screen):
everything in its place; Pixel, faint on the screen: "the thinking is broken"; the screen pulls them in, they shrink
and fall into the dark (cliffhanger) -> the Ways of Computers intro -> title -> the Processor Forge, dark and still:
hardware you can touch, software you can't; Chutki's hands and the harmonium song -> the first room in the Forge:
the Starting Scroll, torn by the Gadbads' tug of war -> written again, step by step -> the Forge lights up, Pixel
bright again -> back in the shop (Rafiq Chacha's radio) -> Tech Words -> try it -> heart-to-heart.
In the shop nobody stands in front of the PC screen (Mausa-ji sits on the desk left, Chutki under it, Kabir right).
"""
ID = 'cmp09'
TITLE = 'Hardware or Software?'
SEASON_LINE = 'Season 1 \u00b7 Episode 9'
SOURCE = ['From the textbook', 'Class 3 to 5 Computer books, Hardware and Software',
          'Also: Class 6 Computer Science, Parts of a Computer and Starting Up']
WORDS = [('Hardware', 'the parts you can touch'), ('Software', 'instructions that tell the hardware what to do'),
         ('Program', 'one set of instructions, like a game'), ('Start up', 'a computer waking up with its first instructions')]
NUGGET = 'Hardware you can touch.\nSoftware tells it what to do.'

SHOP = {'kabir': (722, 1530, 1.0), 'chutki': (450, 1550, 1.0), 'mausa': (212, 1162, 0.78)}
FORGE = {'mausa': (0.0, 6.0), 'kabir': (2.8, 4.6), 'chutki': (5.4, 4.0), 'jeebo': (8.0, 5.2), 'pixel': (10.8, 7.0)}
ROOM = {'mausa': (0.4, 6.0), 'kabir': (3.4, 4.6), 'chutki': (6.2, 4.0), 'jeebo': (9.2, 5.2), 'pixel': (12.0, 3.4)}
LIT = {'mausa': (0.0, 5.4), 'kabir': (2.8, 6.4), 'chutki': (5.4, 4.0), 'jeebo': (8.0, 5.2), 'gadbad': (10.4, 8.5),
       'pixel': (10.8, 7.0)}

SHOTS = [
    # ---------------------------------------------------------------- cold open: a computer that won't start
    dict(set='shop', cue='shop', cam=(1.0, 1.05, 540, 1250), slot='top', cast=dict(SHOP),
         steps=[('beat', 'press', 0.9), ('say', 'n1'), ('say', 'k1'), ('say', 'c1'), ('beat', 'poke', 0.9)]),
    dict(set='board', cue=None, slot='top', cast={},
         steps=[('beat', 'pin', 0.9), ('say', 'k2')]),
    dict(set='shop', cue='mystery', cam=(1.02, 1.1, 540, 1250), slot='top', cast=dict(SHOP),
         steps=[('say', 'n2'), ('say', 'm1'), ('beat', 'blip', 0.8), ('say', 'p1'), ('say', 'c2')]),
    # ---------------------------------------------------------------- cliffhanger: shrinking, falling into the dark
    dict(set='pull', cue=None, cam=(1.0, 1.0, 540, 960),
         cast={'chutki': (470, 1480, 1.0), 'mausa': (585, 1162, 0.78), 'kabir': (722, 1540, 1.0)},
         steps=[('say', 'cz'), ('beat', 'dark', 1.8)]),
    dict(set='intro', cue=None, cast={}, steps=[('beat', 'intro', 5.5)]),
    dict(set='title', cue='arrival', cast={}, steps=[('beat', 'title', 3.6)]),
    # ---------------------------------------------------------------- the Processor Forge, dark and still
    dict(set='forge', cue=None, cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(FORGE),
         enter={'mausa': ('drop', 0), 'chutki': ('drop', 0), 'kabir': ('drop', 0)},
         steps=[('say', 'n3'), ('say', 'j1'), ('say', 'k3')]),
    # ---------------------------------------------------------------- hardware and software
    dict(set='forge', cue='tour', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(FORGE),
         steps=[('say', 'm2'), ('say', 'm3'), ('say', 'c3'), ('say', 'm4')]),
    # ---------------------------------------------------------------- the first room: the torn Starting Scroll
    dict(set='c09_room', cue='mystery', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(ROOM),
         steps=[('say', 'n4'), ('say', 'p2'), ('say', 'k4')]),
    dict(set='c09_room', cue='gadbad', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(ROOM),
         steps=[('say', 'g1'), ('beat', 'tug', 1.2), ('say', 'c4'), ('say', 'g2')]),
    # ---------------------------------------------------------------- writing it again, one line at a time
    dict(set='c09_room', cue='forge', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(ROOM),
         steps=[('say', 'n5'), ('say', 'k5'), ('say', 'j2'), ('say', 'c5')]),
    # ---------------------------------------------------------------- the Forge lights up
    dict(set='forge', cue='game', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(LIT),
         enter={'gadbad': ('pop', 2)},
         steps=[('say', 'n6'), ('say', 'p3'), ('say', 'g3'), ('say', 'k6'), ('beat', 'home', 1.2)]),
    # ---------------------------------------------------------------- back in the shop: Rafiq Chacha's radio
    dict(set='shop2', cue='home', cam=(1.0, 1.04, 540, 1300), slot='top',
         cast={'rafiq': (205, 1600, 0.8), 'chutki': (480, 1690, 1.0), 'kabir': (722, 1640, 1.0), 'mausa': (612, 1162, 0.5)},
         enter={'rafiq': ('walkin_r', 0)},
         steps=[('say', 'n7'), ('say', 'r1'), ('say', 'k7'), ('beat', 'tune', 1.0), ('say', 'r2'), ('say', 'c6'),
                ('say', 'm5')]),
    dict(set='words', cue='quiz', cast={'pixel': (13.6, 4.0)},
         steps=[('say', 'p4'), ('say', 'p5'), ('say', 'p6'), ('say', 'p7'), ('say', 'p8'), ('beat', 'source', 3.2)]),
    dict(set='try', cue=None, cam=(1.0, 1.04, 540, 1300), slot='top', cast=dict(SHOP, kabir=(722, 1560, 1.0), chutki=(450, 1570, 1.0)),
         steps=[('say', 'nt'), ('say', 'k8'), ('say', 'c7'), ('say', 'm6')]),
    dict(set='end', cue='home', cast={'mausa': (4.0, 7.0), 'pixel': (10.0, 6.0)},
         steps=[('say', 'nh'), ('say', 'm7'), ('beat', 'end', 3.0)]),
]
