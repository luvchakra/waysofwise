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
scene(EP, 'clues', [
    ('rumi', '{thinking_point_up} Yesterday, last week, in nineteen ninety. Those want the past.'),
    ('nanu', '{kind_give} And just, already, never, ever. Those want has or have.'),
    ('bittu', '{proud_hips} I have eaten lunch, so I am full. I ate it at one, and it was laddoo.'),
    ('myna', 'Present, and perfect!'),
], cast='rumi bittu nanu myna', view='board', music='teamwork', sfx=[(3, 0, 'ding')],
    panel=[(0, flip('YESTERDAY', 'LAST WEEK', 'IN 1990', head='SIMPLE PAST')), (1, flip('JUST  ALREADY', 'NEVER  EVER', 'YET', head='HAS OR HAVE')),
           (2, flip('I HAVE EATEN', 'I ATE AT ONE', head='BITTU'))])
scene(EP, 'quiz', [
    ('rumi', '{curious_give} Your turn. I have seen a lion, or I saw a lion, last Sunday?'),
    ('bittu', '{joy_up} I saw! Last Sunday is over. And so is that lion\'s lunch.'),
], cast='rumi bittu', view='board', gap=2.2, music='playful', sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('I ... A LION', 'LAST SUNDAY', head='YOUR TURN')), (1, flip('I SAW A LION', 'LAST SUNDAY', head='YOUR TURN', mood='happy'))])
scene(EP, 'stars', [
    ('aunty', '{worried_shrug} So I have missed it.'),
    ('nanu', '{kind_point_up} Have you ever watched the stars from this platform?'),
    ('aunty', '{curious_relax} Never. In thirty years, I have never once stopped.'),
    ('nanu', '{kind_give} The next train comes at ten. Sit with us.'),
], cast='aunty nanu', tod='night', music='home', clock=(9, 25), panel=pic('moon'), act=dict(expr=dict(nanu='kind')))
scene(EP, 'heart', [
    ('narrator', 'Some things happened, and they are over. Some have happened, and are still warm in your hands. '
                 'What have you done today, little one, that you are proud of?'),
], cast='rumi bittu aunty nanu', tod='night', music='wise', panel=flip('TODAY I HAVE', '...', head='YOU'), post=0.8)
ending(EP, 'night')
