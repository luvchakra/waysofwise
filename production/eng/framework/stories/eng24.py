"""Advanced 4: simile, metaphor, personification. Something growls behind the curtain."""
from eng.kit import *

EP = story('eng24', 'As Brave as a Lion', tod='night',
           nugget='Paint it with words!',
           sub='Simile: as brave as a lion. Metaphor: she is a lion. Personification: the wind whispered.',
           quotes=[('Simile and metaphor', 'Class 7 English (Poorvi), "Try Again"'),
                   ('Simile, metaphor and personification', 'Class 8 English (Poorvi), "Harvest Hymn"')])

scene(EP, 'cold', [
    ('narrator', 'Tonight, Rumi had to read her own poem to the whole station. Her knees were shaking.'),
    ('rumi', '{worried_fist} My tummy is a washing machine.'),
    ('bittu', '{shock_up} What? Where do you put the soap?'),
], cast='rumi bittu', music='playful', panel=flip('TONIGHT AT 8', 'A POEM', 'BY RUMI', head='POETRY NIGHT'))
scene(EP, 'cliffhanger', [
    ('narrator', 'Then, from behind the curtain, came a low, deep growl. Was there really a lion at Shabdpur?'),
], cast='rumi', view='board', music='twist', act=dict(expr=dict(rumi='shock')), panel=flip('G R R R R R', head='???', mood='cancelled', wobble=1.0))
series_intro(EP)
scene(EP, 'roar', [
    ('bittu', '{joy_up} [roaring] Roar! I am a lion!'),
    ('rumi', '{joy_give} [laughs] You growl like a lion with a cold!'),
    ('myna', 'Stop there! You have each painted a picture with words.'),
], cast='rumi bittu myna', music='reveal', panel=pic('lion'))
scene(EP, 'simile', [
    ('myna', 'Like a lion. As brave as a lion. Like and as are the brushes of a simile.'),
    ('rumi', '{curious_chin} And he is a lion? With no like, and no as?'),
    ('myna', 'That is a metaphor. It does not compare. It simply becomes.'),
    ('bittu', '{proud_hips} I have become.'),
], cast='rumi bittu myna', view='board', music='teamwork', sfx=[(3, 1.2, 'boing')],
    panel=[(0, flip('AS BRAVE AS', 'A LION', head='SIMILE')), (1, flip('HE IS A LION', head='METAPHOR'))])
scene(EP, 'moon', [
    ('nanu', '{kind_point_up} Look up. The moon is a silver coin.'),
    ('bittu', '{thinking_chin} No. The moon is like a biscuit that somebody has bitten.'),
    ('rumi', '{kind_relax} And the wind is whispering to it.'),
    ('myna', 'A whispering wind! When things act like people, that is personification.'),
], cast='rumi bittu nanu myna', view='board', music='calm',
    panel=[(0, pic('moon', coin=True)), (1, pic('moon')), (3, flip('THE WIND', 'WHISPERS', head='PERSONIFICATION'))])
scene(EP, 'quiz', [
    ('bittu', '{smug_point_up} Your turn! Rumi is a star. Simile or metaphor?'),
    ('myna', 'Metaphor. No like, no as. And quite true.'),
], cast='rumi bittu myna', view='board', gap=2.0, music='playful', sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('RUMI IS', 'A STAR', head='YOUR TURN')), (1, flip('METAPHOR!', head='YOUR TURN', mood='happy'))])
scene(EP, 'poem', [
    ('rumi', '{kind_book} [softly] My fear was a mouse in a very big hall. It squeaked like a door, and then, not at all.'),
    ('aunty', '{joy_up} [cheering] Wonderful! Wonderful!'),
], cast='rumi bittu aunty', music='home', sfx=[(1, -0.2, 'claps')],
    panel=paper('My fear was a mouse', 'in a very big hall.', 'It squeaked like a door,', 'and then, not at all.', size=33), post=0.7)
scene(EP, 'heart', [
    ('narrator', 'When a feeling is too big to explain, little one, give it a picture. '
                 'How is your heart tonight? As light as what?'),
], cast='rumi bittu', music='wise', panel=pic('moon'), post=0.8)
ending(EP, 'night')
