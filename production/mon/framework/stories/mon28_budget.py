"""The Ways of Money, Advanced, Episode 8: The Government's Gullak (the budget: revenue, spending, choosing, deficit and
borrowing). The colony has 100 coins: playground 40 + street lights 30 + drain 40 = 110, 10 short. India's Union
Budget is presented on 1 February. No shares of the real budget are given, only that interest is a big part of it."""
from mon.lesson import *

EP = episode('mon28', "The Government's Gullak", "A hundred coins. A hundred and ten wishes. Now what?",
             'A budget is a list of choices: what comes in, what goes out, and what must wait.',
             [('Class 12 Economics', 'Government Budget and the Economy'), ('Class 10 Economics', 'Sectors of the Indian Economy')])
lines(EP, [
    ('a1', 'narrator', '!happy', "The colony had never been so quiet. Everyone was in the park, looking at one steel tin. In it were a hundred gold coins, cut out of card."),
    ('a2', 'papa', '!excited', "Today, our colony plays government! These hundred coins are our taxes. And our minister of money is... Monty!"),
    ('a3', 'monty', '!joy', "Me? Then it's easy. A playground! Forty coins. Everybody say yes!"),
    ('a4', 'ira', '!worried', "But the street lights are broken. That's thirty. And the drain smells. That's forty more."),
    ('a5', 'narrator', '!tense', "Forty, and thirty, and forty. Monty counted on his fingers. Then he counted again. And the whole park was waiting for him."),
    ('i1', 'ira', '!curious', "Today's riddle. You have a hundred coins, and a hundred and ten coins of wishes. What would you do?"),
    ('c1', 'chavanni', '!joy', "Minister Monty! Oh, I like the sound of that. Sit up straight, sir. The real minister does this for the whole country, on the first of February!"),
    ('b1', 'monty', '!worried', "I'm ten coins short! Can I just say, everybody gets everything?"),
    ('c2', 'chavanni', 'happy', "You can say it. But the tin won't. You have three roads, minister. Drop something, make it smaller, or borrow."),
    ('b2', 'ira', 'question', "Does the real government borrow too?"),
    ('c3', 'chavanni', 'sure', "Almost every year. When it spends more than it earns, the gap is called a deficit. It borrows to fill it, and pays interest on it."),
    ('b3', 'monty', 'thinking', "So next year, some coins are already gone before I start?"),
    ('c4', 'chavanni', 'small', "Yes. A big part of the country's money goes to pay interest on old loans. So a wise minister borrows for things that help for many years."),
    ('b4', 'ira', 'curious', "Like a road, or a school. Not like a party."),
    ('c5', 'chavanni', 'proud', "Exactly. Now, minister. Who needs your help the most? Don't look at who shouts the loudest. Look for who's quiet."),
    ('n1', 'narrator', '!kind', "Monty looked around. At the back stood an old aunty with a bandage on her hand. Last week, she'd fallen in the dark. She hadn't asked for anything."),
    ('b5', 'monty', '!sure', "Lights first. Thirty coins. Then the drain, because it makes babies sick. Forty."),
    ('b6', 'ira', 'happy', "Thirty coins left. The playground needs forty."),
    ('b7', 'monty', '!excited', "Then a smaller playground! One swing, one slide. And we paint the wall ourselves!"),
    ('n2', 'narrator', '!joy', "For a moment, nobody spoke. Then the old aunty began to clap. And then the whole park did."),
    ('p1', 'papa', '!proud', "One hundred in. One hundred out. Minister, your budget has passed!"),
    ('h1', 'narrator', '!kind', "Little one, choosing is hard, because every yes has a small no hiding behind it. When it's your turn to choose for others, look at the back of the crowd first. That's where the quiet ones stand."),
    ('w1', 'chavanni', 'kind', "Money Words! Revenue: money the government gets. Deficit: spending more than you get. Public goods: things everyone can use, like street lights."),
    ('t1', 'ira', '!excited', "Take twenty buttons and be the minister of your home. Food, school, fun, savings. How many buttons for each? Ask everyone to vote!"),
    ('z1', 'chavanni', 'sure', "A budget shows what you care about. In numbers."),
])
scene(EP, 'tin', ['a1', 'a2'], 'papa monty ira', 'park', board='COLONY|BUDGET', hold={'papa': 'tin'}, music='playful')
scene(EP, 'easy', ['a3', 'a4'], 'monty ira', 'park', board='COLONY|BUDGET', jump='monty')
cliffhanger(EP, ['a5'], 'monty', 'park', board='COLONY|BUDGET', hold={'monty': 'tin'})
paheli(EP, 'i1', ['100 coins.', '110 coins', 'of wishes.', 'What will you do?'], reel=False)
wakes(EP, 'c1')
teach(EP, 'short', ['b1', 'c2'], [('b1', 0.0, ('bill', dict(title='Colony wishes', rows=[('Playground', '40'), ('Street lights', '30'), ('Drain', '40')], total=('Total', '110'), col='#c0392b')), '110 - 100 = 10 short', 2.5), ('c2', 'Drop something', ('row', dict(items=[(('big', dict(txt='X', col='#ff9fb0', size=90)), 'drop one'), (('coin', {}), 'make it smaller'), ('bank', 'borrow')])), None, 3.0)], who='chavanni monty', music='wise')
teach(EP, 'deficit', ['b2', 'c3', 'b3', 'c4', 'b4'], [('c3', 0.0, ('bars', dict(vals=[100, 110], names=['comes in', 'goes out'], pre='', cols=['#9cf08a', '#ff9fb0'], note='coins')), None), ('c3', 'a deficit', None, 'The gap = deficit'), ('c4', 0.0, ('hundred', dict(parts=[('for this year', 80, '#9cf08a'), ('old interest', 20, '#ff9fb0')])), 'Just an example', 2.0), ('b4', 0.0, ('row', dict(items=[('road', 'road'), ('school', 'school'), ('clinic', 'clinic')])), 'Helps for many years', 1.6)], who='chavanni monty ira', reel_lines=['b2', 'c3'])
scene(EP, 'quiet', ['c5'], 'chavanni', reel=False)
scene(EP, 'aunty', ['n1'], 'weaver monty', 'park', board='COLONY|BUDGET', music='twist')
teach(EP, 'choose', ['b5', 'b6', 'b7'], [('b5', 0.1, ('row', dict(items=[('lamp', '30'), (('big', dict(txt='drain')), '40')], op='+')), '30 + 40 = 70'), ('b6', 0.0, None, '100 - 70 = 30 left'), ('b7', 0.1, ('hundred', dict(parts=[('lights', 30, '#ffd34a'), ('drain', 40, '#7fd0ff'), ('small playground', 30, '#9cf08a')])), '30 + 40 + 30 = 100')], who='monty ira')
scene(EP, 'clap', ['n2', 'p1'], 'weaver papa monty ira', 'park', board='BUDGET|PASSED!', music='finale', jump='monty')
finish(EP, 'h1', ('w1', [('REVENUE', 'money the government gets'), ('DEFICIT', 'spending more than you get'), ('PUBLIC GOODS', 'things everyone can use')]), 't1', 'z1', heart_hold={'monty': 'tin'})
