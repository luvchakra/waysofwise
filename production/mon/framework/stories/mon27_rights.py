"""The Ways of Money, Advanced, Episode 7: Know Your Rights at the Shop (MRP, expiry date, bill, warranty, complaint).
India's National Consumer Helpline is 1915. A packed thing may not be sold above its printed maximum retail price.
The shopkeeper never speaks; the narrator tells what he says."""
from mon.lesson import *

EP = episode('mon27', 'Know Your Rights at the Shop', "He charged me twenty-five. The bottle says twenty!",
             'Check the price, check the date, and always keep the bill.',
             [('Class 10 Economics', 'Consumer Rights'), ('Class 7 Social Science', 'Understanding Markets')])
lines(EP, [
    ('a1', 'narrator', '!happy', "Monty's torch was the best torch in the world. It was red. It had three lights. It lasted exactly one night."),
    ('a2', 'monty', '!sad', "Click. Click, click. It's dead! I saved for four weeks for this!"),
    ('a3', 'narrator', 'small', "Back at the shop, the shopkeeper didn't even look up. Sold is sold, he said. No return."),
    ('a4', 'ira', '!upset', "And he took twenty-five rupees for this water. It says twenty, right here!"),
    ('a5', 'narrator', '!tense', "He was big, and they were small. He had a whole shop, and they had one dead torch. Who would ever listen to two children?"),
    ('i1', 'ira', '!curious', "Today's riddle. It's thin as a leaf, and people throw it away. But it can make a big shopkeeper listen. What is it?"),
    ('c1', 'chavanni', '!proud', "Sold is sold? Ha! I've heard that one since before your Papa was born. Children, you have something stronger than a loud voice. You have rights!"),
    ('c2', 'chavanni', 'curious', "First, turn the bottle around. See the letters? M, R, P."),
    ('b1', 'ira', 'sure', "Maximum retail price. The most he can ask!"),
    ('c3', 'chavanni', 'sure', "Less, he may ask. More, he may not. That's the law, for every packed thing in India."),
    ('b2', 'monty', 'question', "And these tiny numbers?"),
    ('c4', 'chavanni', 'kind', "The date. Best before! Always look, for milk, for medicine, for biscuits. Old things can make you sick."),
    ('b3', 'monty', '!worried', "But my torch doesn't have a best before."),
    ('c5', 'chavanni', 'smug', "No. It has something better. What did he give you with it?"),
    ('b4', 'ira', '!joy', "The bill! It says, six months warranty!"),
    ('c6', 'chavanni', 'happy', "A bill is a shop's promise on paper. Without it, it's your word against his. With it, he has to listen."),
    ('n1', 'narrator', '!tense', "So back they went. Mumma came too, but she only stood behind them. Ira put the bill on the counter. She didn't shout."),
    ('b5', 'ira', '!sure', "Uncle, this torch has a six month warranty. Please repair it, or change it. And the water is twenty rupees, not twenty-five."),
    ('n2', 'narrator', 'smug', "The shopkeeper looked at the bill. He looked at the bottle. He began to say, sold is sold..."),
    ('m1', 'mumma', '!kind', "There's also a helpline, bhaiya. One, nine, one, five. The National Consumer Helpline. They're very polite. Shall we ask them together?"),
    ('n3', 'narrator', '!happy', "And do you know what happened? A new torch came out of the box. And five rupees came out of the drawer."),
    ('b6', 'monty', '!joy', "Three lights! It works! And Uncle, thank you. We'll come again."),
    ('h1', 'narrator', '!kind', "Little one, you don't have to be big to be right. You don't have to be loud either. Know what's fair, keep your proof, and say it kindly. A quiet voice with the truth in it goes a long way."),
    ('w1', 'chavanni', 'kind', "Money Words! M, R, P: the most a shop can charge. Warranty: a promise to repair or replace. Consumer: anyone who buys. That's you!"),
    ('t1', 'ira', '!excited', "Be a label detective! Pick three packets at home. Find the M, R, P, and the best before date on each. Is anything too old?"),
    ('z1', 'chavanni', 'sure', "Keep the bill. It's small, but it remembers."),
])
scene(EP, 'dead', ['a1', 'a2'], 'monty ira', tod='night', hold={'monty': 'torch_dead'}, music='playful')
scene(EP, 'sold', ['a3', 'a4'], 'cobbler ira monty', 'toyshop', plain=True, sign='TOYS & MORE', hold={'ira': 'water', 'monty': 'torch_dead'})
cliffhanger(EP, ['a5'], 'monty ira', 'toyshop', plain=True, sign='TOYS & MORE', hold={'monty': 'torch_dead', 'ira': 'water'})
paheli(EP, 'i1', ['Thin as a leaf,', 'often thrown away.', 'It makes a big', 'shopkeeper listen.'], reel=False)
wakes(EP, 'c1')
teach(EP, 'mrp', ['c2', 'b1', 'c3'], [('c2', 0.1, ('row', dict(items=[('water', 'MRP ₹20'), (('big', dict(txt='₹25', col='#ff9fb0')), 'he asked')])), None), ('b1', 0.0, None, 'MRP = the most he can ask'), ('c3', 'the law', None, '25 - 20 = 5 to give back')], who='chavanni ira', music='wise')
teach(EP, 'date', ['b2', 'c4'], [('c4', 0.2, ('row', dict(items=[('milk', 'milk'), ('medicine', 'medicine'), ('toffee', 'sweets')])), 'Best before: check it', 5.0)], who='chavanni monty', reel=False)
teach(EP, 'bill', ['b3', 'c5', 'b4', 'c6'], [('b3', 0.0, ('row', dict(items=[(('torch', dict(broken=True)), 'dead in one night')])), None), ('b4', 0.1, ('bill', dict(title='TOYS & MORE', rows=[('Torch', '240'), ('Warranty', '6 months')], total=('Paid', '240'))), None), ('c6', 0.4, None, 'The bill is your proof')], who='chavanni monty ira')
scene(EP, 'counter', ['n1', 'b5'], 'cobbler ira mumma', 'toyshop', plain=True, sign='TOYS & MORE', hold={'ira': 'bill'}, music='twist')
scene(EP, 'polite', ['n2', 'm1'], 'cobbler mumma', 'toyshop', plain=True, sign='TOYS & MORE', hold={'mumma': 'phone'})
scene(EP, 'works', ['n3', 'b6'], 'cobbler monty ira', 'toyshop', plain=True, sign='TOYS & MORE', hold={'monty': 'torch', 'ira': 'coin10'}, music='finale', jump='monty')
finish(EP, 'h1', ('w1', [('MRP', 'the most a shop can charge'), ('WARRANTY', 'a promise to repair or replace'), ('CONSUMER', 'anyone who buys: you!')]), 't1', 'z1', heart_hold={'monty': 'torch'})
