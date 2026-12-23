"""The Ways of Numbers, Intermediate, Episode 3: When Do the Vans Meet? (multiples and the LCM)."""
from num.lesson import *

# id='num13', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num13', 'When Do the Vans Meet?',
             "Samosas AND kulfi on the same day? When?!",
             "Write the multiples of both numbers. The first one they share is the lowest common multiple. For 4 and 6 it is 12.",
             [("Class 6 Maths · Ganita Prakash", "Chapter 5: Prime Time"),
              ("Class 7 Maths · Ganita Prakash, Part 2", "Finding Common Ground")])

lines(EP, [
    ('a1', 'narrator', 'kind', "Two vans came to the lane on the very same day. A samosa van, and a kulfi van."),
    ('a2', 'babloo', '!joy', "Hot samosa, cold kulfi! Best day of my life!"),
    ('a3', 'dadi_n', 'kind', "The samosa van comes every four days. The kulfi van, every six."),
    ('c1', 'noor', '!worried', "My birthday party needs both together. But which day will that be?"),
    ('t1', 'shunya', 'sure', "Count each van's days. Samosas come on day four, day eight, and so on. Those are the multiples of four."),
    ('q1', 'narrator', 'curious', "Four, eight... on which day does the samosa van come next?"),
    ('w1', 'babloo', 'happy', "Add four again. Day twelve!"),
    ('t2', 'noor', 'thinking', "Now the kulfi van. Six, and then..."),
    ('q2', 'narrator', 'curious', "Samosas every four days, kulfi every six. On which day do they first meet?"),
    ('w2', 'noor', '!excited', "Six, twelve! Twelve is in both rows! My party is on day twelve!"),
    ('t3', 'shunya', 'kind', "The first number both rows share is called the lowest common multiple."),
    ('t4', 'gilli', 'curious', "My tummy rings every three hours. Babloo's rings every five."),
    ('q3', 'narrator', 'curious', "Gilli is hungry every three hours, Babloo every five. After how many hours are they hungry together?"),
    ('w3', 'babloo', 'thinking', "Five, no. Ten, no. Fifteen! Three fives and five threes."),
    ('e1', 'narrator', 'kind', "On day twelve, two horns blew at the two ends of the lane."),
    ('e2', 'noor', '!joy', "They came! They really came together!"),
    ('e3', 'babloo', 'happy', "Happy birthday, Noor. I counted every single day."),
    ('h', 'narrator', 'kind', "Little one, waiting is easier when you can count it. What are you counting the days to?"),
    ('z', 'shunya', 'sure', "Find the first number they share."),
])
VS = ('van', 690, 1580, 0.95, {'col': '#f08a2a', 'text': 'SAMOSA'})
VK = ('van', 690, 1850, 0.95, {'col': '#5ec4c9', 'text': 'KULFI'})
TR = lambda a=4, b=6, up=12, **k: ('tracks', dict(a=a, b=b, upto=up, **k))
scene(EP, 'open', ['a1', 'a2'], 'babloo', 'lane', music='playful', props=[VS, VK], at={'babloo': 250}, jump='babloo', sfx=[(0.2, 'scooter')])
scene(EP, 'days', ['a3'], 'dadi', 'lane', props=[VS, VK], at={'dadi': 250})
cliffhanger(EP, ['c1'], 'noor babloo', 'lane')
teach(EP, 't1s', ['t1'], [('t1', 0.0, ('words', dict(rows=['samosa van: every 4 days'])), None),
      ('t1', 0.3, ('words', dict(rows=['samosa van: every 4 days', '4, 8, ...'])), 'multiples of 4')], 'shunya')
sum_(EP, 1, 'q1', 'Day 4, day 8... when does the samosa van come next?', ['day 10', 'day 12', 'day 14'], 1, pic=['4', ',', '8', ',', '?'])
teach(EP, 'w1s', ['w1', 't2'], [('w1', 0.0, ('words', dict(rows=['samosa: 4, 8, 12'])), '8 + 4 = 12'),
      ('t2', 0.2, ('words', dict(rows=['samosa: 4, 8, 12', 'kulfi: 6, ...'])), None)], 'babloo shunya noor')
sum_(EP, 2, 'q2', 'Every 4 days and every 6 days. When do the vans first meet?', ['day 10', 'day 12', 'day 24'], 1,
     pic=['4, 8 ...', '6 ...'])
teach(EP, 'w2s', ['w2', 't3'], [('w2', 0.0, TR(meet=12), None), ('t3', 0.4, None, 'LCM of 4 and 6 = 12')], 'noor shunya')
scene(EP, 'tummy', ['t4'], 'gilli babloo', 'lane', reel=False)
sum_(EP, 3, 'q3', 'Gilli: every 3 hours. Babloo: every 5 hours. When are they hungry together?', ['8 hours', '15 hours', '35 hours'], 1,
     pic=['3', '&', '5', ':', '?'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, TR(3, 5, 15, la='Gilli', lb='Babloo', meet=15), None), ('w3', 0.5, None, 'LCM of 3 and 5 = 15')], 'babloo gilli')
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'noor babloo', 'lane', props=[('van', 780, 1580, 0.8, VS[4]), ('van', 780, 1830, 0.8, VK[4])], at={'noor': 150, 'babloo': 400})
