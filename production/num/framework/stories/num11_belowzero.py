"""The Ways of Numbers, Intermediate, Episode 1: Can You Have Less Than Zero? (integers)."""
from num.lesson import *

# id='num11', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num11', 'Can You Have Less Than Zero?',
             "Psst... what's hiding on the other side of zero?",
             "Numbers go on below zero: −1, −2, −3. On a number line, the further left you go, the smaller the number. Zero sits in the middle.",
             [("Class 6 Maths · Ganita Prakash", "Chapter 10: The Other Side of Zero"),
              ("Class 7 Maths · Ganita Prakash, Part 2", "Integers: Multiplication and Division")])

lines(EP, [
    ('a1', 'narrator', 'kind', "Dadi bought a freezer for her kulfi. Its little screen said two degrees."),
    ('a2', 'shunya', '!smug', "It can only fall to me. Nothing is smaller than zero."),
    ('a3', 'babloo', 'curious', "Then why does it say minus three now?"),
    ('c1', 'shunya', '!shock', "Something smaller than me? [nervous]Then what am I? Am I even needed?"),
    ('t1', 'noor', 'kind', "Don't be scared, Shunya. Look, you're not the end. You're the door in the middle!"),
    ('t2', 'babloo', 'happy', "On your right, one, two, three. On your left, minus one, minus two, minus three."),
    ('q1', 'narrator', 'curious', "It was two degrees. It got five degrees colder. What does the screen say now?"),
    ('w1', 'babloo', 'happy', "Hop left five times. One, zero, minus one, minus two, minus three!"),
    ('t3', 'dadi_n', 'worried', "My kulfi needs the coldest shelf. One says minus three, one says minus eight."),
    ('q2', 'narrator', 'curious', "Which is the coldest? Zero, minus three, or minus eight?"),
    ('w2', 'noor', 'sure', "Minus eight! It's further left, so it's smaller and colder."),
    ('t4', 'gilli', '!excited', "Kulfi! I have ten rupees. It costs fifteen. Write the rest in Dadi's khata!"),
    ('q3', 'narrator', 'curious', "Gilli has ten rupees and spends fifteen. Where is she on the number line?"),
    ('w3', 'shunya', 'thinking', "Ten take away fifteen is minus five. She owes five rupees."),
    ('e1', 'gilli', 'small', "Five peanuts, Dadi? Is that zero again?"),
    ('e2', 'dadi_n', 'kind', "That's zero again. And Shunya, without you, how would we know hot from cold?"),
    ('e3', 'shunya', '!happy', "I'm not the end. I'm the middle!"),
    ('h', 'narrator', 'kind', "Little one, some days feel below zero. But zero is a door, and you can always hop back to the right."),
    ('z', 'shunya', 'sure', "Left is smaller, right is bigger."),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'babloo', 'curious', "Shunya, does anything else live down there, on your left?"),
    ('m2', 'shunya', 'wonder', "Lots! Snowy mountain towns. The floors under a lift. Even the deep sea, counted down from the top of the water."),
    ('m3', 'noor', 'kind', "So you're the ground floor, Shunya. Everybody counts from you, up or down."),
    ('n1', 'narrator', 'tense', "Then somebody left the freezer door open, and the kulfi began to drip."),
    ('n2', 'dadi_n', 'worried', "It was minus eight. It's warmed up by six degrees already!"),
    ('q4', 'narrator', 'curious', "Minus eight, and six degrees warmer. What does the screen say now?"),
    ('w4', 'noor', 'happy', "Warmer means hop to the right. Six hops from minus eight. Minus two!"),
    ('n3', 'gilli', 'small', "It was me. I only wanted to say good night to the kulfi."),
    ('n4', 'dadi_n', 'smug', "Shut the door, Gilli. Minus two is still cold enough. We saved it, just in time."),
    ('r1', 'gilli', 'worried', "Minus five rupees? Will Dadi come and take my tail?"),
    ('r2', 'dadi_n', 'kind', "Nobody takes tails here, Gilli. You owe a little, so you pay back a little. That's all."),
    ('r3', 'noor', 'happy', "Five hops to the right, and you're back at zero."),
])
FZ = lambda t: ('freezer', 800, 1560, 1.15, {'temp': t})
scene(EP, 'open', ['a1', 'a2'], 'dadi shunya', 'lane', music='playful', props=[FZ('2')], at={'dadi': 260, 'shunya': 520})
scene(EP, 'dial', ['a3'], 'babloo shunya', 'lane', props=[FZ('-3')], at={'babloo': 260, 'shunya': 520}, sfx=[(0.3, 'blip')])
cliffhanger(EP, ['c1'], 'babloo shunya', 'lane', props=[FZ('-3')], at={'babloo': 260, 'shunya': 520})
teach(EP, 't1s', ['t1', 't2'], [('t1', 0.3, ('numline', dict(lo=-5, hi=5)), None),
      ('t2', 0.05, ('numline', dict(lo=-5, hi=5, hops=[(0, 3)])), None),
      ('t2', 0.5, ('numline', dict(lo=-5, hi=5, hops=[(0, 3), (0, -3)])), None)], 'noor shunya babloo')
