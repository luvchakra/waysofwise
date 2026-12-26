"""The Ways of Money, Intermediate, Episode 8: Why Samosas Cost More Now (prices, supply, inflation).
Sums: 60 rupees buys 6 samosas at 10 and 5 at 12; with prices up 5 percent a year, a 100 rupee basket costs 105."""
from mon.lesson import *

EP = episode('mon18', 'Why Samosas Cost More Now', "One rupee for a samosa? Nani, that's a fairy tale!",
             'When most prices slowly climb, the same money buys a little less. That is inflation.',
             [('Class 7 Social Science', 'Understanding Markets'), ('Class 12 Economics', 'prices, demand and supply')])
lines(EP, [
    ('a1', 'narrator', '!kind', "Every Friday, Monty took sixty rupees to the samosa stall. And every Friday, he came home with six hot samosas."),
    ('a2', 'monty', '!shock', "One, two, three, four, five. Five! Ira, somebody ate one on the way!"),
    ('a3', 'ira', '!smug', "Monty, there's chutney on your chin."),
    ('a4', 'monty', '!upset', "That was from testing! He only gave me five. For the same sixty rupees!"),
    ('a5', 'narrator', '!tense', "The same money. The same stall. One samosa missing. Was the samosa man cheating? Or had something happened to Monty's money?"),
    ('i1', 'ira', '!curious', "Today's riddle. Last week, sixty rupees bought six samosas. This week it buys five. What does one samosa cost now?"),
    ('c1', 'chavanni', '!sad', "Oh, this story hurts my heart. Do you know, I could once buy sweets for four children? All by myself!"),
    ('c2', 'chavanni', 'curious', "First, the sum. Sixty rupees, six samosas. And now sixty rupees, five samosas."),
    ('b1', 'ira', 'thinking', "It was ten rupees each. Now it's twelve!"),
    ('b2', 'monty', '!angry', "Two rupees more! That's greedy!"),
    ('g1', 'gopal', '!kind', "Not greedy, beta. It rained and rained in the hills. Half the potatoes rotted in the fields. So the few good ones cost more."),
    ('c3', 'chavanni', 'sure', "Few potatoes, and many hungry people. So the price goes up. Plenty of potatoes, and it comes down again."),
    ('b3', 'monty', 'happy', "So when the sun comes back, it'll be ten again?"),
    ('c4', 'chavanni', 'kind', "Maybe. But there's a slower thing too. Year after year, most prices climb a little. Milk, buses, pencils. That's called inflation."),
    ('b4', 'ira', '!surprised', "Look at Nani's old kitchen diary. Samosa, one rupee!"),
    ('b5', 'monty', '!wonder', "One rupee! I'd have bought sixty!"),
    ('c5', 'chavanni', 'smug', "With what? Your Nani's whole pocket money was two rupees. Prices were small, and so were the pockets."),
    ('b6', 'ira', 'worried', "Then the money sleeping in our gullak buys a little less every year."),
    ('c6', 'chavanni', 'sure', "Clever girl. That's why people keep big savings in a bank. The interest helps the money climb along with the prices."),
    ('n1', 'narrator', '!happy', "The next month, the sun came out, and the new potatoes came in. Monty ran to the stall with his sixty rupees."),
    ('b7', 'monty', '!joy', "Ten rupees again! Six samosas! I'll never complain about the sun."),
    ('b8', 'ira', '!smug', "Six? I count five. Chutney on your chin again, Monty!"),
    ('h1', 'narrator', '!kind', "Little one, when a price goes up, it isn't always a bad person. Sometimes it's a rainy field, very far away. Every price has a small story behind it. You only have to ask."),
    ('w1', 'chavanni', 'kind', "Money Words! Supply: how much there is to sell. Demand: how much people want. Inflation: when most prices slowly rise."),
    ('t1', 'ira', '!excited', "Ask a grandparent what a samosa, a bus ride and a pencil cost when they were ten. Make a then and now list!"),
    ('z1', 'chavanni', 'sure', "Prices climb. So help your savings climb too."),
])
scene(EP, 'five', ['a1', 'a2'], 'monty ira', 'haat', hold={'monty': 'samosa'}, music='playful')
scene(EP, 'chin', ['a3', 'a4'], 'ira monty', 'haat', hold={'monty': 'samosa'})
cliffhanger(EP, ['a5'], 'monty', 'haat', hold={'monty': 'samosa'})
paheli(EP, 'i1', ['60 rupees:', 'six, now five.', 'What does one', 'cost now?'])
wakes(EP, 'c1')
teach(EP, 'six', ['c2', 'b1', 'b2'], [('c2', 'Sixty rupees, six', ('many', dict(icon='samosa', n=6, per=3)), '60 ÷ 6 = 10 each'), ('c2', 'And now', ('many', dict(icon='samosa', n=6, per=3, cross=1)), None), ('b1', 'twelve', None, '60 ÷ 5 = 12 each')], who='chavanni monty ira', music='wise')
scene(EP, 'rain', ['g1'], 'gopal monty', 'haat', tod='dusk')
teach(EP, 'supply', ['c3', 'b3'], [('c3', 0.0, ('versus', dict(left=('FEW POTATOES', ('potato', {}), ('many want them', 'price goes UP')), right=('PLENTY', ('potato', {}), ('enough for all', 'price comes DOWN')), cols=('#c0392b', '#1f7a4a'))), None, 5.0)])
teach(EP, 'climb', ['c4', 'b4', 'b5'], [('c4', 'Year after year', ('bars', dict(vals=[100, 105, 110, 116], names=['now', '1 year', '2 years', '3 years'], top=130, note='the same shopping basket')), None, 4.0), ('c4', 'inflation', None, 'Inflation: most prices climb'), ('b4', 'Samosa', ('bars', dict(vals=[1, 12], names=["Nani's time", 'now'])), 'One samosa')], who='chavanni monty ira')
scene(EP, 'pocket', ['c5'], 'chavanni', reel=False)
scene(EP, 'gullak', ['b6', 'c6'], 'chavanni ira', reel=False)
scene(EP, 'again', ['n1', 'b7', 'b8'], 'monty ira', 'haat', hold={'monty': 'samosa'}, music='finale', jump='monty')
finish(EP, 'h1', ('w1', [('SUPPLY', 'how much there is to sell'), ('DEMAND', 'how much people want'), ('INFLATION', 'when most prices slowly rise')]), 't1', 'z1', heart_hold={'monty': 'samosa'})
