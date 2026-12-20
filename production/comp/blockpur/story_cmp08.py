"""The Ways of Computers S1 E8 "Chutki Moves the Robot" in the blocky Blockpur look.

Same shot format as story_cmp01.py. Props, gags, sounds and the Hole Field set (c08_holes) are in ep_cmp08.py.
Cold open (real shop): Nani's golden egg in a soft cloth, Pixel on the screen asks for a delivery, Chutki will give
Jeebo the directions -> into Blockpur, the Hole Field: "Go there!" does nothing, "Forward!" and Jeebo marches on and on,
toes at the edge of a deep hole with the egg in his hands (cliffhanger) -> the Ways of Computers intro -> title ->
STOP! -> Chutki's feelings, Mausa-ji: he isn't naughty, he needs exact steps -> Pixel lights the field into a grid of
squares, exact steps (back 1, turn right, forward 2, turn left, forward 3) = a sequence -> the long straight path:
repeat forward 4 times = a loop (a Gadbad wants "forever") -> the egg reaches the hen house and a blocky chick hatches
-> back in the shop (Rafiq Chacha's "near the tree") -> Tech Words -> try it -> heart-to-heart.
In the shop nobody stands in front of the PC screen (Mausa-ji sits on the desk left, Chutki under it, Kabir right).
In the Hole Field the friends watch from the front; Jeebo walks the squares behind them (ep_cmp08.pose moves him).
"""
ID = 'cmp08'
TITLE = 'Chutki Moves the Robot'
SEASON_LINE = 'Season 1 \u00b7 Episode 8'
SOURCE = ['From the textbook', 'Class 1 to 4 Computer books, Giving Instructions, Sequence and Loops',
          'Also: Maths, Left, Right and Maps (NCERT Class 2 to 5)']
WORDS = [('Instruction', 'one exact step, like forward 2'), ('Sequence', 'steps in the right order'),
         ('Loop', 'repeating steps, like forward 4 times'), ('Direction', 'which way to go: left or right')]
NUGGET = 'Exact steps, right order.\nRepeat with a loop!'

# Hole Field line-up: the friends in front (Mausa-ji left, Chutki, Kabir right), Pixel floating high on the left
# above the field, Jeebo far back (his square-by-square walk is set in ep_cmp08.pose).
FIELD = {'jeebo': (0.0, 30.0), 'pixel': (-3.0, 25.3), 'mausa': (1.6, 6.0), 'chutki': (6.5, 4.0), 'kabir': (10.9, 3.5)}
SHOP = {'kabir': (722, 1530, 1.0), 'chutki': (450, 1550, 1.0), 'mausa': (212, 1162, 0.78)}   # egg on the scanner, right

SHOTS = [
    # ---------------------------------------------------------------- cold open: Nani's golden egg
    dict(set='shop', cue='shop', cam=(1.0, 1.05, 540, 1250), cast=dict(SHOP),
         steps=[('say', 'n1'), ('say', 'c1'), ('beat', 'blip', 0.8), ('say', 'p1'), ('say', 'k1'), ('say', 'c2'),
                ('say', 'm1')]),
    dict(set='pull', cue=None, cam=(1.0, 1.0, 540, 960),
         cast={'chutki': (470, 1480, 1.0), 'mausa': (585, 1162, 0.78), 'kabir': (722, 1540, 1.0)},
         steps=[('beat', 'fall', 2.0)]),
    # ---------------------------------------------------------------- the Hole Field: "go there!", "forward!" (cliffhanger)
    dict(set='c08_holes', name='cliffhanger', cue='game', cam=(1.0, 1.06, 560, 1100), slot='top', cast=dict(FIELD),
         enter={'mausa': ('drop', 0), 'chutki': ('drop', 0), 'kabir': ('drop', 0), 'pixel': ('pop', 0)},
         steps=[('say', 'n2'), ('say', 'c3'), ('say', 'j1'), ('say', 'c4'), ('say', 'j2'), ('say', 'k2'), ('say', 'cz'),
                ('beat', 'edge', 1.4)]),
    dict(set='intro', cue=None, cast={}, steps=[('beat', 'intro', 5.5)]),
    dict(set='title', cue='arrival', cast={}, steps=[('beat', 'title', 3.6)]),
    # ---------------------------------------------------------------- STOP! and how Chutki feels
    dict(set='c08_holes', cue=None, slot='top', cast=dict(FIELD),
         steps=[('say', 'c5'), ('say', 'j3'), ('say', 'n3'), ('say', 'c6'), ('say', 'm2'), ('say', 'p2')]),
    # ---------------------------------------------------------------- the grid of squares: exact steps, a sequence
    dict(set='c08_holes', cue='forge', slot='top', cast=dict(FIELD),
         steps=[('say', 'n4'), ('say', 'k3'), ('say', 'c7'), ('say', 'j4'), ('say', 'c8'), ('say', 'j5'), ('say', 'm3')]),
    # ---------------------------------------------------------------- the long straight path: a loop
    dict(set='c08_holes', cue='game', slot='top', cast=dict(FIELD),
         steps=[('say', 'n5'), ('say', 'c9'), ('say', 'c10'), ('say', 'j6'), ('say', 'p3'), ('say', 'g1'), ('say', 'k4'),
                ('say', 'g2')]),
    # ---------------------------------------------------------------- the egg arrives, a chick hatches
    dict(set='c08_holes', cue='home', slot='top', cast=dict(FIELD),
         steps=[('say', 'n6'), ('say', 'j7'), ('say', 'n7'), ('say', 'c11'), ('say', 'j8'), ('beat', 'home', 1.2)]),
    # ---------------------------------------------------------------- back in the shop
    dict(set='shop2', cue='shop', cam=(1.0, 1.04, 540, 1300),
         cast={'rafiq': (194, 1700, 0.7), 'chutki': (460, 1690, 1.0), 'kabir': (722, 1640, 1.0), 'mausa': (215, 1162, 0.74)},
         enter={'rafiq': ('walkin', 0)},
         steps=[('say', 'n8'), ('say', 'r1'), ('say', 'c12'), ('say', 'r2'), ('say', 'm4')]),
    dict(set='words', cue='quiz', cast={'pixel': (13.6, 4.0)},
         steps=[('say', 'p4'), ('say', 'p5'), ('say', 'p6'), ('say', 'p7'), ('say', 'p8'), ('beat', 'source', 3.2)]),
    dict(set='try', cue=None, cam=(1.0, 1.04, 540, 1300),
         cast={'kabir': (722, 1560, 1.0), 'chutki': (450, 1570, 1.0), 'mausa': (212, 1162, 0.78)},
         steps=[('say', 'nt'), ('say', 'k5'), ('say', 'c13'), ('say', 'm5')]),
    dict(set='end', cue='home', cast={'mausa': (4.0, 7.0), 'pixel': (10.0, 6.0)},
         steps=[('say', 'nh'), ('say', 'm6'), ('beat', 'end', 3.0)]),
]
