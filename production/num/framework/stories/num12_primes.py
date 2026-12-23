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
G = lambda r, c, e=0: ('grid', dict(rows=r, cols=c, extra=e))
scene(EP, 'open', ['a1', 'a2'], 'noor gilli babloo', 'lane', music='playful', front=[('peanut', 330 + i * 80, 1935 + (i % 2) * 34, 0.9) for i in range(6)])
teach(EP, 'seven', ['a3'], [('a3', 0.0, G(2, 3), None), ('a3', 0.3, G(2, 3, 1), None)], 'gilli', music=None)
cliffhanger(EP, ['c1'], 'babloo gilli', 'lane')
teach(EP, 't1s', ['t1'], [('t1', 0.25, G(2, 6), '2 × 6 = 12'), ('t1', 0.7, G(3, 4), '3 × 4 = 12')], 'shunya')
sum_(EP, 1, 'q1', '12 peanuts in 3 equal rows. How many in each row?', ['3', '4', '6'], 1, pic=['3', '×', '?', '=', '12'])
teach(EP, 'w1s', ['w1'], [('w1', 0.0, G(3, 4), None), ('w1', 0.2, None, '3 × 4 = 12')], 'noor shunya')
teach(EP, 't2s', ['t2'], [('t2', 0.1, G(1, 7), None), ('t2', 0.5, None, '1 × 7 = 7'), ('t2', 0.8, None, '7 is prime')], 'shunya gilli')
sum_(EP, 2, 'q2', 'Which one is a prime number?', ['9', '11', '15'], 1, pic=['9', ',', '11', ',', '15'])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, G(3, 3), '9 = 3 × 3'), ('w2', 0.33, G(3, 5), '15 = 3 × 5'), ('w2', 0.7, G(1, 11), '11 = 1 × 11')], 'babloo shunya')
scene(EP, 'odd', ['t3'], 'gilli shunya', 'lane', reel=False)
sum_(EP, 3, 'q3', 'Which is the smallest prime number?', ['1', '2', '3'], 1, pic=['1', ',', '2', ',', '3'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, G(1, 2), None), ('w3', 0.1, None, '2 = 1 × 2')], 'shunya')
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'babloo noor gilli', 'lane', heart_who='noor gilli babloo')
