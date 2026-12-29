"""The Ways of Numbers, Advanced, Episode 8: Round and Round with Aryabhata (sine, waves)."""
from num.lesson import *

# id='num28', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num28', 'Round and Round with Aryabhata',
             "Gilli is stuck on the giant wheel. How high is she?",
             "Sine tells you how high a point on a turning wheel is. At 30° it's half the radius, at 90° the whole of it. Aryabhata wrote a table of these in the year 499.",
             [("Class 11 Maths · NCERT", "Chapter 3: Trigonometric Functions"), ("Class 10 Maths · NCERT", "Chapter 8: Introduction to Trigonometry")], tod='sunset')

lines(EP, [
    ('a1', 'narrator', 'kind', "At the mela, Gilli jumped into the giant wheel without a ticket. Up she went. And then, clunk."),
    ('a2', 'gilli', '!scared', "It's stopped! Why has it stopped? I'm at the very top!"),
    ('a3', 'babloo', 'worried', "The motor's broken. They can only turn it by hand, a little at a time."),
    ('c1', 'noor', '!worried', "And the rescue ladder is short. How far must they turn it before we can reach her?"),
    ('t1', 'shunya', 'kind', "Aryabhata asked questions like this fifteen hundred years ago. Start with the turn. One full round is three hundred and sixty degrees."),
    ('q1', 'narrator', 'curious', "From the side to the very top is a quarter of a round. How many degrees is that?"),
    ('w1', 'noor', 'happy', "Three sixty divided by four. Ninety degrees."),
    ('t2', 'shunya', 'sure', "Now the height. The wheel's arm is ten metres long. At ninety degrees, it points straight up."),
    ('q2', 'narrator', 'curious', "So how far above the middle of the wheel is Gilli?"),
    ('w2', 'babloo', 'worried', "All ten metres! The ladder only reaches five metres above the middle."),
    ('t3', 'shunya', 'wonder', "Then turn her down to thirty degrees. There, the height is exactly half the arm. That number is called the sine."),
    ('q3', 'narrator', 'curious', "The arm is ten metres. At thirty degrees the height is half of it. How high is that?"),
    ('w3', 'noor', '!excited', "Five metres! The ladder will reach. Turn it to thirty degrees!"),
    ('t4', 'shunya', 'wonder', "And watch her height as the wheel goes round. Up and down, up and down. It draws a wave!"),
    ('e1', 'gilli', 'happy', "Ground! Lovely, flat ground! I'm never riding that again."),
    ('e2', 'babloo', 'smug', "It's fixed now. And I've got four tickets."),
    ('e3', 'gilli', '!joy', "Well... once more, then!"),
    ('h', 'narrator', 'kind', "Little one, some days you're at the top, and some days at the bottom. The wheel keeps turning. Hold on, and enjoy the view."),
    ('z', 'shunya', 'sure', "Round and round makes a wave."),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'gilli', 'scared', "I can see my house! I don't want to see my house. I want to be in my house!"),
    ('m2', 'babloo', 'kind', "Hold on, Gilli! Close your eyes and count peanuts!"),
    ('m3', 'gilli', 'small', "One. Two. Oh no. I dropped one."),
    ('n1', 'narrator', 'tense', "Slowly, slowly, they turned the great wheel. And the ladder touched her seat."),
    ('n2', 'babloo', 'curious', "And if they had turned it further, half a round from the side?"),
    ('q4', 'narrator', 'curious', "After half a round, the arm points straight out to the other side. How far above the middle is the seat?"),
    ('w4', 'shunya', 'happy', "Zero! That's me again. Half a round, and you're level with the middle."),
    ('n3', 'noor', 'wonder', "Up to the top, back to zero, down, and up again. Over and over."),
    ('r1', 'gilli', 'small', "Is anyone still down there?"),
    ('r2', 'noor', 'kind', "All of us, Gilli. Nobody's going home without you."),
])
W = lambda **k: ('wheel', k)
BIG = lambda s=1.2: [('bigwheel', 640, 1450, s)]
scene(EP, 'open', ['a1', 'a2'], 'noor gilli', 'lane', music='playful', props=BIG(), at={'noor': 190, 'gilli': 640}, lift={'gilli': (1168, 0.42)})
scene(EP, 'stuck', ['a3'], 'babloo noor', 'lane')
cliffhanger(EP, ['c1'], 'noor gilli', 'lane', props=BIG(), at={'noor': 190, 'gilli': 640}, lift={'gilli': (1168, 0.42)})
scene(EP, 'count', ['m1', 'm2', 'm3'], 'babloo gilli', 'lane', props=BIG(), at={'babloo': 190, 'gilli': 640}, lift={'gilli': (1168, 0.42)}, reel=False)
teach(EP, 't1s', ['t1'], [('t1', 0.0, ('words', dict(rows=['Aryabhata', 'the year 499'])), None), ('t1', 0.5, W(deg=360, R=''), 'one round = 360°')], 'shunya')
sum_(EP, 1, 'q1', 'A quarter of a round is how many degrees?', ['45°', '90°', '180°'], 1, pic=['360°', '÷', '4', '=', '?'])
teach(EP, 'w1s', ['w1', 't2'], [('w1', 0.0, W(deg=90, R=''), '360 ÷ 4 = 90°'), ('t2', 0.3, W(deg=90, frm=89.9), 'arm = 10 m')], 'noor shunya')
sum_(EP, 2, 'q2', 'The arm is 10 m and points straight up. How far above the middle is Gilli?', ['5 m', '10 m', '90 m'], 1, pic=['90°', ',', '10 m', ',', '?'])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, W(deg=90, frm=89.9, R='', height='10 m'), 'sin 90° = 1')], 'babloo shunya')
teach(EP, 't3s', ['t3'], [('t3', 0.1, W(deg=30, frm=90), None), ('t3', 0.75, None, 'sin 30° = 1/2')], 'shunya')
sum_(EP, 3, 'q3', 'The arm is 10 m. At 30° the height is half of it. How high?', ['3 m', '5 m', '30 m'], 1, pic=['10', '×', '1/2', '=', '?'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, W(deg=30, frm=29.9, height='5 m'), '10 × 1/2 = 5 m')], 'noor shunya')
scene(EP, 'warm', ['r1', 'r2'], 'noor babloo gilli', 'lane', props=BIG(), at={'noor': 190, 'babloo': 400, 'gilli': 640}, lift={'gilli': (1168, 0.42)}, reel=False)
scene(EP, 'ladder', ['n1', 'n2'], 'babloo noor', 'lane', reel=False)
sum_(EP, 0, 'q4', 'Half a round: the arm points to the other side. How far above the middle?', ['0 m', '5 m', '10 m'], 0, pic=['180°', ',', '10 m', ',', '?'], reel=False)
teach(EP, 'w4s', ['w4', 'n3'], [('w4', 0.0, W(deg=180, frm=90, R=''), None), ('w4', 0.3, None, 'sin 180° = 0'), ('n3', 0.1, W(deg=360, frm=180, R='', slow=2.5), '0, 1, 0, −1, 0')], 'shunya noor', reel=False)
teach(EP, 't4s', ['t4'], [('t4', 0.1, W(deg=360, R='', wave=True, slow=3.5), None)], 'shunya', reel=False)
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'babloo gilli noor', 'lane')
