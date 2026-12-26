"""The Ways of Money, Advanced, Episode 5: Mumma's Savings Group (self help groups: small regular savings, loans inside the
group, bank linkage). Sums: 10 women x 100 = 1,000 a month; six months 6,000; a 5,000 loan leaves 1,000 in the tin;
interest 1 on a hundred a month = 50 in the first month, and it goes back into their own tin."""
from mon.lesson import *

EP = episode('mon25', "Mumma's Savings Group", "Ten aunties, one tin, and a very big secret.",
             'A little from each, kept together, can lift one friend at a time.',
             [('Class 10 Economics', 'Money and Credit: self help groups'), ('Class 12 Economics', 'Rural development and credit')])
lines(EP, [
    ('a1', 'narrator', '!kind', "On the first Sunday of every month, Mumma took a hundred rupees and a red notebook, and went to the park. She never said why."),
    ('a2', 'monty', '!curious', "Ten aunties. Under the neem tree. Whispering! It's a secret club."),
    ('a3', 'ira', 'surprised', "Look, they're all putting money in a tin. And now Mumma is giving the whole tin to Meena Aunty!"),
    ('a4', 'monty', '!shock', "All of it? Five thousand rupees? Mumma's giving our money away!"),
    ('a5', 'narrator', '!tense', "Why would ten women give all their savings to one? And what if Meena Aunty never came back?"),
    ('i1', 'ira', '!curious', "Today's riddle. Ten friends save a hundred rupees each, every month. How much do they have after six months?"),
    ('c1', 'chavanni', '!happy', "A tin full of coins, under a tree? That's my kind of party! Don't spy on them, Monty. Sit down, and count with me."),
    ('c2', 'chavanni', 'kind', "Ten women, a hundred rupees each. That's a thousand a month."),
    ('b1', 'ira', 'happy', "Six months. Six thousand rupees!"),
    ('m1', 'mumma', '!surprised', "And who are these two spies behind the tree? Come, come. It's no secret. This is our savings group."),
    ('m2', 'mumma', '!kind', "Meena stitches beautiful blouses, all by hand. With a sewing machine, she could stitch five times as many. But a big loan needs papers and land. She has neither."),
    ('b2', 'monty', 'thinking', "So the tin is her bank!"),
    ('m3', 'mumma', 'sure', "Yes. We all know her. We all sign the notebook. She takes five thousand, and pays it back bit by bit."),
    ('c3', 'chavanni', 'curious', "With a small interest too. One rupee on every hundred, each month. And guess who gets that interest?"),
    ('b3', 'ira', '!surprised', "It goes back in the tin. So they pay it to themselves!"),
    ('b4', 'monty', '!worried', "But what if someone doesn't pay?"),
    ('m4', 'mumma', 'kind', "Then nine friends come home, with tea, and ask what's wrong. It's very hard to run away from nine friends."),
    ('n1', 'narrator', '!happy', "Tak, tak, tak, tak! All that winter, the sewing machine sang in Meena Aunty's window. Before the mangoes came, she'd paid back every rupee."),
    ('m5', 'mumma', '!proud', "And now Bharosa Bank has seen our notebook. They want to lend to the whole group! Next, Salma's pickles."),
    ('b5', 'ira', '!joy', "One tin. Ten dreams!"),
    ('b6', 'monty', '!excited', "I'm starting one too! Five friends, ten rupees each, every Sunday. First, a football. For everybody!"),
    ('h1', 'narrator', '!kind', "Little one, one stick breaks easily. Ten sticks tied together don't. When you save with friends, you're not only keeping money. You're keeping each other."),
    ('w1', 'chavanni', 'kind', "Money Words! Self help group: friends who save and lend together. Credit: money you can use now and pay back later. Trust: the reason it works."),
    ('t1', 'ira', '!excited', "Start a tin with your family. Everyone puts in the same small amount each week. After a month, vote on one good thing to do with it."),
    ('z1', 'chavanni', 'sure', "Small coins, held together, can do big things."),
])
scene(EP, 'club', ['a1', 'a2'], 'monty ira', 'park', board='SUNDAY|4 o\'clock', music='playful', hold={'ira': 'diary'})
scene(EP, 'tin', ['a3', 'a4'], 'monty ira', 'park', board="SUNDAY|4 o'clock")
cliffhanger(EP, ['a5'], 'mumma weaver', 'park', hold={'mumma': 'tin'})
paheli(EP, 'i1', ['10 friends,', '100 each, monthly.', 'How much in', 'six months?'])
wakes(EP, 'c1')
teach(EP, 'six', ['c2', 'b1'], [('c2', 0.0, ('many', dict(icon=('note', dict(val='100')), n=10, cap='10 friends, one month')), '10 x 100 = 1,000'), ('b1', 'Six months', ('bars', dict(vals=[1000, 2000, 3000, 4000, 5000, 6000], names=['1', '2', '3', '4', '5', '6'], note='in the tin, month by month')), '1,000 x 6 = 6,000', 2.2)], who='chavanni monty ira', music='wise')
scene(EP, 'spies', ['m1'], 'mumma ira monty', 'park', hold={'mumma': 'tin'}, reel=False)
scene(EP, 'meena', ['m2', 'b2'], 'weaver mumma monty', 'park')
teach(EP, 'back', ['m3', 'c3', 'b3'], [('m3', 'five thousand', ('row', dict(items=[(('tin', dict(coins=1.0)), 'the tin'), ('sewing', '5,000')], op='→')), '6,000 - 5,000 = 1,000 left'), ('c3', 'One rupee', None, '1 on 100, each month'), ('b3', 0.0, ('flow', dict(nodes=[(('tin', dict(coins=1.0)), 'the tin'), ('sewing', 'Meena Aunty'), ('coin', 'paid back + interest')])), 'They pay themselves', 2.5)], who='chavanni mumma ira')
scene(EP, 'nine', ['b4', 'm4'], 'monty mumma', 'park', reel=False)
scene(EP, 'tak', ['n1', 'm5'], 'weaver mumma', 'park', hold={'mumma': 'diary'}, music='finale')
scene(EP, 'ten', ['b5', 'b6'], 'ira monty', 'park', hold={'monty': 'ball'}, jump='monty')
finish(EP, 'h1', ('w1', [('SELF HELP GROUP', 'friends who save and lend together'), ('CREDIT', 'use now, pay back later'), ('TRUST', 'the reason it works')]), 't1', 'z1', heart_hold={'monty': 'tin'})
