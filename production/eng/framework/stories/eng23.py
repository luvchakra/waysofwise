"""Advanced 3: conditionals. A stormy night full of ifs."""
from eng.kit import *

EP = story('eng23', 'If the Train Comes Late...', tod='night', rain=True,
           nugget='If worries knock, sort your ifs!',
           sub='If it comes, we will wait: real. If I were a whale, I would fly: a dream. If we had left early, we would have won: over.',
           quotes=[('Conditional sentences', 'Secondary English grammar, Classes 9 and 10'),
                   ('Clauses, a review', 'Class 11 English Core, grammar')])

scene(EP, 'cold', [
    ('narrator', "The hills were dark, the rain was loud, and Bittu's mother was on the late train."),
    ('bittu', '{worried_fist} What if it is lost? What if a whale ate it?'),
    ('rumi', '{curious_shrug} A whale? In the mountains?'),
    ('bittu', '{shock_up} But what if!'),
], cast='rumi bittu', music='twist', panel=pic('storm'))
scene(EP, 'cliffhanger', [
    ('narrator', 'Far down the line, one tiny light blinked, and went out. Nobody spoke. What was happening on the hill?'),
], cast='rumi bittu', view='board', act=dict(expr=dict(rumi='worried', bittu='worried')),
    panel=pic('storm', light=0.15))
series_intro(EP)
scene(EP, 'first', [
    ('nanu', '{kind_give} Come, stand by me. Let us sort your ifs into three pockets.'),
    ('myna', 'Pocket one, the real if. If the train comes late, we will wait. That can happen.'),
    ('bittu', '{thinking_chin} If Mummy comes, I will hug her.'),
], cast='rumi bittu nanu myna', view='board', music='calm',
    panel=[(0, flip('IF IT COMES', 'LATE, WE WILL', 'WAIT', head='1: REAL')), (2, flip('IF SHE COMES,', 'I WILL HUG HER', head='1: REAL'))])
scene(EP, 'second', [
    ('myna', 'Pocket two, the dreaming if. If I were a whale, I would swim through the clouds.'),
    ('rumi', '{curious_point_up} I were? Not I was?'),
    ('myna', 'For dreams, dear, the careful choice is were.'),
    ('bittu', '{joy_up} If I had wings, I would fetch her myself!'),
], cast='rumi bittu myna', view='board', music='discovery',
    panel=[(0, pic('whale')), (1, flip('IF I WERE...', 'I WOULD...', head='2: DREAM'))])
scene(EP, 'third', [
    ('nanu', '{kind_give} And pocket three, the if that is over. If she had left early, she would have missed this storm.'),
    ('rumi', '{thinking_chin} We cannot change that one.'),
    ('nanu', '{kind_relax} No. So that is the one you may put down.'),
], cast='rumi bittu nanu', view='board', music='calm', panel=flip('IF SHE HAD LEFT', 'SHE WOULD HAVE', 'MISSED IT', head='3: OVER'))
scene(EP, 'quiz', [
    ('myna', 'Your turn. If it rains tomorrow, we will stay in. Real, dream, or over?'),
    ('bittu', '{proud_hips} Real! Very real. I am standing in it.'),
], cast='rumi bittu myna', view='board', gap=2.0, music='playful', sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('IF IT RAINS,', 'WE WILL STAY IN', head='YOUR TURN')), (1, flip('IF IT RAINS,', 'WE WILL STAY IN', 'REAL!', head='YOUR TURN', mood='happy'))])
scene(EP, 'train', [
    ('rumi', '{shock_point_up} [excited] Listen! A horn!'),
    ('bittu', '{joy_up} [shouting] It came! Mummy! Mummy, we have no whales!'),
], cast='rumi bittu nanu', music='triumph', sfx=[(None, 0.0, 'horn'), (0, 1.6, 'chug')], panel=pic('storm', light=1.0),
    train_x=ease(1100, 60, 1.0, 4.5), train_moving=1.0, post=0.9)
scene(EP, 'heart', [
    ('narrator', 'Some ifs are worries, some are wishes, and some are already over. '
                 'Which one is in your pocket tonight, little one? You can tell it to someone who loves you.'),
], cast='rumi bittu nanu', music='wise', rain=False, train_x=60, panel=pic('moon'), post=0.8)
ending(EP, 'night', rain=False)
