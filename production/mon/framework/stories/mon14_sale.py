"""The Ways of Money, Intermediate, Episode 4: The Big Sale (percent off, prices raised before a sale, hurry signs).
Sums: 25 percent of 800 = 8 x 25 = 200; 800 - 200 = 600, last week's price; next door the same kite set costs 500."""
from mon.lesson import *

EP = episode('mon14', 'The Big Sale', "HURRY! LAST DAY! Er... wasn't it the last day yesterday?",
             'Percent means out of a hundred. Work out the real price, and ask if you needed it at all.',
             [('Class 8 Maths', 'percentages and discounts'), ('Class 10 Economics', 'Consumer Rights')])
lines(EP, [
    ('a1', 'narrator', '!excited', "The toy shop was shouting. Red signs! Loud music! Big sale! Twenty-five percent off!"),
    ('a2', 'monty', '!excited', "Ira, look! The big yellow robot! It was eight hundred. Now there's twenty-five percent off. And it's the last day!"),
    ('a3', 'ira', 'curious', "Wait. I saw this robot last week. I wrote down the price in my diary."),
    ('a4', 'monty', '!whine', "No time for diaries! Hurry, hurry, hurry!"),
    ('a5', 'narrator', '!tense', "Monty had saved for five months. His hand was on the money. But what was written in Ira's diary?"),
    ('i1', 'ira', '!curious', "Today's riddle. The robot says eight hundred rupees. Twenty-five percent off. What do you really pay?"),
    ('c1', 'chavanni', '!smug', "Hurry, hurry? When a sign tells you to run, sit down. That's what I say. I'm a coin. I'm very good at lying down."),
    ('c2', 'chavanni', 'kind', "Percent is a tiny word for out of a hundred. Twenty-five percent off means, for every hundred rupees, twenty-five come off."),
    ('b1', 'ira', 'thinking', "Eight hundred has eight hundreds. Eight times twenty-five is two hundred!"),
    ('b2', 'monty', '!joy', "So it's six hundred! I save two hundred rupees!"),
    ('c3', 'chavanni', 'curious', "Do you? Ira, open your diary."),
    ('b3', 'ira', '!shock', "Last Sunday. Yellow robot... six hundred rupees!"),
    ('b4', 'monty', '!shock', "It was six hundred before the sale?"),
    ('c4', 'chavanni', 'smug', "Somebody pushed the price up first. Then they pulled it down, with a big red sign. You'd save nothing at all!"),
    ('n1', 'narrator', 'curious', "Right next door was a quiet little shop. No music. No signs. And in the window sat the very same robot."),
    ('b5', 'monty', '!surprised', "Five hundred rupees! And nobody's even shouting!"),
    ('b6', 'ira', 'smug', "Maybe that's why."),
    ('c5', 'chavanni', 'sure', "Three questions beat any sale. What was the old price? What's the price next door? And did I want it before I saw the sign?"),
    ('b7', 'monty', 'thinking', "I wanted the robot since my birthday. So, yes, yes, and yes!"),
    ('n2', 'narrator', '!happy', "Monty took his robot home, with a hundred rupees still in his pocket. And the next morning..."),
    ('b8', 'monty', '!surprised', "Ira! The big shop has a new sign. Last day! Again!"),
    ('d1', 'dheeru', '!smug', "It's... been... the... last... day... since... I... was... an... egg."),
    ('h1', 'narrator', '!kind', "Little one, some signs are made to make your heart beat fast. That's all right. Take one slow breath, and do one small sum. A good price will still be good after you think."),
    ('w1', 'chavanni', 'kind', "Money Words! Percent: out of every hundred. Discount: money taken off the price. Compare: look at two prices before you pay."),
    ('t1', 'ira', '!excited', "Find something with a discount sticker. What was the old price? How much comes off? Check it on paper!"),
    ('z1', 'chavanni', 'sure', "The sign shouts. The sum whispers. Listen to the sum."),
])
scene(EP, 'shop', ['a1', 'a2'], 'monty ira', 'toyshop', sign='BIG SALE!', sub='25% OFF · LAST DAY!', music='playful', jump='monty')
scene(EP, 'wait', ['a3', 'a4'], 'ira monty', 'toyshop', sign='BIG SALE!', sub='25% OFF · LAST DAY!', hold={'ira': 'diary', 'monty': 'notes'})
cliffhanger(EP, ['a5'], 'monty ira', 'toyshop', sign='BIG SALE!', sub='25% OFF · LAST DAY!', hold={'monty': 'notes', 'ira': 'diary'})
paheli(EP, 'i1', ['Robot: 800.', '25% off.', 'What do you', 'really pay?'])
wakes(EP, 'c1')
teach(EP, 'percent', ['c2', 'b1', 'b2'], [('c2', 'out of a hundred', ('hundred', dict(parts=[('off', 25, '#ff9fb0'), ('you pay', 75, '#9cf08a')])), '25% = 25 out of 100'),
      ('b1', 'Eight times', ('words', dict(rows=['800 is 8 hundreds', '8 x 25 = 200 off', '800 - 200 = 600'])), None, 5.0), ('b2', 'six hundred', None, 'You pay 600')], who='chavanni monty ira', music='wise')
teach(EP, 'diary', ['c3', 'b3', 'b4', 'c4'], [('c3', 0.4, ('bars', dict(vals=[600], names=['last week'], top=800)), None), ('c4', 'pushed', ('bars', dict(vals=[600, 800], names=['last week', 'sign says'], top=800, shown=1)), None),
      ('c4', 'pulled', ('bars', dict(vals=[600, 800, 600], names=['last week', 'sign says', 'sale'], top=800, shown=2)), None), ('c4', 'save nothing', None, 'Saved: 0')], who='chavanni monty ira')
scene(EP, 'next', ['n1', 'b5', 'b6'], 'monty ira', 'toyshop', plain=True, music='reveal', hold={'ira': 'diary'})
teach(EP, 'three', ['c5'], [('c5', 0.25, ('words', dict(rows=['1. The old price?', '2. The price next door?', '3. Did I want it before?'], size=56)), None, 6.0)])
scene(EP, 'yes', ['b7'], 'monty ira', 'toyshop', plain=True, reel=False)
scene(EP, 'home', ['n2', 'b8'], 'monty ira', hold={'monty': 'note100'}, music='finale')
scene(EP, 'snail', ['d1'], 'dheeru')
finish(EP, 'h1', ('w1', [('PERCENT', 'out of every hundred'), ('DISCOUNT', 'money taken off the price'), ('COMPARE', 'look at two prices first')]), 't1', 'z1', heart_hold={'ira': 'diary'})
