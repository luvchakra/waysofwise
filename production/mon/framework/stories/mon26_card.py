"""The Ways of Money, Advanced, Episode 6: Card or Cash? (debit card, credit card, the bill and its date, interest on
unpaid cards). Sums: 2,000 on credit, unpaid, at 3 on a hundred every month: 2,000 x 1.03^12 = about 2,850 after a year."""
from mon.lesson import *

EP = episode('mon26', 'Card or Cash?', "One tap, no money, new shoes! Is this card magic?",
             "A debit card spends your money. A credit card spends the bank's, and the bank wants it back on time.",
             [('Class 9 Social Science', 'Personal finance: ways to pay'), ('Class 10 Economics', 'Money and Credit')])
lines(EP, [
    ('a1', 'narrator', '!happy', "Papa has two cards in his wallet. A blue one, and a purple one. To Monty, they were both magic."),
    ('a2', 'monty', '!excited', "Papa tapped the purple one, beep, and we got shoes! No money went out at all!"),
    ('a3', 'ira', '!curious', "Papa, your bank message didn't come. Did they forget to take the money?"),
    ('a4', 'monty', '!joy', "Free shoes! Let's go back. I want a skateboard, a robot, and a drum!"),
    ('a5', 'narrator', '!tense', "But somewhere, a quiet little computer had written down every rupee. And it had also written down a date."),
    ('i1', 'ira', '!curious', "Today's riddle. Two cards look just the same. One spends your own money. One spends somebody else's. Which is which?"),
    ('c1', 'chavanni', '!smug', "Free shoes? Oh ho ho! In my whole long life, I have never met a free shoe. Bring me those two cards!"),
    ('c2', 'chavanni', 'kind', "The blue one says debit. It's like a tiny door to Papa's own savings. Tap, and his money leaves, right now."),
    ('c3', 'chavanni', 'curious', "The purple one says credit. Tap, and the bank pays for you. It's a loan, dressed up as a card!"),
    ('b1', 'monty', '!surprised', "A loan? We took a loan for shoes?"),
    ('p1', 'papa', '!happy', "A very short one. The bill comes once a month, with a last date on it. I pay all of it before that day, and it costs nothing extra."),
    ('b2', 'ira', 'question', "And if you forget?"),
    ('c4', 'chavanni', '!upset', "Then the purple card shows its teeth! Three rupees on every hundred. Every month. And interest on the interest, too."),
    ('b3', 'ira', '!shock', "The shoes were two thousand. After one year, they'd cost almost two thousand, eight hundred and fifty!"),
    ('b4', 'monty', 'worried', "And by then, my feet will be too big for them!"),
    ('p2', 'papa', 'sure', "There's a trick on the bill, too. It says, minimum due, only a hundred rupees. If I pay just that, the rest keeps growing."),
    ('b5', 'ira', 'thinking', "So the small number is there to make you feel safe."),
    ('c5', 'chavanni', 'sure', "Smart girl. Cash is easy to feel. When it leaves your hand, your heart says, ouch! A card never says ouch. So you must."),
    ('n1', 'narrator', '!happy', "That evening, Monty made something for the fridge. A big red circle, around the tenth of the month."),
    ('b6', 'monty', '!proud', "Bill day! I'm the captain of bill day. Nobody forgets when I'm around."),
    ('p3', 'papa', '!joy', "Paid, captain! Every rupee, and two days early."),
    ('b7', 'monty', '!kind', "Then, Papa... I don't need the drum. But can we have one small kulfi? In cash."),
    ('h1', 'narrator', '!kind', "Little one, when something feels free, stop and ask, who is paying, and when? Things you've already paid for are so light to carry. You can run in them all day long."),
    ('w1', 'chavanni', 'kind', "Money Words! Debit card: spends your own money now. Credit card: borrows from the bank until bill day. Due date: the last day to pay."),
    ('t1', 'ira', '!excited', "Ask a grown up to show you a bill. Can you find the due date? And can you find the total? Never share the card number with anyone!"),
    ('z1', 'chavanni', 'sure', "Tap with your finger. But first, tap with your head."),
])
scene(EP, 'magic', ['a1', 'a2'], 'papa monty', 'shopfront', sign='SHOES', goods=('shoe', 'raincoat', 'shoe'), hold={'papa': 'credit'}, music='playful', jump='monty', sfx=[(6.5, 'ting')])
scene(EP, 'free', ['a3', 'a4'], 'ira papa monty', hold={'ira': 'phone'})
cliffhanger(EP, ['a5'], 'papa', tod='night', hold={'papa': 'credit'})
paheli(EP, 'i1', ['Two cards.', 'One spends mine.', 'One spends', "somebody else's."])
wakes(EP, 'c1')
D, C_ = ('card', dict(text='DEBIT')), ('card', dict(text='CREDIT', col='#8a4fc0'))
teach(EP, 'debit', ['c2'], [('c2', 0.1, ('row', dict(items=[(D, 'tap'), (('face', dict(name='papa')), "Papa's savings"), ('shop', 'shop')], op='→')), None, 4.0), ('c2', 'right now', None, 'Money leaves today')], music='wise')
teach(EP, 'credit', ['c3', 'b1', 'p1'], [('c3', 0.1, ('row', dict(items=[(C_, 'tap'), ('bank', 'bank pays'), ('shop', 'shop')], op='→')), None, 4.0), ('c3', "a loan", None, 'A loan from the bank'), ('p1', 'The bill', ('row', dict(items=[('bill', 'the bill'), ('clock', 'last date'), ('sparkle', 'all paid')], op='→')), 'Paid on time = nothing extra')], who='chavanni monty papa')
teach(EP, 'teeth', ['b2', 'c4', 'b3', 'b4'], [('b2', 0.0, ('row', dict(items=[(C_, 'not paid?')])), None), ('c4', 'Three rupees', None, '3 on 100, every month'), ('b3', 0.1, ('bars', dict(vals=[2000, 2850], names=['shoes', 'one year late'], cols=['#9cf08a', '#ff9fb0'], note='2,000 left unpaid')), 'About 850 extra')], who='chavanni monty ira')
teach(EP, 'min', ['p2', 'b5'], [('p2', 0.1, ('bill', dict(title='Card bill', rows=[('Minimum due', '100', '#1f7a4a'), ('Last date', '10th')], total=('Total due', '2,000'), col='#8a4fc0')), None), ('b5', 0.2, None, 'Pay the total!')], who='papa ira', reel=False)
scene(EP, 'ouch', ['c5'], 'chavanni')
scene(EP, 'captain', ['n1', 'b6', 'p3'], 'monty papa', hold={'papa': 'phone_paid', 'monty': 'marker'}, music='finale')
scene(EP, 'cash', ['b7'], 'monty kulfi', 'haat', hold={'monty': 'note20', 'kulfi': 'kulfi'}, reel=False)
finish(EP, 'h1', ('w1', [('DEBIT CARD', 'spends your own money now'), ('CREDIT CARD', 'borrows until bill day'), ('DUE DATE', 'the last day to pay')]), 't1', 'z1', who='chavanni ira monty', heart_hold={'monty': 'kulfi'})
