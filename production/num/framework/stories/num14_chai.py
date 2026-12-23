"""The Ways of Numbers, Intermediate, Episode 4: Dadi's Secret Chai Formula (ratio and proportion)."""
from num.lesson import *

# id='num14', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num14', "Dadi's Secret Chai Formula",
             "Shhh! The secret is hiding in the cups.",
             "A ratio compares two amounts. 2 cups of milk to 1 cup of water is 2 : 1. Double both and the taste stays the same: 4 : 2.",
             [("Class 8 Maths · Ganita Prakash", "Chapter 7: Proportional Reasoning")])

lines(EP, [
    ('a1', 'narrator', 'kind', "Everybody loved Dadi's chai. One rainy day she had to go out, and she left Babloo in charge of the pot."),
    ('a2', 'babloo', '!proud', "Six guests? Easy. I'll just pour in more water!"),
    ('a3', 'noor', 'worried', "Babloo... this doesn't taste like chai. It tastes like a puddle."),
    ('c1', 'babloo', '!scared', "The guests are at the door! How does Dadi make it taste the same every time?"),
    ('t1', 'shunya', 'smug', "I've lived in her khata for years. Two cups of milk, one cup of water. Two is to one. That's a ratio."),
    ('q1', 'narrator', 'curious', "Two cups of milk need one cup of water. Babloo has six cups of milk. How much water?"),
    ('w1', 'noor', 'happy', "Three times the milk, so three times the water. Three cups!"),
    ('t2', 'babloo', 'curious', "And the tea leaves? Dadi puts one spoon for every two cups of chai."),
    ('q2', 'narrator', 'curious', "One spoon for two cups. How many spoons for ten cups?"),
    ('w2', 'babloo', 'happy', "Ten cups is five pairs. Five spoons!"),
    ('t3', 'gilli', 'small', "I made my own in a tiny pot. Does it match?"),
    ('q3', 'narrator', 'curious', "Dadi's chai is two to one. Which of these will taste the same?"),
    ('w3', 'shunya', 'sure', "Four to two! Both numbers doubled together, so the taste doesn't change."),
    ('e1', 'dadi_n', 'surprised', "Who made this chai? It tastes like mine!"),
    ('e2', 'babloo', 'small', "First I made a puddle, Dadi. Then we found your secret."),
    ('e3', 'dadi_n', '!happy', "That wasn't the secret. The secret is making it for people you love."),
    ('h', 'narrator', 'kind', "Little one, when you make more of something good, keep every part in balance. Ask to stir the pot at home today!"),
    ('z', 'shunya', 'sure', "Grow both together, and it stays the same."),
])
CU = lambda *r, **k: ('cups', dict(rows=r, **k))
scene(EP, 'open', ['a1', 'a2'], 'dadi babloo', 'shop', music='playful', hold={'dadi': 'cup'})
scene(EP, 'puddle', ['a3'], 'babloo noor', 'shop', hold={'noor': 'cup'}, sfx=[(0.2, 'splash')])
cliffhanger(EP, ['c1'], 'noor babloo', 'shop')
teach(EP, 't1s', ['t1'], [('t1', 0.4, CU((2, 1)), None), ('t1', 0.75, None, 'milk : water = 2 : 1')], 'shunya')
sum_(EP, 1, 'q1', '2 cups of milk need 1 cup of water. How much water for 6 cups of milk?', ['2 cups', '3 cups', '5 cups'], 1,
     pic=[('cup', 6), '+', '?'])
teach(EP, 'w1s', ['w1'], [('w1', 0.0, CU((2, 1), (6, 3)), None), ('w1', 0.6, None, '2 : 1 = 6 : 3')], 'noor shunya')
scene(EP, 'leaves', ['t2'], 'babloo noor', 'shop', reel=False)
sum_(EP, 2, 'q2', '1 spoon of tea for 2 cups. How many spoons for 10 cups?', ['5', '8', '20'], 0, pic=[('cup', 10, 'c')])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, ('grid', dict(rows=2, cols=5, kind='cup')), None), ('w2', 0.5, None, '10 ÷ 2 = 5 spoons')], 'babloo shunya')
scene(EP, 'tiny', ['t3'], 'gilli shunya', 'lane', reel=False)
sum_(EP, 3, 'q3', "Dadi's chai is 2 : 1. Which tastes the same?", ['4 : 1', '3 : 2', '4 : 2'], 2, pic=['2 : 1', '=', '?'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, CU((2, 1), (4, 2)), None), ('w3', 0.4, None, '2 : 1 = 4 : 2')], 'shunya gilli')
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'babloo dadi', 'shop', hold={'dadi': 'cup'})
