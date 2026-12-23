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
more(EP, 'pockets', [
    ('nanu', '{kind_give} Pyjamas only means, clothes for the legs. And a bungalow was a little house, in the style of Bengal.'),
    ('bittu', '{shock_up} So when I say pyjamas in English, I am speaking Hindi, by accident?'),
    ('rumi', '{joy_give} [laughs] You have been doing it every single night!'),
    ('narrator', 'Rumi lifted the words out, one by one. They were warm, as if somebody had just been using them.'),
    ('rumi', '{kind_relax} My grandmother says jungle. The man in the film says jungle. It is the very same word, wearing two hats.'),
], cast='rumi bittu nanu', music='home', sfx=[(1, 0, 'boing')],
    panel=[(0, flip('PYJAMAS', 'BUNGALOW', head='FROM INDIA')), (4, flip('JUNGLE', 'JUNGLE', head='TWO HATS'))])
scene(EP, 'more', [
    ('myna', 'Catamaran sailed in from Tamil. Robot marched in from Czech. Piano came from Italian.'),
    ('bittu', '{thinking_chin} So English borrows from everybody?'),
    ('myna', 'Constantly. And never gives anything back. Until tonight!'),
], cast='rumi bittu myna', view='board', music='playful', panel=pic('trunk', words=('catamaran', 'robot', 'piano', 'tea')))
more(EP, 'borrow', [
    ('rumi', '{curious_chin} Ma\'am, is it wrong to borrow a word?'),
    ('myna', 'Oh, no, dear. A word is not like an umbrella. When you lend it, you still have it.'),
    ('bittu', '{thinking_chin} Like a song. Or a joke. Or a cold!'),
    ('myna', 'Just like that. Words travel wherever people sit down together, and share their tea.'),
    ('nanu', '{smug_give} And tea is a word that came from China, by ship.'),
    ('bittu', '{shock_give} Is there anything in this station that has not been on a journey?'),
], cast='rumi bittu nanu myna', view='board', music='calm', sfx=[(2, 3.0, 'boing')], panel=[(0, flip('BORROW?', head='IS IT WRONG?')), (4, flip('TEA', 'FROM CHINA', head='BY SHIP'))])
more(EP, 'new', [
    ('bittu', '{joy_up} Can I make a word, and put it in the trunk?'),
    ('nanu', '{joy_give} Of course. Somebody had to be the first to say every word there is.'),
    ('bittu', '{proud_point_up} Laddoo-full. It means, so happy that you cannot eat any more.'),
    ('rumi', '{joy_give} [laughs] I am going to use that one tomorrow!'),
], cast='rumi bittu nanu', music='playful', sfx=[(2, 0.2, 'ding')], panel=flip('LADDOO-FULL', head='A NEW WORD', mood='happy'))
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
more(EP, 'gift', [
    ('narrator', 'At the very bottom of the trunk, there was one more thing. It was a small ticket, and it was blank.'),
    ('rumi', '{curious_give} There is nothing on it. Where does it go?'),
    ('nanu', '{kind_give} I have kept this station for forty years, child. That one is never printed. You write it yourself.'),
    ('bittu', '{worried_fist} [quietly] Nanu? When we go, will you be all right?'),
    ('nanu', '{kind_relax} I have a goat, a clock, and a very talkative bird. And I shall have your letters.'),
    ('bittu', '{kind_give} I will write, dear Nanu. And after the comma, I will put everything.'),
], cast='rumi bittu nanu', music='wise', panel=[(0, paper('From: Shabdpur', 'To: ............', title='TICKET')), (5, paper('Dear Nanu,', title=''))])
more(EP, 'farewell', [
    ('aunty', '{worried_fan} I am not crying. It is the steam.'),
    ('bittu', '{kind_give} Aunty, this train does not have any steam.'),
    ('aunty', '{kind_relax} [softly] Then it is an idiom, my dear. Come here, both of you.'),
    ('narrator', 'And Chompu came too, and he pushed his small white head right into the middle. And for once, he did not eat anything.'),
], cast='rumi bittu aunty', music='home', sfx=[(3, 1.2, 'bleat')], panel=pic('moon'))
scene(EP, 'bye', [
    ('aunty', '{joy_wave} All aboard! Raja has saved you a seat!'),
    ('bittu', '{joy_cheer} [shouting] Goodbye, Shabdpur! We will write! With commas!'),
], cast='rumi bittu aunty nanu', music='triumph', train_x=60, sfx=[(None, 0.1, 'whistle'), (1, 2.6, 'horn')], panel=flip('ALL ABOARD', 'ON TIME', head='DEPARTURES'))
scene(EP, 'heart', [
    ('narrator', 'You have ridden thirty trains with us, little one, and your words are packed. '
                 'The whistle is blowing. So tell me. Where will you take them first?'),
], cast='rumi bittu aunty nanu', music='wise', train_x=60, panel=pic('train'), post=1.0)
ending(EP, 'night')
