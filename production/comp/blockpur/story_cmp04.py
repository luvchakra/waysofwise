"""The Ways of Computers S1 E4 "Ye Button Kya Karta Hai?" in the blocky Blockpur look.

Same shot format as story_cmp01.py. Props, gags and sounds for this episode are in ep_cmp04.py.
Cold open (real shop): Rafiq Chacha's all-in-one printer, Chutki presses every button, it prints and prints,
the bug board (Bug #4), Mausa-ji buried in paper, the red button blinking: "Should I press it?" (cliffhanger)
-> the Ways of Computers intro -> title -> Pixel calls them in -> the Button Bazaar: doors in (inputs),
doors out (outputs), the picture signs (icons), the Gadbads press everything, the square stop sign,
the red light = empty paper tray -> back in the shop -> Tech Words -> try it -> heart-to-heart.
In the shop nobody stands in front of the PC screen (Mausa-ji sits on the desk left, Chutki left, Kabir right).
"""
ID = 'cmp04'
TITLE = 'Ye Button Kya Karta Hai?'
SEASON_LINE = 'Season 1 \u00b7 Episode 4'
SOURCE = ['From the textbook', 'Class 3 to 5 Computer books, Input and Output Devices',
          'Also: using icons safely (most Class 2 to 4 books)']
WORDS = [('Input', 'goes INTO the computer'), ('Output', 'comes OUT of the computer'),
         ('Icon', 'a little picture that shows what a button does'), ('Device', 'one machine, like a printer')]
NUGGET = 'Inputs go in. Outputs come out.\nRead the picture. Ask first!'

BAZ = {'mausa': (-0.8, 6.0), 'chutki': (3.0, 3.6), 'kabir': (6.0, 3.6), 'jeebo': (10.4, 5.0), 'pixel': (8.6, 3.0)}
SHOP = {'kabir': (722, 1530, 1.0), 'chutki': (450, 1550, 1.0), 'mausa': (212, 1162, 0.78)}   # printer on a stool, bottom left

SHOTS = [
    # ---------------------------------------------------------------- cold open, the real shop
    dict(set='shop', cue='shop', cam=(1.0, 1.05, 560, 1250), cast=dict(SHOP),
         steps=[('beat', 'open', 0.6), ('say', 'n1'), ('say', 'k1'), ('say', 'c1'), ('say', 'k2'), ('say', 'c2'),
                ('beat', 'print', 1.2), ('say', 'm1')]),
    dict(set='board', cue=None, slot='top', cast={},
         steps=[('beat', 'pin', 0.9), ('say', 'k3')]),
    dict(set='shop', cue='mystery', cam=(1.02, 1.1, 560, 1250), cast=dict(SHOP),
         steps=[('say', 'n2'), ('say', 'm2'), ('beat', 'blink', 0.8), ('say', 'cz'), ('beat', 'gone', 1.4)]),
    dict(set='intro', cue=None, cast={}, steps=[('beat', 'intro', 5.5)]),
    dict(set='title', cue='arrival', cast={}, steps=[('beat', 'title', 3.6)]),
    # ---------------------------------------------------------------- Pixel calls them in
    dict(set='shop', cue=None, cam=(1.0, 1.05, 540, 1250), cast=dict(SHOP),
         steps=[('beat', 'blip', 0.8), ('say', 'p1')]),
    dict(set='pull', cue='mystery', cam=(1.0, 1.0, 540, 960),
         cast={'chutki': (470, 1480, 1.0), 'mausa': (585, 1162, 0.78), 'kabir': (722, 1540, 1.0)},
         steps=[('beat', 'fall', 2.0)]),
    # ---------------------------------------------------------------- the Button Bazaar: doors in
    dict(set='bazaar', cue='tour', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(BAZ),
         enter={'mausa': ('drop', 0), 'chutki': ('drop', 0), 'kabir': ('drop', 0), 'pixel': ('pop', 0)},
         steps=[('say', 'n3'), ('say', 'j1'), ('say', 'p2'), ('say', 'k4'), ('say', 'j2'), ('say', 'm3'), ('say', 'c3'),
                ('say', 'm4')]),
    # ---------------------------------------------------------------- doors out
    dict(set='bazaar', cue=None, cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(BAZ),
         steps=[('say', 'n4'), ('say', 'p3'), ('say', 'j3'), ('say', 'k5'), ('say', 'c4')]),
    # ---------------------------------------------------------------- the picture signs, and the Gadbads
    dict(set='bazaar', cue='gadbad', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(BAZ),
         steps=[('say', 'n5'), ('say', 'p4'), ('say', 'c5'), ('say', 'm5'), ('say', 'g1'), ('say', 'j4'), ('say', 'k6'),
                ('say', 'c6'), ('say', 'j5'), ('say', 'g2')]),
    # ---------------------------------------------------------------- the blinking red button: ask first
    dict(set='bazaar', cue='home', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(BAZ),
         steps=[('say', 'n6'), ('say', 'c7'), ('say', 'm6'), ('say', 'k7'), ('beat', 'home', 1.2)]),
    # ---------------------------------------------------------------- back in the shop
    dict(set='shop2', cue=None, cam=(1.0, 1.04, 540, 1300),
         cast={'chutki': (450, 1690, 1.0), 'kabir': (722, 1640, 1.0), 'mausa': (212, 1162, 0.78)},
         steps=[('say', 'n7'), ('say', 'm7'), ('say', 'c8'), ('say', 'k8'), ('say', 'c9')]),
    dict(set='words', cue='quiz', cast={'pixel': (13.6, 4.0)},
         steps=[('say', 'p5'), ('say', 'p6'), ('say', 'p7'), ('say', 'p8'), ('say', 'p9'), ('beat', 'source', 3.2)]),
    dict(set='try', cue=None, cam=(1.0, 1.04, 540, 1300), cast={'kabir': (722, 1560, 1.0), 'chutki': (450, 1570, 1.0),
                                                                'mausa': (212, 1162, 0.78)},
         steps=[('say', 'nt'), ('say', 'k9'), ('say', 'c10'), ('say', 'm8')]),
    dict(set='end', cue='home', cast={'mausa': (4.0, 7.0), 'pixel': (10.0, 6.0)},
         steps=[('say', 'nh'), ('say', 'm9'), ('beat', 'end', 3.0)]),
]
