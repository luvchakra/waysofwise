"""The Ways of Computers S1 E5 "Spot the Pattern, Catch the Thief" in the blocky Blockpur look.

Same shot format as story_cmp01.py. Props, gags and sounds for this episode are in ep_cmp05.py.
Cold open: Pixel on the shop screen (gems are vanishing), into Blockpur, a night watch in the Sandook Vault,
tiny footsteps, a fuzzy shape slips past and Pixel's light goes out (cliffhanger) -> the Ways of Computers intro ->
title -> the Bug Book: red, blue, red, blue -> the pattern -> patterns everywhere -> the Friday trap -> a small Gadbad
who only wanted something shiny -> back in the shop (Rafiq Chacha's samosa days) -> Tech Words -> try it -> heart-to-heart.
In the shop nobody stands in front of the PC screen (Mausa-ji sits on the desk left, Chutki left, Kabir right).
"""
ID = 'cmp05'
TITLE = 'Spot the Pattern, Catch the Thief'
SEASON_LINE = 'Season 1 \u00b7 Episode 5'
SOURCE = ['From the textbook', 'Class 3 to 6 Computer books, Patterns and Logical Thinking',
          'Also: Maths, Patterns (NCERT Class 3 to 5)']
WORDS = [('Pattern', 'something that repeats the same way'), ('Predict', 'use a pattern to guess what comes next'),
         ('Data', 'facts we collect'), ('Clue', 'one piece of data that helps')]
NUGGET = 'Spot the pattern.\nGuess what comes next!'

VAULT = {'mausa': (0.4, 6.0), 'kabir': (3.4, 4.6), 'chutki': (6.2, 4.0), 'jeebo': (9.4, 5.2), 'pixel': (12.4, 3.0)}
NIGHT = {'mausa': (1.0, 6.0), 'kabir': (4.4, 5.0), 'chutki': (7.4, 4.0), 'pixel': (12.0, 4.0)}
SHOP = {'kabir': (722, 1530, 1.0), 'chutki': (450, 1550, 1.0), 'mausa': (212, 1162, 0.78)}

SHOTS = [
    # ---------------------------------------------------------------- cold open: Pixel calls from the shop screen
    dict(set='shop', cue='mystery', cam=(1.0, 1.05, 540, 1250), cast=dict(SHOP),
         steps=[('say', 'n1'), ('beat', 'blip', 0.8), ('say', 'p1'), ('say', 'k1'), ('say', 'm1')]),
    dict(set='pull', cue=None, cam=(1.0, 1.0, 540, 960),
         cast={'chutki': (470, 1480, 1.0), 'mausa': (585, 1162, 0.78), 'kabir': (722, 1540, 1.0)},
         steps=[('beat', 'fall', 2.0)]),
    # ---------------------------------------------------------------- the night watch (cliffhanger)
    dict(set='vault', cue=None, cam=(1.0, 1.05, 540, 1250), slot='top', cast=dict(NIGHT),
         enter={'mausa': ('drop', 0), 'chutki': ('drop', 0), 'kabir': ('drop', 0), 'pixel': ('pop', 0)},
         steps=[('say', 'n2'), ('say', 'c1'), ('beat', 'steps', 1.4), ('say', 'k2'), ('beat', 'swish', 1.0), ('say', 'cz'),
                ('beat', 'out', 1.4)]),
    dict(set='intro', cue=None, cast={}, steps=[('beat', 'intro', 5.5)]),
    dict(set='title', cue='arrival', cast={}, steps=[('beat', 'title', 3.6)]),
    # ---------------------------------------------------------------- the Bug Book
    dict(set='vault', cue='tour', cam=(1.0, 1.05, 540, 1250), slot='top', cast=dict(VAULT),
         steps=[('say', 'n3'), ('say', 'p2'), ('say', 'k3'), ('say', 'j1'), ('say', 'j2'), ('say', 'k4'), ('say', 'c2'),
                ('say', 'm2'), ('say', 'p3'), ('say', 'k5'), ('say', 'c3')]),
    # ---------------------------------------------------------------- patterns everywhere
    dict(set='vault', cue=None, cam=(1.0, 1.05, 540, 1250), slot='top', cast=dict(VAULT),
         steps=[('say', 'n4'), ('say', 'c4'), ('say', 'j3'), ('say', 'm3')]),
    # ---------------------------------------------------------------- the Friday trap
    dict(set='vault', cue='gadbad', cam=(1.0, 1.05, 540, 1250), slot='top', cast=dict(VAULT),
         steps=[('say', 'n5'), ('say', 'g1'), ('say', 'k6'), ('say', 'g2'), ('say', 'j4'), ('say', 'c5'), ('say', 'm4'),
                ('say', 'p4'), ('say', 'g3'), ('say', 'n6'), ('beat', 'home', 1.2)]),
    # ---------------------------------------------------------------- back in the shop
    dict(set='shop2', cue='home', cam=(1.0, 1.04, 540, 1300),
         cast={'rafiq': (205, 1600, 0.8), 'chutki': (480, 1690, 1.0), 'kabir': (722, 1640, 1.0), 'mausa': (455, 1162, 0.5)},
         enter={'rafiq': ('walkin_r', 0)},
         steps=[('say', 'n7'), ('say', 'r1'), ('say', 'k7'), ('say', 'r2'), ('say', 'c6'), ('say', 'm5')]),
    dict(set='words', cue='quiz', cast={'pixel': (13.6, 4.0)},
         steps=[('say', 'p5'), ('say', 'p6'), ('say', 'p7'), ('say', 'p8'), ('say', 'p9'), ('beat', 'source', 3.2)]),
    dict(set='try', cue=None, cam=(1.0, 1.04, 540, 1300),
         cast={'kabir': (722, 1560, 1.0), 'chutki': (450, 1570, 1.0), 'mausa': (212, 1162, 0.78)},
         steps=[('say', 'nt'), ('say', 'k8'), ('say', 'c7'), ('say', 'm6')]),
    dict(set='end', cue='home', cast={'mausa': (4.0, 7.0), 'pixel': (10.0, 6.0)},
         steps=[('say', 'nh'), ('say', 'm7'), ('beat', 'end', 3.0)]),
]
