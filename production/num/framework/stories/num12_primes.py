"""The Ways of Numbers, Intermediate, Episode 2: The Peanuts Nobody Can Share (factors and prime numbers)."""
from num.lesson import *

# id='num12', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num12', 'The Peanuts Nobody Can Share',
             "Six fits. Eight fits. Why won't seven fit?",
             "A prime number has just two factors: 1 and itself. 2, 3, 5, 7 and 11 are prime. 12 is not, because 3 × 4 = 12.",
             [("Class 6 Maths · Ganita Prakash", "Chapter 5: Prime Time")])

lines(EP, [
    ('a1', 'narrator', 'kind', "Gilli was packing peanuts for a picnic, in neat, equal rows."),
    ('a2', 'gilli', '!proud', "Six peanuts, two rows of three. Eight peanuts, two rows of four."),
    ('a3', 'gilli', 'surprised', "Seven... hey! One is always left over!"),
    ('c1', 'babloo', 'worried', "Two rows, no. Three rows, no. Gilli, is somebody playing a trick on us?"),
    ('t1', 'shunya', 'kind', "No trick. Neat rows show you a number's factors. Twelve can stand in rows of two, three, four or six."),
    ('q1', 'narrator', 'curious', "Twelve peanuts stand in three equal rows. How many in each row?"),
    ('w1', 'noor', 'happy', "Four! Three fours are twelve. So three and four are factors of twelve."),
    ('t2', 'shunya', 'wonder', "But seven stands only in one long line. One times seven, and nothing else. We call it a prime number."),
    ('q2', 'narrator', 'curious', "One of these is a prime number. Nine, eleven, or fifteen?"),
    ('w2', 'babloo', 'thinking', "Nine is three threes. Fifteen is three fives. Eleven won't split. It's prime!"),
    ('t3', 'gilli', 'curious', "So all primes are odd, like me?"),
    ('q3', 'narrator', 'curious', "Look carefully. Which is the smallest prime number?"),
    ('w3', 'shunya', 'sure', "It's two! One has only one factor, so it isn't prime. Two is the only even prime."),
    ('e1', 'gilli', 'sad', "But what do I do with my seven?"),
    ('e2', 'noor', 'kind', "One line of seven, for all of us to hold together. Like a garland!"),
    ('e3', 'gilli', '!joy', "A prime garland! Nobody can break it into rows."),
    ('h', 'narrator', 'kind', "Little one, if you ever feel you don't fit in the rows, remember the primes. Every other number is built from them."),
    ('z', 'shunya', 'sure', "Only one and itself? That's a prime."),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'gilli', 'proud', "So twelve is a friendly number. It lets everybody stand in rows."),
    ('m2', 'babloo', 'curious', "How many factors does it have, all together?"),
    ('m3', 'noor', 'thinking', "One and twelve. Two and six. Three and four. Six factors, and they come in pairs!"),
    ('n1', 'shunya', 'wonder', "Here's my favourite secret. Break any number as small as it goes, and you always find primes inside."),
    ('n2', 'babloo', 'curious', "Even the number on my jersey? Ten?"),
    ('q4', 'narrator', 'curious', "Which two prime numbers multiply together to make ten?"),
    ('w4', 'noor', 'happy', "Two and five! Two fives are ten, and neither of them can be broken any more."),
    ('n3', 'shunya', 'kind', "And twelve is two times two times three. Primes are the bricks. The other numbers are the houses."),
    ('r1', 'noor', 'curious', "Shunya, are there many primes?"),
    ('r2', 'shunya', 'wonder', "They never run out. People are still hunting for bigger ones, with huge computers, this very minute."),
    ('r3', 'babloo', 'excited', "I'll find one today! Thirteen! Oh. Somebody found it already."),
])
G = lambda r, c, e=0: ('grid', dict(rows=r, cols=c, extra=e))
scene(EP, 'open', ['a1', 'a2'], 'noor gilli babloo', 'lane', music='playful', front=[('peanut', 330 + i * 80, 1935 + (i % 2) * 34, 0.9) for i in range(6)])
teach(EP, 'seven', ['a3'], [('a3', 0.0, G(2, 3), None), ('a3', 0.3, G(2, 3, 1), None)], 'gilli', music=None)
cliffhanger(EP, ['c1'], 'babloo gilli', 'lane')
teach(EP, 't1s', ['t1'], [('t1', 0.25, G(2, 6), '2 × 6 = 12'), ('t1', 0.7, G(3, 4), '3 × 4 = 12')], 'shunya')
sum_(EP, 1, 'q1', '12 peanuts in 3 equal rows. How many in each row?', ['3', '4', '6'], 1, pic=['3', '×', '?', '=', '12'])
teach(EP, 'w1s', ['w1'], [('w1', 0.0, G(3, 4), None), ('w1', 0.2, None, '3 × 4 = 12')], 'noor shunya')
scene(EP, 'friendly', ['m1', 'm2'], 'gilli babloo', 'lane', reel=False)
teach(EP, 'm3s', ['m3'], [('m3', 0.0, ('words', dict(rows=['1 × 12'])), None), ('m3', 0.25, ('words', dict(rows=['1 × 12', '2 × 6'])), None),
      ('m3', 0.45, ('words', dict(rows=['1 × 12', '2 × 6', '3 × 4'])), None), ('m3', 0.7, None, '6 factors')], 'noor gilli', reel=False)
teach(EP, 't2s', ['t2'], [('t2', 0.1, G(1, 7), None), ('t2', 0.5, None, '1 × 7 = 7'), ('t2', 0.8, None, '7 is prime')], 'shunya gilli')
sum_(EP, 2, 'q2', 'Which one is a prime number?', ['9', '11', '15'], 1, pic=['9', ',', '11', ',', '15'])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, G(3, 3), '9 = 3 × 3'), ('w2', 0.33, G(3, 5), '15 = 3 × 5'), ('w2', 0.7, G(1, 11), '11 = 1 × 11')], 'babloo shunya')
scene(EP, 'secret', ['n1', 'n2'], 'shunya babloo', 'lane', reel=False)
sum_(EP, 0, 'q4', 'Which two primes multiply to make 10?', ['1 and 10', '2 and 5', '4 and 6'], 1, pic=['?', '×', '?', '=', '10'], reel=False)
teach(EP, 'w4s', ['w4', 'n3'], [('w4', 0.0, G(2, 5), '2 × 5 = 10'), ('n3', 0.05, G(3, 4), '2 × 2 × 3 = 12')], 'noor shunya', reel=False)
scene(EP, 'odd', ['t3'], 'gilli shunya', 'lane', reel=False)
sum_(EP, 3, 'q3', 'Which is the smallest prime number?', ['1', '2', '3'], 1, pic=['1', ',', '2', ',', '3'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, G(1, 2), None), ('w3', 0.1, None, '2 = 1 × 2')], 'shunya')
scene(EP, 'warm', ['r1', 'r2', 'r3'], 'babloo shunya noor', 'lane', reel=False)
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'babloo noor gilli', 'lane', heart_who='noor gilli babloo')
