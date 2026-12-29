"""The Ways of Numbers, Advanced, Episode 7: Gilli's Growing Peanut Pile (arithmetic progressions)."""
from num.lesson import *

# id='num27', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num27', "Gilli's Growing Peanut Pile",
             "2, 4, 6, 8... will it be enough for winter?",
             "When you add the same amount every time, pair the first with the last. Each pair has the same total: 5 pairs of 22 make 110.",
             [("Class 9 Maths · Ganita Manjari", "Chapter 8: Sequences and Progressions"), ("Class 10 Maths · NCERT", "Chapter 5: Arithmetic Progressions")])

lines(EP, [
    ('a1', 'narrator', 'kind', "The first cold wind blew through the lane. Gilli sat up straight."),
    ('a2', 'gilli', 'scared', "Winter in ten days! I need a hundred peanuts, and I have none!"),
    ('a3', 'gilli', 'sure', "Right. Two today. Four tomorrow. Then six. Two more every day."),
    ('c1', 'noor', '!worried', "Only two today? Oh, Gilli. Will you have a hundred before the cold comes?"),
    ('t1', 'shunya', 'kind', "Look at the steps. Each day is two more than the day before. Day one, two. Day two, four. Day three, six."),
    ('q1', 'narrator', 'curious', "How many peanuts will Gilli bring on day ten?"),
    ('w1', 'babloo', 'happy', "Ten times two. Twenty, all in one day!"),
    ('t2', 'gilli', 'worried', "But what's the total? Adding ten numbers takes me all winter!"),
    ('t3', 'shunya', 'smug', "Here's a trick. Put the first with the last. Two and twenty make twenty two. Four and eighteen, twenty two again!"),
    ('q2', 'narrator', 'curious', "Ten days make five pairs, and each pair is twenty two. What is the total?"),
    ('w2', 'noor', '!joy', "A hundred and ten! Gilli, it's enough!"),
    ('t4', 'babloo', 'proud', "My runs grow like that too. Five, then eight, then eleven."),
    ('q3', 'narrator', 'curious', "Five, eight, eleven. What comes next?"),
    ('w3', 'shunya', 'happy', "Three more each time. Fourteen!"),
    ('e1', 'narrator', 'kind', "Ten days later the cold came, and Gilli counted her pile. A hundred and ten."),
    ('e2', 'gilli', 'kind', "I needed a hundred. So these ten are for you. Two each, and two for Dadi's tea."),
    ('e3', 'babloo', 'happy', "Gilli, you're sharing peanuts? Is it really you?"),
    ('h', 'narrator', 'kind', "Little one, big things don't need a big start. Do a little today, and a little more tomorrow. You'll be amazed."),
    ('z', 'shunya', 'sure', "Pair the first with the last."),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'narrator', 'kind', "By day four Gilli's paws were sore, and the pile still looked very small."),
    ('m2', 'babloo', 'kind', "Can I carry some for you?"),
    ('m3', 'gilli', 'proud', "No, thank you. Day four is eight peanuts, and I promised eight."),
    ('n1', 'noor', 'curious', "Could you tell me about day one hundred, without counting all the days?"),
    ('n2', 'shunya', 'smug', "Easy. For Gilli's peanuts, just double the day."),
    ('q4', 'narrator', 'curious', "The rule is two times the day. How many peanuts on day one hundred?"),
    ('w4', 'gilli', 'shock', "Two hundred, in one day? I'd need a bigger tree!"),
    ('n3', 'shunya', 'kind', "That's why a rule is wonderful. It takes you to any day you like, in one jump."),
    ('r1', 'gilli', 'proud', "I'm small. So I'll start small."),
    ('r2', 'babloo', 'worried', "But a hundred is so far away!"),
    ('r3', 'noor', 'thinking', "Then let's take the days one step at a time, and see where they go."),
])
ST = lambda n, **k: ('stairs', dict(vals=[2 * (i + 1) for i in range(n)], **k))
scene(EP, 'open', ['a1', 'a2'], 'gilli noor', 'lane', music='playful')
scene(EP, 'plan', ['a3'], 'gilli babloo', 'lane')
cliffhanger(EP, ['c1'], 'noor gilli', 'lane')
scene(EP, 'warm', ['r1', 'r2', 'r3'], 'babloo gilli noor', 'lane', reel=False)
teach(EP, 't1s', ['t1'], [('t1', 0.1, ST(3), None), ('t1', 0.6, None, '2, 4, 6 ...')], 'shunya')
sum_(EP, 1, 'q1', 'Day 1: 2, day 2: 4, day 3: 6. How many on day 10?', ['12', '20', '100'], 1, pic=['10', '×', '2', '=', '?'])
teach(EP, 'w1s', ['w1', 't2'], [('w1', 0.0, ST(10), 'day 10 : 20')], 'babloo gilli')
teach(EP, 't3s', ['t3'], [('t3', 0.1, ST(10), None), ('t3', 0.45, ST(10, flip=True), '2 + 20 = 22'), ('t3', 0.8, None, '4 + 18 = 22')], 'shunya')
sum_(EP, 2, 'q2', '5 pairs, and each pair makes 22. What is the total?', ['27', '110', '220'], 1, pic=['5', '×', '22', '=', '?'])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, ST(10), '5 × 22 = 110')], 'noor gilli')
scene(EP, 'sore', ['m1', 'm2', 'm3'], 'babloo gilli', 'lane', reel=False)
teach(EP, 't4s', ['t4'], [('t4', 0.2, ('stairs', dict(vals=[5, 8, 11])), None)], 'babloo', reel=False)
sum_(EP, 3, 'q3', '5, 8, 11... what comes next?', ['12', '14', '19'], 1, pic=['5,', '8,', '11,', '?'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, ('stairs', dict(vals=[5, 8, 11, 14])), '+3, +3, +3')], 'shunya babloo')
scene(EP, 'hundred', ['n1', 'n2'], 'noor shunya', 'lane', reel=False)
sum_(EP, 0, 'q4', 'Peanuts = 2 × the day. How many on day 100?', ['102', '200', '1000'], 1, pic=['2', '×', '100', '=', '?'], reel=False)
teach(EP, 'w4s', ['w4', 'n3'], [('w4', 0.0, ('words', dict(rows=['day 1 : 2', 'day 10 : 20', 'day 100 : 200'])), None), ('n3', 0.1, None, 'peanuts = 2 × day')], 'gilli shunya', reel=False)
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'gilli noor babloo', 'lane', tod='sunset')
