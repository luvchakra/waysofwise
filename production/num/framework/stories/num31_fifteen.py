"""The Ways of Numbers, Sunday Stories, Episode 1: Who Can Open Dadi's Box? (magic squares, adding, missing numbers)."""
from num.lesson import *

# id='num31', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num31', "Who Can Open Dadi's Box?",
             "Psst! It only opens if you say fifteen.",
             "A magic square: every row, column and corner-to-corner line adds up to the same number. Here it is 15.",
             [("Class 7 Maths · Ganita Prakash", "Number Play: magic squares")], tod='sunset')

lines(EP, [
    ('a1', 'narrator', 'kind', "On top of Dadi's cupboard sat an old wooden box. Nobody had ever seen it open."),
    ('a2', 'dadi_n', 'small', "My father made it for me. I lost the trick of it when I was small."),
    ('a3', 'noor', 'curious', "Nine places, and nine tiles. One to nine!"),
    ('c1', 'babloo', '!excited', "Dadi has gone to the temple. Can we open it before she comes home?"),
    ('t1', 'shunya', 'thinking', "There's a note under it. Every row, every column, and corner to corner. All the same!"),
    ('q1', 'narrator', 'curious', "One to nine add up to forty five. Share that between three rows. What does each row make?"),
    ('w1', 'noor', 'happy', "Fifteen! Every line has to make fifteen."),
    ('t2', 'babloo', 'curious', "Look, two tiles are still in the top row. A two and a seven."),
    ('q2', 'narrator', 'curious', "Two, and seven, and one more tile make fifteen. Which tile is it?"),
    ('w2', 'babloo', 'happy', "Six! Two and seven is nine, and six more is fifteen."),
    ('t3', 'gilli', 'thinking', "The middle one is in the most lines. It must be a very friendly number."),
    ('q3', 'narrator', 'curious', "Corner to corner we have four and six. Which number sits in the middle?"),
    ('w3', 'noor', 'sure', "Five! Four and five and six. That's fifteen again."),
    ('e1', 'narrator', 'wonder', "Click. The lid went up. Inside lay a paper bird, and a tiny letter."),
    ('e2', 'dadi_n', '!sad', "It says, I knew you wouldn't give up. Oh, Baba. It took me sixty years."),
    ('e3', 'noor', 'kind', "You didn't give up, Dadi. You just waited for us."),
    ('h', 'narrator', 'kind', "Little one, some boxes take a long time to open. You can stop, and rest, and ask a friend. Then try one more tile."),
    ('z', 'shunya', 'happy', "Every way you look, fifteen!"),
])
# the longer website story; the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('d1', 'noor', 'curious', "Didn't you try to open it, Dadi?"),
    ('d2', 'dadi_n', 'sad', "I tried until I cried, beta. Then I put it up high, where I couldn't see it."),
    ('m1', 'shunya', 'upset', "One to nine? And where is zero? Nobody made a tile for me!"),
    ('m2', 'gilli', 'kind', "You can hold the lamp, Shunya. We can't see a thing without you."),
    ('m3', 'shunya', 'proud', "Hmm. The lamp is a very important job."),
    ('n1', 'babloo', 'upset', "I put the nine in the corner, and now nothing works. I've spoiled it!"),
    ('n2', 'noor', 'kind', "You haven't spoiled it. Now we know one place where nine doesn't live."),
    ('n3', 'babloo', 'small', "So a wrong try is a clue?"),
    ('n4', 'noor', 'happy', "The best kind. Come on, slide it out."),
    ('w5', 'narrator', 'kind', "Then the nine slid in, and the one, and the three."),
    ('q4', 'narrator', 'curious', "One place is left. The last column has six and one. Which tile is missing?"),
    ('w4', 'babloo', '!joy', "Eight! Six and one is seven, and eight makes fifteen. That's the last tile!"),
    ('r1', 'gilli', 'worried', "I can hear her sandals. Quick, quick!"),
])
MG = lambda cells, **k: ('magic', dict(cells=cells, **k))
BOX = lambda cells='270000000', **k: [('tilebox', 805, 1660, 0.9, dict(cells=cells, **k))]
scene(EP, 'open', ['a1', 'a2'], 'dadi', 'shop', music='wise', at={'dadi': 330}, props=BOX())
scene(EP, 'tried', ['d1', 'd2'], 'noor dadi', 'shop', at={'noor': 210, 'dadi': 470}, props=BOX(), reel=False)
scene(EP, 'tiles', ['a3'], 'noor', 'shop', at={'noor': 330}, props=BOX())
cliffhanger(EP, ['c1'], 'babloo noor', 'shop', at={'babloo': 230, 'noor': 480}, props=BOX())
teach(EP, 't1s', ['t1'], [('t1', 0.1, MG('270000000'), None), ('t1', 0.35, MG('270000000', ring=(0, 1, 2)), None), ('t1', 0.52, MG('270000000', ring=(0, 3, 6)), None),
      ('t1', 0.68, MG('270000000', ring=(0, 4, 8)), None), ('t1', 0.85, None, 'all the same!')], 'shunya noor')
