"""The Ways of Money, Intermediate, Episode 3: Mumma's Tiffin Budget (planning before spending, keeping a little for
surprises). Sums: 400 + 250 + 150 + 100 = 900 of 1,000, 100 left; with 200 of sweets 1,100, over by 100;
kheer 50 + auto 50 = the last 100."""
from mon.lesson import *

EP = episode('mon13', "Mumma's Tiffin Budget", "Gulab jamuns for everyone! Wait... with what money?",
             'A budget is a plan for money before it runs away. Always keep a little for surprises.',
             [('Class 7 Maths', 'adding, comparing and percentages'), ('Class 9 Social Science', 'Personal finance: making a budget')])
lines(EP, [
    ('a1', 'narrator', '!joy', "What a day! The whole cricket club wanted lunch from Mumma's kitchen. And they had paid a thousand rupees to buy everything!"),
    ('a2', 'mumma', '!happy', "One thousand rupees. If we plan well, it's enough."),
    ('a3', 'monty', '!excited', "Enough? It's a fortune! I've already ordered gulab jamuns. Two hundred rupees!"),
    ('a4', 'mumma', '!shock', "Monty! Before I bought the vegetables?"),
    ('a5', 'narrator', '!tense', "Lunch was in four hours. The sweets were ordered. But was there any money left for the lunch?"),
    ('i1', 'ira', '!curious', "Today's riddle. Vegetables four hundred. Rice and dal two hundred fifty. Oil and spices one fifty. Gas one hundred. Is a thousand rupees enough?"),
    ('c1', 'chavanni', '!smug', "Sweets first, dinner later? That's how a gullak gets a headache. Let me see this plan."),
    ('c2', 'chavanni', 'kind', "A budget is a list you make before you spend. Write the things you must have first."),
    ('b1', 'ira', 'thinking', "Four hundred, two fifty, one fifty, and one hundred. That's nine hundred!"),
    ('b2', 'monty', 'happy', "So a hundred is left over."),
    ('c3', 'chavanni', 'curious', "Now add your gulab jamuns."),
    ('b3', 'monty', '!worried', "Nine hundred and two hundred. Eleven hundred. Oh no. We're short by a hundred."),
    ('c4', 'chavanni', 'sure', "When the plan is too big for the money, you have two choices. Bring more money, or make the plan smaller."),
    ('m1', 'mumma', '!kind', "Or make it smarter! We have rice and milk. Kheer for everybody will cost only fifty rupees."),
    ('b4', 'monty', '!joy', "I'll run and cancel the sweets!"),
    ('b5', 'ira', 'happy', "Then fifty rupees are still free. Shall we buy balloons?"),
    ('m2', 'mumma', 'sure', "No, Ira. That fifty has a job. Its job is to wait."),
    ('n1', 'narrator', '!worried', "At noon, the tiffins were packed. And then... psssss. Papa's scooter had a flat tyre."),
    ('p1', 'papa', '!shock', "Twenty lunches, and no scooter!"),
    ('m3', 'mumma', '!sure', "Call an auto. It's fifty rupees. And I have exactly fifty rupees."),
    ('b6', 'ira', '!surprised', "So that's what it was waiting for!"),
    ('n2', 'narrator', '!happy', "The cricket club ate every grain. And they asked for the kheer twice."),
    ('h1', 'narrator', '!kind', "Little one, a plan doesn't take the fun away. It keeps the fun safe. And always leave a small space in your plan, for the day the tyre goes flat."),
    ('w1', 'chavanni', 'kind', "Money Words! Budget: a plan for your money. Expense: something you pay for. Emergency fund: money that waits for a surprise."),
    ('t1', 'ira', '!excited', "Plan a pretend party with five hundred rupees. Write what you must have first. And save a little for surprises!"),
    ('z1', 'chavanni', 'sure', "Tell your money where to go, or it'll run away."),
])
M = [('Vegetables', '400'), ('Rice and dal', '250'), ('Oil and spices', '150'), ('Gas', '100')]
scene(EP, 'order', ['a1', 'a2'], 'ira mumma', 'kitchen', hold={'mumma': 'note500'}, music='playful', tiffins=8)
scene(EP, 'sweets', ['a3', 'a4'], 'monty mumma', 'kitchen', hold={'monty': 'laddoo'}, jump='monty', tiffins=8)
cliffhanger(EP, ['a5'], 'mumma monty', 'kitchen', tiffins=8)
paheli(EP, 'i1', ['400 + 250', '+ 150 + 100.', 'Is a thousand', 'enough?'])
wakes(EP, 'c1')
teach(EP, 'list', ['c2', 'b1', 'b2'], [('c2', 0.1, ('bill', dict(title='Must have', rows=M, total=('Total', '900'))), None, 9.0),
      ('b1', "nine hundred", None, '400 + 250 + 150 + 100 = 900'), ('b2', 'left over', None, '1,000 - 900 = 100 left')], who='chavanni monty ira', music='wise')
teach(EP, 'over', ['c3', 'b3'], [('c3', 0.3, ('bill', dict(title='And the sweets', rows=[('Must have', '900'), ('Gulab jamuns', '200', '#c0392b')], total=('Total', '1,100'), col='#c0392b')), None),
      ('b3', 'short', None, '1,100 is 100 too many')])
teach(EP, 'choices', ['c4'], [('c4', 0.4, ('versus', dict(left=('MORE MONEY', ('note', dict(val='500')), ('earn it', 'or save longer')), right=('SMALLER PLAN', 'jar', ('leave some out', 'or swap it')))), None, 3.0)], reel=False)
scene(EP, 'kheer', ['m1', 'b4'], 'mumma monty', 'kitchen', hold={'mumma': 'milk'}, music='playful', tiffins=8)
scene(EP, 'fifty', ['b5', 'm2'], 'ira mumma', 'kitchen', hold={'mumma': 'coin10'}, reel=False, tiffins=8)
scene(EP, 'tyre', ['n1', 'p1'], 'papa ira', 'road', music='twist', hold={'papa': 'tiffin'})
scene(EP, 'auto', ['m3', 'b6'], 'mumma ira', 'road', hold={'mumma': 'phone'})
teach(EP, 'exact', ['n2'], [('n2', 0.0, ('bill', dict(title="Mumma's budget", rows=[('Must have', '900'), ('Kheer', '50'), ('Surprise: auto', '50', '#c0392b')], total=('Total', '1,000'))), 'Exactly enough')], who='mumma monty ira', music='finale')
finish(EP, 'h1', ('w1', [('BUDGET', 'a plan for your money'), ('EXPENSE', 'something you pay for'), ('EMERGENCY FUND', 'money that waits for a surprise')]), 't1', 'z1', heart_hold={'ira': 'diary'})
