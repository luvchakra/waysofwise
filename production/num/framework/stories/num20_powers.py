"""The Ways of Numbers, Intermediate, Episode 10: One Grain, Then Two... Uh-Oh! (powers). Last of Intermediate."""
from num.lesson import *

# id='num20', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num20', 'One Grain, Then Two... Uh-Oh!',
             "Just one grain of rice. What could go wrong?",
             "Doubling grows fast: 1, 2, 4, 8, 16... Two multiplied by itself ten times is 1024. We say 2 to the power 10.",
             [("Class 8 Maths · Ganita Prakash", "Chapter 2: Power Play")])
EP.season_thanks = 'Thank you for solving with Shunya, Noor, Babloo, Gilli and Dadi.'

lines(EP, [
    ('a1', 'narrator', 'kind', "Babloo had never beaten Dadi at chess. Until today."),
    ('a2', 'dadi_n', 'surprised', "Checkmate? Well played, beta! Ask for any prize from my shop."),
    ('a3', 'babloo', '!smug', "Just rice, Dadi. One grain on the first square, two on the next, then four. Double it every time."),
    ('a4', 'dadi_n', 'happy', "Only that? Done!"),
    ('c1', 'shunya', '!shock', "Dadi, no! You don't know what you've promised! Count the squares!"),
    ('t1', 'shunya', 'worried', "A chessboard has sixty four squares, and every square doubles the one before."),
    ('q1', 'narrator', 'curious', "One, two, four, eight. How many grains go on the fifth square?"),
    ('w1', 'noor', 'happy', "Double eight is sixteen. That's not so bad."),
    ('t2', 'shunya', 'thinking', "Multiply two by itself again and again, and we call it a power of two."),
    ('q2', 'narrator', 'curious', "Two to the power five means two times two, five twos in all. What is it?"),
    ('w2', 'babloo', 'happy', "Two, four, eight, sixteen, thirty two!"),
    ('t3', 'noor', 'worried', "Square eleven already needs one thousand and twenty four grains."),
    ('q3', 'narrator', 'curious', "Square eleven has one thousand and twenty four. How many on square twelve?"),
    ('w3', 'babloo', 'shock', "Two thousand and forty eight! And there are fifty two squares still to go!"),
    ('e1', 'shunya', 'worried', "By the last square you'd need more rice than the whole world grows in hundreds of years."),
    ('e2', 'babloo', 'small', "Dadi, can I change my prize? One plate of your khichdi. For all of us."),
    ('e3', 'dadi_n', '!joy', "Now that, I can do!"),
    ('h', 'narrator', 'kind', "Little one, small things grow big when they double. One kind word, passed on to two, then four. Will you start it today?"),
    ('z', 'shunya', 'sure', "Double, and double, and double again."),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('n1', 'noor', 'thinking', "How much rice have we used so far? One, two, four and eight."),
    ('q4', 'narrator', 'curious', "One and two and four and eight. How many grains is that all together?"),
    ('w4', 'noor', 'surprised', "Fifteen. Just one less than the next square!"),
    ('n2', 'shunya', 'smug', "It always is. The next square alone holds more than all the squares before it."),
    ('m1', 'dadi_n', 'happy', "But thirty two grains isn't even one spoon! Keep going, beta, keep going."),
    ('m2', 'shunya', 'worried', "That's just what the king said, in the old story."),
    ('m3', 'babloo', 'curious', "What king?"),
    ('m4', 'shunya', 'wonder', "The one who promised this very prize to the man who gave him chess. He laughed at first, too."),
    ('r1', 'gilli', 'scared', "The whole world's rice? Where would we even put it?"),
    ('r2', 'dadi_n', 'surprised', "And I said done, without counting. My own khata is laughing at me."),
    ('r3', 'shunya', 'kind', "Doubling is very quiet at first, Dadi. Then it roars."),
])
CH = lambda n: ('chess', dict(n=n))
scene(EP, 'open', ['a1', 'a2'], 'babloo dadi', 'shop', music='playful', jump='babloo')
scene(EP, 'wish', ['a3', 'a4'], 'babloo dadi', 'shop')
cliffhanger(EP, ['c1'], 'babloo shunya dadi', 'shop')
teach(EP, 't1s', ['t1'], [('t1', 0.1, CH(0), None), ('t1', 0.6, CH(4), None)], 'shunya')
sum_(EP, 1, 'q1', '1, 2, 4, 8... how many grains on the fifth square?', ['10', '12', '16'], 2, pic=['1,', '2,', '4,', '8,', '?'])
teach(EP, 'w1s', ['w1', 't2'], [('w1', 0.0, CH(5), '8 × 2 = 16'), ('t2', 0.3, ('words', dict(rows=['2 × 2 = 4', '2 × 2 × 2 = 8'])), 'powers of 2')], 'noor shunya')
sum_(EP, 2, 'q2', '2 to the power 5 = 2 × 2 × 2 × 2 × 2. What is it?', ['10', '25', '32'], 2, pic=['2', '×', '2', '×', '2', '×', '2', '×', '2'])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, ('words', dict(rows=['2, 4, 8, 16, 32'], size=80)), None), ('w2', 0.6, None, '2 to the power 5 = 32')], 'babloo shunya')
scene(EP, 'sofar', ['n1'], 'noor babloo', 'shop', reel=False)
sum_(EP, 0, 'q4', 'How many grains are on the first four squares?', ['14', '15', '16'], 1, pic=['1', '+', '2', '+', '4', '+', '8'], reel=False)
teach(EP, 'w4s', ['w4', 'n2'], [('w4', 0.0, CH(4), '1 + 2 + 4 + 8 = 15'), ('n2', 0.2, CH(5), 'next square: 16')], 'noor shunya', reel=False)
scene(EP, 'king', ['m1', 'm2', 'm3', 'm4'], 'babloo shunya dadi', 'shop', reel=False)
teach(EP, 't3s', ['t3'], [('t3', 0.0, CH(11), None)], 'noor', reel=False)
sum_(EP, 3, 'q3', 'Square 11 has 1024 grains. How many on square 12?', ['1026', '1124', '2048'], 2, pic=['1024', '×', '2', '=', '?'])
teach(EP, 'w3s', ['w3', 'e1'], [('w3', 0.0, CH(12), '1024 × 2 = 2048'), ('e1', 0.0, CH(30), '')], 'babloo shunya')
scene(EP, 'warm', ['r1', 'r2', 'r3'], 'gilli shunya dadi', 'shop', reel=False)
finish(EP, ['e2', 'e3'], 'h', 'z', 'noor babloo dadi', 'shop')
