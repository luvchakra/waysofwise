"""Intermediate 9: idioms. Bittu waits in the rain for the first puppy to fall."""
from eng.kit import *

EP = story('eng19', 'Raining Cats and Dogs at Shabdpur', rain=True, tod='dusk',
           nugget='Words in fancy dress? Idioms!',
           sub='An idiom says one thing and means another. Raining cats and dogs: raining very hard. A piece of cake: very easy.',
           quotes=[('Idioms', 'Class 8 English (Poorvi), "Somebody\'s Mother" and "Magnifying Glass"'),
                   ('Idioms and phrases', 'Middle school English, Classes 6 to 8')])

scene(EP, 'cold', [
    ('aunty', '{shock_up} [shouting] Quick, open the umbrella! It is raining cats and dogs!'),
    ('bittu', '{shock_up} Cats and dogs? Oh no! I will catch them!'),
    ('narrator', 'And he ran out into the rain, with a basket.'),
], cast='rumi bittu aunty', music='playful', panel=[(1, pic('cats_dogs'))])
scene(EP, 'cliffhanger', [
    ('narrator', 'There he stood, dripping wet, waiting for the first puppy. Would one ever fall?'),
], cast='bittu', view='board', music='twist', act=dict(arms=dict(bittu='up'), expr=dict(bittu='curious')))
series_intro(EP)
scene(EP, 'idiom', [
    ('rumi', '{joy_give} [laughs] Bittu, come in! It is an idiom. The words say one thing, and mean another.'),
    ('aunty', '{kind_give} I only meant that it is raining very hard, my dear.'),
    ('bittu', '{worried_fist} So... no puppies?'),
], cast='rumi bittu aunty', view='board', music='calm',
    panel=[(0, flip('CATS AND DOGS', head='IT SAYS')), (1, flip('RAINING VERY', 'HARD', head='IT MEANS'))])
scene(EP, 'cake', [
    ('nanu', '{kind_give} Do not worry. Learning idioms is a piece of cake.'),
    ('bittu', '{joy_up} [excited] There is cake?'),
    ('myna', 'It means it is easy, dear.'),
    ('bittu', '{worried_shrug} No puppies. No cake. I do not like idioms.'),
], cast='rumi bittu nanu myna', place='room', music='playful', sfx=[(1, -0.1, 'ding'), (3, 0.2, 'boing')], panel=pic('cake'), rain=False)
scene(EP, 'bag', [
    ('rumi', '{smug_point_up} Try this one. Nanu let the cat out of the bag.'),
    ('bittu', '{thinking_chin} There is no cat. There is no bag. So... he told a secret?'),
    ('rumi', '{joy_cheer} You got it!'),
    ('myna', 'You cannot open an idiom word by word. Look at the story around it.'),
], cast='rumi bittu myna', place='room', view='board', music='reveal', sfx=[(2, 0, 'ding')], panel=pic('cat_bag'), rain=False)
scene(EP, 'quiz', [
    ('myna', 'Your turn. Aunty says, I am all ears. What is she doing?'),
    ('aunty', '{smug_fan} Listening, of course! I have only two, and lovely earrings on both.'),
], cast='rumi aunty myna', place='room', view='board', gap=2.0, sfx=[(1, -0.2, 'ding')], rain=False,
    panel=[(0, flip('I AM ALL EARS', head='YOUR TURN')), (1, flip('I AM ALL EARS', 'I AM LISTENING', head='YOUR TURN', mood='happy'))])
scene(EP, 'kitten', [
    ('rumi', '{curious_chin} Wait. Who said meow?'),
    ('bittu', '{joy_up} [excited] I told you! I told you it was raining cats!'),
], cast='rumi bittu', music='discovery', sfx=[(None, 0.1, 'meow')], front=[('umbrella', 850, 1720, 0.95, dict(open=1.0)), ('kitten', 850, 1720, 0.62)],
    xs=[190, 470], panel=pic('cats_dogs'))
scene(EP, 'heart', [
    ('narrator', 'Sometimes words wear fancy dress, little one, just for fun. So what do you think it means, '
                 'when your heart is over the moon?'),
], cast='rumi bittu', music='wise', rain=False, tod='sunset', front=[('kitten', 850, 1720, 0.62)], xs=[190, 470], panel=pic('moon'), post=0.8)
ending(EP, 'sunset', rain=False)
