"""The Ways of Computers S1 E2 "The Nimbu Pani Algorithm" in the blocky Blockpur look.

Same shot format as story_cmp01.py. Props, gags and sounds for this episode are in ep_cmp02.py.
Cold open (real shop): a heatwave, Pixel calls for help from the monitor, Mausa-ji says "Chalo, andar chalte hain!",
the bug board (Bug #2), the shop dissolves into blocks -> inside Blockpur, Jeebo squeezes lemons with no stopping
step and the lemon tower topples onto everyone (cliffhanger) -> the Ways of Computers intro -> title card -> Ret Ghati.
"""
ID = 'cmp02'
TITLE = 'The Nimbu Pani Algorithm'
SEASON_LINE = 'Season 1 \u00b7 Episode 2'
SOURCE = ['From the textbook', 'Class 6 Computer Science, Algorithms and Flowcharts',
          'Also in most Class 3 to 5 computer books']
WORDS = [('Algorithm', 'a list of steps to get a job done'), ('Sequence', 'the order of the steps'),
         ('Bug', 'a mistake in the steps'), ('Debug', 'finding the mistake and fixing it')]
NUGGET = 'Clear steps, the right order,\nand know when to stop.'

# Ret Ghati line-up: the gang in front, Jeebo behind them, the Oont on the right
# (Mausa-ji watches from the stall counter, up out of the crowd)
TEAM = {'mausa': (1.6, 17.0, 3), 'chutki': (1.4, 4.0), 'kabir': (4.6, 5.0), 'oont': (9.2, 8.0), 'jeebo': (12.6, 11.0)}

