"""The Ways of Money, Intermediate, Episode 5: Mumma's Profit and Loss (cost, selling price, profit, loss).
Sums: potatoes 250 + flour and oil 250 + table 100 = 600 for 60 samosas = 10 each; sold at 15. Day 1 (rain): 30 x 15 =
450, loss 150. Day 2: 60 x 15 = 900, profit 300. Both days: 300 - 150 = 150."""
from mon.lesson import *

EP = episode('mon15', "Mumma's Profit and Loss", "The money box is full! So why isn't Mumma smiling?",
             'Profit is what is left after you pay for everything. A bad day is a lesson, not the end.',
             [('Class 7 and 8 Maths', 'profit and loss'), ('Class 11 Business Studies', 'Small business')])
lines(EP, [
    ('a1', 'narrator', '!kind', "The school fair! Mumma made sixty samosas, and put up a table with a yellow cloth. And then, it began to rain."),
    ('a2', 'monty', '!excited', "Mumma, the money box is heavy! Four hundred and fifty rupees! We're rich!"),
    ('a3', 'mumma', '!sad', "Oh, Monty. We've lost money today."),
    ('a4', 'monty', '!shock', "Lost? But the box is full!"),
    ('a5', 'narrator', '!tense', "A box full of money, and Mumma says it's a loss. How can that be? And will she come back tomorrow?"),
    ('i1', 'ira', '!curious', "Today's riddle. Mumma spent six hundred rupees to make sixty samosas. What did one samosa cost her?"),
    ('c1', 'chavanni', '!curious', "A full box and a sad face? I know that story. The box only tells you half of it."),
    ('c2', 'chavanni', 'kind', "Before you sell anything, you spend. Potatoes. Flour and oil. The table at the fair. That's the cost."),
    ('b1', 'ira', 'thinking', "Two fifty, two fifty, and a hundred. Six hundred rupees! So each samosa cost ten."),
    ('c3', 'chavanni', 'sure', "And she sold each one for fifteen. Five rupees more. If it sells, that little five is her profit."),
    ('b2', 'monty', 'question', "But it rained. Only thirty people came."),
    ('b3', 'ira', 'sad', "Thirty samosas, fifteen rupees each. Four hundred and fifty came in. But six hundred went out."),
    ('c4', 'chavanni', 'small', "So she's a hundred and fifty short. When more goes out than comes in, that's a loss."),
    ('b4', 'monty', '!sad', "So the box was full, and we were still poorer. Is it over, Mumma?"),
    ('m1', 'mumma', '!kind', "Over? No, beta. Today taught me two things. Carry an umbrella. And make the chutney spicier."),
    ('n1', 'narrator', '!happy', "The next day, the sun came out. So did a big umbrella, just in case. And Ira painted a sign."),
    ('b5', 'monty', '!joy', "Hot, hot samosas! Fifteen rupees! Chutney so spicy, you'll dance!"),
    ('b6', 'ira', '!excited', "All sixty are gone! Nine hundred rupees!"),
    ('c5', 'chavanni', 'happy', "Now do the sum before you dance. Nine hundred came in. Six hundred went out."),
    ('b7', 'monty', '!proud', "Three hundred profit! Now we can say it. We're rich!"),
    ('b8', 'ira', 'smug', "Almost. Take away yesterday's hundred and fifty. For both days, we made a hundred and fifty."),
    ('m2', 'mumma', '!proud', "And one very good sign painter. She gets the last samosa."),
    ('h1', 'narrator', '!kind', "Little one, everyone who makes something has a rainy day. A loss doesn't mean you're bad at it. It means, look, learn, and come back with an umbrella."),
    ('w1', 'chavanni', 'kind', "Money Words! Cost: what you spend to make it. Profit: what is left after the cost. Loss: when the cost is bigger."),
    ('t1', 'ira', '!excited', "Plan a lemonade table. What will lemons, sugar and cups cost? What price will leave you a small profit?"),
    ('z1', 'chavanni', 'sure', "Don't count the box. Count what stays in it."),
])
C = [('Potatoes', '250'), ('Flour and oil', '250'), ('Table at the fair', '100')]
scene(EP, 'fair', ['a1', 'a2'], 'monty mumma', 'haat', tod='dusk', hold={'monty': 'tin', 'mumma': 'samosa'}, music='playful')
scene(EP, 'lost', ['a3', 'a4'], 'mumma monty', 'haat', tod='dusk', hold={'monty': 'tin'})
cliffhanger(EP, ['a5'], 'monty mumma', 'haat', tod='dusk', hold={'monty': 'tin'})
paheli(EP, 'i1', ['60 samosas', 'cost 600 to make.', 'What did one', 'samosa cost?'])
wakes(EP, 'c1')
teach(EP, 'cost', ['c2', 'b1', 'c3'], [('c2', 'Potatoes', ('bill', dict(title='To make 60 samosas', rows=C, total=('Cost', '600'))), None, 5.0), ('b1', 'each samosa', None, '600 ÷ 60 = 10 each'),
      ('c3', 'sold each', ('row', dict(items=[('samosa', 'costs 10'), ('samosa', 'sells for 15'), (('coin', dict(val='5')), 'profit 5')], op=['→', '='])), '15 - 10 = 5')], who='chavanni monty ira', music='wise')
teach(EP, 'loss', ['b2', 'b3', 'c4'], [('b2', 'Only thirty', ('many', dict(icon='samosa', n=10, cross=5, cap='Half of them sold')), None), ('b3', 'Four hundred', ('bars', dict(vals=[450, 600], names=['came in', 'went out'], cols=['#9cf08a', '#ff9fb0'])), '30 x 15 = 450'),
      ('c4', 'a loss', None, '600 - 450 = 150 loss')], who='chavanni monty ira')
scene(EP, 'over', ['b4', 'm1'], 'monty mumma', 'kitchen', hold={'mumma': 'samosa'})
scene(EP, 'sun', ['n1', 'b5'], 'monty mumma', 'haat', hold={'mumma': 'samosa'}, music='playful', jump='monty')
teach(EP, 'profit', ['b6', 'c5', 'b7'], [('b6', 'Nine hundred', ('bars', dict(vals=[900, 600], names=['came in', 'went out'], cols=['#9cf08a', '#ff9fb0'])), '60 x 15 = 900'), ('b7', 'Three hundred', None, '900 - 600 = 300 profit')], who='chavanni monty ira', music='finale')
teach(EP, 'both', ['b8'], [('b8', 0.1, ('words', dict(rows=['Rainy day: - 150', 'Sunny day: + 300', 'Both days: + 150'], cols=['#ff9fb0', '#9cf08a', '#ffd34a'])), None, 4.0)], who='monty ira', reel=False)
scene(EP, 'last', ['m2'], 'mumma ira', 'haat', hold={'mumma': 'samosa'}, reel=False)
finish(EP, 'h1', ('w1', [('COST', 'what you spend to make it'), ('PROFIT', 'what is left after the cost'), ('LOSS', 'when the cost is bigger')]), 't1', 'z1', heart_hold={'monty': 'samosa'})
