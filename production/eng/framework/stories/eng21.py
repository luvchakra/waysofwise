"""Advanced 1: present perfect and simple past. One small difference on the platform."""
from eng.kit import *

EP = story('eng21', 'Has the Train Left, or Did It Leave?',
           nugget='Yesterday is over. Just now is still warm!',
           sub='A finished time takes the simple past: it left at nine. No clock, but it matters now: it has left.',
           quotes=[('The present perfect tense', 'Class 7 English (Poorvi), "Animals, Birds and Dr. Dolittle"'),
                   ('Tenses', 'Class 10 English, grammar; Class 11 English Core, review of tenses')])

scene(EP, 'cold', [
    ('narrator', 'Aunty came flying up the steps, with one shoe on, and one shoe in her hand.'),
    ('aunty', '{shock_up} [panting] Nanu! Has the train left?'),
    ('nanu', '{kind_give} It left at nine.'),
    ('bittu', '{proud_hips} Yes! It has left at nine!'),
], cast='bittu aunty nanu', music='playful', sfx=[(None, 0.1, 'footsteps')], clock=(9, 10))
scene(EP, 'cliffhanger', [
    ('narrator', "Myna Ma'am nearly fell off her perch. Three sentences, and one of them was broken. Which one, little one?"),
], cast='bittu myna', view='board', music='twist', act=dict(myna=dict(flap=1.0)),
    panel=flip('HAS IT LEFT?', 'IT LEFT AT NINE', 'IT HAS LEFT', 'AT NINE', head='WHICH ONE?', mood='delayed'))
series_intro(EP)
scene(EP, 'past', [
    ('rumi', "{curious_chin} It's Bittu's. But why? It sounds perfectly fine."),
    ('myna', 'Nine o\'clock is finished. The door is shut. So we use the simple past. It left at nine.'),
    ('rumi', '{joy_point_up} And has left?'),
    ('myna', 'Has left carries no clock. It cares about now. The train has left, so the platform is empty.'),
], cast='rumi bittu myna', view='board', music='calm',
    panel=[(0, flip('IT LEFT', 'AT NINE', head='WHEN? OVER!')), (3, pic('empty'))])
more(EP, 'doors', [
    ('bittu', '{thinking_chin} So the simple past is a shut door. And the other one is a door that is still open?'),
    ('myna', 'That is better than my own lesson, dear. Listen. I lost my umbrella, last year.'),
    ('rumi', '{kind_give} Shut door. It is a story now.'),
    ('myna', 'And, I have lost my umbrella.'),
    ('bittu', '{shock_up} Then you are getting wet! Right now! The door is open, and the rain is coming in!'),
    ('narrator', 'And Bittu held his school bag over her head, though the sky was perfectly clear.'),
], cast='rumi bittu myna', view='board', music='playful', sfx=[(4, 0.2, 'boing')],
    panel=[(0, flip('SHUT DOOR?', 'OPEN DOOR?', head='WHICH?')), (1, flip('I LOST IT', 'LAST YEAR', head='SHUT')), (3, flip('I HAVE LOST IT', head='OPEN'))])
scene(EP, 'clues', [
    ('rumi', '{thinking_point_up} Yesterday, last week, in nineteen ninety. Those want the past.'),
    ('nanu', '{kind_give} And just, already, never, ever. Those want has or have.'),
    ('bittu', '{proud_hips} I have eaten lunch, so I am full. I ate it at one, and it was laddoo.'),
    ('myna', 'Present, and perfect!'),
], cast='rumi bittu nanu myna', view='board', music='teamwork', sfx=[(3, 0, 'ding')],
    panel=[(0, flip('YESTERDAY', 'LAST WEEK', 'IN 1990', head='SIMPLE PAST')), (1, flip('JUST  ALREADY', 'NEVER  EVER', 'YET', head='HAS OR HAVE')),
           (2, flip('I HAVE EATEN', 'I ATE AT ONE', head='BITTU'))])
more(EP, 'diary', [
    ('aunty', '{worried_fan} I had such a plan for tonight. I packed my bag yesterday. I bought my ticket on Monday.'),
    ('rumi', '{curious_chin} Yesterday. Monday. Two shut doors. What happened this evening, Aunty?'),
    ('aunty', '{worried_shrug} I have watered the plants. I have fed the cat. I have folded forty handkerchiefs.'),
    ('bittu', '{shock_give} Forty! Have you eaten?'),
    ('narrator', 'Aunty opened her mouth, and closed it again. In all that hurry, nobody had asked her that. Not even Aunty.'),
    ('bittu', '{kind_give} I have saved half a laddoo. It has been in my pocket, but it is still quite round.'),
], cast='rumi bittu aunty', music='home',
    panel=[(0, flip('I PACKED', 'I BOUGHT', head='SHUT DOORS')), (2, flip('I HAVE WATERED', 'I HAVE FED', 'I HAVE FOLDED', head='OPEN DOORS')), (3, flip('HAVE YOU EATEN?', head='ASK'))])
