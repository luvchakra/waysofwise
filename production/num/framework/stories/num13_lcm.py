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
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'babloo', 'curious', "Why don't we just ask the drivers?"),
    ('m2', 'dadi_n', 'smug', "I did. Each one said, Dadi, I only know my own days."),
    ('m3', 'noor', 'thinking', "Then we'll have to find it ourselves. We'll write down every day they come."),
    ('n1', 'babloo', 'excited', "And when do they come together after that? I want a party too!"),
    ('n2', 'shunya', 'thinking', "On day twelve they both begin again, side by side. So it takes twelve more days."),
    ('q4', 'narrator', 'curious', "They met on day twelve. On which day do they meet the second time?"),
    ('w4', 'babloo', 'happy', "Twelve and twelve. Day twenty four!"),
    ('n3', 'noor', 'happy', "And then thirty six, and forty eight. They'll keep on meeting for ever."),
    ('n4', 'gilli', 'smug', "Samosas for ever? I like maths now."),
    ('r1', 'noor', 'small', "Nine days to go. Eight. I've never waited so long for anything."),
    ('r2', 'dadi_n', 'kind', "Waiting is part of the party, beta. The samosas will taste better for it."),
    ('r3', 'babloo', 'happy', "I've drawn twelve circles on the wall. I cross one out every night."),
])
VS = ('van', 690, 1580, 0.95, {'col': '#f08a2a', 'text': 'SAMOSA'})
VK = ('van', 690, 1850, 0.95, {'col': '#5ec4c9', 'text': 'KULFI'})
TR = lambda a=4, b=6, up=12, **k: ('tracks', dict(a=a, b=b, upto=up, **k))
scene(EP, 'open', ['a1', 'a2'], 'babloo', 'lane', music='playful', props=[VS, VK], at={'babloo': 250}, jump='babloo', sfx=[(0.2, 'scooter')])
scene(EP, 'days', ['a3'], 'dadi', 'lane', props=[VS, VK], at={'dadi': 250})
cliffhanger(EP, ['c1'], 'noor babloo', 'lane')
scene(EP, 'drivers', ['m1', 'm2', 'm3'], 'babloo dadi noor', 'lane', reel=False)
teach(EP, 't1s', ['t1'], [('t1', 0.0, ('words', dict(rows=['samosa van: every 4 days'])), None),
      ('t1', 0.3, ('words', dict(rows=['samosa van: every 4 days', '4, 8, ...'])), 'multiples of 4')], 'shunya')
sum_(EP, 1, 'q1', 'Day 4, day 8... when does the samosa van come next?', ['day 10', 'day 12', 'day 14'], 1, pic=['4', ',', '8', ',', '?'])
teach(EP, 'w1s', ['w1', 't2'], [('w1', 0.0, ('words', dict(rows=['samosa: 4, 8, 12'])), '8 + 4 = 12'),
      ('t2', 0.2, ('words', dict(rows=['samosa: 4, 8, 12', 'kulfi: 6, ...'])), None)], 'babloo shunya noor')
sum_(EP, 2, 'q2', 'Every 4 days and every 6 days. When do the vans first meet?', ['day 10', 'day 12', 'day 24'], 1,
     pic=['4, 8 ...', '6 ...'])
teach(EP, 'w2s', ['w2', 't3'], [('w2', 0.0, TR(meet=12), None), ('t3', 0.4, None, 'LCM of 4 and 6 = 12')], 'noor shunya')
scene(EP, 'again', ['n1', 'n2'], 'babloo shunya', 'lane', reel=False)
sum_(EP, 0, 'q4', 'The vans met on day 12. When do they meet the second time?', ['day 18', 'day 24', 'day 36'], 1, pic=['12', '+', '12', '=', '?'], reel=False)
teach(EP, 'w4s', ['w4', 'n3'], [('w4', 0.0, ('words', dict(rows=['4, 8, 12, 16, 20, 24', '6, 12, 18, 24'])), None), ('w4', 0.6, None, '12 + 12 = 24'),
      ('n3', 0.1, ('words', dict(rows=['12, 24, 36, 48 ...'])), 'multiples of 12')], 'babloo noor', reel=False)
scene(EP, 'forever', ['n4'], 'gilli noor', 'lane', reel=False)
scene(EP, 'tummy', ['t4'], 'gilli babloo', 'lane', reel=False)
sum_(EP, 3, 'q3', 'Gilli: every 3 hours. Babloo: every 5 hours. When are they hungry together?', ['8 hours', '15 hours', '35 hours'], 1,
     pic=['3', '&', '5', ':', '?'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, TR(3, 5, 15, la='Gilli', lb='Babloo', meet=15), None), ('w3', 0.5, None, 'LCM of 3 and 5 = 15')], 'babloo gilli')
scene(EP, 'warm', ['r1', 'r2', 'r3'], 'noor dadi babloo', 'lane', reel=False)
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'noor babloo', 'lane', props=[('van', 780, 1580, 0.8, VS[4]), ('van', 780, 1830, 0.8, VK[4])], at={'noor': 150, 'babloo': 400})
