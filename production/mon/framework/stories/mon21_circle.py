"""The Ways of Money, Advanced, Episode 1: Where Did My Hundred Rupees Go? (the circular flow of income: one person's
spending is the next person's earning). One 100 rupee note is paid three times in a day (kulfi, mangoes, lunch): 3 x 100 = 300 rupees of work;
the pocket money that brings it home is a gift, so it is not counted."""
from mon.lesson import *

EP = episode('mon21', 'Where Did My Hundred Rupees Go?', "I spent it in the morning. It came home for dinner!",
             'What you spend is what somebody else earns. Money goes round and round, and work gets done.',
             [('Class 12 Economics', 'National Income: the circular flow'), ('Class 10 Economics', 'Money and Credit')])
lines(EP, [
    ('a1', 'narrator', '!kind', "Monty had a favourite hundred rupee note. Its number ended in two five, two five. He called it Lucky."),
    ('a2', 'monty', '!sad', "Goodbye, Lucky. I need a mango kulfi party for my team."),
    ('a3', 'kulfi', '!happy', "Five small kulfis! Thank you, Monty."),
    ('a4', 'narrator', 'curious', "That was at ten in the morning. At seven in the evening, Mumma opened her purse, and gave Monty his pocket money."),
    ('a5', 'monty', '!shock', "Two five, two five! It's Lucky! Mumma, how did you get my note?"),
    ('a6', 'narrator', '!tense', "He'd spent it nine hours ago, on the other side of the haat. So how did it find its way home?"),
    ('i1', 'ira', '!curious', "Today's riddle. A hundred rupee note went out in the morning and came home at night. How many people did it help on the way?"),
    ('c1', 'chavanni', '!joy', "A travelling note! Oh, I miss those days. I once crossed the whole city in one afternoon. Come, let's follow Lucky!"),
    ('c2', 'chavanni', 'curious', "You gave it to Kulfi Wala Bhaiya. And what did he need, to make more kulfi?"),
    ('k1', 'kulfi', 'happy', "Mangoes! I went straight to Gopal's cart."),
    ('g1', 'gopal', 'happy', "And I was hungry! I bought my lunch from your mother's kitchen."),
    ('b1', 'ira', '!surprised', "And Mumma gave it to Monty. It went all the way round!"),
    ('c3', 'chavanni', 'sure', "Every time it moved, somebody got paid, and somebody got what they needed. What you spend is what another person earns."),
    ('b2', 'monty', 'thinking', "So one note did three hundred rupees of work?"),
    ('c4', 'chavanni', '!proud', "In one day! That's why the whole country counts money as it moves. All the things made and sold in a year. It's called G, D, P."),
    ('b3', 'monty', '!worried', "What if I had kept Lucky under my pillow?"),
    ('c5', 'chavanni', 'small', "Then no kulfi for your team. No mangoes sold. No lunch for Gopal. When everyone stops spending at once, everyone earns less."),
    ('b4', 'ira', 'question', "Then should we never save?"),
    ('c6', 'chavanni', 'kind', "Save, of course! But save in a bank, not under a pillow. The bank lends it out, and it keeps on moving."),
    ('n1', 'narrator', '!happy', "The next Sunday, Monty took Lucky back to the haat. This time, he was smiling."),
    ('b5', 'monty', '!joy', "Go on, Lucky! Help three more people. And come home for dinner!"),
    ('h1', 'narrator', '!kind', "Little one, when you buy a clay lamp from an old potter, you aren't only buying a lamp. You're cooking his dinner, and he's paying for somebody's school bag. We're all holding the same note, one after another."),
    ('w1', 'chavanni', 'kind', "Money Words! Income: money you earn. Spending: money that becomes someone's income. G, D, P: everything a country makes in a year."),
    ('t1', 'ira', '!excited', "Pick one thing you bought this week. Draw a circle, and write who got paid, and what they might buy next. How far can you go?"),
    ('z1', 'chavanni', 'sure', "Money is like a river. It helps the most when it flows."),
])
scene(EP, 'lucky', ['a1', 'a2', 'a3'], 'monty kulfi', 'haat', hold={'monty': 'note100', 'kulfi': 'kulfi'}, music='playful')
scene(EP, 'purse', ['a4', 'a5'], 'monty mumma', 'kitchen', hold={'mumma': 'note100'}, tiffins=8)
cliffhanger(EP, ['a6'], 'monty', tod='night', hold={'monty': 'note100'})
paheli(EP, 'i1', ['One note went out', 'and came home.', 'How many people', 'did it help?'])
wakes(EP, 'c1')
F = lambda n: ('face', dict(name=n))
N = [(F('monty'), 'Monty'), (F('kulfi'), 'Kulfi Wala'), (F('gopal'), 'Gopal'), (F('mumma'), 'Mumma')]
scene(EP, 'mango', ['c2', 'k1'], 'chavanni kulfi', 'haat', hold={'kulfi': 'kulfi'})
scene(EP, 'lunch', ['g1'], 'gopal', 'haat', hold={'gopal': 'tiffin'}, reel=False)
teach(EP, 'round', ['b1', 'c3', 'b2'], [('b1', 0.0, ('flow', dict(nodes=N)), None, 4.0), ('b2', 'three hundred', None, '3 x 100 = 300')], who='chavanni monty ira', music='wise')
teach(EP, 'gdp', ['c4'], [('c4', 'whole country', ('row', dict(items=[('kulfi', 'food'), (('shop', {}), 'shops'), ('car', 'things'), ('road', 'roads')], op='+')), None, 4.0), ('c4', 'G, D, P', None, 'All in a year = GDP')])
teach(EP, 'pillow', ['b3', 'c5'], [('b3', 0.2, ('row', dict(items=[(('note', {}), 'under the pillow')])), None), ('c5', 'no kulfi', ('row', dict(items=[('kulfi', 'no party'), ('cart', 'no sale'), ('tiffin', 'no lunch')])), None, 4.0), ('c5', 'everyone earns', None, 'Everyone earns less')])
teach(EP, 'bank', ['b4', 'c6'], [('c6', 0.0, ('flow', dict(nodes=[(F('ira'), 'you save'), ('bank', 'bank lends'), ('cart', 'a shop grows'), (F('gopal'), 'someone earns')])), None, 4.0)], who='chavanni ira', reel=False)
scene(EP, 'again', ['n1', 'b5'], 'monty ira', 'haat', hold={'monty': 'note100'}, music='finale', jump='monty')
finish(EP, 'h1', ('w1', [('INCOME', 'money you earn'), ('SPENDING', "becomes someone's income"), ('GDP', 'all a country makes in a year')]), 't1', 'z1', heart_hold={'monty': 'note100'})
