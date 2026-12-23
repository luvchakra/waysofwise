"""Advanced 8: notice writing. A fair, a hundred laddoos, and nobody there."""
from eng.kit import *

EP = story('eng28', 'Notice! Notice!',
           nugget='What? When? Where? Who? Done!',
           sub='A notice sits in a box: place, NOTICE, date, heading, about fifty words, then a name and a post.',
           quotes=[('Notice writing', 'Class 12 English Core, short writing tasks'),
                   ('Writing a notice', 'Class 8 English (Poorvi), "A Concrete Example"')])
LAD = [('laddoos', 870, 1740, 1.0)]

scene(EP, 'cold', [
    ('narrator', 'It was the day of the Shabdpur fair. There were a hundred laddoos, and not one single guest.'),
    ('bittu', '{worried_shrug} But I wrote a notice!'),
    ('rumi', '{smug_give} Big fun! Come soon! Bring things! ...Bittu.'),
], cast='rumi bittu', music='playful', props=LAD, xs=[200, 480], panel=[(0, pic('fair')), (2, paper('BIG FUN!', 'Come soon!', 'Bring things!'))])
scene(EP, 'cliffhanger', [
    ('narrator', 'Three cheerful lines, and nobody came. What had the notice forgotten to say, little one? And was there still time?'),
], cast='rumi bittu', view='board', music='twist', act=dict(expr=dict(rumi='thinking', bittu='worried')))
series_intro(EP)
scene(EP, 'four', [
    ('myna', 'A notice must answer before anybody asks. What? When? Where? Who can come?'),
    ('bittu', '{worried_fist} Mine answered nothing.'),
    ('nanu', '{kind_give} It was very cheerful, child. Now let us make it useful.'),
], cast='rumi bittu nanu myna', view='board', music='calm', panel=flip('WHAT?', 'WHEN?', 'WHERE?', 'WHO?', head='A GOOD NOTICE'))
scene(EP, 'write', [
    ('rumi', '{joy_point_up} The name of the place on top. Then the word notice, the date, and a heading.'),
    ('nanu', '{kind_give} Keep it to about fifty words, inside a box.'),
    ('myna', 'And no I, no you, dears. Write, all are invited. A notice speaks for everyone.'),
    ('bittu', '{proud_hips} And my name at the bottom, so they know whom to thank!'),
], cast='rumi bittu nanu myna', view='board', music='teamwork', sfx=[(None, 0.2, 'chalk'), (3, 1.0, 'stamp')],
    panel=[(0, paper('NOTICE', '5 January', 'THE SHABDPUR FAIR', title='SHABDPUR JUNCTION', size=36)),
           (2, paper('All are invited to the fair', 'today at 4 p.m. on Platform', 'One. Entry is free.', title='THE SHABDPUR FAIR', size=32)),
           (3, paper('All are invited to the fair', 'today at 4 p.m. on Platform', 'One. Entry is free.', '[Bittu,] [Fair] [Secretary]', title='THE SHABDPUR FAIR', size=32))])
scene(EP, 'bite', [
    ('rumi', '{shock_up} [shouting] Chompu, no! He has eaten the time!'),
    ('bittu', '{angry_hips} Again? Write it bigger! Four o\'clock!'),
], cast='rumi bittu chompu', music='reveal', sfx=[(None, 0.1, 'chew'), (1, 0.2, 'bleat')], act=dict(chompu=dict(chew=1.0, paper=1.0)),
    panel=[(0, paper('All are invited to the fair', 'today at [] on Platform', 'One. Entry is free.', title='THE SHABDPUR FAIR', size=32)),
           (1, flip('FAIR TODAY', '4:00 PLATFORM 1', head='NOTICE'))])
scene(EP, 'crowd', [
    ('aunty', '{joy_wave} I read it. I understood it. I am here! Now, where are the laddoos?'),
    ('bittu', '{joy_up} [excited] They all came! Everybody came!'),
], cast='bittu aunty', music='triumph', sfx=[(1, 0, 'claps')], panel=pic('fair', crowd=11), props=LAD, xs=[210, 530])
scene(EP, 'quiz', [
    ('myna', 'Your turn. Lost, one blue bottle. Meet Rumi. What is missing?'),
    ('rumi', '{curious_chin} Where it was lost, and when! And where to find me.'),
], cast='rumi myna', view='board', gap=2.2, music='playful', sfx=[(1, -0.2, 'ding')],
    panel=[(0, paper('LOST', 'One blue bottle.', 'Meet Rumi.', title='NOTICE')), (1, flip('WHERE?', 'WHEN?', head='MISSING', mood='happy'))])
scene(EP, 'heart', [
    ('narrator', 'A good notice is a small kindness. Nobody has to guess, and nobody is left out. '
                 'If you could invite the whole world, little one, what would it be to?'),
], cast='rumi bittu aunty', music='wise', tod='sunset', panel=flip('ALL ARE', 'INVITED', head='NOTICE'), post=0.8)
ending(EP, 'sunset')
