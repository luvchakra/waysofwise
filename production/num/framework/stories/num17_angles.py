"""The Ways of Numbers, Intermediate, Episode 7: Why Won't the Kite Fly Straight? (angles and triangles)."""
from num.lesson import *

# id='num17', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num17', "Why Won't the Kite Fly Straight?",
             "Wobble, wobble... crash! Is it the corners?",
             "A square corner is 90°. A straight line is 180°. The three angles of any triangle always add up to 180°.",
             [("Class 6 Maths · Ganita Prakash", "Chapter 2: Lines and Angles"),
              ("Class 7 Maths · Ganita Prakash", "Chapter 7: A Tale of Three Intersecting Lines")])

lines(EP, [
    ('a1', 'narrator', 'kind', "It was Makar Sankranti, and the whole sky was full of kites. All except one."),
    ('a2', 'babloo', 'upset', "I made it myself! Why does it spin and crash every time?"),
    ('a3', 'noor', 'curious', "Look at the two sticks. One is leaning."),
    ('c1', 'narrator', '!tense', "The big kite race would start before sunset. Could they find what was wrong in time?"),
    ('t1', 'shunya', 'sure', "Two sticks should cross like the corner of a book. That's a right angle, ninety degrees."),
    ('q1', 'narrator', 'curious', "Fold a ninety degree corner exactly in half. How big is each part?"),
    ('w1', 'noor', 'happy', "Half of ninety is forty five degrees. Now we have a paper tool to check with!"),
    ('t2', 'babloo', 'thinking', "My leaning stick makes sixty degrees on this side. What about the other side?"),
    ('q2', 'narrator', 'curious', "A straight line is one hundred and eighty degrees. One side is sixty. How big is the other side?"),
    ('w2', 'shunya', 'happy', "One hundred and twenty. Sixty here, one twenty there. No wonder it spins!"),
    ('t3', 'gilli', 'curious', "I tore the corners off a paper triangle. Look, they make a straight line!"),
    ('q3', 'narrator', 'curious', "A triangle's angles add up to one hundred and eighty. Two of them are ninety and sixty. What is the third?"),
    ('w3', 'noor', 'thinking', "Ninety and sixty is one fifty. Thirty more makes one eighty!"),
    ('e1', 'babloo', 'tense', "Ninety degrees on every side. Now, please, fly!"),
    ('e2', 'narrator', '!happy', "The kite shook once, then climbed, higher than the neem tree."),
    ('e3', 'babloo', '!joy', "It's flying! My own kite is flying!"),
    ('h', 'narrator', 'kind', "Little one, when something you made keeps falling, don't throw it away. Look closely. It may only need one small turn."),
    ('z', 'shunya', 'sure', "Three angles, one straight line."),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'noor', 'curious', "Put the folded corner on the sticks. It should fit exactly twice."),
    ('m2', 'babloo', 'sad', "It doesn't fit. And I cut these sticks myself. I was so proud."),
    ('m3', 'dadi_n', 'kind', "My first kite fell straight into the well, beta. The second one flew."),
    ('n1', 'babloo', 'thinking', "The top of my kite is a triangle. Its point is eighty degrees, and the two sides are equal."),
    ('q4', 'narrator', 'curious', "The point is eighty degrees, and the other two angles are equal. How big is each one?"),
    ('w4', 'shunya', 'happy', "Eighty from one eighty leaves one hundred. Share it by two. Fifty degrees each!"),
    ('n2', 'noor', 'happy', "Now both sides match. Tie the sticks tight, with a perfect corner in the middle."),
    ('r1', 'narrator', 'kind', "Over their heads the other kites danced and dipped, and a red one came floating down."),
    ('r2', 'babloo', 'small', "Everyone else is flying already."),
    ('r3', 'noor', 'kind', "And we'll be the only ones who know why ours flies."),
])
KT = lambda x, y, a=0.0, s=1.0, st=None: ('kite', x, y, s, {'ang': a, 'string': st} if st else {'ang': a})
A = lambda d, **k: ('angle', dict(deg=d, **k))
scene(EP, 'open', ['a1'], 'noor babloo', 'lane', music='playful', props=[KT(300, 800, 0.2, 0.55), KT(560, 850, -0.2, 0.7), KT(850, 780, 0.1, 0.5)], sfx=[(0.3, 'birds')])
scene(EP, 'crash', ['a2', 'a3'], 'babloo noor', 'lane', props=[KT(780, 1650, 0.9, 1.1)], at={'babloo': 200, 'noor': 460}, sfx=[(0.2, 'thud')])
cliffhanger(EP, ['c1'], 'babloo noor', 'lane', tod='sunset')
teach(EP, 't1s', ['t1'], [('t1', 0.2, A(90, right=True, text='90°'), None), ('t1', 0.7, None, 'right angle = 90°')], 'shunya')
sum_(EP, 1, 'q1', 'Fold a 90° corner exactly in half. How big is each part?', ['30°', '45°', '60°'], 1, pic=['90°', '÷', '2', '=', '?'])
teach(EP, 'w1s', ['w1'], [('w1', 0.0, A(45), '90° ÷ 2 = 45°')], 'noor shunya')
scene(EP, 'well', ['m1', 'm2', 'm3'], 'noor babloo dadi', 'lane', reel=False)
scene(EP, 'lean', ['t2'], 'babloo noor', 'lane', props=[KT(780, 1650, 0.3, 1.1)], at={'babloo': 200, 'noor': 460}, reel=False)
sum_(EP, 2, 'q2', 'A straight line is 180°. One side is 60°. The other side?', ['90°', '120°', '240°'], 1, pic=[('angle', 1, '60,60°,?')])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, A(60, rest=True), None), ('w2', 0.5, None, '60° + 120° = 180°')], 'shunya babloo')
scene(EP, 'warm', ['r1', 'r2', 'r3'], 'babloo noor', 'lane', reel=False)
teach(EP, 't3s', ['t3'], [('t3', 0.0, ('triangle', dict(angles=('90°', '40°', '50°'))), None),
      ('t3', 0.55, ('triangle', dict(tear=1.0)), 'three corners = 180°')], 'gilli shunya')
sum_(EP, 3, 'q3', "A triangle's angles make 180°. Two are 90° and 60°. The third?", ['30°', '60°', '150°'], 0, pic=['90°', '+', '60°', '+', '?', '=', '180°'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, ('words', dict(rows=['90° + 60° = 150°', '180° − 150° = 30°'])), None), ('w3', 0.6, None, '30°')], 'noor shunya')
scene(EP, 'top', ['n1'], 'babloo noor', 'lane', reel=False)
sum_(EP, 0, 'q4', 'The point is 80°. The other two angles are equal. How big is each?', ['50°', '80°', '100°'], 0, pic=['80°', '+', '?', '+', '?', '=', '180°'], reel=False)
teach(EP, 'w4s', ['w4'], [('w4', 0.0, ('words', dict(rows=['180° − 80° = 100°'])), None), ('w4', 0.55, ('words', dict(rows=['180° − 80° = 100°', '100° ÷ 2 = 50°'])), '50° and 50°')], 'shunya babloo', reel=False)
scene(EP, 'tie', ['n2'], 'noor babloo', 'lane', reel=False)
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'noor babloo', 'lane', tod='sunset', props=[KT(540, 860, 0.1, 0.9, (640, 1560))])