sum_(EP, 1, 'q1', 'It is 2°. It gets 5° colder. What does the screen say?', ['3°', '−3°', '−7°'], 1, pic=['2', '−', '5', '=', '?'])
teach(EP, 'w1s', ['w1'], [('w1', 0.0, ('numline', dict(lo=-5, hi=5, marks=[(2, '')])), None)] +
      [('w1', 0.35 + i * 0.13, ('numline', dict(lo=-5, hi=5, hops=[(2 - j, 1 - j) for j in range(i + 1)])), None) for i in range(5)] +
      [('w1', 0.95, None, '2 − 5 = −3')], 'shunya babloo')
scene(EP, 'left', ['m1', 'm2', 'm3'], 'babloo shunya noor', 'lane', reel=False)
scene(EP, 'shelves', ['t3'], 'dadi noor', 'lane', reel=False, props=[('freezer', 800, 1560, 1.15, {'temp': '-8'})],
      at={'dadi': 260, 'noor': 540})
sum_(EP, 2, 'q2', 'Which is the coldest?', ['0°', '−3°', '−8°'], 2, pic=['0', ',', '−3', ',', '−8'])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, ('numline', dict(lo=-9, hi=1, marks=[(-3, '−3'), (-8, '−8')])), None),
      ('w2', 0.6, None, '−8 is smaller than −3')], 'noor shunya')
scene(EP, 'drip', ['n1', 'n2'], 'dadi noor', 'lane', reel=False, props=[FZ('-2')], at={'dadi': 260, 'noor': 540}, music='tension')
sum_(EP, 0, 'q4', 'It is −8°. It gets 6° warmer. What does the screen say?', ['−14°', '−2°', '2°'], 1, pic=['−8', '+', '6', '=', '?'], reel=False)
teach(EP, 'w4s', ['w4'], [('w4', 0.0, ('numline', dict(lo=-9, hi=1, marks=[(-8, '')])), None), ('w4', 0.4, ('numline', dict(lo=-9, hi=1, hops=[(-8, -2)])), None),
      ('w4', 0.9, None, '−8 + 6 = −2')], 'noor shunya', reel=False)
scene(EP, 'goodnight', ['n3', 'n4'], 'gilli dadi', 'lane', reel=False)
scene(EP, 'khata', ['t4'], 'gilli dadi', 'lane', jump='gilli')
sum_(EP, 3, 'q3', 'Gilli has ₹10 and spends ₹15. Where is she now?', ['−5', '5', '−25'], 0, pic=['10', '−', '15', '=', '?'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, ('numline', dict(lo=-10, hi=15, step=5, marks=[(10, '')])), None),
      ('w3', 0.2, ('numline', dict(lo=-10, hi=15, step=5, hops=[(10, -5)])), '10 − 15 = −5')], 'shunya gilli')
scene(EP, 'warm', ['r1', 'r2', 'r3'], 'gilli dadi noor', 'lane', reel=False)
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'gilli dadi shunya', 'lane')
