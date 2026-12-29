"""The Ways of Numbers, Advanced, Episode 6: How Tall Is the Neem Tree? (similar triangles, trigonometry)."""
from num.lesson import *

# id='num26', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num26', 'How Tall Is the Neem Tree?',
             "Can you measure a tree without climbing it?",
             "At the same moment, every shadow keeps the same share. And at an angle of 45°, the height is the same as your distance from the tree.",
             [("Class 10 Maths · NCERT", "Chapter 8: Introduction to Trigonometry"), ("Class 10 Maths · NCERT", "Chapter 9: Some Applications of Trigonometry")])

lines(EP, [
    ('a1', 'narrator', 'kind', "Last night's storm had cracked the old neem tree. Now it was leaning, right towards Dadi's shop."),
    ('a2', 'dadi_n', 'worried', "The shop is ten metres away. If the tree is taller than that..."),
    ('a3', 'babloo', 'sure', "I'll climb up and measure it!"),
    ('c1', 'noor', '!scared', "No! It could fall any minute! How do we measure a tree we can't even touch?"),
    ('t1', 'shunya', 'kind', "Ask its shadow. This stick is one metre tall, and its shadow is two metres long."),
    ('t2', 'shunya', 'sure', "The sun treats the tree the same way. Every shadow is twice as long as the thing."),
    ('q1', 'narrator', 'curious', "The tree's shadow is sixteen metres long. How tall is the tree?"),
    ('w1', 'noor', 'happy', "Half of sixteen. Eight metres!"),
    ('t3', 'babloo', 'worried', "But are we sure? Can we check it another way?"),
    ('t4', 'shunya', 'smug', "With an angle! Stand where you look up at exactly forty five degrees. Your distance and the height are then equal."),
    ('q2', 'narrator', 'curious', "Noor sees the top at forty five degrees from eight metres away. How tall is the tree?"),
    ('w2', 'noor', '!happy', "Eight again! It can't reach the shop. Dadi, you're safe!"),
    ('t5', 'shunya', 'kind', "For other angles there's a helper called tan. For sixty degrees, tan is about one point seven."),
    ('q3', 'narrator', 'curious', "The temple tower is ten metres away, at sixty degrees. Ten times one point seven is how many metres?"),
    ('w3', 'babloo', 'happy', "Seventeen metres! And I never left the ground."),
    ('e1', 'dadi_n', 'sad', "This tree gave us shade for fifty years. Must we cut it?"),
    ('e2', 'noor', 'kind', "No, Dadi. We'll tie it up, and give it a strong stick to lean on."),
    ('h', 'narrator', 'kind', "Little one, even the tallest ones need to lean on somebody sometimes. That's not weak. That's how they stay standing."),
    ('z', 'shunya', 'sure', "Ask the shadow, or ask the angle."),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'gilli', 'scared', "My house is in that tree! My whole peanut room is up there!"),
    ('m2', 'noor', 'kind', "We'll save it, Gilli. But first we have to know how far the tree can fall."),
    ('n1', 'gilli', 'curious', "Can a shadow measure anything? Can it measure Babloo?"),
    ('q4', 'narrator', 'curious', "Babloo's shadow is two point six metres long, twice as long as he is. How tall is Babloo?"),
    ('w4', 'babloo', 'proud', "One point three metres! I've grown! Last year I was one point two."),
    ('n2', 'shunya', 'smug', "Come back in the evening, and your shadow will be as long as the lane. But you'll still be you."),
    ('r1', 'babloo', 'surprised', "A stick, a shadow and an angle. We measured a whole temple!"),
    ('r2', 'shunya', 'kind', "People have measured mountains the same way. And even how far away the moon is."),
    ('r3', 'gilli', 'curious', "And has anyone measured the moon for peanuts?"),
])
S = lambda **k: ('sight', k)
SH = lambda t: S(shadow=True, base=('2 m', '16 m'), height=('1 m', t))
scene(EP, 'open', ['a1', 'a2'], 'dadi noor', 'lane', music='playful')
scene(EP, 'climb', ['a3'], 'babloo dadi', 'lane')
cliffhanger(EP, ['c1'], 'noor babloo', 'lane')
scene(EP, 'house', ['m1', 'm2'], 'gilli noor', 'lane', reel=False)
teach(EP, 't1s', ['t1', 't2'], [('t1', 0.2, SH('?'), None), ('t1', 0.7, None, '1 m : 2 m'), ('t2', 0.5, None, 'shadow = 2 × height')], 'shunya')
sum_(EP, 1, 'q1', "The tree's shadow is 16 m. How tall is the tree?", ['8 m', '16 m', '32 m'], 0, pic=['?', '×', '2', '=', '16'])
teach(EP, 'w1s', ['w1', 't3'], [('w1', 0.0, SH('8 m'), '16 ÷ 2 = 8 m')], 'noor babloo')
teach(EP, 't4s', ['t4'], [('t4', 0.1, S(deg=45, base='8 m', height='?'), None), ('t4', 0.6, None, '45° : height = distance')], 'shunya')
sum_(EP, 2, 'q2', 'She stands 8 m away and looks up at 45°. How tall is the tree?', ['4 m', '8 m', '45 m'], 1, pic=['45°', ',', '8 m', ',', '?'])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, S(deg=45, base='8 m', height='8 m'), '8 m < 10 m')], 'noor shunya')
scene(EP, 'anything', ['n1'], 'gilli babloo', 'lane', reel=False)
sum_(EP, 0, 'q4', "Babloo's shadow is 2.6 m, twice his height. How tall is he?", ['1.3 m', '2.6 m', '5.2 m'], 0, pic=['?', '×', '2', '=', '2.6'], reel=False)
teach(EP, 'w4s', ['w4'], [('w4', 0.0, S(shadow=True, base=('2 m', '2.6 m'), height=('1 m', '1.3 m')), '2.6 ÷ 2 = 1.3 m')], 'babloo gilli', reel=False)
scene(EP, 'evening', ['n2'], 'shunya babloo', 'lane', reel=False)
teach(EP, 't5s', ['t5'], [('t5', 0.1, S(deg=60, base='10 m', height='?', tower=True), None), ('t5', 0.6, None, 'tan 60° ≈ 1.7')], 'shunya', reel=False)
sum_(EP, 3, 'q3', 'The tower is 10 m away, at 60°. 10 × 1.7 = ?', ['11.7 m', '17 m', '60 m'], 1, pic=['10', '×', '1.7', '=', '?'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, S(deg=60, base='10 m', height='17 m', tower=True), '10 × 1.7 = 17 m')], 'babloo shunya')
scene(EP, 'warm', ['r1', 'r2', 'r3'], 'babloo shunya gilli', 'lane', reel=False)
finish(EP, ['e1', 'e2'], 'h', 'z', 'dadi noor babloo', 'lane', tod='sunset')
