"""The Ways of Money, Intermediate, Episode 1: From Cowrie Shells to QR Codes (how money changed: cowries, stamped coins,
paper promises, digital payments; what stays the same is that everybody trusts it and agrees to take it).
Facts: cowries came to India from the Maldives by sea and were used as small money into the 1800s; Indian notes (except
the one rupee note) carry "I promise to pay the bearer the sum of ... rupees"."""
from mon.lesson import *

EP = episode('mon11', 'From Cowrie Shells to QR Codes', "Forty bananas for a shell? Once upon a time, yes!",
             'Shells, coins, notes and phone payments all work for one reason: everybody trusts them.',
             [('Class 7 Social Science', 'From Barter to Money'), ('Class 10 Economics', 'Money and Credit')])
lines(EP, [
    ('a1', 'narrator', '!kind', "Nani's old trunk had a secret. Under the winter blankets, Monty found a bag of little white shells."),
    ('a2', 'monty', '!excited', "Treasure! Ira, are we rich?"),
    ('a3', 'ira', 'smug', "They're only seashells, Monty."),
    ('a4', 'gopal', '!joy', "Only shells? Arre, long ago you could have bought my bananas with those!"),
    ('a5', 'monty', 'excited', "Then forty bananas, please!"),
    ('a6', 'narrator', '!tense', "Bananas for a seashell? Was Gopal Bhaiya only joking? Or was Monty really holding a bag full of money?"),
    ('i1', 'ira', '!curious', "Today's riddle. A shell, a coin, a paper note, and a square of dots. What's the same about all four?"),
    ('c1', 'chavanni', '!joy', "Shells! Those are my great-great-grandparents! Ask a coin about her family, and she never stops talking."),
    ('c2', 'chavanni', 'kind', "Gopal is right. Long ago, people here paid with cowrie shells. They were small, they were strong, and nobody could make a false one."),
    ('b1', 'monty', '!smug', "But I can pick up shells at the beach. Free money!"),
    ('c3', 'chavanni', 'smug', "Not these ones. Cowries came by ship, from islands far across the sea. If everyone could pick them up, nobody would want them."),
    ('c4', 'chavanni', '!proud', "Then came my side of the family. Coins! A king stamped each one. The stamp said, trust me."),
    ('b2', 'ira', 'thinking', "But a big bag of coins is so heavy."),
    ('c5', 'chavanni', 'kind', "So people began to carry paper. Go on, Ira. Read what is written on a hundred rupee note."),
    ('b3', 'ira', '!surprised', "I promise to pay the bearer the sum of one hundred rupees. It's a promise!"),
    ('c6', 'chavanni', 'sure', "A promise you can fold! And today, even the paper is gone. A phone sends a message, and one bank pays another."),
    ('b4', 'monty', 'question', "So money keeps getting lighter?"),
    ('c7', 'chavanni', 'happy', "Lighter and lighter! But one thing never changed. It only works if everybody trusts it."),
    ('n1', 'narrator', 'kind', "That very evening, the lights went out at the haat. The phones stopped working too. And Papa was holding a dozen bananas."),
    ('p1', 'papa', '!worried', "It won't scan! And I didn't bring any cash."),
    ('b5', 'ira', '!proud', "I did! One old-fashioned promise, folded in my diary."),
    ('g1', 'gopal', '!happy', "See? New money is fast. Old money doesn't need a battery. Keep a little of both!"),
    ('b6', 'monty', 'question', "And what about my shells?"),
    ('g2', 'gopal', 'smug', "Open a museum, Monty. The ticket is one banana!"),
    ('h1', 'narrator', '!kind', "Little one, a shell is just a shell, and paper is just paper. What turns them into money is people trusting each other. That's a lovely thing to carry in your pocket, isn't it?"),
    ('w1', 'chavanni', 'kind', "Money Words! Cowrie: a small shell once used as money. Currency: the money a country uses. Digital payment: paying with a message between banks."),
    ('t1', 'ira', '!excited', "Ask the oldest person at home. What's the smallest coin you ever used, and what could it buy?"),
    ('z1', 'chavanni', 'sure', "Money changes its clothes. Trust stays the same."),
])
scene(EP, 'trunk', ['a1', 'a2', 'a3'], 'monty ira', hold={'monty': 'shell'}, music='playful', jump='monty', sfx=[(0.6, 'whoosh')])
scene(EP, 'gopal', ['a4', 'a5'], 'monty gopal', 'haat', hold={'monty': 'shell'})
cliffhanger(EP, ['a6'], 'monty', 'haat', hold={'monty': 'shell'})
paheli(EP, 'i1', ['A shell, a coin,', 'a note, some dots.', "What's the same", 'about all four?'])
wakes(EP, 'c1')
teach(EP, 'shells', ['c2', 'b1', 'c3'], [
    ('c2', 'cowrie', ('many', dict(icon='cowrie', n=10)), 'Money, long ago'),
    ('c3', 'came by ship', ('row', dict(items=[('cowrie', 'small'), ('lock', 'hard to copy'), (('big', dict(txt='~~~', col='#7fd0ff')), 'from far away')])), 'Hard to find, easy to trust')], music='wise')
FAM = [('cowrie', 'shell'), ('coin', 'coin'), (('note', dict(val='100')), 'note'), ('qr', 'QR code')]
teach(EP, 'coins', ['c4', 'b2'], [('c4', 'Coins', ('row', dict(items=FAM[:2], op='→')), None), ('c4', 'trust me', None, 'The stamp says: trust me')], who='chavanni ira')
teach(EP, 'paper', ['c5', 'b3'], [('c5', 0.05, ('row', dict(items=FAM[:3], op='→', shown=2)), None),
                                  ('b3', 0.1, None, 'I promise to pay the bearer...')], who='chavanni ira')
teach(EP, 'dots', ['c6', 'b4', 'c7'], [('c6', 'today', ('row', dict(items=FAM, op='→', shown=3)), None), ('c7', 'trusts it', None, 'Everybody trusts it')])
scene(EP, 'dark', ['n1', 'p1', 'b5'], 'papa ira', 'haat', tod='night', music='twist', hold={'papa': 'phone', 'ira': 'note100'})
scene(EP, 'both', ['g1', 'b6', 'g2'], 'gopal monty ira', 'haat', tod='night', music='finale', hold={'ira': 'diary'}, reel=False)
finish(EP, 'h1', ('w1', [('COWRIE', 'a small shell once used as money'), ('CURRENCY', 'the money a country uses'),
                         ('DIGITAL PAYMENT', 'a message between two banks')]), 't1', 'z1', heart_hold={'monty': 'shell'})
