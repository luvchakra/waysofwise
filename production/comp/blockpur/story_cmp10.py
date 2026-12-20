"""The Ways of Computers S1 E10 "The Stranger Who Said Hi" in the blocky Blockpur look (Season 1 finale).

Same shot format as story_cmp01.py. Props, gags, sounds and the episode's own Input Gate set ('c10_gate') are in
ep_cmp10.py. Cold open (real shop): Chutki's drawing game, a sweet message pops up, it asks for her school's name,
she starts typing S, T... and in the screen a shadow with a shiny smile stands at the Input Gate with a bag of gifts
(cliffhanger, seen through the monitor) -> the Ways of Computers intro -> title -> into Blockpur -> the Stranger's
sweet words and many questions, Pixel's light flickers -> Chutki stops and runs to Mausa-ji -> Mausa-ji is proud ->
Block: the gate closes -> the golden sandook of things that are yours -> back in the shop (Rafiq Chacha's lottery
message) -> Tech Words -> try it (a list of trusted grown-ups) -> heart-to-heart.
Care: calm, never scary. The Stranger is a featureless shadow with a shiny smile, no face, no menace beyond questions.
In the shop nobody stands in front of the PC screen (Mausa-ji sits on the desk left, Chutki under it, Kabir right).
"""
ID = 'cmp10'
TITLE = 'The Stranger Who Said Hi'
SEASON_LINE = 'Season 1 \u00b7 Episode 10'
SOURCE = ['From the textbook', 'Class 3 to 6 Computer books, Internet Safety and Being Safe Online',
          'Also: Good touch, safe talk and trusted adults (Class 1 to 5 life skills)']
WORDS = [('Online', 'using the internet, like a game or a message'),
         ('Stranger', "someone you don't know in real life"),
         ('Private', 'yours to keep safe: name, school, home, photos'),
         ('Block', 'stops someone sending you messages')]
NUGGET = "Stop. Don't answer.\nTell a grown-up you trust."

SHOP = {'kabir': (722, 1530, 1.0), 'chutki': (450, 1550, 1.0), 'mausa': (212, 1162, 0.78)}
# the Input Gate (episode set c10_gate): the gate stands far back; everyone stays in front, below the doorway
GATE_A = {'jeebo': (-0.4, 5.0), 'chutki': (4.2, 4.6), 'pixel': (11.6, 3.4)}
GATE_C = {'mausa': (-1.6, 5.4), 'chutki': (2.0, 4.6), 'kabir': (5.8, 4.8), 'jeebo': (9.8, 5.0), 'pixel': (13.2, 4.0)}
FIELD = {'kabir': (0.6, 5.4), 'mausa': (3.8, 6.0), 'chutki': (7.2, 4.4)}
VAULT = {'mausa': (0.4, 6.0), 'kabir': (3.4, 4.6), 'chutki': (6.4, 4.0), 'pixel': (11.6, 3.0)}

SHOTS = [
    # ---------------------------------------------------------------- cold open: the shop, a friendly message
    dict(set='shop', cue='shop', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(SHOP),
         steps=[('say', 'n1'), ('beat', 'msg', 0.9), ('say', 'c1'), ('say', 'c2'), ('say', 'k1'), ('say', 'c3')]),
    dict(set='shop', cue='mystery', cam=(1.0, 1.07, 500, 1150), slot='top', cast=dict(SHOP),
         steps=[('say', 'n2'), ('beat', 'flick', 0.9)]),
    # ---------------------------------------------------------------- the cliffhanger: inside the screen, the Input Gate
    dict(set='c10_gate', cue=None, cam=(1.0, 1.1, 556, 1030), slot='top', cast={},
         steps=[('say', 'cz'), ('beat', 'smile', 2.2)]),
    dict(set='intro', cue=None, cast={}, steps=[('beat', 'intro', 5.5)]),
    dict(set='title', cue='arrival', cast={}, steps=[('beat', 'title', 3.6)]),
    dict(set='pull', cue=None, cam=(1.0, 1.0, 540, 960),
         cast={'chutki': (470, 1480, 1.0), 'mausa': (585, 1162, 0.78), 'kabir': (722, 1540, 1.0)},
         steps=[('beat', 'fall', 2.0)]),
    # ---------------------------------------------------------------- the stranger at the gate: sweet words, many questions
    dict(set='c10_gate', cue='mystery', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(GATE_A),
         enter={'chutki': ('drop', 0), 'pixel': ('pop', 0), 'jeebo': ('roll', 0)},
         steps=[('say', 'n3'), ('say', 'j1'), ('say', 'p1'), ('say', 'n4'), ('say', 'p2'), ('say', 'c4')]),
    # ---------------------------------------------------------------- Chutki stops and runs to Mausa-ji; he is proud
    dict(set='field', cue='home', cam=(1.0, 1.04, 540, 1300), slot='top', cast=dict(FIELD),
         enter={'chutki': ('walk', 0)},
         steps=[('say', 'n5'), ('say', 'c5'), ('say', 'n6'), ('say', 'm1'), ('say', 'm2'), ('say', 'k2'), ('say', 'm3')]),
    # ---------------------------------------------------------------- Block: the gate closes
    dict(set='c10_gate', cue='game', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(GATE_C),
         steps=[('say', 'n7'), ('beat', 'press', 1.0), ('say', 'j2'), ('say', 'p3'), ('say', 'g1'), ('say', 'c6')]),
    # ---------------------------------------------------------------- the golden sandook of things that are yours
    dict(set='vault', cue='tour', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(VAULT),
         steps=[('say', 'n8'), ('say', 'p4'), ('say', 'k3'), ('say', 'g2'), ('beat', 'home', 1.2)]),
    # ---------------------------------------------------------------- back in the shop: Rafiq Chacha's lottery message
    dict(set='shop2', cue='shop', cam=(1.0, 1.04, 540, 1300), slot='top',
         cast={'rafiq': (205, 1600, 0.8), 'chutki': (480, 1690, 1.0), 'kabir': (722, 1640, 1.0), 'mausa': (612, 1162, 0.5)},
         enter={'rafiq': ('walkin_r', 0)},
         steps=[('say', 'n9'), ('say', 'r1'), ('say', 'c7'), ('say', 'r2'), ('say', 'k4'), ('say', 'm4'), ('say', 'c8')]),
    dict(set='words', cue='quiz', cast={'pixel': (13.6, 4.0)},
         steps=[('say', 'p5'), ('say', 'p6'), ('say', 'p7'), ('say', 'p8'), ('say', 'p9'), ('beat', 'source', 3.2)]),
    dict(set='try', cue=None, cam=(1.0, 1.04, 540, 1300), slot='top',
         cast={'kabir': (722, 1560, 1.0), 'chutki': (450, 1570, 1.0), 'mausa': (212, 1162, 0.78)},
         steps=[('say', 'nt'), ('say', 'k5'), ('say', 'c9'), ('say', 'm5')]),
    dict(set='end', cue='home', cast={'mausa': (4.0, 7.0), 'pixel': (10.0, 6.0)},
         steps=[('say', 'nh'), ('say', 'm6'), ('beat', 'end', 3.0)]),
]
