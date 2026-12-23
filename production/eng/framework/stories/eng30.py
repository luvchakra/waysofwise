"""Advanced 10, the last stop: loanwords. An old trunk comes home from English."""
from eng.kit import *

EP = story('eng30', 'Words That Came by Train', tod='night',
           nugget='Words love to travel. So can you!',
           sub='Shampoo, jungle, bungalow and pyjamas came into English from Hindi and Urdu, and catamaran from Tamil.',
           quotes=[('Where words come from', 'Oxford English Dictionary, word histories'),
                   ('Word study and vocabulary', 'Secondary English, Classes 9 to 12')])
EP.source_head = 'Look it up'
EP.season_thanks = 'Thank you for riding all thirty trains with Rumi, Bittu and Shabdpur Junction.'
EP.season_next = 'Your words are packed. Travel well.'

scene(EP, 'cold', [
    ('narrator', 'On the very last night, a train with no name stopped at Platform One. It left behind an old trunk.'),
    ('bittu', '{worried_fist} [whispers] It is rattling!'),
    ('rumi', '{shock_give} There is a label. Returned to India, with thanks. From, the English language.'),
], cast='rumi bittu nanu', music='twist', sfx=[(None, 0.1, 'horn')], panel=[(0, pic('trunk', label='RETURNED WITH THANKS|From: English'))])
scene(EP, 'cliffhanger', [
    ('narrator', 'What could the English language be giving back to us, little one? Slowly, Rumi lifted the lid.'),
], cast='rumi bittu nanu', view='board', act=dict(expr=dict(rumi='curious', bittu='shock', nanu='curious')))
series_intro(EP)
W1 = ('shampoo', 'jungle', 'bungalow', 'pyjamas')
scene(EP, 'open', [
    ('bittu', '{curious_give} Shampoo? Jungle? But those are English words!'),
    ('myna', 'Now they are. But they were born here. Shampoo came from a Hindi word. It meant, press the head.'),
    ('rumi', '{joy_up} Bungalow! Pyjamas! They all got on the train here?'),
    ('nanu', '{proud_give} Here. And they went all the way round the world.'),
], cast='rumi bittu nanu myna', view='board', music='discovery', panel=pic('trunk', words=W1))
scene(EP, 'more', [
    ('myna', 'Catamaran sailed in from Tamil. Robot marched in from Czech. Piano came from Italian.'),
    ('bittu', '{thinking_chin} So English borrows from everybody?'),
    ('myna', 'Constantly. And never gives anything back. Until tonight!'),
], cast='rumi bittu myna', view='board', music='playful', panel=pic('trunk', words=('catamaran', 'robot', 'piano', 'tea')))
scene(EP, 'quiz', [
    ('rumi', '{curious_point_up} Your turn! Which one came from India? Pizza, or loot?'),
    ('bittu', '{joy_up} Loot! Although I would like the pizza.'),
], cast='rumi bittu', view='board', gap=2.0, sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('PIZZA', 'OR LOOT?', head='YOUR TURN')), (1, flip('LOOT!', head='FROM INDIA', mood='happy'))])
scene(EP, 'mine', [
    ('rumi', '{kind_relax} [softly] Nanu, I used to be afraid of English. I thought it belonged to other people.'),
    ('nanu', '{kind_give} It belongs to whoever speaks it with love, child.'),
    ('rumi', '{curious_chin} And my own language?'),
    ('nanu', '{proud_give} That is the platform you stand on. Every train leaves from there.'),
], cast='rumi nanu', music='calm', panel=pic('train'))
scene(EP, 'bye', [
    ('aunty', '{joy_wave} All aboard! Raja has saved you a seat!'),
    ('bittu', '{joy_cheer} [shouting] Goodbye, Shabdpur! We will write! With commas!'),
], cast='rumi bittu aunty nanu', music='triumph', train_x=60, sfx=[(None, 0.1, 'whistle'), (1, 2.6, 'horn')], panel=flip('ALL ABOARD', 'ON TIME', head='DEPARTURES'))
scene(EP, 'heart', [
    ('narrator', 'You have ridden thirty trains with us, little one, and your words are packed. '
                 'The whistle is blowing. So tell me. Where will you take them first?'),
], cast='rumi bittu aunty nanu', music='wise', train_x=60, panel=pic('train'), post=1.0)
ending(EP, 'night')
