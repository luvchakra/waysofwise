"""The Ways of Numbers, Advanced, Episode 10: Shunya Meets Ananta (infinity). The last episode of the series."""
from num.lesson import *

# id='num30', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num30', 'Shunya Meets Ananta',
             "What is the biggest number of all?",
             "There's no biggest number: you can always add 1. And 1/2 + 1/4 + 1/8 + 1/16... goes on for ever, yet it only creeps up to 1.",
             [("Class 11 Maths · NCERT", "Chapter 8: Sequences and Series"), ("Class 11 Maths · NCERT", "Chapter 12: Limits and Derivatives")], tod='night')
EP.season_thanks = 'Thank you for counting with Shunya, Noor, Babloo, Gilli and Dadi.'
EP.series_end = 'You began at zero. There is no last number.'

lines(EP, [
    ('a1', 'narrator', 'kind', "One warm night, Babloo lay in the lane, counting stars."),
    ('a2', 'babloo', 'small', "Nine hundred and ninety seven, ninety eight, ninety nine... What's the last number, Shunya?"),
    ('a3', 'ananta', 'wonder', "There isn't one, little one. I should know. I am Ananta, the one without an end."),
    ('a4', 'shunya', 'surprised', "Didi! My big sister!"),
    ('c1', 'ananta', 'kind', "Come home with me, Shunya. The sky has plenty of numbers to look after."),
    ('c2', 'noor', '!sad', "Home? Shunya, no! You're not leaving us... are you?"),
    ('t1', 'ananta', 'kind', "Babloo, tell me the biggest number you know. I'll make it bigger with just one."),
    ('q1', 'narrator', 'curious', "What is nine hundred and ninety nine, plus one?"),
    ('w1', 'babloo', 'happy', "One thousand! And one more is a thousand and one. Oh! It never stops!"),
    ('t2', 'noor', 'thinking', "Then here's half my laddoo for you, Ananta. And half of what's left. And half again..."),
    ('q2', 'narrator', 'curious', "One half and one quarter. How much of the laddoo is that?"),
    ('w2', 'noor', 'happy', "Three quarters. There's always a bit left to share."),
    ('t3', 'ananta', 'wonder', "Keep adding halves for ever. An eighth, a sixteenth... The pieces never end."),
    ('q3', 'narrator', 'curious', "But the total creeps closer and closer to one number. Which one?"),
    ('w3', 'shunya', 'wonder', "One. One whole laddoo. So something endless can fit in the palm of your hand."),
    ('e1', 'shunya', 'kind', "Didi, I'm staying. Every time a child starts to count, someone has to be there at the beginning."),
    ('e2', 'ananta', 'happy', "Then I'll wait at the other end. They'll never reach me. But oh, how far they'll go!"),
    ('h', 'narrator', 'kind', "Little one, you began with zero, with nothing at all. And look how much you know now. Keep counting. There's no last number, and no last wonder."),
    ('z', 'shunya', 'sure', "Always one more."),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'babloo', 'wonder', "So if I count for my whole life, I'll never finish?"),
    ('m2', 'ananta', 'kind', "Never. And isn't that lovely? Nobody can ever use up all the numbers."),
    ('m3', 'noor', 'happy', "Not even Dadi, with all her khatas!"),
    ('n1', 'babloo', 'curious', "Ananta, are there more counting numbers, or more even numbers?"),
    ('n2', 'ananta', 'wonder', "Let them hold hands. One with two. Two with four. Three with six. Every number with its double."),
    ('q4', 'narrator', 'curious', "Every number holds hands with its double. Who does number ten hold hands with?"),
    ('w4', 'noor', 'surprised', "Twenty! And nobody is ever left alone. So there are just as many even numbers as numbers!"),
    ('n3', 'shunya', 'smug', "Even half of my sister is as big as my sister. That's Didi for you."),
    ('r1', 'shunya', 'small', "Didi, was I very small when I left home?"),
    ('r2', 'ananta', 'kind', "You were nothing at all, Shunya. And I missed you every single day."),
])
HV = lambda n: ('halves', dict(n=n))
scene(EP, 'open', ['a1', 'a2'], 'babloo shunya', 'lane', music='playful')
scene(EP, 'arrives', ['a3', 'a4'], 'shunya ananta', 'lane', sfx=[(0.2, 'sparkle')])
cliffhanger(EP, ['c1', 'c2'], 'noor ananta', 'lane')
teach(EP, 't1s', ['t1'], [('t1', 0.1, ('numline', dict(lo=0, hi=5, inf=True)), None), ('t1', 0.6, None, '? + 1')], 'ananta')
sum_(EP, 1, 'q1', '999 + 1 = ?', ['1000', '9991', '9999'], 0, pic=['999', '+', '1', '=', '?'])
teach(EP, 'w1s', ['w1'], [('w1', 0.0, ('words', dict(rows=['999 + 1 = 1000', '1000 + 1 = 1001', '1001 + 1 = ...'])), None), ('w1', 0.7, None, '∞')], 'babloo ananta')
scene(EP, 'life', ['m1', 'm2', 'm3'], 'babloo ananta noor', 'lane', reel=False)
teach(EP, 't2s', ['t2'], [('t2', 0.15, HV(1), '1/2'), ('t2', 0.6, HV(2), '1/2 + 1/4')], 'noor ananta')
sum_(EP, 2, 'q2', '1/2 + 1/4 = ?', ['2/6', '3/4', '1'], 1, pic=['1/2', '+', '1/4', '=', '?'])
teach(EP, 'w2s', ['w2', 't3'], [('w2', 0.0, HV(2), '1/2 + 1/4 = 3/4'), ('t3', 0.3, HV(3), '1/2 + 1/4 + 1/8'), ('t3', 0.5, HV(4), None), ('t3', 0.7, HV(6), 'and on, for ever...')], 'noor ananta')
sum_(EP, 3, 'q3', '1/2 + 1/4 + 1/8 + 1/16... The total gets closer to?', ['1', '2', '100'], 0, pic=['1/2', '+', '1/4', '+', '...'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, HV(9), '1/2 + 1/4 + 1/8 + ... = 1')], 'shunya')
scene(EP, 'evens', ['n1'], 'babloo ananta', 'lane', reel=False)
teach(EP, 'n2s', ['n2'], [('n2', 0.2, ('words', dict(rows=['1 : 2'])), None), ('n2', 0.4, ('words', dict(rows=['1 : 2', '2 : 4'])), None), ('n2', 0.6, ('words', dict(rows=['1 : 2', '2 : 4', '3 : 6'])), None),
      ('n2', 0.8, None, 'number : double')], 'ananta babloo', reel=False)
sum_(EP, 0, 'q4', 'Every number holds hands with its double. Who holds hands with 10?', ['12', '20', '100'], 1, pic=['10', '×', '2', '=', '?'], reel=False)
teach(EP, 'w4s', ['w4'], [('w4', 0.0, ('words', dict(rows=['1 : 2', '2 : 4', '3 : 6', '10 : 20', '... for ever'])), None)], 'noor ananta', reel=False)
scene(EP, 'half', ['n3'], 'shunya ananta', 'lane', reel=False)
scene(EP, 'warm', ['r1', 'r2'], 'shunya ananta', 'lane', reel=False)
finish(EP, ['e1', 'e2'], 'h', 'z', 'shunya ananta', 'lane', heart_who='noor babloo')
