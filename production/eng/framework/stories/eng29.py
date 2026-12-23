"""Advanced 9: debate and argument. Should goats be allowed on the platform?"""
from eng.kit import *

EP = story('eng29', 'The Great Platform Debate',
           nugget='Loud is not right. Reasons are!',
           sub='Make a point, give a reason, show an example. Listen, agree where you can, then say however.',
           quotes=[('Debate and speech writing', 'Class 11 English Core, writing'),
                   ('Building an argument', 'Secondary English, Classes 9 to 12')])

scene(EP, 'cold', [
    ('narrator', "A letter came to Nanu's desk. And it was all about Chompu."),
    ('nanu', '{worried_give} It says, no more goats on the platform.'),
    ('bittu', '{angry_fist} [shouting] No! You are all horrible!'),
], cast='bittu nanu chompu', music='calm', sfx=[(2, 1.8, 'bleat')], panel=[(0, paper('No more goats', 'on the platform!', title='NEW RULE'))])
scene(EP, 'cliffhanger', [
    ('narrator', 'Shouting would not save him. By sunset, somebody had to win with words. Could a six year old do it?'),
], cast='bittu chompu', view='board', music='twist', act=dict(expr=dict(bittu='worried')))
series_intro(EP)
scene(EP, 'pre', [
    ('myna', 'A debate, then! First, your point. Next, your reason. Then, an example.'),
    ('rumi', '{kind_give} And listen to her, Bittu. Answer what Aunty says. Never who she is.'),
], cast='rumi bittu myna', view='board', music='teamwork', panel=flip('POINT', 'REASON', 'EXAMPLE', head='AN ARGUMENT'))
scene(EP, 'for', [
    ('aunty', '{proud_give} Respected judge, goats eat tickets. Mine has been eaten twice!'),
    ('bittu', '{worried_fist} That is... true.'),
    ('rumi', '{kind_give} [whispers] Good. Agree first. Now say, however.'),
], cast='rumi bittu aunty', music='playful', panel=flip('GOATS EAT', 'TICKETS!', head='AUNTY', mood='delayed'))
scene(EP, 'against', [
    ('bittu', '{proud_point_up} However! He also eats all the litter. On Monday, he cleaned the whole platform.'),
    ('aunty', '{curious_chin} Hmm. But who will save my ticket?'),
    ('bittu', '{joy_give} We can make a ticket box, with a lid. Therefore, everybody wins!'),
    ('nanu', '{proud_give} However. Therefore. What fine hinges those words are.'),
], cast='rumi bittu aunty nanu', view='board', music='reveal', sfx=[(2, 3.0, 'ding')],
    panel=[(0, flip('HOWEVER,', 'HE EATS LITTER', head='BITTU')), (2, flip('THEREFORE,', 'A TICKET BOX!', head='BITTU', mood='happy'))])
scene(EP, 'win', [
    ('myna', 'The judge has decided. The goat... stays!'),
    ('bittu', '{joy_up} [cheering] Chompu! You are legal!'),
    ('aunty', '{kind_give} Well argued, my dear. And I still like you, even when you are against me.'),
], cast='bittu aunty chompu myna', music='triumph', sfx=[(1, -0.2, 'claps'), (1, 1.6, 'bleat')], panel=flip('THE GOAT', 'STAYS!', head='RESULT', mood='happy'))
scene(EP, 'quiz', [
    ('rumi', '{curious_point_up} Your turn! Homework should be shorter. That is a point. Can you give a reason?'),
    ('bittu', '{smug_hips} Because then, there is less for the goat to eat.'),
], cast='rumi bittu', view='board', gap=2.4, music='playful', sfx=[(1, 2.4, 'boing')],
    panel=flip('HOMEWORK SHOULD', 'BE SHORTER', 'BECAUSE...', head='YOUR TURN'))
scene(EP, 'heart', [
    ('narrator', 'You can disagree with somebody, little one, and still share your laddoo. '
                 'Whose side could you listen to today, before you answer?'),
], cast='rumi bittu aunty', music='wise', tod='sunset', panel=flip('LISTEN', 'THEN SPEAK', head='A GOOD DEBATE'), post=0.8)
ending(EP, 'sunset')
