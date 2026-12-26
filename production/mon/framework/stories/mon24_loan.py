"""The Ways of Money, Advanced, Episode 4: Gopal Bhaiya's Loan (interest per month and per year, moneylender and bank,
instalments, borrowing for something that earns). Sums on 12,000 rupees for one year, simple interest: moneylender 5 on a
hundred a month = 600 a month = 7,200; bank 10 on a hundred a year = 1,200; 13,200 / 12 = 1,100 a month (a real bank
works its instalments out a little differently, said in the story); the new cart earns 2,000 more a month, 900 left."""
from mon.lesson import *

EP = episode('mon24', "Gopal Bhaiya's Loan", "Only five rupees? Read that tiny line again, Bhaiya!",
             'Before you borrow, ask: how much interest, for how long, and will it help me earn?',
             [('Class 10 Economics', 'Money and Credit: terms of credit'), ('Class 9 Social Science', 'Personal finance: loans and EMIs')])
lines(EP, [
    ('a1', 'narrator', '!kind', "Gopal Bhaiya had a dream. It had three wheels, a bell, and a little roof to keep the mangoes cool."),
    ('a2', 'gopal', '!happy', "A cycle cart! I could sell in four colonies, not just one. But it costs twelve thousand rupees."),
    ('a3', 'narrator', 'smug', "A man in a silk shirt had the money ready. No forms, he said. No waiting. Only five rupees interest on a hundred!"),
    ('a4', 'gopal', '!excited', "Only five! And the bank wants ten! Where do I sign?"),
    ('a5', 'ira', '!worried', "Bhaiya, wait! There's a tiny word at the end of the line."),
    ('a6', 'narrator', '!tense', "His thumb was on the ink. The paper was on the table. What did the tiny word say?"),
    ('i1', 'ira', '!curious', "Today's riddle. One man wants five rupees on every hundred. The bank wants ten. Which one costs more?"),
    ('c1', 'chavanni', '!upset', "I know that silk shirt! He tried that on Nani's brother in nineteen eighty-eight. Read him the tiny word, Ira. Loudly!"),
    ('b1', 'ira', '!shock', "It says... per month!"),
    ('b2', 'monty', 'question', "Is that bad?"),
    ('c2', 'chavanni', 'sure', "Let's see. Five on a hundred, on twelve thousand, is six hundred rupees. Every single month."),
    ('b3', 'ira', 'thinking', "Twelve months. Seven thousand, two hundred rupees, just in interest!"),
    ('c3', 'chavanni', 'happy', "And the bank? Ten on a hundred, for the whole year. That's one thousand two hundred."),
    ('g1', 'gopal', '!shock', "Six times less! And I almost gave him my thumb!"),
    ('p1', 'papa', '!kind', "Come, Gopal. I'll help you with the bank's form. They'll ask what the loan is for, and how you'll pay it back."),
    ('c4', 'chavanni', 'kind', "Thirteen thousand two hundred, in twelve parts. About eleven hundred a month. That's called an instalment. A real bank's sum is a little different, but close."),
    ('b4', 'monty', 'worried', "Eleven hundred every month! Can he do it?"),
    ('g2', 'gopal', '!proud', "With four colonies, I'll earn two thousand more each month. I can pay the bank, and still keep nine hundred."),
    ('c5', 'chavanni', 'sure', "That's a good loan. It helps you earn more than it costs. A loan just to show off only eats."),
    ('n1', 'narrator', '!happy', "Two weeks later, a bell rang in the lane. Tring, tring! It had three wheels, and a little roof."),
    ('b5', 'monty', '!joy', "Mangoes at the door! Bhaiya, can I ring the bell?"),
    ('g3', 'gopal', '!joy', "Ring it, Monty! And Ira, for you, one mango. Interest free!"),
    ('h1', 'narrator', '!kind', "Little one, borrowing isn't bad. It's a promise your future self has to keep. So be kind to that future you. Read every line, even the tiny ones, and sign only when you're sure."),
    ('w1', 'chavanni', 'kind', "Money Words! Interest rate: the price of borrowing. Instalment: a part you pay every month. Collateral: something you promise in case you can't pay."),
    ('t1', 'ira', '!excited', "Be a loan detective! Two on a hundred every month, or fifteen on a hundred every year. Which is cheaper? Work it out!"),
    ('z1', 'chavanni', 'sure', "Read the tiny line. It has the biggest teeth."),
])
scene(EP, 'dream', ['a1', 'a2'], 'gopal ira', 'haat', hold={'ira': 'diary'}, music='playful')
scene(EP, 'silk', ['a3', 'a4'], 'cowman gopal', 'haat', hold={'cowman': 'notes'}, music='twist')
scene(EP, 'wait', ['a5'], 'ira gopal', 'haat', hold={'ira': 'bill'}, post=0.2)
cliffhanger(EP, ['a6'], 'gopal', 'haat', hold={'gopal': 'bill'})
paheli(EP, 'i1', ['Man: 5 on 100.', 'Bank: 10 on 100.', 'Which one', 'costs more?'])
wakes(EP, 'c1')
teach(EP, 'month', ['b1', 'b2', 'c2', 'b3'], [('b1', 0.2, ('row', dict(items=[(('big', dict(txt='5 on 100')), 'per month!')])), None), ('c2', 'on twelve', ('bill', dict(title='The silk shirt', rows=[('One month', '600'), ('Twelve months', '600 x 12')], total=('Interest', '7,200'), col='#c0392b')), None, 7.0), ('b3', 'Seven', None, '600 x 12 = 7,200')], who='chavanni monty ira', music='wise')
teach(EP, 'bank', ['c3', 'g1'], [('c3', 0.2, ('bars', dict(vals=[7200, 1200], names=['silk shirt', 'bank'], cols=['#ff9fb0', '#9cf08a'], note='interest for one year')), None), ('g1', 'Six times', None, '7,200 ÷ 1,200 = 6')], who='chavanni gopal')
scene(EP, 'form', ['p1'], 'papa gopal', 'counter', hold={'papa': 'bill'})
teach(EP, 'parts', ['c4', 'b4', 'g2'], [('c4', 0.0, ('bill', dict(title='Bank loan, one year', rows=[('Loan', '12,000'), ('Interest', '1,200')], total=('To pay', '13,200'))), None), ('c4', 'twelve parts', None, '13,200 ÷ 12 = 1,100 a month'), ('g2', 'two thousand', ('bill', dict(title='Every month', rows=[('Extra earnings', '+ 2,000', '#1f7a4a'), ('Instalment', '- 1,100', '#c0392b')], total=('He keeps', '900'))), '2,000 - 1,100 = 900')], who='chavanni monty gopal')
scene(EP, 'good', ['c5'], 'chavanni', reel=False)
scene(EP, 'bell', ['n1', 'b5', 'g3'], 'monty gopal ira', 'road', hold={'gopal': 'coin10'}, music='finale', jump='monty', sfx=[(3.2, 'ting'), (3.6, 'ting')])
finish(EP, 'h1', ('w1', [('INTEREST RATE', 'the price of borrowing'), ('INSTALMENT', 'a part you pay every month'), ('COLLATERAL', "promised in case you can't pay")]), 't1', 'z1', heart_hold={'ira': 'diary'})
