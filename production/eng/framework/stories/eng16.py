"""Intermediate 6: active and passive voice. A ticket is missing, and one sentence is hiding somebody."""
from eng.kit import *

EP = story('eng16', 'The Ticket Was Eaten by Chompu',
           nugget='Who did it? Put them first!',
           sub='Active: Chompu ate the ticket. Passive: the ticket was eaten by Chompu. The doer can move, or even hide.',
           quotes=[('Active and passive voice', 'Class 8 English (Poorvi), "Bibha Chowdhuri"'),
                   ('Changing the voice of a verb', 'Middle school English grammar, Classes 6 to 8')])

scene(EP, 'cold', [
    ('nanu', '{shock_shrug} My last ticket! Who ate it?'),
    ('bittu', '{worried_hips} The ticket... was eaten.'),
    ('rumi', '{smug_hips} Was eaten? Eaten by whom?'),
], cast='rumi bittu nanu', music='playful', sfx=[(None, 0.1, 'chew'), (1, 1.6, 'gulp')], panel=paper('TICKET', '[] [] []', title='One only'))
scene(EP, 'cliffhanger', [
    ('narrator', 'What a slippery little sentence! Somebody has been left out of it. Can you guess who?'),
], cast='bittu chompu', view='board', music='twist', panel=flip('THE TICKET', 'WAS EATEN', 'BY ? ? ?', head='MYSTERY', mood='delayed'),
    act=dict(expr=dict(bittu='worried'), chompu=dict(chew=1.0, paper=0.6)))
series_intro(EP)
scene(EP, 'active', [
    ('myna', 'Aha! The passive voice. The ticket sits in front, and the doer hides at the back.'),
    ('rumi', '{joy_point_up} Chompu ate the ticket. That is active. The doer comes first!'),
    ('myna', 'Now turn it round. Bring the ticket forward. Add was. Then use eaten, the third form.'),
], cast='rumi bittu myna', view='board', music='teamwork',
    panel=[(0, flip('CHOMPU ATE', 'THE TICKET', head='WHO DID IT?')),
           (1, flip('CHOMPU ATE', 'THE TICKET', head='ACTIVE')),
           (2, flip('THE TICKET', 'WAS EATEN', 'BY CHOMPU', head='PASSIVE', mood='delayed'))])
scene(EP, 'try', [
    ('bittu', '{joy_up} The bell was rung by Nanu! The songs were sung by birds!'),
    ('nanu', '{kind_give} Sometimes it is useful. This station was built long ago. Nobody knows by whom.'),
    ('rumi', '{curious_chin} So we use it when we do not know who did it.'),
    ('myna', 'Or when somebody does not want us to know. Hmm, Bittu?'),
], cast='rumi bittu nanu myna', sfx=[(0, 0.6, 'bell'), (0, 2.6, 'birds')], panel=flip('THE BELL', 'WAS RUNG', 'BY NANU', head='PASSIVE'))
scene(EP, 'quiz', [
    ('rumi', '{curious_point_up} Your turn! Aunty lost the key. Now start with the key.'),
    ('myna', 'The key was lost by Aunty. Well done, you!'),
], cast='rumi bittu myna', view='board', gap=2.2, sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('AUNTY LOST', 'THE KEY', head='YOUR TURN')), (1, flip('THE KEY', 'WAS LOST', 'BY AUNTY', head='YOUR TURN', mood='happy'))])
scene(EP, 'truth', [
    ('bittu', '{worried_pray} [quietly] Nanu, the ticket was fed to Chompu. By me.'),
    ('rumi', '{kind_give} Try it the active way.'),
    ('bittu', '{worried_relax} I fed it to him. He looked so hungry. I am sorry.'),
    ('nanu', '{kind_give} [warmly] Thank you, child. That was the shortest sentence today, and the bravest.'),
], cast='rumi bittu nanu', music='calm', panel=flip('I DID IT', head='ACTIVE'), act=dict(expr=dict(nanu='kind')))
scene(EP, 'heart', [
    ('narrator', 'Mistakes were made is easy to say. I made a mistake is harder, and so much braver. '
                 'Which one will you try, little one?'),
], cast='rumi bittu nanu', music='wise', tod='sunset', panel=flip('I MADE', 'A MISTAKE', head='A BRAVE LINE'), post=0.8)
ending(EP, 'sunset')
