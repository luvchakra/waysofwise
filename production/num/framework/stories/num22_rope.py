"""The Ways of Numbers, Advanced, Episode 2: The Rope That Knew a Secret (the Baudhayana-Pythagoras theorem)."""
from num.lesson import *

# id='num22', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num22', 'The Rope That Knew a Secret',
             "3, 4, 5... how can a rope make a perfect corner?",
             "In a right-angled triangle, the squares on the two short sides add up to the square on the long side: 3 × 3 + 4 × 4 = 5 × 5.",
             [("Class 8 Maths · Ganita Prakash, Part 2", "The Baudhayana-Pythagoras Theorem")])

lines(EP, [
    ('a1', 'narrator', 'kind', "The children were building a stage for the school play. But the corners looked crooked."),
    ('a2', 'gilli', 'worried', "I stood on it, and it wobbled!"),
    ('a3', 'dadi_n', 'smug', "You need a perfect corner. Take my old rope. It has twelve equal parts."),
    ('c1', 'noor', '!worried', "A rope? The play is tonight! How can a soft rope make a perfect corner?"),
    ('t1', 'shunya', 'wonder', "Baudhayana knew, nearly three thousand years ago. Bend it into sides of three, four and five."),
    ('t2', 'shunya', 'sure', "Now draw a square on each side. The two small squares together fill the big one, exactly."),
    ('q1', 'narrator', 'curious', "Three times three, plus four times four. How much is that?"),
    ('w1', 'babloo', 'surprised', "Nine and sixteen, twenty five. And five times five is twenty five!"),
    ('t3', 'noor', 'curious', "Our stage is bigger. Its sides are six and eight metres."),
    ('q2', 'narrator', 'curious', "The short sides are six and eight. How long is the line from corner to corner?"),
    ('w2', 'noor', 'happy', "Thirty six and sixty four is a hundred. Ten times ten. It's ten metres!"),
    ('t4', 'babloo', 'curious', "I'll hang the curtain. My ladder is five metres, and its foot is three metres from the wall."),
    ('q3', 'narrator', 'curious', "The ladder is five metres long. Its foot is three metres from the wall. How high does it reach?"),
    ('w3', 'shunya', 'happy', "Twenty five take away nine is sixteen. So, four metres."),
    ('e1', 'gilli', '!happy', "I'm jumping on it, and it doesn't wobble at all!"),
    ('e2', 'dadi_n', 'kind', "My mother built our house with that rope."),
    ('e3', 'noor', 'kind', "Then tonight, Dadi, the first seat is yours."),
    ('h', 'narrator', 'kind', "Little one, old things often hold clever secrets. Ask someone older at home to share one with you tonight."),
    ('z', 'shunya', 'sure', "Two small squares fill the big one."),
])
R = lambda a=3, b=4, c='5', **k: ('right_tri', dict(a=a, b=b, c=c, **k))
scene(EP, 'open', ['a1', 'a2'], 'babloo noor gilli', 'lane', music='playful')
scene(EP, 'rope', ['a3'], 'dadi noor', 'shop', hold={'dadi': 'rope'}, at={'dadi': 270, 'noor': 830})
cliffhanger(EP, ['c1'], 'noor babloo', 'lane')
teach(EP, 't1s', ['t1', 't2'], [('t1', 0.1, ('words', dict(rows=['Baudhayana', 'about 2,800 years ago'])), None),
      ('t1', 0.5, R(squares=False), '3, 4 and 5'), ('t2', 0.1, R(), None)], 'shunya')
sum_(EP, 1, 'q1', '3 × 3 + 4 × 4 = ?', ['14', '25', '49'], 1, pic=['9', '+', '16', '=', '?'])
teach(EP, 'w1s', ['w1'], [('w1', 0.0, R(), None), ('w1', 0.5, None, '9 + 16 = 25 = 5 × 5')], 'babloo shunya')
scene(EP, 'stage', ['t3'], 'noor gilli', 'lane', reel=False)
sum_(EP, 2, 'q2', 'The short sides are 6 m and 8 m. How long is the third side?', ['10 m', '14 m', '48 m'], 0, pic=[('tri', 1, '6 m,8 m,?')])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, R(6, 8, '10', squares=False), None), ('w2', 0.2, None, '36 + 64 = 100 = 10 × 10')], 'noor shunya')
scene(EP, 'ladder', ['t4'], 'babloo dadi', 'lane', reel=False)
sum_(EP, 3, 'q3', 'A 5 m ladder stands 3 m from the wall. How high does it reach?', ['2 m', '4 m', '8 m'], 1, pic=[('tri', 1, '?,3 m,5 m')])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, R(4, 3, '5 m', squares=False, la='?', lb='3 m'), '25 − 9 = 16'), ('w3', 0.7, R(4, 3, '5 m', squares=False, la='4 m', lb='3 m'), '4 × 4 = 16')], 'shunya babloo')
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'gilli noor dadi', 'lane', tod='sunset', jump='gilli', heart_who='noor dadi')
