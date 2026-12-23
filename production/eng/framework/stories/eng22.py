"""Advanced 2: modal verbs. For one hour, Bittu is the station master."""
from eng.kit import *

EP = story('eng22', 'Could, Should, Must',
           nugget='Must pushes. Could opens the door!',
           sub='Must: a rule. Should: advice. Could: a polite ask or a choice. May: permission. Might: perhaps.',
           quotes=[('Modal verbs', 'Class 7 English (Poorvi), "Three Days to Appreciation"; Class 8, "Wisdom Paves the Way"'),
                   ('Modals', 'Class 10 English, grammar')])

scene(EP, 'cold', [
    ('narrator', 'For one whole hour, Nanu made Bittu the station master.'),
    ('bittu', '{proud_point_up} [shouting] You must stand straight! You must sing! And you must give me a laddoo!'),
    ('aunty', '{shock_hips} [gasps] Must I, indeed?'),
], cast='bittu aunty nanu', music='playful', sfx=[(1, -0.3, 'toot')], panel=[(1, flip('MUST!', 'MUST!', 'MUST!', head='BITTU SAYS', mood='cancelled', wobble=1.0))])
scene(EP, 'cliffhanger', [
    ('narrator', 'One by one, the passengers picked up their bags, and walked away. What was wrong with his words?'),
], cast='bittu', view='board', music='twist', act=dict(expr=dict(bittu='worried')))
series_intro(EP)
scene(EP, 'must', [
    ('bittu', '{worried_shrug} But you say must all the time, Nanu!'),
    ('nanu', '{kind_give} Only for danger. You must stay behind the yellow line. Must is heavy. I carry it carefully.'),
    ('rumi', '{joy_point_up} Should is lighter. That is advice. You should carry water.'),
    ('myna', 'Could is lighter still. You could sit by the window. The choice is yours.'),
], cast='rumi bittu nanu myna', view='board', music='calm',
    panel=[(0, pic('rulebook', words=(('MUST', 'a rule'),))), (2, pic('rulebook', words=(('MUST', 'a rule'), ('SHOULD', 'advice')))),
           (3, pic('rulebook', words=(('MUST', 'a rule'), ('SHOULD', 'advice'), ('COULD', 'a choice'))))])
scene(EP, 'may', [
    ('rumi', '{curious_give} And may asks at the door. May I come in?'),
    ('nanu', '{thinking_chin} And might only wonders. It might rain tonight.'),
], cast='rumi bittu nanu', view='board', panel=pic('rulebook', words=(('MAY', 'permission'), ('MIGHT', 'perhaps'))))
scene(EP, 'again', [
    ('bittu', '{happy_wave} Could you please stand back? You should hold her hand, there is a step.'),
    ('aunty', '{joy_give} [warmly] What a gentleman! Of course, sir.'),
    ('bittu', '{angry_point_r} Chompu! You must not cross that line!'),
    ('nanu', '{proud_give} Ah. Now that is a proper must.'),
], cast='bittu aunty nanu', music='triumph', sfx=[(2, 1.8, 'bleat'), (3, 0.2, 'whistle')])
scene(EP, 'quiz', [
    ('myna', 'Your turn. There is a crumb of paper on his beard. He must have eaten it, or he should have eaten it?'),
    ('rumi', '{joy_cheer} He must have! Must also means, I am almost sure.'),
], cast='rumi myna', view='board', gap=1.8, music='playful', sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('HE ... HAVE', 'EATEN IT!', head='YOUR TURN')), (1, flip('HE MUST HAVE', 'EATEN IT!', head='ALMOST SURE', mood='happy'))])
scene(EP, 'heart', [
    ('narrator', 'Heavy words push, little one, and gentle words open doors. Is there a must in your house today '
                 'that you could turn into a could?'),
], cast='rumi bittu nanu', music='wise', tod='sunset', panel=flip('COULD YOU,', 'PLEASE?', head='GENTLE WORDS'), post=0.8)
ending(EP, 'sunset')
