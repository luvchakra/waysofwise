"""The Ways of Numbers, Advanced, Episode 9: How Fast Is the Ball Right Now? (rates of change, limits)."""
from num.lesson import *

# id='num29', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num29', 'How Fast Is the Ball Right Now?',
             "In no time at all, a ball goes nowhere. So is it standing still?",
             "To find the speed at one moment, measure over a shorter and shorter time: 7, 6.1, 6.01... It gets closer and closer to 6. That's called a limit.",
             [("Class 11 Maths · NCERT", "Chapter 12: Limits and Derivatives")])

lines(EP, [
    ('a1', 'narrator', 'kind', "Babloo's ball went rolling down the hill, faster and faster."),
    ('a2', 'babloo', 'proud', "Look at it go! I'm the fastest bowler in the lane!"),
    ('a3', 'gilli', 'curious', "How fast is it right now? No, now! No... now!"),
    ('c1', 'noor', '!curious', "Wait. In one single moment, no time passes, so the ball goes nowhere. Then... is it standing still?"),
    ('t1', 'shunya', 'smug', "What a question! Start simply. Speed is how far, divided by how long."),
    ('q1', 'narrator', 'curious', "A ball goes sixty metres in three seconds. How far does it go in one second?"),
    ('w1', 'noor', 'happy', "Sixty divided by three. Twenty metres every second."),
    ('t2', 'shunya', 'kind', "But our ball keeps speeding up. After three seconds it had rolled nine metres. After four, sixteen."),
    ('q2', 'narrator', 'curious', "From nine metres to sixteen. How far did it roll in that one second?"),
    ('w2', 'babloo', 'happy', "Seven metres. So its speed was seven!"),
    ('t3', 'shunya', 'thinking', "That's over a whole second. Now make the time tiny. Over a tenth of a second, six point one. Over a hundredth, six point zero one."),
    ('q3', 'narrator', 'curious', "Seven. Six point one. Six point zero one. Which number is it getting closer and closer to?"),
    ('w3', 'noor', '!excited', "Six! At exactly three seconds, its speed was six!"),
    ('t4', 'shunya', 'wonder', "We never let the time become zero. We only creep closer. That's called a limit, and it can catch a moment."),
    ('e1', 'babloo', 'worried', "And how fast is my ball right now?"),
    ('e2', 'gilli', 'smug', "Zero. It's in Dadi's bucket."),
    ('e3', 'dadi_n', '!angry', "Babloo!"),
    ('h', 'narrator', 'kind', "Little one, this moment, right now, is very small. But you're in it. Look around. Who's sitting beside you?"),
    ('z', 'shunya', 'sure', "Closer, and closer, and closer."),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'gilli', 'surprised', "Standing still? But I can see it moving!"),
    ('m2', 'babloo', 'thinking', "In a photo it's standing still. But the ball isn't."),
    ('m3', 'shunya', 'wonder', "Thinkers argued about that for two thousand years, you know."),
    ('n1', 'noor', 'curious', "And at five seconds? Must we creep up to it all over again?"),
    ('n2', 'shunya', 'smug', "No need. Look. At one second the speed is two. At two seconds, four. At three seconds, six."),
    ('q4', 'narrator', 'curious', "One gives two. Two gives four. Three gives six. What is the speed at five seconds?"),
    ('w4', 'babloo', 'excited', "Ten! The speed is always double the time!"),
    ('n3', 'shunya', 'kind', "Finding a rule like that has a big name, calculus. And you did it with a ball and a hill."),
    ('r1', 'noor', 'wonder', "So a moment does have a speed. It isn't standing still at all."),
    ('r2', 'gilli', 'smug', "I told you. I could see it moving."),
    ('r3', 'shunya', 'kind', "You could, Gilli. And now we can prove it."),
])
F2 = lambda x: x * x
PL = lambda **k: ('plane', dict(dict(xr=(0, 5), yr=(0, 25), ystep=5, xname='seconds', yname='metres rolled', fn=F2), **k))
scene(EP, 'open', ['a1', 'a2'], 'babloo noor', 'lane', music='playful', props=[('cricketball', 560, 1800, 1.3)], at={'babloo': 220, 'noor': 820})
scene(EP, 'now', ['a3'], 'gilli babloo', 'lane')
cliffhanger(EP, ['c1'], 'noor babloo', 'lane')
scene(EP, 'photo', ['m1', 'm2', 'm3'], 'gilli shunya babloo', 'lane', reel=False)
teach(EP, 't1s', ['t1'], [('t1', 0.55, ('words', dict(rows=['how far ÷ how long'])), 'speed')], 'shunya')
sum_(EP, 1, 'q1', '60 m in 3 seconds. How far in 1 second?', ['20 m', '57 m', '180 m'], 0, pic=['60', '÷', '3', '=', '?'])
teach(EP, 'w1s', ['w1', 't2'], [('w1', 0.0, ('words', dict(rows=['60 ÷ 3 = 20'])), '20 metres a second'), ('t2', 0.1, PL(), ''),
      ('t2', 0.5, PL(ball=(0, 3), pts=[]), '3 seconds : 9 m'), ('t2', 0.85, PL(ball=(3, 4), pts=[(3, 9)]), '4 seconds : 16 m')], 'noor shunya')
sum_(EP, 2, 'q2', 'From 9 m to 16 m in one second. How far did it roll?', ['7 m', '16 m', '25 m'], 0, pic=['16', '−', '9', '=', '?'])
teach(EP, 'w2s', ['w2', 't3'], [('w2', 0.0, PL(chord=(3, 4)), '16 − 9 = 7'), ('t3', 0.45, PL(chord=(3, 3.4)), '1/10 second : 6.1'), ('t3', 0.8, PL(chord=(3, 3.1)), '1/100 second : 6.01')], 'babloo shunya')
sum_(EP, 3, 'q3', '7, 6.1, 6.01... which number is it getting closer to?', ['0', '6', '7'], 1, pic=['7,', '6.1,', '6.01,', '?'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, PL(chord=(3, 3.02)), 'speed at 3 seconds = 6')], 'noor shunya')
teach(EP, 't4s', ['t4'], [('t4', 0.0, ('words', dict(rows=['7', '6.1', '6.01', '6.001...'])), None), ('t4', 0.65, None, 'limit = 6')], 'shunya', reel=False)
scene(EP, 'warm', ['r1', 'r2', 'r3'], 'gilli shunya noor', 'lane', reel=False)
scene(EP, 'five', ['n1'], 'noor shunya', 'lane', reel=False)
teach(EP, 'n2s', ['n2'], [('n2', 0.2, ('words', dict(rows=['1 second : 2'])), None), ('n2', 0.5, ('words', dict(rows=['1 second : 2', '2 seconds : 4'])), None),
      ('n2', 0.75, ('words', dict(rows=['1 second : 2', '2 seconds : 4', '3 seconds : 6'])), None)], 'shunya noor', reel=False)
sum_(EP, 0, 'q4', 'Speed at 1, 2, 3 seconds: 2, 4, 6. What is it at 5 seconds?', ['8', '10', '25'], 1, pic=['2,', '4,', '6,', '...', '?'], reel=False)
teach(EP, 'w4s', ['w4', 'n3'], [('w4', 0.0, None, '2 × 5 = 10'), ('w4', 0.05, PL(chord=(4.98, 5)), None), ('w4', 0.4, None, 'speed = 2 × time')], 'babloo shunya', reel=False)
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'babloo gilli dadi', 'lane')
