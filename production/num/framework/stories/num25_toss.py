"""The Ways of Numbers, Advanced, Episode 5: Who Wins the Toss? (probability)."""
from num.lesson import *

# id='num25', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num25', 'Who Wins the Toss?',
             "Tails, tails, tails, tails... now it MUST be heads?",
             "A fair coin has a 1 in 2 chance of heads, every single time. It doesn't remember. For two heads in a row, the chance is 1 in 4.",
             [("Class 9 Maths · Ganita Manjari", "Chapter 7: The Mathematics of Maybe"), ("Class 10 Maths · NCERT", "Chapter 14: Probability")])

lines(EP, [
    ('a1', 'narrator', 'kind', "Babloo was captain, and he always called heads. Four matches, four tosses."),
    ('a2', 'babloo', 'upset', "Tails, tails, tails, tails! This coin hates me."),
    ('a3', 'gilli', 'sure', "Then today it must be heads. It's your turn!"),
    ('c1', 'babloo', '!smug', "Yes! I'm so sure, I'll bet my whole bat on it."),
    ('c2', 'noor', '!worried', "Your bat? Babloo, stop! Does the coin even know it's your turn?"),
    ('t1', 'shunya', 'kind', "Let's ask the coin. It has two sides, and each is just as likely as the other."),
    ('q1', 'narrator', 'curious', "You toss one fair coin. What is the chance of heads?"),
    ('w1', 'noor', 'happy', "One out of two. Half."),
    ('t2', 'babloo', 'curious', "But after four tails? Surely heads is due!"),
    ('q2', 'narrator', 'curious', "Four tails have come in a row. What is the chance of heads now?"),
    ('w2', 'shunya', 'sure', "Still one out of two. A coin has no memory. It doesn't know what came before."),
    ('t3', 'gilli', 'curious', "What if we toss two coins and I want two heads?"),
    ('q3', 'narrator', 'curious', "Two coins. Heads heads, heads tails, tails heads, tails tails. What is the chance of two heads?"),
    ('w3', 'noor', 'thinking', "Four ways it can land, and only one is two heads. One out of four."),
    ('e1', 'babloo', 'small', "So I nearly gave away my bat to a coin that can't even remember me."),
    ('e2', 'noor', 'kind', "Keep the bat. Lose the toss. Then win the match!"),
    ('e3', 'narrator', 'happy', "The coin went up. Tails, again. And Babloo laughed, and picked up his bat."),
    ('h', 'narrator', 'kind', "Little one, luck has no memory. A bad day doesn't mean tomorrow will be bad. Every new day is a fresh toss."),
    ('z', 'shunya', 'sure', "The coin doesn't remember."),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'babloo', 'curious', "Only half? But my hand was feeling so lucky."),
    ('m2', 'noor', 'kind', "Your hand hits sixes, Babloo. But the coin has never met your hand."),
    ('n1', 'gilli', 'curious', "What about a dice? I always want a six!"),
    ('q4', 'narrator', 'curious', "A dice has six sides, and each is just as likely. What is the chance of a six?"),
    ('w4', 'babloo', 'thinking', "One side out of six. So a six is much harder to get than heads."),
    ('n2', 'shunya', 'kind', "And if you roll ten times without a six, it's still one out of six. A dice doesn't remember, either."),
    ('n3', 'gilli', 'small', "So nobody owes me a six?"),
    ('n4', 'noor', 'happy', "Nobody at all. But it's fun to hope!"),
    ('r1', 'babloo', 'thinking', "So every toss is new. The old tails don't count at all?"),
    ('r2', 'shunya', 'sure', "They happened. But they can't push the coin."),
    ('r3', 'gilli', 'happy', "Good. Nobody likes to be pushed."),
])
C = lambda *r, **k: ('coins', dict(rows=r, **k))
scene(EP, 'open', ['a1', 'a2'], 'gilli babloo', 'lane', music='playful', sfx=[(0.4, 'ting')])
scene(EP, 'due', ['a3'], 'gilli babloo', 'lane')
cliffhanger(EP, ['c1', 'c2'], 'babloo noor', 'lane')
teach(EP, 't1s', ['t1'], [('t1', 0.3, C('HT'), None)], 'shunya')
sum_(EP, 1, 'q1', 'You toss one fair coin. What is the chance of heads?', ['1 out of 1', '1 out of 2', '1 out of 4'], 1, pic=[('ht', 1, 'H'), '?', ('ht', 1, 'T')])
teach(EP, 'w1s', ['w1'], [('w1', 0.0, C('H', 'T', win=0), '1 out of 2 = 1/2')], 'noor shunya')
scene(EP, 'lucky', ['m1', 'm2'], 'babloo noor', 'lane', reel=False)
teach(EP, 't2s', ['t2'], [('t2', 0.0, C('TTTT?'), None)], 'babloo shunya', reel=False)
sum_(EP, 2, 'q2', '4 tails in a row. What is the chance of heads now?', ['less than 1/2', 'exactly 1/2', 'more than 1/2'], 1, pic=[('ht', 4, 'T'), '?'])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, C('TTTT?'), 'still 1/2')], 'shunya babloo')
scene(EP, 'warm', ['r1', 'r2', 'r3'], 'babloo shunya gilli', 'lane', reel=False)
scene(EP, 'two', ['t3'], 'gilli shunya', 'lane', reel=False)
sum_(EP, 3, 'q3', 'Two coins: HH, HT, TH, TT. What is the chance of two heads?', ['1/2', '1/3', '1/4'], 2, pic=[('ht', 2, 'H'), '=', '?'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, C('HH', 'HT', 'TH', 'TT', win=0), None), ('w3', 0.7, None, '1 out of 4')], 'noor shunya')
scene(EP, 'dice', ['n1'], 'gilli babloo', 'lane', reel=False)
sum_(EP, 0, 'q4', 'A dice has 6 sides. What is the chance of a 6?', ['1 out of 2', '1 out of 6', '6 out of 6'], 1, pic=['1', '2', '3', '4', '5', '6'], reel=False)
teach(EP, 'w4s', ['w4', 'n2'], [('w4', 0.0, ('words', dict(rows=['1  2  3  4  5  6'], size=80)), None), ('w4', 0.3, None, '1 out of 6 = 1/6'), ('n2', 0.4, None, 'still 1/6')], 'babloo shunya', reel=False)
scene(EP, 'hope', ['n3', 'n4'], 'gilli noor', 'lane', reel=False)
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'noor babloo', 'lane')
