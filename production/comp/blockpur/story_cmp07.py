"""The Ways of Computers S1 E7 "The Map That Left Things Out" in the blocky Blockpur look.

Same shot format as story_cmp01.py. Props, gags and sounds for this episode are in ep_cmp07.py.
Cold open (real shop): Kabir's perfect map of Blockpur, with every block, flower, cloud and bug on it -> into Blockpur
-> Chutki follows the map past the blue bit, which is a lake: splash -> in Ret Ghati a hot wind blows the map away
as the sun goes down: "Which way is home?" (cliffhanger) -> the Ways of Computers intro -> title -> lost in the sand
-> Pixel floats up high: only paths and big places (the view from above) -> a good map keeps only what you need ->
the friends draw a new map in the sand with five things and a star for home, the Gadbads want more clouds ->
home before dark, round the lake -> back in the shop (Rafiq Chacha's wedding map, three lines and a star) ->
Tech Words -> try it -> heart-to-heart.
In the shop nobody stands in front of the PC screen (Mausa-ji on the desk left, Chutki under it, Kabir right,
Rafiq Chacha far left).
"""
ID = 'cmp07'
TITLE = 'The Map That Left Things Out'
SEASON_LINE = 'Season 1 \u00b7 Episode 7'
SOURCE = ['From the textbook', 'Class 6 to 8 Computer Science, Computational Thinking: Abstraction',
          'Also: Geography, Maps, Sketches and Symbols (NCERT Class 6)']
WORDS = [('Abstraction', 'keep only what matters, leave the rest out'), ('Detail', 'a small part you may or may not need'),
         ('Model', 'a simple picture of something big, like a map'),
         ('Symbol', 'a little drawing that stands for something')]
NUGGET = 'Keep what matters.\nLeave out the rest.'

SHOP = {'kabir': (722, 1530, 1.0), 'chutki': (450, 1550, 1.0), 'mausa': (212, 1162, 0.78)}
LAKE = {'mausa': (-1.0, 6.5), 'kabir': (2.2, 5.0), 'pixel': (4.6, 8.0), 'chutki': (5.0, 4.0)}
LOST = {'mausa': (-0.4, 6.5), 'chutki': (3.8, 4.0), 'pixel': (6.0, 9.0), 'kabir': (8.6, 5.0)}
TEAM = {'mausa': (-0.4, 6.5), 'chutki': (3.2, 4.0), 'kabir': (6.8, 5.0), 'pixel': (8.6, 9.5), 'jeebo': (11.2, 8.0)}
HOME = {'kabir': (-1.0, 5.0), 'jeebo': (1.4, 6.0), 'pixel': (0.6, 10.0), 'mausa': (3.4, 6.5), 'chutki': (5.0, 9.0)}

SHOTS = [
    # ---------------------------------------------------------------- cold open: the perfect map, in the real shop
    dict(set='shop', cue='shop', cam=(1.0, 1.05, 540, 1250), slot='top', cast=dict(SHOP),
         steps=[('beat', 'open', 0.6), ('say', 'n1'), ('say', 'k1'), ('say', 'c1'), ('say', 'k2'), ('say', 'm1')]),
    dict(set='pull', cue=None, cam=(1.0, 1.0, 540, 960),
         cast={'chutki': (470, 1480, 1.0), 'mausa': (585, 1162, 0.78), 'kabir': (722, 1540, 1.0)},
         steps=[('beat', 'fall', 2.0)]),
    # ---------------------------------------------------------------- Chutki follows the map: splash
    dict(set='c07_lake', cue='tour', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(LAKE),
         enter={'mausa': ('drop', 0), 'kabir': ('drop', 0), 'pixel': ('pop', 0), 'chutki': ('drop', 0)},
         steps=[('beat', 'land', 1.2), ('say', 'n2'), ('say', 'c2'), ('say', 'n3'), ('beat', 'splash', 0.9),
                ('say', 'c3')]),
    # ---------------------------------------------------------------- the hot wind, the map flies away (cliffhanger)
    dict(set='ghati', cue='mystery', cam=(1.0, 1.08, 540, 1300), slot='top', cast=dict(LOST),
         steps=[('say', 'n4'), ('beat', 'gone', 0.8), ('say', 'cz'), ('beat', 'dusk', 1.6)]),
    dict(set='intro', cue=None, cast={}, steps=[('beat', 'intro', 5.5)]),
    dict(set='title', cue='arrival', cast={}, steps=[('beat', 'title', 3.6)]),
    # ---------------------------------------------------------------- lost in Ret Ghati
    dict(set='ghati', cue='mystery', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(LOST),
         steps=[('say', 'n5'), ('say', 'k3'), ('say', 'm2'), ('say', 'p1')]),
    # ---------------------------------------------------------------- the view from above
    dict(set='c07_above', cue='tour', cam=(1.35, 1.0, 360, 1350), slot='top', cast={'pixel': (5.15, 5.0)},
         steps=[('beat', 'rise', 0.8), ('say', 'n6'), ('say', 'p2')]),
    dict(set='ghati', cue=None, cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(LOST),
         steps=[('say', 'c4'), ('say', 'm3')]),
    # ---------------------------------------------------------------- the new map, in the sand
    dict(set='ghati', cue='forge', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(TEAM),
         enter={'jeebo': ('roll', 0)},
         steps=[('say', 'n7'), ('say', 'j1'), ('say', 'k4'), ('say', 'c5')]),
    dict(set='ghati', cue='gadbad', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(TEAM),
         steps=[('say', 'g1'), ('say', 'k5'), ('say', 'g2')]),
    # ---------------------------------------------------------------- home before dark, round the lake
    dict(set='c07_lake', cue='game', cam=(1.0, 1.04, 540, 1250), slot='top', cast=dict(HOME),
         steps=[('say', 'n8'), ('beat', 'round', 1.0), ('beat', 'home', 1.2)]),
    # ---------------------------------------------------------------- back in the shop
    dict(set='shop2', cue='home', cam=(1.0, 1.04, 540, 1300), slot='top',
         cast={'rafiq': (205, 1600, 0.8), 'chutki': (480, 1690, 1.0), 'kabir': (722, 1640, 1.0), 'mausa': (455, 1162, 0.5)},
         enter={'rafiq': ('walkin_r', 0)},
         steps=[('say', 'n9'), ('say', 'r1'), ('say', 'k6'), ('say', 'r2'), ('say', 'c6'), ('say', 'm4'), ('say', 'k7')]),
    dict(set='words', cue='quiz', cast={'pixel': (13.6, 4.0)},
         steps=[('say', 'p3'), ('say', 'p4'), ('say', 'p5'), ('say', 'p6'), ('say', 'p7'), ('beat', 'source', 3.2)]),
    dict(set='try', cue=None, cam=(1.0, 1.04, 540, 1300), slot='top',
         cast={'kabir': (722, 1560, 1.0), 'chutki': (450, 1570, 1.0), 'mausa': (212, 1162, 0.78)},
         steps=[('say', 'nt'), ('say', 'k8'), ('say', 'c7'), ('say', 'm5')]),
    dict(set='end', cue='home', cast={'mausa': (4.0, 7.0), 'pixel': (10.0, 6.0)},
         steps=[('say', 'nh'), ('say', 'm6'), ('beat', 'end', 3.0)]),
]
