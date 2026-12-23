"""The Ways of Money, Advanced, Episode 9: Mumma's Tiffin Grows Up (raising money for a business: own money, loan, a share;
profit and loss are shared). Sums: 40,000 needed = 30,000 Mumma + 10,000 Gopal, so a quarter is his; profit 8,000 gives
him 2,000; a bad month with 4,000 gives him 1,000. A share can also lose value (said in the story)."""
from mon.lesson import *

EP = episode('mon29', "Mumma's Tiffin Grows Up", "He gave ten thousand. Now one tiffin in four is his!",
             'A share means you own a part: a part of the profit, and a part of the risk.',
             [('Class 11 Business Studies', 'Forms of business: partnership and shares'), ('Class 12 Business Studies', 'Raising money')])
lines(EP, [
    ('a1', 'narrator', '!kind', "Eight tiffins had become twenty. Twenty had become forty. There were tiffins on the chairs. There was a tiffin in Papa's shoe."),
    ('a2', 'papa', '!shock', "I put my foot in the dal!"),
    ('a3', 'mumma', '!excited', "It's time. There's a small shop on the corner. Two stoves, a big window. I need forty thousand rupees. I've saved thirty."),
    ('a4', 'gopal', '!happy', "Didi, I have ten thousand. Take it. I don't want interest. I want... a piece of the kitchen!"),
    ('a5', 'narrator', '!tense', "A piece of the kitchen? Which piece? The stove? The window? Mumma put down her spoon. If she said yes, it would never be only hers again."),
    ('i1', 'ira', '!curious', "Today's riddle. The shop needs forty thousand. Gopal Bhaiya gives ten. What part of the shop is his?"),
    ('c1', 'chavanni', '!joy', "A shop! With a window! I was there when you were cooking eight tiffins, and burning two. Sit, sit. Let's cut this kitchen like a pizza."),
    ('b1', 'ira', 'thinking', "Ten out of forty. That's one part in four. A quarter!"),
    ('c2', 'chavanni', 'sure', "So Mumma owns three parts, and Gopal owns one. That part is called a share. He's a partner now."),
    ('b2', 'monty', 'question', "So he gets a quarter of the parathas?"),
    ('c3', 'chavanni', 'happy', "A quarter of the profit! If the shop makes eight thousand in a month, how much is his?"),
    ('b3', 'monty', '!excited', "Two thousand! And six for Mumma!"),
    ('c4', 'chavanni', 'small', "And in a bad month, with only four thousand?"),
    ('b4', 'ira', 'worried', "Then he gets only one thousand. And if there's no profit, nothing at all."),
    ('c5', 'chavanni', 'sure', "That's the difference. A loan must be paid back, rain or shine. A partner shares the sunshine, and the rain too."),
    ('b5', 'monty', '!curious', "Do big companies do this?"),
    ('c6', 'chavanni', '!wonder', "They cut themselves into crores of tiny shares! People buy and sell them in the share market. Prices go up, and prices go down. Nobody can promise which."),
    ('m1', 'mumma', '!kind', "Gopal, we'll write it all on paper. Who gives what, who gets what, and what we'll do if we disagree. Friends should write things down. That's how they stay friends."),
    ('n1', 'narrator', '!happy', "The shop opened on a Monday. In the first week, it rained and rained, and hardly anyone came. Mumma was worried. But Gopal wasn't."),
    ('g1', 'gopal', '!proud', "It's my kitchen too, Didi! I told everyone at the haat. A tiffin with every kilo of mangoes!"),
    ('b6', 'ira', '!joy', "Look at the line! It goes all the way to the bus stop!"),
    ('m2', 'mumma', '!joy', "Papa! Put your shoes on, and come and help. And check them first!"),
    ('h1', 'narrator', '!kind', "Little one, some dreams are too big for one pair of hands. It's all right to share them. Choose someone who will stay when it rains, and you'll have a partner, and a friend."),
    ('w1', 'chavanni', 'kind', "Money Words! Share: a part of a business you own. Partner: someone who shares profit and loss. Capital: money to start or grow a business."),
    ('t1', 'ira', '!excited', "Plan a stall with a friend. Who puts in how much? Draw it as a pizza, and cut the profit the same way. Fair?"),
    ('z1', 'chavanni', 'sure', "Share the work, share the risk, share the laddoos."),
])
scene(EP, 'forty', ['a1', 'a2'], 'papa monty', 'kitchen', hold={'monty': 'tiffin'}, music='playful', tiffins=8)
scene(EP, 'piece', ['a3', 'a4'], 'mumma gopal', 'kitchen', hold={'gopal': 'notes'}, tiffins=8)
cliffhanger(EP, ['a5'], 'mumma', 'kitchen', hold={'mumma': 'tiffin'}, tiffins=8)
paheli(EP, 'i1', ['Shop: 40,000.', 'Gopal gives 10,000.', 'What part', 'is his?'])
wakes(EP, 'c1')
F = lambda n: ('face', dict(name=n))
teach(EP, 'quarter', ['b1', 'c2'], [('b1', 0.0, ('hundred', dict(parts=[('Mumma', 75, '#ffab5e'), ('Gopal', 25, '#9cf08a')])), '10,000 out of 40,000 = 1/4', 1.8), ('c2', 'a share', None, 'One part in four = his share')], who='chavanni ira', music='wise')
teach(EP, 'profit', ['b2', 'c3', 'b3', 'c4', 'b4'], [('b2', 0.0, ('row', dict(items=[(F('mumma'), '3 parts'), (F('gopal'), '1 part')], op='+')), None), ('b3', 0.0, ('bars', dict(vals=[6000, 2000], names=['Mumma', 'Gopal'], cols=['#ffab5e', '#9cf08a'], top=8000, note='a good month: 8,000')), '8,000 ÷ 4 = 2,000', 1.2), ('b4', 0.0, ('bars', dict(vals=[3000, 1000], names=['Mumma', 'Gopal'], cols=['#ffab5e', '#9cf08a'], top=8000, note='a bad month: 4,000')), '4,000 ÷ 4 = 1,000', 1.2)], who='chavanni monty ira')
teach(EP, 'rain', ['c5'], [('c5', 0.0, ('versus', dict(left=('LOAN', 'bank', ('pay it back', 'every month')), right=('SHARE', F('gopal'), ('share profit', 'and loss')))), None, 5.0)])
teach(EP, 'market', ['b5', 'c6'], [('c6', 0.0, ('bars', dict(vals=[100, 130, 90, 150, 120], names=['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], note='price of one share, made up')), None, 5.0), ('c6', 'Nobody can', None, 'Up and down. No promises!')], who='chavanni monty', reel=False)
scene(EP, 'paper', ['m1'], 'mumma gopal', 'kitchen', hold={'mumma': 'bill'}, reel=False)
SH = dict(sign="MUMMA'S TIFFIN", goods=('tiffin', 'rice', 'tiffin', 'samosa'), col='#d9643a')
scene(EP, 'open', ['n1', 'g1'], 'mumma gopal', 'shopfront', music='twist', **SH)
scene(EP, 'queue', ['b6', 'm2'], 'ira mumma monty', 'shopfront', hold={'monty': 'tiffin'}, music='finale', jump='monty', **SH)
finish(EP, 'h1', ('w1', [('SHARE', 'a part of a business you own'), ('PARTNER', 'shares profit and loss'), ('CAPITAL', 'money to start or grow')]), 't1', 'z1', heart_hold={'monty': 'tiffin'})
