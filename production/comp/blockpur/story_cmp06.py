"""The Ways of Computers S1 E6 "The Giant Laddoo Problem" in the blocky Blockpur look.

Same shot format as story_cmp01.py. Props, gags, the Laddoo Hill set and sounds for this episode are in ep_cmp06.py.
Cold open (real shop): Mausa-ji's birthday is tomorrow, the kids whisper a plan (the biggest laddoo in Blockpur) ->
the shop pours into the screen -> on Laddoo Hill Jeebo builds a laddoo as tall as a house, it wobbles, and rolls
straight at the Output Window (cliffhanger) -> the Ways of Computers intro -> title -> the chase, Jeebo's wall,
a thousand crumbs -> Kabir feels stuck; Mausa-ji: "how do you eat a laddoo?" -> the Job Board at the Thinking Table:
one big job, four small jobs, ticked off one by one; the Gadbads want everything at once -> the next morning, a little
tower of perfect laddoos -> back in the shop, Rafiq Chacha's box of twenty -> Tech Words -> try it -> heart-to-heart.
In the shop nobody stands in front of the PC screen (Mausa-ji on the desk left, Chutki under it, Kabir right,
Rafiq Chacha far left; with him in the shop Mausa-ji hops to the desk just right of the screen).
"""
ID = 'cmp06'
TITLE = 'The Giant Laddoo Problem'
SEASON_LINE = 'Season 1 \u00b7 Episode 6'
SOURCE = ['From the textbook', 'Class 4 to 6 Computer books, Computational Thinking: Decomposition',
          'Also: planning steps for a task (most Class 3 to 5 books)']
WORDS = [('Decompose', 'break a big problem into smaller parts'), ('Task', 'one small job, part of a bigger one'),
         ('Plan', 'the list of tasks, in order'), ('Team', 'friends who each take a task')]
NUGGET = 'Big job? Break it into small jobs.\nThen do just one!'

SHOP = {'kabir': (722, 1530, 1.0), 'chutki': (450, 1550, 1.0), 'mausa': (212, 1162, 0.78)}
# Laddoo Hill: the hill and the laddoo up on the left, the Output Window on the right, the gang in front
HILL = {'mausa': (0.4, 6.0), 'kabir': (3.4, 4.6), 'chutki': (6.2, 4.0), 'jeebo': (9.4, 5.2), 'pixel': (12.4, 3.0)}
CHASE = {'mausa': (2.0, 6.0), 'kabir': (5.4, 4.6), 'chutki': (8.8, 4.0), 'pixel': (13.4, 3.0)}   # Jeebo is up on the hill
TABLE = {'mausa': (1.0, 9.0), 'chutki': (4.4, 4.0), 'kabir': (6.8, 4.5), 'jeebo': (11.0, 9.0), 'pixel': (9.4, 6.0)}

SHOTS = [
    # ---------------------------------------------------------------- cold open: the real shop, a secret plan
    dict(set='shop', cue='shop', cam=(1.0, 1.05, 540, 1250), cast=dict(SHOP),
         steps=[('say', 'n1'), ('say', 'c1'), ('say', 'k1'), ('say', 'c2'), ('say', 'm1'), ('say', 'k2'), ('say', 'n2')]),
    dict(set='pull', cue=None, cam=(1.0, 1.0, 540, 960),
         cast={'chutki': (470, 1480, 1.0), 'mausa': (585, 1162, 0.78), 'kabir': (722, 1540, 1.0)},
         steps=[('beat', 'fall', 2.0)]),
    # ---------------------------------------------------------------- Laddoo Hill: the biggest laddoo (cliffhanger)
    dict(name='cliffhanger', set='c06_hill', cue='mystery', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(HILL),
         enter={'mausa': ('drop', 0), 'chutki': ('drop', 0), 'kabir': ('drop', 0), 'jeebo': ('drop', 0), 'pixel': ('pop', 0)},
         steps=[('beat', 'land', 1.2), ('say', 'j1'), ('beat', 'build', 2.0), ('say', 'c3'), ('say', 'k3'),
                ('beat', 'wobble', 0.9), ('say', 'cz'), ('beat', 'roll', 1.6)]),
    dict(set='intro', cue=None, cast={}, steps=[('beat', 'intro', 5.5)]),
    dict(set='title', cue='arrival', cast={}, steps=[('beat', 'title', 3.6)]),
    # ---------------------------------------------------------------- the chase, the wall, a thousand crumbs
    dict(set='c06_hill', cue='game', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(CHASE),
         steps=[('say', 'n3'), ('say', 'p1'), ('say', 'k4'), ('say', 'j2'), ('say', 'n4'), ('say', 'c4')]),
    # ---------------------------------------------------------------- feeling stuck; one bite at a time
    dict(set='c06_hill', cue=None, cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(HILL),
         steps=[('say', 'n5'), ('say', 'k5'), ('say', 'p2'), ('say', 'm2'), ('say', 'k6'), ('say', 'm3')]),
    # ---------------------------------------------------------------- the Job Board
    dict(set='table', cue='forge', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(TABLE),
         steps=[('say', 'n6'), ('say', 'c5'), ('say', 'k7'), ('say', 'j3'), ('say', 'p3'), ('say', 'm4'), ('say', 'c6'),
                ('say', 'n7')]),
    dict(set='table', cue='gadbad', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(TABLE),
         steps=[('say', 'g1'), ('beat', 'jumble', 1.0), ('say', 'k8'), ('say', 'g2')]),
    # ---------------------------------------------------------------- the birthday morning
    dict(set='table', cue='home', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(TABLE),
         steps=[('say', 'n8'), ('say', 'c7'), ('say', 'm5'), ('say', 'k9'), ('beat', 'home', 1.2)]),
    # ---------------------------------------------------------------- back in the shop: Rafiq Chacha's box
    dict(set='shop2', cue='shop', cam=(1.0, 1.04, 540, 1300),
         cast={'rafiq': (205, 1600, 0.8), 'chutki': (480, 1690, 1.0), 'kabir': (730, 1640, 1.0), 'mausa': (612, 1162, 0.5)},
         enter={'rafiq': ('walkin_r', 0)},
         steps=[('say', 'n9'), ('say', 'r1'), ('say', 'k10'), ('say', 'r2'), ('say', 'c8'), ('say', 'm6')]),
    dict(set='words', cue='quiz', cast={'pixel': (13.6, 4.0)},
         steps=[('say', 'p4'), ('say', 'p5'), ('say', 'p6'), ('say', 'p7'), ('say', 'p8'), ('beat', 'source', 3.2)]),
    dict(set='try', cue=None, cam=(1.0, 1.04, 540, 1300), cast=dict(SHOP),
         steps=[('say', 'nt'), ('say', 'k11'), ('say', 'c9'), ('say', 'm7')]),
    dict(set='end', cue='home', cast={'mausa': (4.0, 7.0), 'pixel': (10.0, 6.0)},
         steps=[('say', 'nh'), ('say', 'm8'), ('beat', 'end', 3.0)]),
]
