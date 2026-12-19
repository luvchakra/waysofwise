"""The Ways of Computers S1 E1 "Is the Computer Clever?" in the blocky Blockpur look.

Shots run in order. Each shot has a set, a music cue (music/<cue>.mp3), where everyone stands
(grid column x, row z, optional height y, on that set's block grid), and steps:
  ('say', line id)        a line from lines_cmp01.py, timed by its ElevenLabs take
  ('beat', name, secs)    a silent action beat the set animates
Optional: 'cam' (zoom from, zoom to, focus x, focus y), 'slot' (caption slot), 'enter' (who arrives how, at which step).
Cold open (real world, round art): shop -> bug board -> Mausa-ji -> Kabir goes for chai -> curious Chutki types
"build tower and me" -> the scanner turns them into blocks -> the shop falls apart (cliffhanger)
-> the 5.5 s Ways of Computers intro -> title card -> Blockpur.
"""
ID = 'cmp01'
TITLE = 'Is the Computer Clever?'
SEASON_LINE = 'Season 1 \u00b7 Episode 1'
SOURCE = ['From the textbook', 'Class 9 Computer Applications, Unit 1: Basics of Information Technology',
          'Also in most Class 1 to 3 computer books']
WORDS = [('Input', 'what goes into a computer'), ('Process', 'the work it does by following instructions'),
         ('Output', 'what comes out'), ('Storage', 'where it keeps things for later')]

KIDS = {'kabir': (4.2, 4.5), 'chutki': (7.0, 3.5)}

