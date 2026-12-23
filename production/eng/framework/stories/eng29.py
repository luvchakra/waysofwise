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
more(EP, 'practise', [
    ('bittu', '{angry_hips} Point! Chompu must stay! Reason! Because I say so!'),
    ('rumi', '{worried_give} That is not a reason, Bittu. That is only the point again, wearing a louder hat.'),
    ('myna', 'Ask yourself, why? And when you have an answer, ask it again.'),
    ('bittu', '{thinking_chin} He should stay. Why? Because he is useful. Why? Because... he eats the rubbish!'),
    ('rumi', '{joy_cheer} And that is a real reason! Somebody could go and look at it!'),
    ('narrator', 'So they went, and they looked. And the platform was as clean as a plate.'),
], cast='rumi bittu myna', view='board', music='playful', sfx=[(5, 0.2, 'footsteps')],
    panel=[(0, flip('BECAUSE I', 'SAY SO!', head='A REASON?', mood='delayed')), (2, flip('WHY?', 'WHY?', head='ASK AGAIN')), (3, flip('HE EATS THE', 'RUBBISH', head='A REASON!', mood='happy'))])
more(EP, 'example', [
    ('rumi', '{curious_point_up} Now give an example. One real thing, that really happened.'),
    ('bittu', '{thinking_chin} On Monday, somebody dropped a whole bag of peanut shells. And by Tuesday, there was only a goat, smiling.'),
    ('myna', 'Lovely! An example is a window, dear. You open it, and the judge can see for himself.'),
    ('bittu', '{worried_fist} My tummy is still jumping. But now, it is jumping in a straight line.'),
], cast='rumi bittu myna', view='board', music='teamwork', sfx=[(1, 6.0, 'bleat')], panel=[(0, flip('POINT', 'REASON', 'EXAMPLE', head='AN ARGUMENT')), (1, flip('ON MONDAY...', head='EXAMPLE'))])
scene(EP, 'for', [
    ('aunty', '{proud_give} Respected judge, goats eat tickets. Mine has been eaten twice!'),
    ('bittu', '{worried_fist} That is... true.'),
    ('rumi', '{kind_give} [whispers] Good. Agree first. Now say, however.'),
], cast='rumi bittu aunty', music='playful', panel=flip('GOATS EAT', 'TICKETS!', head='AUNTY', mood='delayed'))
more(EP, 'slip', [
    ('bittu', '{angry_point_r} However! Aunty is always cross, and her bag is too big!'),
    ('narrator', 'It went very quiet. Aunty looked down at her bag. And she held it a little closer.'),
    ('nanu', '{kind_give} Is that an answer to the tickets, child?'),
    ('bittu', '{worried_relax} [quietly] No. That was only a stone. I threw it because I was losing.'),
    ('bittu', '{worried_pray} I am sorry, Aunty. It is a good bag. Can I try again?'),
    ('aunty', '{kind_relax} You may. It takes a strong speaker to pick up his own stone.'),
], cast='rumi bittu aunty nanu', music='calm', panel=[(0, flip('ABOUT AUNTY?', head='HOWEVER...', mood='delayed')), (2, flip('ANSWER THE', 'POINT', head='NOT THE PERSON'))])
scene(EP, 'against', [
    ('bittu', '{proud_point_up} However! He also eats all the litter. On Monday, he cleaned the whole platform.'),
    ('aunty', '{curious_chin} Hmm. But who will save my ticket?'),
    ('bittu', '{joy_give} We can make a ticket box, with a lid. Therefore, everybody wins!'),
    ('nanu', '{proud_give} However. Therefore. What fine hinges those words are.'),
], cast='rumi bittu aunty nanu', view='board', music='reveal', sfx=[(2, 3.0, 'ding')],
    panel=[(0, flip('HOWEVER,', 'HE EATS LITTER', head='BITTU')), (2, flip('THEREFORE,', 'A TICKET BOX!', head='BITTU', mood='happy'))])
more(EP, 'other', [
    ('myna', 'And now, the hardest part. Each of you will say the best thing about the other side.'),
    ('aunty', '{thinking_fan} Hmm. He did sit beside me, on the day that my train was four hours late. He only ate one glove.'),
    ('bittu', '{thinking_chin} And tickets are important. If I lost mine, I would cry. So Aunty is right to be worried.'),
    ('rumi', '{kind_relax} [whispers] Look. They are both nodding.'),
    ('narrator', 'And Chompu, who had not understood one word, felt that it was all going rather well.'),
], cast='bittu aunty chompu rumi', view='board', music='home', sfx=[(4, 4.4, 'bleat')], panel=flip('SHE IS RIGHT', 'THAT...', head='OTHER SIDE'))
scene(EP, 'win', [
    ('myna', 'The judge has decided. The goat... stays!'),
    ('bittu', '{joy_up} [cheering] Chompu! You are legal!'),
    ('aunty', '{kind_give} Well argued, my dear. And I still like you, even when you are against me.'),
], cast='bittu aunty chompu myna', music='triumph', sfx=[(1, -0.2, 'claps'), (1, 1.6, 'bleat')], panel=flip('THE GOAT', 'STAYS!', head='RESULT', mood='happy'))
more(EP, 'box', [
    ('narrator', 'They built the ticket box that same evening. Rumi held the nails, and Aunty painted it blue.'),
    ('bittu', '{proud_give} It has a lid. And a latch. And a small hole, so that he can smell the tickets, and be happy.'),
    ('aunty', '{joy_give} [laughs] You have thought about everybody. That is how one wins an argument, my dear.'),
    ('rumi', '{kind_give} And nobody lost.'),
], cast='rumi bittu aunty', music='teamwork', sfx=[(None, 0.4, 'knock'), (None, 1.0, 'knock'), (1, 1.6, 'click')],
    panel=flip('TICKET BOX', 'WITH A LID', head='THEREFORE', mood='happy'))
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
