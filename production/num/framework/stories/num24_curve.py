"""The Ways of Numbers, Advanced, Episode 4: Why Does a Six Fly in a Curve? (quadratics and parabolas)."""
from num.lesson import *

# id='num24', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num24', 'Why Does a Six Fly in a Curve?',
             "Up, up, up... where will it come down?",
             "A ball's height can be 20t − 5t². Its graph is a curve called a parabola. It rises, stops at the top, and falls the same way it rose.",
             [("Class 10 Maths · NCERT", "Chapter 4: Quadratic Equations"), ("Class 10 Maths · NCERT", "Chapter 2: Polynomials")])

lines(EP, [
    ('a1', 'narrator', 'kind', "Last ball of the match. Noor bowled, and Babloo swung with all his might."),
    ('a2', 'babloo', '!joy', "It's a six! Look how high it's going!"),
    ('a3', 'gilli', 'worried', "It's going up. But Dadi's pickle jars are drying in the sun, and it has to come down."),
    ('c1', 'noor', '!scared', "Run! But run where? When will it land?"),
    ('t1', 'shunya', 'sure', "Stop time! Watch its height. After one second, fifteen metres. After two, twenty."),
    ('t2', 'shunya', 'kind', "Then it falls, the same way it rose. The two sides of the curve match. It's called a parabola."),
    ('q1', 'narrator', 'curious', "It was fifteen metres high at one second. It's at the top at two seconds. How high is it at three seconds?"),
    ('w1', 'noor', 'happy', "The sides match, so it's fifteen metres again!"),
    ('t3', 'babloo', 'thinking', "It took two seconds to reach the top."),
    ('q2', 'narrator', 'curious', "Two seconds up. So how many seconds after the hit will it land?"),
    ('w2', 'babloo', 'happy', "Two up and two down. Four seconds!"),
    ('t4', 'shunya', 'smug', "Here's how grown ups write it. The height is zero when t times four minus t is zero."),
    ('q3', 'narrator', 'curious', "When is t times four minus t equal to zero?"),
    ('w3', 'shunya', 'happy', "Zero times anything is me! So at zero seconds, and at four. The hit, and the landing."),
    ('e1', 'narrator', '!tense', "Start time again. Three seconds. Four..."),
    ('e2', 'babloo', '!joy', "Got it! Right in my hands, just above the pickle!"),
    ('e3', 'noor', 'smug', "Which means you're out, Babloo."),
    ('h', 'narrator', 'kind', "Little one, whatever goes up will slow down and turn. It's all right to come down. That's how the next ball begins."),
    ('z', 'shunya', 'sure', "Up and down, the same on both sides."),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'gilli', 'scared', "Dadi's mango pickle! It took her the whole summer!"),
    ('m2', 'babloo', 'tense', "I'll catch it. I just need to know how long I've got!"),
    ('m3', 'noor', 'kind', "Four seconds is a lot of time, Babloo. Breathe."),
    ('m4', 'babloo', 'worried', "It doesn't feel like a lot!"),
    ('n1', 'noor', 'curious', "Does that rule really know the whole flight? Let's test it."),
    ('q4', 'narrator', 'curious', "The height is five times t, times four minus t. Put in one second. How high is the ball?"),
    ('w4', 'noor', 'happy', "Five times one times three. Fifteen metres, just as we saw!"),
    ('n2', 'shunya', 'wonder', "One small line of writing, and the whole flight is folded up inside it."),
    ('r1', 'gilli', 'curious', "Zero and four. So the ball touches the ground only twice?"),
    ('r2', 'shunya', 'kind', "Once when it leaves, and once when it comes home. Everything in between is sky."),
    ('r3', 'babloo', 'small', "Then I want to be there when it comes home."),
])
H = lambda t: 20 * t - 5 * t * t
PL = lambda **k: ('plane', dict(dict(xr=(0, 4), yr=(0, 20), ystep=5, xname='seconds', yname='metres high', fn=H), **k))
scene(EP, 'open', ['a1', 'a2'], 'babloo noor', 'lane', music='playful', sfx=[(1.0, 'tap')], props=[('cricketball', 560, 900, 1.4)])
scene(EP, 'jars', ['a3'], 'gilli', 'lane', props=[('pickles', 740, 1640, 1.0)], at={'gilli': 330})
cliffhanger(EP, ['c1'], 'noor babloo', 'lane')
scene(EP, 'summer', ['m1', 'm2'], 'gilli babloo', 'lane', reel=False)
teach(EP, 't1s', ['t1', 't2'], [('t1', 0.1, PL(fn=None), None), ('t1', 0.45, PL(ball=(0, 1), pts=[]), '1 second : 15 m'), ('t1', 0.85, PL(ball=(1, 2), pts=[(1, 15)]), '2 seconds : 20 m'), ('t2', 0.75, None, 'a parabola')], 'shunya')
sum_(EP, 1, 'q1', '15 m high at 1 second. The top is at 2 seconds. How high at 3 seconds?', ['5 m', '15 m', '25 m'], 1, pic=['15 m', ',', '20 m', ',', '?'])
teach(EP, 'w1s', ['w1', 't3'], [('w1', 0.0, PL(pts=[(1, 15), (2, 20)], drop=(3, 15)), '3 seconds : 15 m'), ('t3', 0.1, PL(pts=[(1, 15), (3, 15)], drop=(2, 20)), 'top at 2 seconds')], 'noor shunya babloo')
sum_(EP, 2, 'q2', '2 seconds up to the top. How many seconds after the hit does it land?', ['3', '4', '20'], 1, pic=['2', '+', '2', '=', '?'])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, PL(ball=(2, 4), pts=[(1, 15), (2, 20), (3, 15)]), '2 + 2 = 4 seconds')], 'babloo shunya')
scene(EP, 'breathe', ['m3', 'm4'], 'noor babloo', 'lane', reel=False)
teach(EP, 't4s', ['t4'], [('t4', 0.1, ('words', dict(rows=['height = 5 × t × (4 − t)'])), None), ('t4', 0.5, ('words', dict(rows=['height = 5 × t × (4 − t)', 't × (4 − t) = 0'])), None)], 'shunya', reel=False)
sum_(EP, 3, 'q3', 't × (4 − t) = 0. What can t be?', ['0 or 4', '2 or 4', 'only 5'], 0, pic=['t', '×', '(4 − t)', '=', '0'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, PL(pts=[(0, 0), (4, 0)]), None), ('w3', 0.4, None, 't = 0 or t = 4')], 'shunya')
scene(EP, 'warm', ['r1', 'r2', 'r3'], 'gilli shunya babloo', 'lane', reel=False)
scene(EP, 'test', ['n1'], 'noor shunya', 'lane', reel=False)
sum_(EP, 0, 'q4', 'height = 5 × t × (4 − t). How high at t = 1?', ['9 m', '15 m', '20 m'], 1, pic=['5', '×', '1', '×', '3', '=', '?'], reel=False)
teach(EP, 'w4s', ['w4', 'n2'], [('w4', 0.0, PL(drop=(1, 15)), '5 × 1 × 3 = 15 m')], 'noor shunya', reel=False)
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'babloo noor', 'lane', hold={'babloo': 'cball'}, props=[('pickles', 560, 1600, 0.75)], at={'babloo': 220, 'noor': 820})
