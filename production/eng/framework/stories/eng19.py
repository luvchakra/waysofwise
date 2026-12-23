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
more(EP, 'basket', [
    ('bittu', '{worried_shrug} But I brought a basket. And a blanket. And I had already chosen a name.'),
    ('rumi', '{curious_give} What name?'),
    ('bittu', '{worried_relax} Umbrella.'),
    ('aunty', '{kind_give} [laughs] That is a wonderful name for a puppy. Come here, let me dry your ears.'),
    ('bittu', '{thinking_chin} But why do people not just say, it is raining very hard?'),
    ('aunty', '{smug_give} Because, my dear, now you will remember this rain for your whole life.'),
], cast='rumi bittu aunty', music='home', rain=True, sfx=[(2, 0.2, 'boing')], panel=pic('cats_dogs'))
more(EP, 'dry', [
    ('narrator', 'So Aunty rubbed his head with her second best shawl, until his hair stood up like a brush.'),
    ('bittu', '{thinking_chin} Do other words do that, too? Say one thing, and mean another?'),
    ('nanu', '{smug_give} Hundreds, child. If you keep your ears open, one will walk past in a minute.'),
    ('bittu', '{proud_hips} My ears are open. They are always open. I cannot close them.'),
], cast='bittu aunty nanu', music='calm', rain=True, sfx=[(3, 2.8, 'boing')], panel=flip('KEEP YOUR', 'EARS OPEN', head='IT SAYS'))
scene(EP, 'cake', [
    ('nanu', '{kind_give} Do not worry. Learning idioms is a piece of cake.'),
    ('bittu', '{joy_up} [excited] There is cake?'),
    ('myna', 'It means it is easy, dear.'),
    ('bittu', '{worried_shrug} No puppies. No cake. I do not like idioms.'),
], cast='rumi bittu nanu myna', place='room', music='playful', sfx=[(1, -0.1, 'ding'), (3, 0.2, 'boing')], panel=pic('cake'), rain=False)
more(EP, 'leg', [
    ('nanu', '{smug_give} When I was small, my teacher told me to hold my tongue.'),
    ('bittu', '{shock_cover_eyes} With your fingers?'),
    ('nanu', '{joy_give} [laughs] I did! For a whole lesson! He only wanted me to be quiet.'),
    ('rumi', '{curious_point_up} And once, Aunty told me that Raja cost an arm and a leg.'),
    ('bittu', '{worried_fist} Whose?'),
    ('myna', 'Nobody\'s, dear. It means that he was very expensive. Everybody still has all their legs.'),
], cast='rumi bittu nanu myna', place='room', view='board', music='playful', sfx=[(1, 0.2, 'boing'), (4, 0.2, 'boing')],
    panel=[(0, flip('HOLD YOUR', 'TONGUE', head='IT SAYS')), (2, flip('BE QUIET', head='IT MEANS')), (3, flip('AN ARM', 'AND A LEG', head='IT SAYS')), (5, flip('VERY EXPENSIVE', head='IT MEANS'))])
scene(EP, 'bag', [
    ('rumi', '{smug_point_up} Try this one. Nanu let the cat out of the bag.'),
    ('bittu', '{thinking_chin} There is no cat. There is no bag. So... he told a secret?'),
    ('rumi', '{joy_cheer} You got it!'),
    ('myna', 'You cannot open an idiom word by word. Look at the story around it.'),
], cast='rumi bittu myna', place='room', view='board', music='reveal', sfx=[(2, 0, 'ding')], panel=pic('cat_bag'), rain=False)
more(EP, 'story', [
    ('myna', 'Let us try your new ears, dears. The bell rang, and Rumi had butterflies in her stomach. It was her first exam.'),
    ('bittu', '{thinking_chin} She did not eat them. She would never eat a butterfly.'),
    ('rumi', '{kind_give} Look at the story around it, Bittu. A first exam. How would you feel?'),
    ('bittu', '{worried_fist} All fluttery, in here. Oh! She was nervous!'),
    ('myna', 'You worked it out all by yourself. The story whispered the answer.'),
    ('bittu', '{proud_hips} And I did not even open the bag.'),
], cast='rumi bittu myna', place='room', view='board', music='discovery', sfx=[(3, 1.8, 'ding')],
    panel=[(0, flip('BUTTERFLIES IN', 'MY STOMACH', head='IT SAYS')), (4, flip('I AM NERVOUS', head='IT MEANS', mood='happy'))])
more(EP, 'hindi', [
    ('rumi', '{joy_point_up} We have them at home, too! My grandmother says that somebody\'s nose was cut.'),
    ('bittu', '{shock_up} Ouch!'),
    ('nanu', '{kind_give} It only means that they felt ashamed, child. Every language keeps a box of fancy dress.'),
    ('bittu', '{thinking_chin} So when Mummy says that I have eaten her brain...'),
    ('rumi', '{joy_give} [laughs] It means that you talk too much!'),
    ('bittu', '{smug_shrug} Good. Because I would never eat that. Unless it was cake.'),
], cast='rumi bittu nanu', place='room', music='playful', sfx=[(1, 0, 'boing'), (5, 2.4, 'boing')], panel=flip('NOSE CUT?', 'BRAIN EATEN?', head='AT HOME'))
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
more(EP, 'name', [
    ('rumi', '{kind_give} She is so small. She is shivering. The rain must have washed her out of her box.'),
    ('bittu', '{kind_give} I have a blanket. And I have a basket. I told you I would need them.'),
    ('narrator', 'He made a little nest, and he tucked in the corners, the way that his mother does.'),
    ('rumi', '{curious_chin} She needs a name, Bittu.'),
    ('bittu', '{joy_give} She has one. Umbrella!'),
], cast='rumi bittu', music='home', rain=False, tod='sunset', front=[('kitten', 850, 1720, 0.62)], xs=[190, 470], sfx=[(4, 1.8, 'meow')])
scene(EP, 'heart', [
    ('narrator', 'Sometimes words wear fancy dress, little one, just for fun. So what do you think it means, '
                 'when your heart is over the moon?'),
], cast='rumi bittu', music='wise', rain=False, tod='sunset', front=[('kitten', 850, 1720, 0.62)], xs=[190, 470], panel=pic('moon'), post=0.8)
ending(EP, 'sunset', rain=False)