scene(EP, 'quiz', [
    ('rumi', '{curious_give} Your turn. I have seen a lion, or I saw a lion, last Sunday?'),
    ('bittu', '{joy_up} I saw! Last Sunday is over. And so is that lion\'s lunch.'),
], cast='rumi bittu', view='board', gap=2.2, music='playful', sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('I ... A LION', 'LAST SUNDAY', head='YOUR TURN')), (1, flip('I SAW A LION', 'LAST SUNDAY', head='YOUR TURN', mood='happy'))])
more(EP, 'since', [
    ('rumi', '{thinking_point_up} There are two more little words. Since, and for. I have known Bittu for six years.'),
    ('myna', 'For counts how long. Since tells you where it began. Since the first day of school.'),
    ('bittu', '{proud_hips} I have been hungry since breakfast, and I have been handsome for my whole life.'),
    ('rumi', '{joy_give} [laughs] The grammar is right, anyway.'),
    ('nanu', '{kind_relax} And I have loved this station since I was a boy, no taller than that bell.'),
], cast='rumi bittu nanu myna', view='board', music='teamwork', sfx=[(2, 3.4, 'boing')],
    panel=[(0, flip('SINCE', 'FOR', head='TWO WORDS')), (1, flip('FOR SIX YEARS', 'SINCE MONDAY', head='HAVE + ...'))])
more(EP, 'gone', [
    ('nanu', '{kind_give} Here is a tricky pair. My brother has gone to Delhi. My neighbour has been to Delhi.'),
    ('rumi', '{curious_chin} Has gone. So he is still there, and his chair at home is empty.'),
    ('bittu', '{joy_point_up} And has been means he came back again! Did he bring any sweets?'),
    ('nanu', '{kind_relax} [laughs] He did. And I have eaten every single one of them.'),
    ('narrator', 'Bittu looked at Nanu for a long time, the way you look at a friend who has not shared.'),
], cast='rumi bittu nanu', view='board', music='playful', sfx=[(4, 0.1, 'boing')],
    panel=[(0, flip('HAS GONE TO', 'HAS BEEN TO', head='DELHI')), (1, flip('HAS GONE', 'STILL THERE', head='BROTHER')),
           (2, flip('HAS BEEN', 'BACK HOME', head='NEIGHBOUR')), (3, flip('HAS EATEN', 'ALL GONE', head='SWEETS'))])
scene(EP, 'stars', [
    ('aunty', '{worried_shrug} So I have missed it.'),
    ('nanu', '{kind_point_up} Have you ever watched the stars from this platform?'),
    ('aunty', '{curious_relax} Never. In thirty years, I have never once stopped.'),
    ('nanu', '{kind_give} The next train comes at ten. Sit with us.'),
], cast='aunty nanu', tod='night', music='home', clock=(9, 25), panel=pic('moon'), act=dict(expr=dict(nanu='kind')))
more(EP, 'sky', [
    ('narrator', 'So they all sat down in a row, and Nanu turned the big lamp low. And one by one, the stars came out.'),
    ('aunty', '{joy_up} [softly] Oh! Have they always been there?'),
    ('nanu', '{kind_point_up} Every single night. They have waited for you very politely.'),
    ('bittu', '{curious_chin} Aunty, where were you going, in such a hurry?'),
    ('aunty', '{worried_relax} To my sister\'s. We had a small quarrel, long ago. I have never said sorry.'),
    ('rumi', '{kind_give} Never is an open door too, Aunty. You can still walk through it.'),
    ('aunty', '{kind_relax} Hmm. Then I shall take the ten o\'clock. And I shall keep both my shoes on.'),
], cast='rumi bittu aunty nanu', tod='night', music='calm', panel=[(0, pic('moon')), (4, flip('I HAVE NEVER', 'SAID SORRY', head='OPEN'))])
scene(EP, 'heart', [
    ('narrator', 'Some things happened, and they are over. Some have happened, and are still warm in your hands. '
                 'What have you done today, little one, that you are proud of?'),
], cast='rumi bittu aunty nanu', tod='night', music='wise', panel=flip('TODAY I HAVE', '...', head='YOU'), post=0.8)
ending(EP, 'night')
