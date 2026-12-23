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
more(EP, 'ready', [
    ('nanu', '{kind_give} A real if is a useful thing. It tells you what to get ready. If she is cold?'),
    ('rumi', '{joy_point_up} We will bring a shawl!'),
    ('nanu', '{curious_give} If she is hungry?'),
    ('bittu', '{thinking_fist} We will give her my biscuit. The whole one. I have only licked it a little.'),
    ('narrator', 'And they found a shawl, and a lamp, and a biscuit. And while their hands were busy, the storm sounded smaller.'),
], cast='rumi bittu nanu', music='teamwork', sfx=[(3, 3.6, 'boing')],
    panel=[(0, flip('IF SHE IS COLD', head='REAL IF')), (1, flip('IF SHE IS COLD', 'WE WILL BRING', 'A SHAWL', head='REAL IF')), (2, flip('IF SHE IS', 'HUNGRY', '...', head='REAL IF'))])
more(EP, 'unless', [
    ('rumi', '{curious_chin} Nanu, how do you stay so calm? Do you never have a what if?'),
    ('nanu', '{smug_give} Oh, dozens. But I ask each one, can you happen? And if you do, what will I do?'),
    ('bittu', '{thinking_fist} And if it is a whale?'),
    ('nanu', '{kind_give} Then I tell it, very politely, that this is a railway.'),
], cast='rumi bittu nanu', music='calm', sfx=[(3, 1.6, 'boing')], panel=flip('CAN IT HAPPEN?', 'WHAT WILL I DO?', head='ASK THE IF'))
scene(EP, 'second', [
    ('myna', 'Pocket two, the dreaming if. If I were a whale, I would swim through the clouds.'),
    ('rumi', '{curious_point_up} I were? Not I was?'),
    ('myna', 'For dreams, dear, the careful choice is were.'),
    ('bittu', '{joy_up} If I had wings, I would fetch her myself!'),
], cast='rumi bittu myna', view='board', music='discovery',
    panel=[(0, pic('whale')), (1, flip('IF I WERE...', 'I WOULD...', head='2: DREAM'))])
more(EP, 'dreams', [
    ('rumi', '{joy_up} My turn. If I were a lighthouse, I would shine all the way up the hill.'),
    ('bittu', '{joy_give} If Chompu were a train, he would stop at every sandwich!'),
    ('nanu', '{kind_relax} If I were young, I would walk up that track with a lantern.'),
    ('myna', 'Do you see? If, and were, and then would. It is a small boat for sailing away in.'),
    ('bittu', '{thinking_chin} It does not bring her here. But it makes the waiting softer.'),
], cast='rumi bittu nanu myna', view='board', music='playful', sfx=[(1, 3.0, 'toot')],
    panel=[(0, flip('IF I WERE...', 'I WOULD...', head='DREAM IF')), (1, pic('train')), (3, flip('IF + WERE', 'WOULD', head='DREAM IF'))])
scene(EP, 'third', [
    ('nanu', '{kind_give} And pocket three, the if that is over. If she had left early, she would have missed this storm.'),
    ('rumi', '{thinking_chin} We cannot change that one.'),
    ('nanu', '{kind_relax} No. So that is the one you may put down.'),
], cast='rumi bittu nanu', view='board', music='calm', panel=flip('IF SHE HAD LEFT', 'SHE WOULD HAVE', 'MISSED IT', head='3: OVER'))
more(EP, 'down', [
    ('bittu', '{worried_relax} [quietly] Nanu. This morning, she asked for a hug. And I said, later. I was playing.'),
    ('narrator', 'Nobody told him that it was silly. Nanu only sat down beside him, on the cold bench.'),
    ('bittu', '{worried_fist} If I had hugged her, I would have felt better.'),
    ('nanu', '{kind_give} Yes. That is pocket three. You cannot go back to this morning, child. But is there another if, in pocket one?'),
    ('rumi', '{kind_give} If she comes tonight...'),
    ('bittu', '{thinking_chin} If she comes tonight, I will hug her first. Before the biscuit. Before anything.'),
], cast='rumi bittu nanu', music='wise',
    panel=[(2, flip('IF I HAD...', 'I WOULD HAVE...', head='IT IS OVER')), (5, flip('IF SHE COMES', 'I WILL...', head='IT CAN HAPPEN'))])
scene(EP, 'quiz', [
    ('myna', 'Your turn. If it rains tomorrow, we will stay in. Real, dream, or over?'),
    ('bittu', '{proud_hips} Real! Very real. I am standing in it.'),
], cast='rumi bittu myna', view='board', gap=2.0, music='playful', sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('IF IT RAINS,', 'WE WILL STAY IN', head='YOUR TURN')), (1, flip('IF IT RAINS,', 'WE WILL STAY IN', 'REAL!', head='YOUR TURN', mood='happy'))])
more(EP, 'light', [
    ('nanu', '{thinking_chin} The telephone says that a tree fell on the line. The driver has stopped, and they are moving it, slowly and safely.'),
    ('bittu', '{shock_give} So it was not a whale.'),
    ('rumi', '{joy_give} It was not a whale. If you hold my hand, I will hold yours.'),
    ('bittu', '{kind_relax} That is a real one.'),
    ('narrator', 'And they stood at the edge of the light, two small shadows and one long one, and they listened.'),
], cast='rumi bittu nanu', music='calm', sfx=[(None, 0.1, 'bell')], panel=pic('storm'))
scene(EP, 'train', [
    ('rumi', '{shock_point_up} [excited] Listen! A horn!'),
    ('bittu', '{joy_up} [shouting] It came! Mummy! Mummy, we have no whales!'),
], cast='rumi bittu nanu', music='triumph', sfx=[(None, 0.0, 'horn'), (0, 1.6, 'chug')], panel=pic('storm', light=1.0),
    train_x=ease(1100, 60, 1.0, 4.5), train_moving=1.0, post=0.9)
more(EP, 'hug', [
    ('narrator', 'And he did not wait for the train to stop talking. He ran straight into her arms, and he stayed there.'),
    ('rumi', '{kind_relax} He forgot the biscuit.'),
    ('nanu', '{smug_give} He did not forget it. Look at Chompu.'),
], cast='rumi nanu', music='home', sfx=[(None, 0.1, 'footsteps'), (2, 2.2, 'chew')], panel=flip('ARRIVED', head='HILL TRAIN', mood='happy'))
scene(EP, 'heart', [
    ('narrator', 'Some ifs are worries, some are wishes, and some are already over. '
                 'Which one is in your pocket tonight, little one? You can tell it to someone who loves you.'),
], cast='rumi bittu nanu', music='wise', rain=False, train_x=60, panel=pic('moon'), post=0.8)
ending(EP, 'night', rain=False)
