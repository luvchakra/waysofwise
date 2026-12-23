"""The Ways of Money, Advanced, Episode 10, the last one: Chavanni's Last Story. The full gullak has to be broken:
3,000 rupees = 1,500 save + 1,000 spend + 500 share. Chavanni (a 25 paise coin, no longer money since 30 June 2011) is
the first coin in the children's new gullak. Goes back over the whole series."""
from mon.lesson import *

EP = episode('mon30', "Chavanni's Last Story", "To open the gullak, you have to break it. But she lives inside!",
             'Save some, spend some, share some. And pass on what you know.',
             [('Class 9 Social Science', 'Personal finance: saving, spending, giving'), ('The Ways of Money', 'All thirty stories')])
EP.season_thanks = 'Thank you for all thirty stories with Chavanni, Ira, Monty and Dheeru.'
EP.series_end = 'Now you know the ways of money. Pass them on.'
lines(EP, [
    ('a1', 'narrator', '!kind', "One morning, Monty dropped a coin into Nani's old clay gullak. It didn't go ting. It went... tup."),
    ('a2', 'monty', '!surprised', "It's full! Ira, it's full to the very top!"),
    ('a3', 'ira', '!joy', "Two years of coins! Now we can open it!"),
    ('a4', 'monty', '!worried', "How? There's no door. There's no lid. There's only... a hammer."),
    ('a5', 'narrator', '!tense', "A clay gullak opens only once. You have to break it. But it was Chavanni's home. Where would she go?"),
    ('i1', 'ira', '!curious', "The last riddle. I'm born empty, and I eat all my life. The day I break is my happiest day. Who am I?"),
    ('c1', 'chavanni', '!happy', "A gullak, of course! Why such long faces? I've been waiting for this day since the first ting."),
    ('b1', 'monty', '!sad', "But it's your house! We won't break it. We'll just stop saving."),
    ('c2', 'chavanni', '!kind', "Monty, Monty. A gullak isn't made to be kept. It's made to become something. Go on. Together. One, two, three!"),
    ('n1', 'narrator', '!wonder', "Crack! And out came a river. Ones and twos, fives and tens, all over the floor, shining in the sun."),
    ('b2', 'ira', '!proud', "Three thousand rupees. We counted it three times!"),
    ('c3', 'chavanni', 'curious', "And now, my students, the last lesson. What will you do with it? I won't say a word. You tell me."),
    ('b3', 'ira', 'sure', "Half goes to Bharosa Bank. Fifteen hundred, for the slow snail to grow."),
    ('b4', 'monty', '!excited', "A thousand for a bicycle! An old one. I already asked the price in three shops, and I'll keep the bill!"),
    ('b5', 'ira', 'kind', "And five hundred to share. Meena Aunty's group is buying books for the little ones."),
    ('c4', 'chavanni', '!proud', "Save, spend, share. You waited. You compared. You read the tiny line. Oh, I'm so shiny with pride, I could light up the street!"),
    ('d1', 'dheeru', '!kind', "They... were... slow... and... they... got... there."),
    ('b6', 'monty', '!small', "But Chavanni... where will you live now?"),
    ('n2', 'narrator', '!happy', "Ira held out both her hands. In them was a new gullak. It was a bit crooked, because she'd made it herself. It was painted yellow, and it was quite empty."),
    ('b7', 'ira', '!kind', "It needs a first coin. We thought... it should be you."),
    ('c5', 'chavanni', '!small', "Me? I'm only twenty-five paise. I haven't bought anything since two thousand and eleven."),
    ('b8', 'monty', '!sure', "You're not for buying. You're for starting."),
    ('n3', 'narrator', '!kind', "Ting! It was the smallest coin in the house, and the loveliest sound in the world."),
    ('h1', 'narrator', '!kind', "Little one, one day you'll have more money than fits in a gullak. Remember these small things then. What you save, what you spend, and what you share. That's how the world will know your heart. And somewhere, on some shelf, an old coin will be very proud of you."),
    ('w1', 'chavanni', 'kind', "The last Money Words! Save, for tomorrow. Spend, for today. Share, for each other."),
    ('t1', 'ira', '!excited', "Start your own gullak today. A jar, a tin, anything! And give the first coin a name. What will you call yours?"),
    ('z1', 'chavanni', '!happy', "Main chalti nahi, but you do. So go, little ones. Go and do good things."),
])
ROOMF = dict(gullak_on=False, props=(('coins_pile', 520, 1890, 1.2), ('shards', 520, 1900, 1.0)))
scene(EP, 'tup', ['a1', 'a2'], 'monty ira', hold={'monty': 'coin10'}, music='playful', jump='monty')
scene(EP, 'hammer', ['a3', 'a4'], 'ira monty')
cliffhanger(EP, ['a5'], 'ira monty')
paheli(EP, 'i1', ['Born empty.', 'I eat all my life.', 'I break on my', 'happiest day.'], reel=False)
wakes(EP, 'c1')
scene(EP, 'made', ['b1', 'c2'], 'monty chavanni ira', hold={'ira': 'gullak'}, gullak_on=False)
scene(EP, 'crack', ['n1', 'b2'], 'monty ira', music='wise', **ROOMF)
teach(EP, 'three', ['c3', 'b3', 'b4', 'b5'], [('c3', 0.2, ('row', dict(items=[(('big', dict(txt='₹3,000')), 'from the gullak')])), None), ('b3', 0.1, ('row', dict(items=[('bank', 'save'), ('bicycle', 'spend'), ('book', 'share')], shown=1)), '1,500'), ('b4', 0.1, ('row', dict(items=[('bank', 'save'), ('bicycle', 'spend'), ('book', 'share')], shown=2)), '1,500 + 1,000'), ('b5', 0.1, ('row', dict(items=[('bank', 'save'), ('bicycle', 'spend'), ('book', 'share')], shown=3)), '1,500 + 1,000 + 500 = 3,000')], who='chavanni monty ira')
scene(EP, 'pride', ['c4'], 'chavanni', gullak_on=False, reel=False)
scene(EP, 'slow', ['d1'], 'dheeru', reel=False, gullak_on=False)
scene(EP, 'new', ['b6', 'n2', 'b7'], 'monty ira', hold={'ira': 'newgullak'}, gullak_on=False, music='twist')
scene(EP, 'first', ['c5', 'b8'], 'monty chavanni ira', hold={'ira': 'newgullak'}, gullak_on=False)
scene(EP, 'ting', ['n3'], 'ira monty', 'room', hold={'ira': 'newgullak'}, gullak_on=False, music='finale', sfx=[(0.3, 'ting')], jump='monty')
finish(EP, 'h1', ('w1', [('SAVE', 'for tomorrow'), ('SPEND', 'for today'), ('SHARE', 'for each other')]), 't1', 'z1', who='chavanni ira monty dheeru', gullak_col='#f2c12e')
