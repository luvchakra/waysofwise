"""The Ways of Numbers, Intermediate, Episode 9: Is Babloo Really the Best Batter? (averages)."""
from num.lesson import *

# id='num19', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num19', 'Is Babloo Really the Best Batter?',
             "One big fifty. But what about the other days?",
             "Average = add them all, then share equally. Noor: 20 + 18 + 22 + 20 = 80, and 80 ÷ 4 = 20 runs a match.",
             [("Class 7 Maths · Ganita Prakash, Part 2", "Connecting the Dots"), ("Class 8 Maths · Ganita Prakash, Part 2", "Tales by Dots and Lines")])

lines(EP, [
    ('a1', 'narrator', 'kind', "The lane's team needed one batter to open the final match."),
    ('a2', 'babloo', '!smug', "Me, of course! I once made fifty runs. Fifty!"),
    ('a3', 'noor', 'small', "I never made fifty. But I always make some."),
    ('c1', 'gilli', 'worried', "Only one of you can open, and the final starts in ten minutes. How do we choose fairly?"),
    ('t1', 'shunya', 'sure', "One big day can fool you. Add up all four matches, then share the runs equally. That's the average."),
    ('q1', 'narrator', 'curious', "Noor made eighty runs in four matches. What is her average?"),
    ('w1', 'noor', 'surprised', "Eighty shared by four is twenty. Twenty runs, every match!"),
    ('t2', 'babloo', 'small', "Mine were fifty, two, four, and... zero."),
    ('q2', 'narrator', 'curious', "Babloo made fifty six runs in four matches. What is his average?"),
    ('w2', 'babloo', 'sad', "Fourteen. My fifty got shared out with all my small days."),
    ('t3', 'gilli', 'curious', "Do my peanuts have an average? I ate three, five and seven."),
    ('q3', 'narrator', 'curious', "Three, five and seven peanuts in three days. What is Gilli's average?"),
    ('w3', 'shunya', 'happy', "Fifteen shared by three is five. The seven gives two to the three!"),
    ('e1', 'babloo', 'kind', "Noor should open. She's steady. I'll come in when we need one big hit."),
    ('e2', 'noor', '!happy', "And we need that too, Babloo. We bat together!"),
    ('e3', 'narrator', 'happy', "Noor made twenty one that day. And Babloo hit the last ball for six."),
    ('h', 'narrator', 'kind', "Little one, nobody is only their best day, or only their worst. Keep playing. All your days count."),
    ('z', 'shunya', 'sure', "Add them all, then share equally."),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'babloo', 'sad', "So I'm not really a fifty batter. I'm a fourteen batter."),
    ('m2', 'noor', 'kind', "You're both, Babloo. The average knows about most days. It doesn't know how your big day felt."),
    ('m3', 'shunya', 'thinking', "Noor is right. One number can't tell the whole story. Always look at the scores too."),
    ('n1', 'noor', 'curious', "If I make thirty runs today, will my average go up?"),
    ('q4', 'narrator', 'curious', "Eighty runs in four matches, and then thirty more. What is Noor's average for five matches?"),
    ('w4', 'shunya', 'happy', "One hundred and ten, shared by five. Twenty two. It goes up, but only a little."),
    ('n2', 'gilli', 'curious', "So one good day lifts up all the other days?"),
    ('n3', 'noor', 'happy', "A tiny bit each. That's why I like to keep playing."),
    ('r1', 'babloo', 'upset', "Fifty is bigger than anything Noor ever made. What's there to choose?"),
    ('r2', 'noor', 'small', "He's right. Maybe I should just carry the water."),
    ('r3', 'gilli', 'kind', "Nobody carries any water until we've done the sum."),
])
BR = lambda v, **k: ('bars', dict(vals=v, **k))
N4 = (20, 18, 22, 20)
B4 = (50, 2, 4, 0)
scene(EP, 'open', ['a1', 'a2'], 'noor babloo', 'lane', music='playful')
scene(EP, 'some', ['a3'], 'noor babloo', 'lane')
cliffhanger(EP, ['c1'], 'noor gilli babloo', 'lane')
scene(EP, 'warm', ['r1', 'r2', 'r3'], 'babloo gilli noor', 'lane', reel=False)
teach(EP, 't1s', ['t1'], [('t1', 0.35, BR(N4, top=50), "Noor's four matches"), ('t1', 0.65, BR(N4, avg=20, level=1.0, top=50), None)], 'shunya')
sum_(EP, 1, 'q1', 'Noor made 80 runs in 4 matches. What is her average?', ['16', '20', '80'], 1, pic=['80', '÷', '4', '=', '?'])
teach(EP, 'w1s', ['w1'], [('w1', 0.0, BR(N4, avg=20, level=1.0, top=50), '80 ÷ 4 = 20')], 'noor shunya')
teach(EP, 't2s', ['t2'], [('t2', 0.1, BR(B4), "Babloo's four matches")], 'babloo', reel=False)
sum_(EP, 2, 'q2', 'Babloo made 56 runs in 4 matches. What is his average?', ['14', '28', '50'], 0, pic=['56', '÷', '4', '=', '?'])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, BR(B4), '50 + 2 + 4 + 0 = 56'), ('w2', 0.3, BR(B4, avg=14, level=1.0), '56 ÷ 4 = 14')], 'babloo shunya')
scene(EP, 'both', ['m1', 'm2', 'm3'], 'babloo shunya noor', 'lane', reel=False)
scene(EP, 'peanuts', ['t3'], 'gilli shunya', 'lane', reel=False)
sum_(EP, 3, 'q3', "3, 5 and 7 peanuts in 3 days. What is Gilli's average?", ['3', '5', '15'], 1, pic=['3 +', '5 +', '7', '=', '15'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, BR((3, 5, 7)), '15 ÷ 3 = 5'), ('w3', 0.5, BR((3, 5, 7), avg=5, level=1.0), None)], 'shunya gilli')
scene(EP, 'thirty', ['n1'], 'noor gilli', 'lane', reel=False)
sum_(EP, 0, 'q4', '80 runs in 4 matches, then 30 more. Average for 5 matches?', ['22', '25', '30'], 0, pic=['80', '+', '30', '=', '110'], reel=False)
teach(EP, 'w4s', ['w4'], [('w4', 0.0, BR(N4 + (30,), top=50), '80 + 30 = 110'), ('w4', 0.5, BR(N4 + (30,), avg=22, level=1.0, top=50), '110 ÷ 5 = 22')], 'shunya noor', reel=False)
scene(EP, 'lifts', ['n2', 'n3'], 'gilli noor', 'lane', reel=False)
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'babloo noor', 'lane', jump='noor')