scene(EP, 'lamp', ['m1', 'm2', 'm3'], 'gilli shunya', 'shop', at={'gilli': 250, 'shunya': 500}, props=BOX(), reel=False)
sum_(EP, 1, 'q1', '1 to 9 add up to 45. Share it by 3 rows. What does each row make?', ['12', '15', '45'], 1, pic=['45', '÷', '3', '=', '?'])
teach(EP, 'w1s', ['w1', 't2'], [('w1', 0.0, ('words', dict(rows=['1 + 2 + 3 + ... + 9 = 45', '3 rows'])), '45 ÷ 3 = 15'), ('t2', 0.05, MG('270000000'), ''),
      ('t2', 0.55, MG('270000000', ring=(0, 1)), '2 + 7 + ? = 15')], 'noor babloo')
sum_(EP, 2, 'q2', '2 + 7 + ? = 15. Which tile is missing?', ['5', '6', '9'], 1, pic=['2', '+', '7', '+', '?'])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, MG('276000000', ring=(0, 1, 2), total='15'), '2 + 7 + 6 = 15')], 'babloo shunya')
scene(EP, 'spoiled', ['n1', 'n2', 'n3', 'n4'], 'babloo noor', 'shop', at={'babloo': 230, 'noor': 480}, props=BOX('276000009'), reel=False)
teach(EP, 't3s', ['t3'], [('t3', 0.0, MG('276000400'), None), ('t3', 0.3, MG('276000400', ring=(2, 4, 6)), '4 + ? + 6 = 15')], 'gilli shunya')
sum_(EP, 3, 'q3', '4 + ? + 6 = 15. Which number sits in the middle?', ['3', '5', '8'], 1, pic=['4', '+', '?', '+', '6'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, MG('276050400', ring=(2, 4, 6), total='15'), '4 + 5 + 6 = 15')], 'noor shunya')
teach(EP, 'w5s', ['w5'], [('w5', 0.0, MG('276050400'), None), ('w5', 0.3, MG('276950400', ring=(3,)), None), ('w5', 0.6, MG('276951400', ring=(5,)), None), ('w5', 0.85, MG('276951430', ring=(7,)), None)], 'noor babloo', reel=False)
scene(EP, 'sandals', ['r1'], 'gilli babloo', 'shop', at={'gilli': 220, 'babloo': 480}, props=BOX('276951430'), reel=False)
sum_(EP, 0, 'q4', '6 + 1 + ? = 15. Which is the last tile?', ['7', '8', '9'], 1, pic=['6', '+', '1', '+', '?'], reel=False)
teach(EP, 'w4s', ['w4'], [('w4', 0.0, MG('276951438', ring=(2, 5, 8), total='15'), '6 + 1 + 8 = 15')], 'babloo noor', reel=False)
# the pay-off, with no voice: all eight lines light up, one after another
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
teach(EP, 'eight', [], [(0.4 + 2.5 * i, 0, MG('276951438', ring=r, total='15'), ' + '.join('276951438'[c] for c in r) + ' = 15') for i, r in enumerate(LINES)],
      'babloo noor', dur=21.5, reel=False)
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'noor dadi', 'shop', at={'noor': 210, 'dadi': 490}, props=BOX('276951438', lid=1.0))
