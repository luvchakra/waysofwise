"""The Ways of Money, Intermediate, Episode 7: Interest at Bharosa Bank (simple and compound interest).
Sums at a round 10 percent (banks usually give less, said so): simple 1,000 + 3 x 100 = 1,300; compound 1,100, 1,210,
1,331; the extra 31 is interest on interest (10 + 21)."""
from mon.lesson import *

EP = episode('mon17', 'Interest at Bharosa Bank', "Shhh! The money is having babies.",
             'Compound interest is interest on interest. Leave it alone, and it grows faster and faster.',
             [('Class 7 and 8 Maths', 'simple and compound interest'), ('Class 9 Social Science', 'Personal finance: savings and deposits')])
lines(EP, [
    ('a1', 'narrator', '!kind', "Three years ago, Nani put a thousand rupees in Bharosa Bank for Ira. And today, the bank gave it back."),
    ('a2', 'ira', '!happy', "The bank promised ten rupees on every hundred, every year. So a hundred a year. Three years. I should get thirteen hundred."),
    ('a3', 'monty', '!surprised', "Then why does it say one thousand, three hundred... and thirty-one?"),
    ('a4', 'ira', 'worried', "Thirty-one rupees too many. The bank made a mistake!"),
    ('a5', 'narrator', '!tense', "Should Ira give the money back? Or was somebody quietly adding rupees at night, when nobody was looking?"),
    ('i1', 'ira', '!curious', "Today's riddle. A thousand rupees. Ten percent every year, for three years. Where did the extra thirty-one come from?"),
    ('c1', 'chavanni', '!joy', "Thirty-one extra! Oh, I love this one. Nobody made a mistake, my dears. The money had children."),
    ('b1', 'monty', '!shock', "Money has children?"),
    ('c2', 'chavanni', 'kind', "Think of a mango tree. In the first year, a thousand rupees grew a hundred more. Eleven hundred."),
    ('b2', 'ira', 'sure', "Yes. That's the hundred I counted."),
    ('c3', 'chavanni', 'curious', "But you didn't take the hundred out. So in the second year, that little hundred also grew. Ten percent of eleven hundred is?"),
    ('b3', 'ira', '!surprised', "A hundred and ten! So now it's twelve hundred and ten."),
    ('c4', 'chavanni', 'sure', "And in the third year, ten percent of that is one hundred and twenty-one."),
    ('b4', 'monty', '!wonder', "One thousand, three hundred and thirty-one! It grew more every year!"),
    ('c5', 'chavanni', 'happy', "If only the first thousand earns, it's called simple interest. If the interest earns too, it's called compound interest."),
    ('d1', 'dheeru', '!wonder', "Interest... on... interest. My... favourite... song."),
    ('b5', 'monty', '!excited', "Leave it for a hundred years! I'll buy the moon!"),
    ('c6', 'chavanni', '!smug', "You'd have to be as patient as Dheeru. And real banks usually give less than ten. I chose ten, so your sums would be easy."),
    ('n1', 'narrator', 'curious', "Just then, Kulfi Wala Bhaiya walked out of the bank, looking at his own paper."),
    ('k1', 'kulfi', '!worried', "It works the other way too, bachcho. I borrowed money. When I forget to pay, my interest grows children as well!"),
    ('b6', 'ira', 'thinking', "So it helps you when you save, and it chases you when you owe."),
    ('n2', 'narrator', '!happy', "Ira didn't give the thirty-one rupees back. She didn't spend it either. She put it all back into the bank."),
    ('b7', 'ira', '!proud', "Go on, little rupees. Have grandchildren!"),
    ('h1', 'narrator', '!kind', "Little one, the best growing is quiet growing. You can't hear a tree, and you can't hear your savings. But come back after a few years, and look up."),
    ('w1', 'chavanni', 'kind', "Money Words! Principal: the money you start with. Simple interest: only the start money earns. Compound interest: the interest earns too."),
    ('t1', 'ira', '!excited', "Start with a hundred. Add ten percent, five times over. Do the interest on the new total each time. Where do you land?"),
    ('z1', 'chavanni', 'sure', "Leave it be, and let it grow."),
])
scene(EP, 'bank', ['a1', 'a2'], 'ira monty', 'counter', hold={'ira': 'passbook'}, music='playful')
scene(EP, 'mistake', ['a3', 'a4'], 'monty ira', 'counter', hold={'ira': 'passbook'})
cliffhanger(EP, ['a5'], 'ira', 'bank', tod='night', hold={'ira': 'passbook'})
paheli(EP, 'i1', ['1,000 + 10%', 'for 3 years.', 'Where did the', 'extra 31 come from?'])
wakes(EP, 'c1')
pl = lambda g: ('plant', dict(grow=g))
teach(EP, 'tree', ['b1', 'c2', 'b2'], [('b1', 0.0, ('row', dict(items=[(pl(0.0), '1,000')])), None), ('c2', 'a hundred more', ('row', dict(items=[(pl(0.0), '1,000'), (pl(0.35), '1,100')], op='→', shown=1)), '1,000 + 100 = 1,100')], who='chavanni monty ira', music='wise')
teach(EP, 'years', ['c3', 'b3', 'c4', 'b4'], [('c3', 0.0, ('bars', dict(vals=[1000], over=[100], names=['year 1'], top=1331)), None), ('b3', 'hundred and ten', ('bars', dict(vals=[1000, 1100], over=[100, 110], names=['year 1', 'year 2'], top=1331, shown=1)), '1,100 + 110 = 1,210'),
      ('c4', 'one hundred', ('bars', dict(vals=[1000, 1100, 1210], over=[100, 110, 121], names=['year 1', 'year 2', 'year 3'], top=1331, shown=2)), '1,210 + 121 = 1,331')], who='chavanni monty ira')
teach(EP, 'kinds', ['c5'], [('c5', 0.0, ('versus', dict(left=('SIMPLE', None, ('+ 100', '+ 100', '+ 100', '= 1,300')), right=('COMPOUND', None, ('+ 100', '+ 110', '+ 121', '= 1,331')))), None, 6.0), ('c5', 'compound interest', None, '31 more: interest on interest')], who='chavanni ira')
scene(EP, 'song', ['d1', 'b5'], 'monty dheeru', music='playful', reel=False)
scene(EP, 'patient', ['c6'], 'chavanni', reel=False)
scene(EP, 'owe', ['n1', 'k1', 'b6'], 'kulfi ira monty', 'bank', music='twist')
scene(EP, 'back', ['n2', 'b7'], 'ira monty', 'counter', hold={'ira': 'notes'}, music='finale')
finish(EP, 'h1', ('w1', [('PRINCIPAL', 'the money you start with'), ('SIMPLE INTEREST', 'only the start money earns'), ('COMPOUND INTEREST', 'the interest earns too')]), 't1', 'z1', heart_hold={'ira': 'passbook'})
