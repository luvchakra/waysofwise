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
more(EP, 'guess', [
    ('rumi', '{thinking_chin} Let us read it as if we were strangers. Big fun! What is it? A circus? A wedding?'),
    ('nanu', '{smug_give} Come soon! Soon is a slippery word, child. My soon is after my tea.'),
    ('bittu', '{shock_give} My soon is now!'),
    ('rumi', '{joy_give} And, bring things! What did people think you wanted?'),
    ('bittu', '{worried_shrug} One man brought me a ladder.'),
    ('narrator', 'And it was true. There was a ladder, leaning against the laddoos, and nobody had known what to do with it.'),
], cast='rumi bittu nanu', view='board', music='playful', sfx=[(4, 0.8, 'boing')],
    panel=[(0, flip('A CIRCUS?', 'A WEDDING?', head='WHAT?')), (1, flip('SOON?', head='WHEN?')), (3, flip('BRING WHAT?', head='THINGS?', mood='delayed'))])
more(EP, 'polite', [
    ('bittu', '{worried_relax} I was in a hurry. I thought that everybody already knew. I knew!'),
    ('myna', 'That is the oldest mistake in writing, dear. It was all in your head, and none of it was on the paper.'),
    ('rumi', '{kind_give} It happens to me, too. I tell a story from the middle, and nobody knows who fell in the pond.'),
    ('bittu', '{curious_chin} Who did fall in the pond?'),
], cast='rumi bittu myna', view='board', music='calm', sfx=[(3, 0.4, 'boing')], panel=flip('IN YOUR HEAD?', 'OR ON PAPER?', head='CHECK'))
scene(EP, 'write', [
    ('rumi', '{joy_point_up} The name of the place on top. Then the word notice, the date, and a heading.'),
    ('nanu', '{kind_give} Keep it to about fifty words, inside a box.'),
    ('myna', 'And no I, no you, dears. Write, all are invited. A notice speaks for everyone.'),
    ('bittu', '{proud_hips} And my name at the bottom, so they know whom to thank!'),
], cast='rumi bittu nanu myna', view='board', music='teamwork', sfx=[(None, 0.2, 'chalk'), (3, 1.0, 'stamp')],
    panel=[(0, paper('NOTICE', '5 January', 'THE SHABDPUR FAIR', title='SHABDPUR JUNCTION', size=36)),
           (2, paper('All are invited to the fair', 'today at 4 p.m. on Platform', 'One. Entry is free.', title='THE SHABDPUR FAIR', size=32)),
           (3, paper('All are invited to the fair', 'today at 4 p.m. on Platform', 'One. Entry is free.', '[Bittu,] [Fair] [Secretary]', title='THE SHABDPUR FAIR', size=32))])
more(EP, 'count', [
    ('bittu', '{proud_point_up} Can I add something? The laddoos are very round, and I made one of them myself, and it is the one with the thumb in it.'),
    ('rumi', '{joy_give} [laughs] That is thirty words about one laddoo!'),
    ('nanu', '{kind_give} A notice is like a small suitcase, child. Pack only what they will need.'),
    ('bittu', '{thinking_chin} They will need the day. And the time. And the place. They will not need my thumb.'),
    ('myna', 'And tell them who may come. Think of somebody who is standing outside, and wondering, is it for me, too?'),
    ('bittu', '{kind_give} It is for everybody. Write that one very big.'),
], cast='rumi bittu nanu myna', view='board', music='calm', sfx=[(0, 7.0, 'boing')],
    panel=[(0, paper('Very round laddoos', 'one has a thumb...', title='NOTICE')), (3, flip('DAY', 'TIME', 'PLACE', head='PACK THIS')), (5, flip('ALL ARE', 'INVITED', head='VERY BIG'))])
scene(EP, 'bite', [
    ('rumi', '{shock_up} [shouting] Chompu, no! He has eaten the time!'),
    ('bittu', '{angry_hips} Again? Write it bigger! Four o\'clock!'),
], cast='rumi bittu chompu', music='reveal', sfx=[(None, 0.1, 'chew'), (1, 0.2, 'bleat')], act=dict(chompu=dict(chew=1.0, paper=1.0)),
    panel=[(0, paper('All are invited to the fair', 'today at [] on Platform', 'One. Entry is free.', title='THE SHABDPUR FAIR', size=32)),
           (1, flip('FAIR TODAY', '4:00 PLATFORM 1', head='NOTICE'))])
more(EP, 'paste', [
    ('narrator', 'So they wrote it out five times. One for the gate, one for the tea stall, one for the school, and one for the bridge.'),
    ('rumi', '{curious_chin} And who is the fifth one for?'),
    ('bittu', '{smug_give} That one is for Chompu. With jam. So that he leaves the others alone.'),
    ('nanu', '{joy_give} [laughs] Now, that is planning.'),
    ('bittu', '{worried_fist} Nanu? What if they read it, and still, nobody comes?'),
    ('nanu', '{kind_give} Then we will eat a hundred laddoos, and tell each other jokes. But let us wait, and see.'),
], cast='rumi bittu nanu', music='teamwork', sfx=[(None, 0.2, 'stamp'), (2, 1.8, 'chew')], panel=flip('GATE', 'TEA STALL', 'SCHOOL', 'BRIDGE', head='PUT IT UP'))
scene(EP, 'crowd', [
    ('aunty', '{joy_wave} I read it. I understood it. I am here! Now, where are the laddoos?'),
    ('bittu', '{joy_up} [excited] They all came! Everybody came!'),
], cast='bittu aunty', music='triumph', sfx=[(1, 0, 'claps')], panel=pic('fair', crowd=11), props=LAD, xs=[210, 530])
more(EP, 'gopal', [
    ('narrator', 'And right at the back, behind everybody, stood a new boy. He had read the notice three times, to be quite sure.'),
    ('rumi', '{kind_wave} Hello! Come in! You do not need a ticket.'),
    ('bittu', '{kind_give} It said all. That means you. Here, take this one. It is special. It has a thumb in it.'),
    ('narrator', 'And the new boy smiled, for the first time since he had come to Shabdpur.'),
], cast='rumi bittu', music='home', panel=[(0, pic('fair', crowd=11)), (2, flip('ALL ARE', 'INVITED', head='IT SAYS ALL', mood='happy'))])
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