SHOTS = [
    # ---------------------------------------------------------------- cold open, in the real shop (round, soft art)
    # real-world shots place people by screen x, feet y and scale.
    dict(set='shop', cue='shop', cam=(1.0, 1.05, 540, 1250),
         cast={'kabir': (722, 1530, 1.0), 'chutki': (450, 1550, 1.0)},
         steps=[('beat', 'open', 0.8), ('say', 'n1'), ('say', 'n0'), ('beat', 'build', 0.6), ('say', 'c1'), ('say', 'k1'),
                ('say', 'c2'), ('beat', 'typing', 1.4), ('say', 'c3'), ('say', 'k2'), ('say', 'c4')]),
    dict(set='board', cue=None, slot='top', cast={},
         steps=[('beat', 'pin', 0.9), ('say', 'k3')]),
    dict(set='shop', cue='mystery', cam=(1.06, 1.1, 640, 1300),
         cast={'kabir': (722, 1530, 1.0), 'chutki': (450, 1550, 1.0), 'mausa': (250, 1162, 0.78)},
         enter={'mausa': ('peek', 'peek'), 'kabir': ('exit', 'ka')},
         steps=[('beat', 'peek', 1.2), ('say', 'm1'), ('say', 'c5'), ('say', 'm2'), ('say', 'k4'), ('say', 'm3'),
                ('say', 'ka'), ('beat', 'gone', 1.0)]),
    dict(set='scan', cue=None, cam=(1.0, 1.05, 560, 1250),
         cast={'chutki': (650, 1550, 1.0), 'mausa': (222, 1162, 0.78), 'kabir': (786, 1475, 0.74)},
         enter={'kabir': ('walkin_r', 'ks'), 'mausa': ('leap', 'mx')},
         steps=[('say', 'cq'), ('beat', 'climb', 0.6), ('say', 'cw'), ('say', 'mx'), ('beat', 'scan', 1.8), ('say', 'ks'),
                ('say', 'nx')]),
    dict(set='pull', cue='mystery', cam=(1.0, 1.0, 540, 960),
         cast={'chutki': (470, 1480, 1.0), 'mausa': (585, 1162, 0.78), 'kabir': (722, 1540, 1.0)},
         steps=[('say', 'n2'), ('say', 'cz'), ('beat', 'fall', 1.2), ('beat', 'dark', 0.5), ('say', 'g0'), ('beat', 'eyes', 0.9)]),
    dict(set='intro', cue=None, cast={}, steps=[('beat', 'intro', 5.5)]),
    dict(set='title', cue='arrival', cast={}, steps=[('beat', 'title', 3.6)]),
    # ---------------------------------------------------------------- Blockpur
    dict(set='field', cue=None, cam=(1.0, 1.04, 540, 1300),
         cast={'kabir': (4.0, 5.0), 'chutki': (7.0, 4.0), 'mausa': (10.2, 6.0), 'pixel': (12.6, 5.0),
               'jeebo': (13.4, 8.0)},
         enter={'kabir': ('drop', 0), 'chutki': ('drop', 0), 'mausa': ('drop', 0), 'pixel': ('pop', 4),
                'jeebo': ('roll', 5)},
         steps=[('say', 'n3'), ('say', 'c6'), ('say', 'k5'), ('say', 'm5'), ('say', 'p1'), ('say', 'j1'),
                ('say', 'c7'), ('say', 'j2'), ('beat', 'whirr', 1.0), ('say', 'j3'), ('say', 'c8')]),
    dict(set='walk', cue='tour', cam=(1.0, 1.0, 540, 1300),
         cast={'kabir': (2.0, 5.0), 'chutki': (4.6, 4.0), 'mausa': (7.0, 6.0), 'pixel': (9.0, 5.0)},
         steps=[('say', 'nb'), ('say', 'n4'), ('beat', 'walk', 1.2)]),
    dict(set='gate', cue=None, cam=(1.0, 1.05, 540, 1200), slot='top',
         cast={'mausa': (0.8, 6.0), 'chutki': (3.9, 4.0), 'kabir': (6.6, 5.0), 'pixel': (9.4, 8.5)},
         steps=[('say', 'ng'), ('say', 'm6'), ('say', 'p2')]),
    dict(set='forge', cue='forge', cam=(1.0, 1.04, 540, 1250),
         cast={'mausa': (4.0, 6.0), 'jeebo': (1.4, 8.5), 'kabir': (10.0, 5.0), 'chutki': (7.2, 4.0),
               'pixel': (11.4, 10.0)},
         steps=[('say', 'nf'), ('say', 'm7'), ('say', 'p3'), ('say', 'k6'), ('say', 'j4'), ('beat', 'tower', 1.0)]),
    dict(set='window', cue=None, cam=(1.0, 1.04, 540, 1150), slot='top',
         cast={'mausa': (3.0, 6.0), 'kabir': (8.6, 5.0), 'chutki': (11.2, 4.0), 'pixel': (13.4, 6.5)},
         steps=[('say', 'nw'), ('say', 'm8')]),
    dict(set='vault', cue=None, cam=(1.0, 1.05, 540, 1250),
         cast={'mausa': (1.6, 6.0), 'kabir': (5.4, 5.0), 'chutki': (8.6, 4.0), 'pixel': (11.6, 9.0)},
         steps=[('say', 'nv'), ('say', 'm9'), ('say', 'c9'), ('say', 'k7')]),
    dict(set='game', cue='game', cam=(1.0, 1.04, 540, 1250),
         cast={'chutki': (5.7, 5.0), 'kabir': (8.4, 5.0), 'pixel': (11.6, 9.5), 'mausa': (12.6, 6.5),
               'jeebo': (10.0, 13.0)},
         enter={'jeebo': ('exit', 3), 'pixel': ('pop', 4)},
         steps=[('say', 'nq'), ('say', 'n5'), ('say', 'k8'), ('say', 'j5'), ('say', 'k9'), ('say', 'c10'), ('say', 'k10'),
                ('say', 'p4'), ('say', 'm10'), ('say', 'c11'), ('say', 'k11'), ('say', 'm11'), ('say', 'm12'),
                ('say', 'k12'), ('say', 'm13')]),
    dict(set='road', cue='gadbad', cam=(1.0, 1.04, 540, 1250),
         cast={'jeebo': (1.4, 8.5), 'mausa': (4.0, 6.0), 'kabir': (10.0, 5.0), 'chutki': (7.2, 4.0),
               'pixel': (11.4, 10.0)},
         steps=[('say', 'n6'), ('say', 'g1'), ('say', 'j6'), ('beat', 'road', 1.6), ('say', 'k13'), ('say', 'j7'),
                ('say', 'm14'), ('say', 'p5'), ('say', 'm15'), ('say', 'nr'), ('beat', 'logout', 1.3)]),
    # ---------------------------------------------------------------- back in the shop
    dict(set='shop2', cue='home', cam=(1.0, 1.04, 540, 1300),
         cast={'rafiq': (205, 1600, 0.8), 'chutki': (480, 1690, 1.0), 'kabir': (722, 1640, 1.0), 'mausa': (455, 1162, 0.5)},
         enter={'rafiq': ('walkin_r', 0)},
         steps=[('beat', 'wake', 0.8), ('say', 'ns'), ('say', 'r1'), ('say', 'c12'), ('say', 'c13'), ('say', 'c14'), ('say', 'k14'),
                ('say', 'p6'), ('beat', 'catwalk', 2.0), ('say', 'p7'), ('say', 'm16'), ('say', 'm17')]),
    dict(set='words', cue='quiz', cast={'pixel': (13.6, 4.0)},
         steps=[('say', 'p8'), ('say', 'p9'), ('say', 'p10'), ('say', 'p11'), ('say', 'p12'), ('beat', 'source', 3.2)]),
    dict(set='try', cue=None, cam=(1.0, 1.04, 540, 1300),
         cast={'kabir': (722, 1560, 1.0), 'chutki': (450, 1570, 1.0), 'mausa': (222, 1162, 0.78)},
         steps=[('say', 'nt'), ('say', 'k15'), ('say', 'c15'), ('say', 'c16')]),
    dict(set='end', cue='home', cast={'mausa': (4.0, 7.0), 'pixel': (10.0, 6.0)},
         steps=[('say', 'nh'), ('say', 'm18'), ('beat', 'end', 3.0)]),
]
