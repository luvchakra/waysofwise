"""The Ways of Money, Intermediate, Episode 6: Who Pays for the Road? (taxes, the bill, things everybody shares).
Sums: a 100 rupee toy with 5 percent GST = 105 (toys are taxed at 5 percent since September 2025). The bill shows it."""
from mon.lesson import *

EP = episode('mon16', 'Who Pays for the Road?', "Psst! You bought a bit of this road.",
             'Taxes are small shares that everybody pays, for things that everybody uses.',
             [('Class 9 Social Science', 'Personal finance: taxes'), ('Class 8 Maths', 'percentages: GST on a bill')])
lines(EP, [
    ('a1', 'narrator', '!kind', "There was a hole in the colony road. It was so big, the frogs had started a swimming club."),
    ('a2', 'kulfi', '!shock', "Oh no! My wheel is stuck! My kulfis are melting!"),
    ('a3', 'monty', 'worried', "Somebody should fix this road."),
    ('a4', 'narrator', 'curious', "And on Monday, somebody did. A roller came, and six workers, and a mountain of hot black tar."),
    ('a5', 'monty', '!surprised', "Wow! Who's paying for all this? Is there a very, very rich man?"),
    ('a6', 'narrator', '!tense', "Nobody in the colony had seen him. So who was this secret rich man? Monty decided to catch him."),
    ('i1', 'ira', '!curious', "Today's riddle. Everyone uses it. No one owns it. Everyone pays for it, and most people never notice. What is it?"),
    ('c1', 'chavanni', '!smug', "A secret rich man! Ooh, I've met him. He's about this tall, he has curly hair, and he hates brushing his teeth."),
    ('b1', 'monty', '!shock', "That's me!"),
    ('c2', 'chavanni', 'kind', "Look at the bill for your new car. The toy is a hundred rupees. Now read the tiny line below it."),
    ('b2', 'monty', 'thinking', "G, S, T. Five rupees. I paid a hundred and five!"),
    ('c3', 'chavanni', 'sure', "That little five is a tax. The shop sends it to the government. When grown-ups earn enough, they also pay a tax on what they earn."),
    ('b3', 'ira', 'question', "And where does it all go?"),
    ('c4', 'chavanni', 'proud', "Into one very big pot. Out of it come roads, schools, street lights, hospitals, and trains."),
    ('b4', 'monty', '!wonder', "So my five rupees bought a tiny bit of the road?"),
    ('c5', 'chavanni', '!joy', "About as big as your thumb! Put a crore of thumbs together, and a road can reach the next city."),
    ('n1', 'narrator', 'curious', "The next day at the toy shop, the shopkeeper leaned over and whispered. No bill, no tax. Five rupees less, just for you."),
    ('b5', 'monty', '!sure', "No, thank you, uncle. Bill, please. I'm building a road!"),
    ('p1', 'papa', '!proud', "Well said, Monty. When there's no bill, that five rupees never reaches the pot."),
    ('n2', 'narrator', 'happy', "On the way home, two big boys were throwing stones at the new street light."),
    ('b6', 'monty', '!upset', "Hey! Stop! That's mine! And his! And... yours too!"),
    ('b7', 'ira', '!joy', "Monty found the rich man. It's all of us."),
    ('h1', 'narrator', '!kind', "Little one, when you see a bench in a park, or a light on a dark street, you can smile at it. A little bit of it is yours. So take care of it, the way you take care of your own toys."),
    ('w1', 'chavanni', 'kind', "Money Words! Tax: a share people pay for things everyone uses. G, S, T: a tax added when you buy. Public: for everybody."),
    ('t1', 'ira', '!excited', "On your next walk, count five things that belong to everybody. And find the G, S, T line on a bill at home!"),
    ('z1', 'chavanni', 'sure', "Many small shares make one long road."),
])
scene(EP, 'hole', ['a1', 'a2', 'a3'], 'monty kulfi', 'road', hole=1.0, music='playful', hold={'kulfi': 'kulfi'}, at={'monty': 250, 'kulfi': 480})
scene(EP, 'fixed', ['a4', 'a5'], 'monty ira', 'road', hold={'ira': 'diary'}, chalk=False)
cliffhanger(EP, ['a6'], 'monty', 'road')
paheli(EP, 'i1', ['Everyone uses it.', 'No one owns it.', 'Everyone pays.', 'What is it?'])
wakes(EP, 'c1')
scene(EP, 'me', ['b1'], 'chavanni monty', post=0.2, reel=False)
teach(EP, 'gst', ['c2', 'b2', 'c3'], [('c2', 'hundred rupees', ('bill', dict(title='TOY SHOP BILL', rows=[('Toy car', '100')], total=('You pay', '...'))), None), ('c2', 'tiny line', ('bill', dict(title='TOY SHOP BILL', rows=[('Toy car', '100'), ('GST 5%', '5', '#c0392b')], total=('You pay', '105'), shown=1)), None),
      ('b2', 'a hundred and five', None, '100 + 5 = 105'), ('c3', 'sends it', ('row', dict(items=[(('coin', dict(val='5')), 'your 5'), (('shop', dict(text='TOYS')), 'shop'), (('sarkar', dict(text='GOVT')), 'government')], op='→')), 'A tax')], music='wise')
teach(EP, 'pot', ['b3', 'c4'], [('b3', 0.0, ('row', dict(items=[(('sarkar', dict(text='GOVT')), 'one big pot')])), None), ('c4', 'roads', ('row', dict(items=[('road', 'roads'), ('school', 'schools'), ('lamp', 'lights'), ('clinic', 'hospitals')])), None, 4.0), ('c4', 'trains', None, 'For everybody')], who='chavanni ira')
teach(EP, 'thumb', ['b4', 'c5'], [('b4', 0.0, ('many', dict(icon=('coin', dict(val='5')), n=1)), None), ('c5', 'a crore', ('many', dict(icon=('coin', dict(val='5')), n=30, per=10)), 'Many small shares'), ('c5', 'a road can', ('row', dict(items=[('road', 'one long road')])), None)])
scene(EP, 'nobill', ['n1', 'b5', 'p1'], 'cobbler monty papa', 'toyshop', sign='TOYS', music='twist')
scene(EP, 'light', ['n2', 'b6', 'b7'], 'monty ira', 'road', tod='sunset', music='finale')
finish(EP, 'h1', ('w1', [('TAX', 'a share for things everyone uses'), ('GST', 'a tax added when you buy'), ('PUBLIC', 'for everybody')]), 't1', 'z1', heart_hold={'monty': 'car'})
