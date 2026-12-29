"""The Ways of Numbers, Advanced, Episode 1: The Number That Never Ends (square roots, irrational numbers)."""
from num.lesson import *

# id='num21', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num21', 'The Number That Never Ends',
             "1.4142135... will it ever stop?",
             "√9 = 3, because 3 × 3 = 9. But √2 = 1.41421356... never ends and never repeats. No fraction is exactly equal to it.",
             [("Class 9 Maths · Ganita Manjari", "Chapter 3: The World of Numbers"), ("Class 8 Maths · Ganita Prakash", "Chapter 1: A Square and a Cube")],
             tod='sunset')

lines(EP, [
    ('a1', 'narrator', 'kind', "Noor had a square window, one metre on each side. She wanted a string of lights from corner to corner."),
    ('a2', 'noor', 'happy', "Dadi, cut me the exact length, please!"),
    ('a3', 'dadi_n', 'worried', "One point four, too short. One point five, too long. One point four one, still short!"),
    ('c1', 'babloo', '!worried', "I've written six more digits and it still isn't exact. Will this number ever end?"),
    ('t1', 'shunya', 'kind', "Start with an easy one. A square has an area of nine. Its side times itself makes nine. That's a square root."),
    ('q1', 'narrator', 'curious', "What is the square root of nine?"),
    ('w1', 'noor', 'happy', "Three! Three times three is nine."),
    ('t2', 'shunya', 'thinking', "Noor's string is the side of a square with an area of two. So we need the square root of two."),
    ('q2', 'narrator', 'curious', "One point five times one point five is two point two five. So is the square root of two smaller, equal, or bigger than one point five?"),
    ('w2', 'babloo', 'thinking', "Two point two five is too much. So it must be a little smaller."),
    ('t3', 'shunya', 'wonder', "One point four one four two one... The digits never end, and they never repeat. We call it irrational."),
    ('q3', 'narrator', 'curious', "Which of these can be written as a simple fraction?"),
    ('w3', 'noor', 'sure', "Zero point five is just one half. The other two go on for ever!"),
    ('e1', 'noor', 'sad', "Then I'll never have the exact string."),
    ('e2', 'dadi_n', 'kind', "Close is enough for lights, beta. Cut it a tiny bit long, and tie a bow."),
    ('e3', 'babloo', '!joy', "It's glowing! A bow at the end of a number that never ends!"),
    ('h', 'narrator', 'kind', "Little one, some things can't be finished, like stars to count, or questions to ask. That's what makes them wonderful."),
    ('z', 'shunya', 'sure', "Some numbers never end."),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'noor', 'curious', "Maybe my scissors are wrong. Or maybe Dadi's ruler is wrong."),
    ('m2', 'dadi_n', 'smug', "My ruler is older than you, beta, and it has never been wrong."),
    ('m3', 'shunya', 'wonder', "The ruler is fine. It's the number that's strange. It's one of the oldest surprises in maths."),
    ('n1', 'gilli', 'curious', "Can you guess where a square root lives, without a long sum?"),
    ('n2', 'shunya', 'kind', "Almost. Look for its neighbours. Nine and sixteen are easy squares."),
    ('q4', 'narrator', 'curious', "The square root of ten. Which two numbers does it sit between?"),
    ('w4', 'babloo', 'happy', "Three threes are nine, and four fours are sixteen. Ten is in between. So it's three and a bit!"),
    ('n3', 'gilli', 'smug', "Three and a bit. I'd bring four peanuts, to be safe."),
    ('r1', 'babloo', 'curious', "So where does it live, this number with no end?"),
    ('r2', 'shunya', 'kind', "On the number line, just like the others. It has its own place, between one point four and one point five."),
    ('r3', 'noor', 'wonder', "A real place, but no last digit. Like a house with no back door."),
])
SQ = lambda **k: ('square', k)
scene(EP, 'open', ['a1', 'a2'], 'noor dadi', 'lane', music='playful', props=[('window', 780, 1330, 0.9)], at={'noor': 440, 'dadi': 180})
scene(EP, 'cut', ['a3'], 'noor dadi', 'shop')
cliffhanger(EP, ['c1'], 'babloo noor', 'shop')
scene(EP, 'ruler', ['m1', 'm2', 'm3'], 'noor shunya dadi', 'shop', reel=False)
teach(EP, 't1s', ['t1'], [('t1', 0.2, SQ(side='?', area='area 9'), None), ('t1', 0.8, None, '? × ? = 9')], 'shunya')
sum_(EP, 1, 'q1', 'What is √9, the square root of 9?', ['3', '4.5', '81'], 0, pic=['?', '×', '?', '=', '9'])
teach(EP, 'w1s', ['w1', 't2'], [('w1', 0.0, SQ(side='3', area='area 9'), '√9 = 3'), ('t2', 0.05, SQ(side='1 m', diag='√2'), ''), ('t2', 0.6, None, '√2 × √2 = 2')], 'noor shunya')
sum_(EP, 2, 'q2', '1.5 × 1.5 = 2.25. So √2 is...', ['smaller than 1.5', 'equal to 1.5', 'bigger than 1.5'], 0, pic=['√2', '?', '1.5'])
teach(EP, 'w2s', ['w2', 't3'], [('w2', 0.0, ('words', dict(rows=['1.5 × 1.5 = 2.25', '1.4 × 1.4 = 1.96'])), '√2 is between them'),
      ('t3', 0.05, ('words', dict(rows=['√2 = 1.41421356', '237309504880', '168872420969...'])), ''), ('t3', 0.8, None, 'irrational')], 'babloo shunya')
sum_(EP, 3, 'q3', 'Which one can be written as a simple fraction?', ['√2', '0.5', 'π'], 1, pic=['√2', ',', '0.5', ',', 'π'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, ('words', dict(rows=['0.5 = 1/2', '√2 = 1.41421...', 'π = 3.14159...'])), None)], 'noor shunya')
scene(EP, 'warm', ['r1', 'r2', 'r3'], 'babloo shunya noor', 'lane', reel=False)
scene(EP, 'lives', ['n1', 'n2'], 'gilli shunya', 'lane', reel=False)
sum_(EP, 0, 'q4', '√10 sits between which two numbers?', ['2 and 3', '3 and 4', '5 and 6'], 1, pic=['9', ',', '10', ',', '16'], reel=False)
teach(EP, 'w4s', ['w4'], [('w4', 0.0, ('numline', dict(lo=1, hi=6)), '3 × 3 = 9'), ('w4', 0.35, None, '4 × 4 = 16'), ('w4', 0.6, ('numline', dict(lo=1, hi=6, marks=[(3.16, '√10')])), '√10 is 3 and a bit')], 'babloo shunya', reel=False)
scene(EP, 'safe', ['n3'], 'gilli babloo', 'lane', reel=False)
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'dadi noor babloo', 'lane', tod='night')
