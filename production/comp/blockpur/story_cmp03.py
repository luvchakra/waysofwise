"""The Ways of Computers S1 E3 "Where Did My Drawing Go?" in the blocky Blockpur look.

Same shot format as story_cmp01.py. Props, gags and sounds for this episode are in ep_cmp03.py.
Cold open (real shop): Chutki's peacock on the screen, Mausa-ji asks "Have you saved it?", the bug board (Bug #3),
a power cut, the screen comes back empty: "where did my peacock GO?" (cliffhanger) -> the Ways of Computers intro ->
title card -> Pixel leads Chutki into Blockpur -> the Thinking Table (RAM) -> the Sandook Vault (storage) -> Save.
"""
ID = 'cmp03'
TITLE = 'Where Did My Drawing Go?'
SEASON_LINE = 'Season 1 \u00b7 Episode 3'
SOURCE = ['From the textbook', 'Class 4 to 6 Computer books, Memory and Storage',
          'Also in most Class 3 computer books (Save your work)']
WORDS = [('RAM', 'quick memory that forgets when the power goes'), ('Storage', 'keeps things safe, even with the power off'),
         ('Save', 'putting your work into storage'), ('File', 'one saved thing, like one drawing')]
NUGGET = 'Quick memory forgets.\nStorage keeps. So save!'

TABLE = {'mausa': (1.0, 9.0), 'chutki': (4.4, 4.0), 'kabir': (6.8, 4.5), 'jeebo': (11.0, 9.0), 'pixel': (9.4, 6.0)}
VAULT = {'mausa': (1.6, 6.0), 'kabir': (5.4, 5.0), 'chutki': (8.6, 4.0), 'pixel': (12.6, 4.0)}

SHOTS = [
    # ---------------------------------------------------------------- cold open, the real shop, an evening
    dict(set='shop', cue='shop', cam=(1.0, 1.05, 540, 1250),
         cast={'kabir': (360, 1530, 1.0), 'chutki': (650, 1550, 1.0), 'mausa': (745, 1162, 0.78)},
         steps=[('beat', 'open', 0.8), ('say', 'n1'), ('say', 'c1'), ('say', 'k1'), ('say', 'm1'), ('say', 'c2')]),
    dict(set='board', cue=None, slot='top', cast={},
         steps=[('beat', 'pin', 0.9), ('say', 'k2')]),
    dict(set='shop', cue='mystery', cam=(1.02, 1.1, 560, 1250),
         cast={'kabir': (360, 1530, 1.0), 'chutki': (650, 1550, 1.0), 'mausa': (745, 1162, 0.78)},
         steps=[('say', 'n2'), ('beat', 'cut', 1.0), ('say', 'c3'), ('beat', 'back', 0.8), ('say', 'k3'), ('say', 'cz'),
                ('beat', 'gone', 1.4)]),
    dict(set='intro', cue=None, cast={}, steps=[('beat', 'intro', 5.5)]),
    dict(set='title', cue='arrival', cast={}, steps=[('beat', 'title', 3.6)]),
    # ---------------------------------------------------------------- Pixel calls them in
    dict(set='shop', cue=None, cam=(1.0, 1.05, 540, 1250),
         cast={'kabir': (360, 1530, 1.0), 'chutki': (650, 1550, 1.0), 'mausa': (745, 1162, 0.78)},
         steps=[('say', 'n3'), ('beat', 'blip', 0.8), ('say', 'p1'), ('say', 'm2')]),
    dict(set='pull', cue='mystery', cam=(1.0, 1.0, 540, 960),
         cast={'chutki': (470, 1480, 1.0), 'mausa': (585, 1162, 0.78), 'kabir': (320, 1540, 1.0)},
         steps=[('beat', 'fall', 2.0)]),
    # ---------------------------------------------------------------- the Thinking Table
    dict(set='table', cue='tour', cam=(1.0, 1.04, 540, 1250), slot='top',
         cast=dict(TABLE),
         enter={'mausa': ('drop', 0), 'chutki': ('drop', 0), 'kabir': ('drop', 0), 'pixel': ('pop', 0)},
         steps=[('say', 'n4'), ('say', 'j1'), ('say', 'p2'), ('say', 'c4'), ('say', 'j2')]),
    dict(set='table', cue='gadbad', cam=(1.0, 1.04, 540, 1250), slot='top',
         cast=dict(TABLE),
         steps=[('say', 'g1'), ('beat', 'off', 1.6), ('say', 'n5'), ('say', 'c5'), ('say', 'j3'), ('say', 'm3'),
                ('say', 'k4'), ('say', 'p3')]),
    # ---------------------------------------------------------------- the Sandook Vault
    dict(set='vault', cue='forge', cam=(1.0, 1.05, 540, 1250), slot='top',
         cast=dict(VAULT),
         steps=[('say', 'n6'), ('say', 'm4'), ('say', 'c6'), ('say', 'p4'), ('say', 'k5')]),
    # ---------------------------------------------------------------- draw it again, and save
    dict(set='vault', cue=None, cam=(1.0, 1.05, 540, 1250), slot='top',
         cast=dict(VAULT),
         steps=[('say', 'c7'), ('beat', 'draw', 2.4), ('say', 'n7'), ('say', 'c8'), ('say', 'j4'), ('say', 'g2'),
                ('beat', 'off', 1.4), ('say', 'c9'), ('say', 'm5'), ('say', 'k6'), ('say', 'g3'), ('beat', 'home', 1.2)]),
    # ---------------------------------------------------------------- back in the shop
    dict(set='shop2', cue='home', cam=(1.0, 1.04, 540, 1300),
         cast={'kabir': (390, 1640, 1.0), 'chutki': (650, 1660, 1.0), 'rafiq': (745, 1560, 0.95), 'mausa': (560, 1162, 0.78)},
         enter={'rafiq': ('walkin_r', 0)},
         steps=[('say', 'n8'), ('say', 'r1'), ('say', 'c10'), ('say', 'r2'), ('say', 'k7'), ('say', 'p5'), ('say', 'c11'),
                ('say', 'm6'), ('say', 'c12')]),
    dict(set='words', cue='quiz', cast={'pixel': (13.6, 4.0)},
         steps=[('say', 'p6'), ('say', 'p7'), ('say', 'p8'), ('say', 'p9'), ('say', 'p10'), ('beat', 'source', 3.2)]),
    dict(set='try', cue=None, cam=(1.0, 1.04, 540, 1300),
         cast={'kabir': (330, 1560, 1.0), 'chutki': (740, 1570, 1.0), 'mausa': (745, 1162, 0.78)},
         steps=[('say', 'nt'), ('say', 'k8'), ('say', 'c13'), ('say', 'm7')]),
    dict(set='end', cue='home', cast={'mausa': (4.0, 7.0), 'pixel': (10.0, 6.0)},
         steps=[('say', 'nh'), ('say', 'm8'), ('beat', 'end', 3.0)]),
]
