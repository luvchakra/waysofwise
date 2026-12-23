"""Advanced 5: reading a poem. Robert Frost, 'The Road Not Taken' (1915, public domain)."""
from eng.kit import *

EP = story('eng25', 'Two Roads at Shabdpur', tod='sunset',
           nugget='A poem has an upstairs!',
           sub='Read what happens. Then ask what it stands for. Two roads can be a walk in a wood, and also a choice.',
           quotes=[('The poem read here', 'Robert Frost, "The Road Not Taken" (1915)'),
                   ('Reading poems: symbol and theme', 'Secondary English, Classes 9 to 12')])

scene(EP, 'cold', [
    ('narrator', 'Rumi had two tickets in her hand, for the very same morning, and only one of her.'),
    ('bittu', '{curious_give} Music school, or star camp? Easy. Cut yourself in half!'),
    ('rumi', '{worried_shrug} Nanu, what if I choose the wrong one?'),
], cast='rumi bittu nanu', music='calm', panel=flip('MUSIC SCHOOL', 'STAR CAMP', 'BOTH AT 9:00', head='DEPARTURES', mood='delayed'))
scene(EP, 'cliffhanger', [
    ('narrator', 'Nanu gave no answer. He only opened an old, old book, at a yellow wood. What was waiting inside it?'),
], cast='rumi bittu nanu', view='board', music='twist', panel=pic('roads'), act=dict(expr=dict(rumi='curious', bittu='curious', nanu='kind')))
series_intro(EP)
scene(EP, 'read', [
    ('nanu', '{kind_book} [softly] Two roads diverged in a yellow wood, and sorry I could not travel both.'),
    ('rumi', '{shock_give} He is stuck! Just like me!'),
    ('bittu', '{thinking_chin} Diverged?'),
    ('nanu', '{kind_give} It means they parted, and went different ways.'),
], cast='rumi bittu nanu', place='room', view='board', music='wise',
    panel=[(0, paper('Two roads diverged', 'in a yellow wood,', 'And sorry I could not', 'travel both...', size=36)), (3, pic('roads'))])
scene(EP, 'floors', [
    ('myna', 'A poem is a house with two floors, dears. Downstairs, a man, a wood, two paths. And upstairs?'),
    ('rumi', '{thinking_chin} Upstairs, it is not about walking. It is about choosing.'),
    ('myna', 'So the road is a symbol. One thing, standing for something bigger.'),
], cast='rumi bittu myna', place='room', view='board', music='discovery', sfx=[(1, 2.0, 'ding')],
    panel=[(0, flip('UPSTAIRS: ?', 'DOWNSTAIRS:', 'A MAN, TWO ROADS', head='A POEM')), (1, flip('UPSTAIRS:', 'A CHOICE', 'DOWNSTAIRS:', 'A MAN, TWO ROADS', head='A POEM'))])
scene(EP, 'last', [
    ('rumi', '{kind_book} I took the one less traveled by, and that has made all the difference.'),
    ('bittu', '{joy_point_up} So the quiet road was better!'),
    ('nanu', '{smug_give} Are you sure? Look higher up. He says both were worn about the same.'),
    ('rumi', '{shock_up} [gasps] So nobody could know! He just chose, and walked, and made it his.'),
], cast='rumi bittu nanu', place='room', view='board', music='reveal',
    panel=[(0, paper('I took the one', 'less traveled by,', 'And that has made', 'all the difference.', size=36)), (2, pic('roads', glow=1))])
scene(EP, 'quiz', [
    ('myna', 'Your turn. In a story, the sun comes up after a sad night. What could that sunrise stand for?'),
    ('bittu', '{joy_up} Hope! Or breakfast.'),
], cast='rumi bittu myna', place='room', view='board', gap=2.4, music='playful', sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('SUNRISE = ?', head='YOUR TURN')), (1, flip('SUNRISE = HOPE', head='YOUR TURN', mood='happy'))])
scene(EP, 'choose', [
    ('rumi', '{joy_cheer} Star camp. And I will sing all the way there.'),
], cast='rumi bittu nanu', music='home', sfx=[(0, 1.8, 'whistle')], panel=flip('STAR CAMP', 'ON TIME', head='DEPARTURES'))
scene(EP, 'heart', [
    ('narrator', 'There is not always a right road, little one. There is the road you walk with your whole heart. '
                 'Which small road did you choose today?'),
], cast='rumi bittu nanu', music='wise', panel=pic('roads', glow=1), post=0.8)
ending(EP, 'sunset')