SHOTS = [
    # ---------------------------------------------------------------- cold open, the real shop in a heatwave
    dict(set='shop', cue='shop', cam=(1.0, 1.05, 540, 1250),
         cast={'kabir': (360, 1530, 1.0), 'chutki': (650, 1550, 1.0), 'mausa': (745, 1162, 0.78)},
         steps=[('beat', 'open', 0.8), ('say', 'n1'), ('say', 'c1'), ('beat', 'blip', 0.8), ('say', 'p1'), ('say', 'k1'),
                ('say', 'p2'), ('say', 'c2'), ('say', 'm1')]),
    dict(set='board', cue=None, slot='top', cast={},
         steps=[('beat', 'pin', 0.9), ('say', 'k2')]),
    dict(set='pull', cue='mystery', cam=(1.0, 1.0, 540, 960),
         cast={'chutki': (470, 1480, 1.0), 'mausa': (585, 1162, 0.78), 'kabir': (320, 1540, 1.0)},
         steps=[('beat', 'fall', 2.0)]),
    # ---------------------------------------------------------------- inside: the lemon tower (cliffhanger)
    dict(set='ghati', cue=None, cam=(1.0, 1.06, 540, 1250),
         cast={'mausa': (1.6, 17.0, 3), 'chutki': (1.4, 4.0), 'kabir': (4.6, 5.0), 'pixel': (10.6, 8.0),
               'jeebo': (7.6, 10.5)},
         enter={'mausa': ('drop', 0), 'chutki': ('drop', 0), 'kabir': ('drop', 0), 'pixel': ('pop', 0)},
         steps=[('say', 'n2'), ('say', 'c3'), ('say', 'j1'), ('beat', 'squeeze', 1.2), ('say', 'n3'), ('say', 'p3'),
                ('say', 'cz'), ('beat', 'topple', 1.0), ('beat', 'dark', 0.7)]),
    dict(set='intro', cue=None, cast={}, steps=[('beat', 'intro', 5.5)]),
    dict(set='title', cue='arrival', cast={}, steps=[('beat', 'title', 3.6)]),
    # ---------------------------------------------------------------- Ret Ghati: Chutki's first steps
    dict(set='ghati', cue='tour', cam=(1.0, 1.03, 540, 1250),
         cast=dict(TEAM),
         steps=[('say', 'n4'), ('say', 'o1'), ('say', 'j2'), ('say', 'n5')]),
    dict(set='ghati', cue=None, cam=(1.0, 1.04, 540, 1250), slot='top',
         cast=dict(TEAM),
         steps=[('say', 'm2'), ('say', 'c4'), ('say', 'j3'), ('say', 'o2'), ('say', 'j4'), ('say', 'k3'), ('say', 'j5'),
                ('say', 'm3'), ('say', 'c5'), ('say', 'm4')]),
    # ---------------------------------------------------------------- Kabir rewrites the scroll
    dict(set='ghati', cue=None, cam=(1.0, 1.04, 540, 1250), slot='top',
         cast={'mausa': (1.6, 17.0, 3), 'chutki': (1.4, 4.0), 'kabir': (4.6, 5.0), 'oont': (9.2, 8.0),
               'pixel': (12.0, 9.0)},
         steps=[('say', 'n6'), ('say', 'k4'), ('say', 'k5'), ('say', 'k6'), ('say', 'k7'), ('say', 'k8'), ('say', 'k9'),
                ('say', 'k10'), ('say', 'p4')]),
    # ---------------------------------------------------------------- the Gadbads swap the order
    dict(set='ghati', cue='gadbad', cam=(1.0, 1.04, 540, 1250), slot='top',
         cast=dict(TEAM),
         steps=[('say', 'g1'), ('beat', 'swap', 1.2), ('say', 'j6'), ('say', 'o3'), ('say', 'c6'), ('say', 'm5'),
                ('say', 'p5')]),
    # ---------------------------------------------------------------- the sugar mountain
    dict(set='ghati', cue=None, cam=(1.0, 1.04, 540, 1250), slot='top',
         cast=dict(TEAM),
         steps=[('say', 'n7'), ('say', 'j7'), ('beat', 'pour', 1.4), ('say', 'k11'), ('say', 'j8'), ('say', 'c7'),
                ('say', 'm6'), ('say', 'k12')]),
    # ---------------------------------------------------------------- the stir that never stops (sun sets, moon rises)
    dict(set='ghati', cue='mystery', cam=(1.0, 1.04, 540, 1250), slot='top',
         cast={'mausa': (1.6, 17.0, 3), 'chutki': (1.4, 4.0), 'kabir': (4.6, 5.0), 'pixel': (10.6, 8.0),
               'jeebo': (7.6, 10.5)},
         steps=[('say', 'j9'), ('say', 'n8'), ('beat', 'night', 1.0), ('say', 'c8'), ('say', 'j10'), ('say', 'p6'),
                ('say', 'm7'), ('say', 'k13')]),
    # ---------------------------------------------------------------- it works
    dict(set='ghati', cue='game', cam=(1.0, 1.04, 540, 1250), slot='top',
         cast=dict(TEAM),
         steps=[('say', 'n9'), ('beat', 'run', 1.6), ('say', 'o4'), ('say', 'c9'), ('say', 'k14'), ('say', 'c10'),
                ('say', 'm8'), ('say', 'g2'), ('beat', 'home', 1.2)]),
    # ---------------------------------------------------------------- back in the shop
    dict(set='shop2', cue='home', cam=(1.0, 1.04, 540, 1300),
         cast={'kabir': (390, 1640, 1.0), 'chutki': (650, 1660, 1.0), 'rafiq': (745, 1560, 0.95), 'mausa': (560, 1162, 0.78)},
         enter={'rafiq': ('walkin_r', 0)},
         steps=[('say', 'n10'), ('say', 'r1'), ('say', 'c11'), ('say', 'r2'), ('say', 'k15'), ('say', 'p7'), ('say', 'c12'),
                ('say', 'k16'), ('say', 'm9')]),
    dict(set='words', cue='quiz', cast={'pixel': (13.6, 4.0)},
         steps=[('say', 'p8'), ('say', 'p9'), ('say', 'p10'), ('say', 'p11'), ('say', 'p12'), ('beat', 'source', 3.2)]),
    dict(set='try', cue=None, cam=(1.0, 1.04, 540, 1300),
         cast={'kabir': (330, 1560, 1.0), 'chutki': (740, 1570, 1.0), 'mausa': (745, 1162, 0.78)},
         steps=[('say', 'nt'), ('say', 'k17'), ('say', 'c13'), ('say', 'm10')]),
    dict(set='end', cue='home', cast={'mausa': (4.0, 7.0), 'pixel': (10.0, 6.0)},
         steps=[('say', 'nh'), ('say', 'm11'), ('beat', 'end', 3.0)]),
]
