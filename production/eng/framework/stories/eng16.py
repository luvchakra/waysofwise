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
more(EP, 'board', [
    ('narrator', 'So Bittu took the chalk, because he liked chalk, and because everybody was looking at him.'),
    ('bittu', '{thinking_chin} The dog chased the ball. So... the ball was chased by the dog?'),
    ('myna', 'Lovely. The same dog. The same ball. Only the front seat has changed.'),
    ('rumi', '{curious_point_up} And the little word was changes too. One ball was chased. Two balls were chased.'),
    ('bittu', '{smug_give} And the poor dog got tired both times.'),
], cast='rumi bittu myna', view='board', music='playful', sfx=[(None, 0.2, 'chalk'), (4, 1.6, 'boing')],
    panel=[(0, flip('THE DOG CHASED', 'THE BALL', head='ACTIVE')), (2, flip('THE BALL', 'WAS CHASED', 'BY THE DOG', head='PASSIVE'))])
scene(EP, 'try', [
    ('bittu', '{joy_up} The bell was rung by Nanu! The songs were sung by birds!'),
    ('nanu', '{kind_give} Sometimes it is useful. This station was built long ago. Nobody knows by whom.'),
    ('rumi', '{curious_chin} So we use it when we do not know who did it.'),
    ('myna', 'Or when somebody does not want us to know. Hmm, Bittu?'),
], cast='rumi bittu nanu myna', sfx=[(0, 0.6, 'bell'), (0, 2.6, 'birds')], panel=flip('THE BELL', 'WAS RUNG', 'BY NANU', head='PASSIVE'))
more(EP, 'proof', [
    ('nanu', '{thinking_chin} Then let us be detectives. That ticket was kept in the drawer. The drawer was opened. The ticket was taken.'),
    ('rumi', '{shock_give} Three things were done, and we do not know who did a single one!'),
    ('narrator', 'Bittu looked at his left shoe. Then he looked at his right shoe. They were very interesting shoes.'),
    ('nanu', '{curious_shrug} And that ticket belonged to an old lady. She is going to see her new grandson.'),
    ('bittu', '{worried_fist} [quietly] A new one? How new?'),
    ('nanu', '{worried_relax} Two days old, child.'),
], cast='rumi bittu nanu', music='twist', panel=flip('WAS KEPT', 'WAS OPENED', 'WAS TAKEN', head='BY WHOM?', mood='delayed'))
scene(EP, 'quiz', [
    ('rumi', '{curious_point_up} Your turn! Aunty lost the key. Now start with the key.'),
    ('myna', 'The key was lost by Aunty. Well done, you!'),
], cast='rumi bittu myna', view='board', gap=2.2, sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('AUNTY LOST', 'THE KEY', head='YOUR TURN')), (1, flip('THE KEY', 'WAS LOST', 'BY AUNTY', head='YOUR TURN', mood='happy'))])
more(EP, 'news', [
    ('nanu', '{smug_give} The newspaper loves the passive. Mangoes were stolen. A window was broken.'),
    ('rumi', '{thinking_chin} Because nobody knows yet who did it?'),
    ('nanu', '{kind_give} Sometimes. And sometimes, because somebody does know, and would rather not say.'),
    ('bittu', '{worried_cover_eyes} [quietly] I do not like the newspaper.'),
], cast='rumi bittu nanu', music='twist', sfx=[(3, 0.2, 'boing')], panel=paper('Mangoes were stolen.', 'A window was broken.', title='NEWS'))
more(EP, 'when', [
    ('rumi', '{curious_chin} Ma\'am, which one is better? Active, or passive?'),
    ('myna', 'Neither, dear. They are two lamps. Point the light at the doer, and it is active. Point it at the thing, and it is passive.'),
    ('rumi', '{joy_point_up} The bridge was finished today. I care about the bridge!'),
    ('myna', 'And, my grandmother built it. Now I care about your grandmother.'),
    ('bittu', '{thinking_fist} And if someone turns the lamp off, so that nobody can see?'),
    ('myna', '[gently] Then, dear, somebody ought to turn it on again.'),
], cast='rumi bittu myna', view='board', music='calm',
    panel=[(0, flip('ACTIVE?', 'PASSIVE?', head='WHICH LAMP?')), (2, flip('THE BRIDGE WAS', 'FINISHED TODAY', head='LOOK AT IT')), (3, flip('MY GRANDMOTHER', 'BUILT IT', head='LOOK AT HER'))])
scene(EP, 'truth', [
    ('bittu', '{worried_pray} [quietly] Nanu, the ticket was fed to Chompu. By me.'),
    ('rumi', '{kind_give} Try it the active way.'),
    ('bittu', '{worried_relax} I fed it to him. He looked so hungry. I am sorry.'),
    ('nanu', '{kind_give} [warmly] Thank you, child. That was the shortest sentence today, and the bravest.'),
], cast='rumi bittu nanu', music='calm', panel=flip('I DID IT', head='ACTIVE'), act=dict(expr=dict(nanu='kind')))
more(EP, 'mend', [
    ('bittu', '{worried_pray} Can we make a new ticket for her? I have three rupees, and a very good button.'),
    ('nanu', '{kind_give} Keep the button. I will write her a pass, and you will carry it to her yourself.'),
    ('narrator', 'So Bittu ran the whole length of the platform. And this time, he did not hide behind any word at all.'),
    ('bittu', '{kind_give} Madam, I lost your ticket. I am sorry. I brought you a new one.'),
    ('rumi', '{joy_give} I lost. I am sorry. I brought. Three active sentences, all in a row!'),
    ('nanu', '{proud_give} And she has asked you to choose a toy for the baby.'),
], cast='rumi bittu nanu', music='home', sfx=[(2, 0.2, 'footsteps'), (5, 0, 'bell')],
    panel=[(0, paper('Please let this', 'lady travel.', title='PASS')), (3, flip('I LOST', 'I AM SORRY', 'I BROUGHT', head='ACTIVE'))])
scene(EP, 'heart', [
    ('narrator', 'Mistakes were made is easy to say. I made a mistake is harder, and so much braver. '
                 'Which one will you try, little one?'),
], cast='rumi bittu nanu', music='wise', tod='sunset', panel=flip('I MADE', 'A MISTAKE', head='A BRAVE LINE'), post=0.8)
ending(EP, 'sunset')
