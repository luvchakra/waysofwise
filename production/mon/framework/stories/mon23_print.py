"""The Ways of Money, Advanced, Episode 3: Why Can't We Just Print More? (more money chasing the same things only pushes
prices up; the Reserve Bank; Zimbabwe's hundred trillion dollar note, 2009). Game: 5 children, 5 laddoos; 10 Monty-money
each -> 10 a laddoo; 100 each -> 100 a laddoo."""
from mon.lesson import *

EP = episode('mon23', "Why Can't We Just Print More?", "Everyone's a millionaire! And nobody can buy a laddoo.",
             'More notes do not make more laddoos. Real wealth is the things we make and do.',
             [('Class 12 Economics', 'Money and Banking: the central bank'), ('Class 10 Economics', 'Money and Credit')])
lines(EP, [
    ('a1', 'narrator', '!happy', "Monty had solved every problem in the world. He'd done it with crayons."),
    ('a2', 'monty', '!excited', "Monty-money! I made it myself! If everybody had more money, nobody would be poor. Why doesn't the government just print more?"),
    ('a3', 'ira', 'thinking', "That's... actually a very good question."),
    ('a4', 'monty', '!proud', "I'll prove it! Tomorrow, every child in the park gets Monty-money. Lots and lots!"),
    ('a5', 'narrator', '!tense', "Five children. Five laddoos. And one big bag of crayon money. What could possibly go wrong?"),
    ('i1', 'ira', '!curious', "Today's riddle. There are five laddoos. Everyone gets ten times more money. How many laddoos are there now?"),
    ('c1', 'chavanni', '!joy', "Print more! Kings tried it. Whole countries tried it. Now Monty will try it. Quick, somebody bring me a good seat!"),
    ('n1', 'narrator', 'kind', "Round one. Each child gets ten Monty-money. The laddoos are sold to whoever pays the most."),
    ('b1', 'ira', 'happy', "Everyone paid ten. One laddoo each. Easy!"),
    ('b2', 'monty', '!excited', "Round two! A hundred each! Now we're all ten times richer!"),
    ('n2', 'narrator', '!excited', "Twenty! Shouted one. Fifty! Shouted another. Ninety! A hundred!"),
    ('b3', 'ira', 'surprised', "A hundred Monty-money for one laddoo. And everybody still got just one."),
    ('b4', 'monty', '!shock', "But we had ten times more money!"),
    ('c2', 'chavanni', 'sure', "And the very same five laddoos. When there's more money, but not more things, prices simply climb up to meet it."),
    ('c3', 'chavanni', 'kind', "It really happened. In Zimbabwe, they printed so much that they made a note for one hundred trillion dollars. It could hardly buy a week's bus rides."),
    ('b5', 'monty', '!wonder', "A hundred trillion! And you couldn't even buy a bicycle?"),
    ('c4', 'chavanni', 'sure', "That's why our Reserve Bank is so careful. It tries to have enough new money for the new things we make. Not much more, and not much less."),
    ('b6', 'ira', 'thinking', "So to be richer, we don't need more notes. We need more laddoos!"),
    ('c5', 'chavanni', '!joy', "More laddoos, more schools, more doctors, more bicycles. That's real wealth, Ira. Money only helps us share it."),
    ('n3', 'narrator', '!happy', "So for round three, Monty didn't bring any money at all. He brought Mumma, a big bowl, and a lot of flour."),
    ('m1', 'mumma', '!happy', "Twenty laddoos! Who's hungry?"),
    ('b7', 'monty', '!proud', "I made more of the right thing this time."),
    ('h1', 'narrator', '!kind', "Little one, a drawing of a mango won't fill your tummy, and a pile of paper won't either. What makes a home rich is what the hands in it can make. Yours are learning, every day."),
    ('w1', 'chavanni', 'kind', "Money Words! Central bank: the bank that makes a country's notes. Hyperinflation: prices rising terribly fast. Wealth: the useful things we have and make."),
    ('t1', 'ira', '!excited', "Play the laddoo game with friends and paper money. Play once with ten each, and once with a hundred each. What happens to the price?"),
    ('z1', 'chavanni', 'sure', "Don't print more notes. Make more laddoos."),
])
scene(EP, 'crayon', ['a1', 'a2'], 'monty ira', hold={'monty': 'monty_money'}, music='playful', jump='monty')
scene(EP, 'prove', ['a3', 'a4'], 'ira monty', hold={'monty': 'monty_money'}, reel=False)
cliffhanger(EP, ['a5'], 'monty ira', 'park', hold={'monty': 'monty_money', 'ira': 'laddoo'})
paheli(EP, 'i1', ['Five laddoos.', 'Ten times more', 'money for all.', 'How many laddoos?'])
wakes(EP, 'c1')
MM = lambda v: ('note', dict(val=v, sym='M', col='#ffb3d1'))
teach(EP, 'one', ['n1', 'b1'], [('n1', 'ten', ('row', dict(items=[(MM('10'), 'each child has'), ('laddoos', '5 laddoos')])), None), ('b1', 'paid ten', None, '1 laddoo = 10')], who='monty ira', music='wise')
scene(EP, 'shout', ['b2', 'n2'], 'monty ira', 'park', hold={'monty': 'monty_money'}, music='playful', jump='monty')
teach(EP, 'two', ['b3', 'b4', 'c2'], [('b3', 0.0, ('row', dict(items=[(MM('100'), 'each child has'), ('laddoos', '5 laddoos')])), '1 laddoo = 100'), ('c2', 'more money', ('bars', dict(vals=[10, 100], names=['round 1', 'round 2'], pre='', note='the price of one laddoo')), None), ('c2', 'prices', None, 'Same laddoos, higher price')], who='chavanni monty ira')
teach(EP, 'zim', ['c3', 'b5'], [('c3', 'Zimbabwe', ('row', dict(items=[(('note', dict(val='100 T', sym='$', col='#9fcf8a')), 'one note, 2009')])), None), ('c3', 'one hundred', None, '100,000,000,000,000')], reel=False)
teach(EP, 'rbi', ['c4'], [('c4', 'Reserve Bank', ('row', dict(items=[(('sarkar', dict(text='RBI')), 'Reserve Bank'), ('press', 'new notes'), ('laddoos', 'new things')], op=['→', '='])), None, 3.0), ('c4', 'Not much more', None, 'Not too much, not too little')], reel=False)
teach(EP, 'wealth', ['b6', 'c5'], [('b6', 'more laddoos', ('row', dict(items=[('laddoos', 'laddoos'), ('school', 'schools'), ('clinic', 'doctors'), ('bicycle', 'bicycles')])), None, 5.0), ('c5', 'real wealth', None, 'This is real wealth')], who='chavanni ira')
scene(EP, 'bowl', ['n3', 'm1', 'b7'], 'mumma monty ira', 'park', hold={'mumma': 'laddoos5', 'ira': 'diary'}, music='finale')
finish(EP, 'h1', ('w1', [('CENTRAL BANK', "makes a country's notes"), ('HYPERINFLATION', 'prices rising terribly fast'), ('WEALTH', 'the useful things we have and make')]), 't1', 'z1', heart_hold={'monty': 'laddoo'})
