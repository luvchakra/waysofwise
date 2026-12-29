"""The Ways of Numbers, Intermediate, Episode 8: The Mystery Box Called x (simple equations)."""
from num.lesson import *

# id='num18', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num18', 'The Mystery Box Called x',
             "Don't peek! Can you guess what x weighs?",
             "x is a number we don't know yet. Do the same thing to both sides and the balance stays level: x + 2 = 7, so x = 5.",
             [("Class 7 Maths · Ganita Prakash", "Chapter 4: Expressions using Letter-Numbers"),
              ("Class 7 Maths · Ganita Prakash, Part 2", "Finding the Unknown")])

lines(EP, [
    ('a1', 'narrator', 'kind', "One morning there was a purple box on Dadi's counter. It had just one letter on it."),
    ('a2', 'babloo', '!excited', "X! Is it a treasure? Let's open it!"),
    ('a3', 'dadi_n', 'smug', "No opening. Whoever finds its weight first may keep what's inside."),
    ('c1', 'gilli', '!worried', "I can't lift it. I can't open it. So how will anybody ever know?"),
    ('t1', 'shunya', 'kind', "X is just a name for a number we don't know yet. Put it on the balance and it'll tell us."),
    ('q1', 'narrator', 'curious', "The box and a two kilo weight balance seven kilos. How heavy is the box?"),
    ('w1', 'noor', 'happy', "Take two kilos off both sides. It stays level! The box is five kilos."),
    ('t2', 'dadi_n', 'smug', "Too easy? Here are two more boxes, both the same."),
    ('q2', 'narrator', 'curious', "Two equal boxes balance twelve kilos. How heavy is one box?"),
    ('w2', 'babloo', 'happy', "Share it in two. Half of twelve is six!"),
    ('t3', 'shunya', 'curious', "Last one. Two equal boxes and one more kilo balance nine kilos."),
    ('q3', 'narrator', 'curious', "Two boxes and one kilo make nine kilos. How heavy is each box?"),
    ('w3', 'noor', 'thinking', "First take away the one. Eight is left. Then share it by two. Four!"),
    ('e1', 'dadi_n', 'happy', "Well done. Now open the purple box, all of you."),
    ('e2', 'babloo', 'surprised', "It's full of old khatas. And here's a tiny drawing of Shunya!"),
    ('e3', 'shunya', 'small', "That's me on my very first page. [warmly]You kept it, Dadi."),
    ('h', 'narrator', 'kind', "Little one, not knowing isn't scary. Give it a name, keep things balanced, and find it one step at a time."),
    ('z', 'shunya', 'sure', "Same thing, both sides."),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'gilli', 'curious', "But why did you take two kilos off both sides? Why not just one?"),
    ('m2', 'shunya', 'kind', "Then it would tip over. A balance likes to be fair. Whatever you do on one side, you do on the other."),
    ('m3', 'gilli', 'proud', "So if Babloo gets a peanut, I get a peanut. I like this balance!"),
    ('n1', 'dadi_n', 'smug', "One more. And this time there are boxes on both sides."),
    ('q4', 'narrator', 'curious', "Three equal boxes balance one box and six kilos. How heavy is each box?"),
    ('w4', 'babloo', 'excited', "Take one box off both sides! Now two boxes are six kilos. So one box is three!"),
    ('n2', 'dadi_n', 'proud', "You took a box away without even knowing its weight. That's algebra, beta."),
    ('r1', 'babloo', 'curious', "Do you think there's gold inside?"),
    ('r2', 'gilli', 'sure', "Peanuts. It smells like peanuts to me."),
    ('r3', 'dadi_n', 'smug', "Everything smells like peanuts to you, Gilli."),
])
BX = ('mysterybox', 700, 1160, 1.7)
B = lambda l, r, **k: ('balance', dict(left=l, right=r, **k))
scene(EP, 'open', ['a1', 'a2'], 'babloo', 'shop', music='playful', props=[BX], at={'babloo': 330}, jump='babloo')
scene(EP, 'rule', ['a3'], 'dadi babloo', 'shop', post=0.5)
cliffhanger(EP, ['c1'], 'gilli', 'shop', props=[('mysterybox', 760, 1890, 2.0)], at={'gilli': 420})
teach(EP, 't1s', ['t1'], [('t1', 0.0, B(('x',), (), tilt=1.0), None), ('t1', 0.6, B(('x', '2'), ('7',)), 'x + 2 = 7')], 'shunya')
sum_(EP, 1, 'q1', 'x + 2 = 7. How heavy is the box x?', ['5 kg', '7 kg', '9 kg'], 0, pic=[('box', 1), '+', ('weight', 1, '2 kg'), '=', ('weight', 1, '7 kg')])
teach(EP, 'w1s', ['w1'], [('w1', 0.0, B(('x', '2'), ('7',)), 'x + 2 = 7'), ('w1', 0.35, B(('x',), ('5',)), 'x = 7 − 2'), ('w1', 0.85, None, 'x = 5')], 'noor shunya')
scene(EP, 'fair', ['m1', 'm2', 'm3'], 'gilli shunya babloo', 'shop', reel=False)
scene(EP, 'easy', ['t2'], 'dadi babloo', 'shop', reel=False)
sum_(EP, 2, 'q2', 'Two equal boxes balance 12 kg. How heavy is one box?', ['6 kg', '10 kg', '24 kg'], 0, pic=[('box', 2), '=', ('weight', 1, '12 kg')])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, B(('x', 'x'), ('12',)), '2x = 12'), ('w2', 0.5, B(('x',), ('6',)), 'x = 6')], 'babloo shunya')
scene(EP, 'warm', ['r1', 'r2', 'r3'], 'babloo gilli dadi', 'shop', reel=False)
teach(EP, 't3s', ['t3'], [('t3', 0.3, B(('x', 'x', '1'), ('9',)), '2x + 1 = 9')], 'shunya', reel=False)
sum_(EP, 3, 'q3', '2x + 1 = 9. How heavy is each box?', ['4 kg', '5 kg', '8 kg'], 0, pic=[('box', 2), '+', ('weight', 1, '1 kg'), '=', ('weight', 1, '9 kg')])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, B(('x', 'x', '1'), ('9',)), '2x + 1 = 9'), ('w3', 0.4, B(('x', 'x'), ('8',)), '2x = 8'), ('w3', 0.85, B(('x',), ('4',)), 'x = 4')], 'noor shunya')
scene(EP, 'both', ['n1'], 'dadi babloo', 'shop', reel=False)
sum_(EP, 0, 'q4', '3x = x + 6. How heavy is each box?', ['2 kg', '3 kg', '6 kg'], 1, pic=[('box', 3), '=', ('box', 1), '+', ('weight', 1, '6 kg')], reel=False)
teach(EP, 'w4s', ['w4'], [('w4', 0.0, B(('x', 'x', 'x'), ('x', '6')), '3x = x + 6'), ('w4', 0.4, B(('x', 'x'), ('6',)), '2x = 6'), ('w4', 0.8, B(('x',), ('3',)), 'x = 3')], 'babloo shunya', reel=False)
scene(EP, 'algebra', ['n2'], 'dadi babloo', 'shop', reel=False)
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'babloo shunya dadi', 'shop')
