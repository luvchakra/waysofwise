"""The Ways of Numbers, Intermediate, Episode 6: Oops! Gilli's Fence Is Too Short (perimeter and area)."""
from num.lesson import *

# id='num16', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num16', "Oops! Gilli's Fence Is Too Short",
             "Around it, or inside it? Gilli mixed them up!",
             "Perimeter is the distance around: 5 + 3 + 5 + 3 = 16 m. Area is the space inside: 5 × 3 = 15 square metres.",
             [("Class 6 Maths · Ganita Prakash", "Chapter 6: Perimeter and Area"), ("Class 8 Maths · Ganita Prakash, Part 2", "Area")])

lines(EP, [
    ('a1', 'narrator', 'kind', "Gilli planted a garden under the neem tree. Five metres long, three metres wide."),
    ('a2', 'gilli', '!proud', "Five and three is eight. I bought eight metres of fence!"),
    ('a3', 'noor', 'worried', "Gilli, the fence stops halfway. Two sides are wide open."),
    ('c1', 'babloo', '!scared', "And there's a hungry goat at the end of the lane! Which way is it looking?"),
    ('t1', 'shunya', 'sure', "Walk all the way around. Five, three, five, three. That walk is called the perimeter."),
    ('q1', 'narrator', 'curious', "The garden is five metres by three. How much fence goes all the way around?"),
    ('w1', 'noor', 'happy', "Five and three is eight, and the same again. Sixteen metres!"),
    ('t2', 'gilli', 'curious', "And how many plants fit? One plant needs one square."),
    ('q2', 'narrator', 'curious', "Five squares in a row, and three rows. How many squares are inside?"),
    ('w2', 'babloo', 'happy', "Five times three, fifteen! That's the area, the space inside."),
    ('t3', 'shunya', 'smug', "Now a little magic. Use the same sixteen metres of fence, but make a square, four by four."),
    ('q3', 'narrator', 'curious', "The fence is still sixteen metres. How many squares are inside a four by four garden?"),
    ('w3', 'noor', 'surprised', "Four fours are sixteen. The same fence, but more garden!"),
    ('e1', 'gilli', '!excited', "The goat is coming! Quick, close the last side!"),
    ('e2', 'narrator', 'happy', "The goat walked all the way around. Sixteen metres, and not one gap."),
    ('e3', 'gilli', 'kind', "Poor goat. It looks so hungry. Here, take one leaf from my extra square."),
    ('h', 'narrator', 'kind', "Little one, a fence keeps your garden safe. But the best gardens always have a little extra to share."),
    ('z', 'shunya', 'sure', "Around is perimeter. Inside is area."),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'babloo', 'tense', "The goat is coming closer. One step. Now two."),
    ('m2', 'gilli', 'worried', "Don't look at it! Goats know when you look at them."),
    ('m3', 'noor', 'happy', "Keep working, Gilli. Sixteen metres. Now we know exactly how much to buy."),
    ('n1', 'babloo', 'curious', "But how will you get in, Gilli? You've closed every side."),
    ('n2', 'gilli', 'surprised', "Oh! I need a gate. One metre wide, so that my tail fits."),
    ('q4', 'narrator', 'curious', "Sixteen metres all the way around, and one metre is a gate. How much fence does Gilli need?"),
    ('w4', 'noor', 'happy', "Fifteen metres of fence, and one gate that shuts tight. Sixteen, all the way around!"),
    ('n3', 'shunya', 'smug', "And look. Sixteen metres around, sixteen squares inside. The same number, but not the same thing at all."),
    ('r1', 'gilli', 'scared', "My little carrots! I only planted them on Monday!"),
    ('r2', 'noor', 'thinking', "Then no more guessing. How long is the whole edge, all the way around?"),
    ('r3', 'babloo', 'sure', "You measure. I'll talk to the goat. I'm good with goats."),
])
GD = lambda w=5, h=3, **k: ('garden', dict(w=w, h=h, **k))
GOAT = lambda x, y=1600, s=1.0: ('goat', x, y, s)
scene(EP, 'open', ['a1', 'a2'], 'noor gilli', 'lane', music='playful', props=[('patch', 700, 1640, 1.0)], at={'noor': 230, 'gilli': 560})
scene(EP, 'gap', ['a3'], 'noor gilli', 'lane', props=[('patch', 700, 1640, 1.0)], at={'noor': 230, 'gilli': 560})
cliffhanger(EP, ['c1'], 'babloo', 'lane', props=[GOAT(760)], at={'babloo': 280})
scene(EP, 'warm', ['r1', 'r2', 'r3'], 'babloo noor gilli', 'lane', reel=False)
teach(EP, 't1s', ['t1'], [('t1', 0.0, GD(), None), ('t1', 0.8, None, 'perimeter')], 'shunya')
sum_(EP, 1, 'q1', 'The garden is 5 m by 3 m. How much fence goes all around?', ['8 m', '15 m', '16 m'], 2, pic=[('rect', 1, '5 m,3 m')])
teach(EP, 'w1s', ['w1'], [('w1', 0.0, GD(), None), ('w1', 0.5, None, '5 + 3 + 5 + 3 = 16 m')], 'noor shunya')
scene(EP, 'closer', ['m1', 'm2', 'm3'], 'babloo gilli noor', 'lane', reel=False)
scene(EP, 'plants', ['t2'], 'gilli babloo', 'lane', reel=False)
sum_(EP, 2, 'q2', '5 squares in a row, 3 rows. How many squares inside?', ['8', '15', '16'], 1, pic=['5', '×', '3', '=', '?'])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, GD(cells=True), None), ('w2', 0.6, None, 'area = 15 squares')], 'babloo gilli')
teach(EP, 't3s', ['t3'], [('t3', 0.45, GD(4, 4), None), ('t3', 0.7, None, '4 + 4 + 4 + 4 = 16 m')], 'shunya')
sum_(EP, 3, 'q3', 'Same 16 m fence, but 4 m by 4 m. How many squares inside?', ['12', '15', '16'], 2, pic=['4', '×', '4', '=', '?'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, GD(4, 4, cells=True), None), ('w3', 0.4, None, '16 squares beat 15!')], 'noor shunya')
scene(EP, 'gate', ['n1', 'n2'], 'babloo gilli', 'lane', reel=False)
sum_(EP, 0, 'q4', '16 m all around, and 1 m is a gate. How much fence?', ['15 m', '16 m', '17 m'], 0, pic=['16', '−', '1', '=', '?'], reel=False)
teach(EP, 'w4s', ['w4', 'n3'], [('w4', 0.0, GD(4, 4), '16 − 1 = 15 m of fence'), ('n3', 0.1, GD(4, 4, cells=True), '16 m, and 16 squares')], 'noor shunya', reel=False)
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'gilli', 'lane', props=[('patch', 480, 1600, 1.0, {'closed': 1.0}), GOAT(800, 1640, 0.8)],
       at={'gilli': 300}, heart_who='gilli noor')
