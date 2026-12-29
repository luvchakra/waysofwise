"""The Ways of Numbers, Advanced, Episode 3: Can a Line Tell the Future? (linear equations and their graphs)."""
from num.lesson import *

# id='num23', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num23', 'Can a Line Tell the Future?',
             "₹100 in my pocket. How far can we go?",
             "The fare is 30 + 10 × km. Mark the points and they make a straight line. Follow the line to find any fare, even for a ride you haven't taken.",
             [("Class 9 Maths · Ganita Manjari", "Chapter 2: Introduction to Linear Polynomials"), ("Class 10 Maths · NCERT", "Chapter 3: Pair of Linear Equations in Two Variables")])

lines(EP, [
    ('a1', 'narrator', 'kind', "The mela was seven kilometres away. Noor and Babloo had one hundred rupees, and one auto stood waiting."),
    ('a2', 'babloo', 'curious', "How much is it, bhaiya? He says, thirty rupees to start, then ten for every kilometre."),
    ('a3', 'gilli', 'worried', "And if the money runs out halfway?"),
    ('c1', 'noor', '!worried', "Then we walk home in the dark. Can we know the fare before we even start?"),
    ('t1', 'shunya', 'smug', "I can see the future! Mark each ride as a dot. Zero kilometres, thirty rupees. One kilometre, forty."),
    ('q1', 'narrator', 'curious', "Thirty rupees to start, and ten for each kilometre. What is the fare for two kilometres?"),
    ('w1', 'babloo', 'happy', "Thirty, and two tens. Fifty rupees!"),
    ('t2', 'shunya', 'wonder', "Now join the dots. They make one straight line, and the line keeps going, past every ride we've taken."),
    ('q2', 'narrator', 'curious', "Follow the line to five kilometres. What is the fare?"),
    ('w2', 'noor', 'happy', "Eighty rupees. We didn't even sit in the auto!"),
    ('t3', 'gilli', 'curious', "But we have a hundred. Can the line work backwards?"),
    ('q3', 'narrator', 'curious', "They have one hundred rupees. How many kilometres can they go?"),
    ('w3', 'noor', '!excited', "Take away thirty, seventy is left. Seven tens. Seven kilometres. That's the mela!"),
    ('e1', 'babloo', '!joy', "Exactly a hundred! We made it!"),
    ('e2', 'noor', 'surprised', "Wait. Babloo, how do we get home?"),
    ('e3', 'shunya', 'smug', "The line knew that too. You never asked."),
    ('h', 'narrator', 'kind', "Little one, a plan is a line you draw before you go. And don't forget to draw the way back home."),
    ('z', 'shunya', 'sure', "Start, then add the same each time."),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'babloo', 'smug', "I'll just ask him the fare at every corner."),
    ('m2', 'noor', 'worried', "And if he says a hundred and ten, in the middle of the road?"),
    ('m3', 'gilli', 'scared', "Then I'm not getting in. I have very small legs!"),
    ('n1', 'narrator', 'kind', "Just then a second auto stopped. Nothing to start, it said, but fifteen rupees for every kilometre."),
    ('n2', 'babloo', 'curious', "Nothing to start? That must be cheaper!"),
    ('q4', 'narrator', 'curious', "Seven kilometres, at fifteen rupees each. What is the fare?"),
    ('w4', 'noor', 'thinking', "One hundred and five. It starts lower, but its line climbs faster. We'll take the first auto."),
    ('n3', 'shunya', 'kind', "For a short ride, the second one is cheaper. The two lines meet at six kilometres."),
    ('r1', 'babloo', 'happy', "I can see the big wheel already, in my head!"),
    ('r2', 'gilli', 'curious', "And what if we stop for a samosa on the way?"),
    ('r3', 'noor', 'smug', "Then our money stops too, Gilli. Seven kilometres, and not a rupee more."),
])
PL = lambda **k: ('plane', dict(dict(xr=(0, 7), yr=(0, 100), ystep=20, xname='kilometres', yname='rupees'), **k))
FN = lambda x: 30 + 10 * x
AUTO = ('auto', 760, 1600, 1.0)
scene(EP, 'open', ['a1', 'a2'], 'noor babloo', 'lane', music='playful', props=[AUTO], at={'noor': 170, 'babloo': 410}, sfx=[(0.3, 'scooter')])
scene(EP, 'halfway', ['a3'], 'gilli noor', 'lane')
cliffhanger(EP, ['c1'], 'noor babloo', 'lane')
scene(EP, 'corner', ['m1', 'm2', 'm3'], 'babloo gilli noor', 'lane', reel=False)
teach(EP, 't1s', ['t1'], [('t1', 0.25, PL(), None), ('t1', 0.5, PL(pts=[(0, 30)]), '0 km : ₹30'), ('t1', 0.85, PL(pts=[(0, 30), (1, 40)]), '1 km : ₹40')], 'shunya')
sum_(EP, 1, 'q1', '₹30 to start, ₹10 for each km. What is the fare for 2 km?', ['₹40', '₹50', '₹60'], 1, pic=['30', '+', '10', '×', '2', '=', '?'])
teach(EP, 'w1s', ['w1', 't2'], [('w1', 0.0, PL(pts=[(0, 30), (1, 40), (2, 50)]), '30 + 20 = 50'), ('t2', 0.1, PL(pts=[(0, 30), (1, 40), (2, 50)], fn=FN), 'fare = 30 + 10 × km')], 'babloo shunya')
sum_(EP, 2, 'q2', 'Follow the line to 5 km. What is the fare?', ['₹50', '₹80', '₹150'], 1, pic=['30', '+', '10', '×', '5', '=', '?'])
teach(EP, 'w2s', ['w2', 't3'], [('w2', 0.0, PL(fn=FN, drop=(5, 80)), '5 km : ₹80')], 'noor gilli')
sum_(EP, 3, 'q3', 'They have ₹100. How many km can they go?', ['7 km', '10 km', '13 km'], 0, pic=['30', '+', '10', '×', '?', '=', '100'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, PL(fn=FN, drop=(7, 100)), '100 − 30 = 70'), ('w3', 0.6, None, '70 ÷ 10 = 7 km')], 'noor shunya')
scene(EP, 'warm', ['r1', 'r2', 'r3'], 'babloo gilli noor', 'lane', reel=False)
scene(EP, 'second', ['n1', 'n2'], 'noor babloo', 'lane', props=[AUTO], at={'noor': 170, 'babloo': 410}, reel=False, sfx=[(0.3, 'scooter')])
sum_(EP, 0, 'q4', '₹0 to start, ₹15 for each km. What is the fare for 7 km?', ['₹100', '₹105', '₹115'], 1, pic=['7', '×', '15', '=', '?'], reel=False)
teach(EP, 'w4s', ['w4', 'n3'], [('w4', 0.0, PL(yr=(0, 120), fn=lambda x: 15 * x, drop=(7, 105)), '7 × 15 = 105'), ('n3', 0.4, ('words', dict(rows=['30 + 10 × 6 = 90', '15 × 6 = 90'])), 'same at 6 km')], 'noor shunya', reel=False)
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'babloo noor shunya', 'lane', props=[('bigwheel', 540, 820, 0.9)])
