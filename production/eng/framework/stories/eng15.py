"""Intermediate 5: conjunctions. A toy train and a sentence both lose their hooks."""
from eng.kit import *

EP = story('eng15', 'And, But, Because',
           nugget='Hook it up! And, but, because!',
           sub='Conjunctions join ideas: and adds, but turns, because tells us why. Then let the sentence stop and breathe.',
           quotes=[('Subordinating conjunctions', 'Class 7 English (Poorvi), "A Homage to Our Brave Soldiers"'),
                   ('Connectors', 'Class 8 English (Poorvi), "Bibha Chowdhuri"')])
I = ('I WAS HUNGRY', 'I ATE NOTHING', 'THE LADDOO WAS GONE')

scene(EP, 'cold', [
    ('narrator', "Crack! Bittu's toy train fell to pieces. And so did his sentence."),
    ('bittu', '{worried_shrug} I was hungry. I ate nothing. The laddoo was gone.'),
    ('rumi', '{joy_give} [laughs] You sound like hiccups!'),
], cast='rumi bittu chompu', music='playful', sfx=[(None, 0.1, 'thud')], panel=[(1, pic('coaches', words=I))],
    act=dict(chompu=dict(chew=1.0)))
scene(EP, 'cliffhanger', [
    ('narrator', 'Every hook was missing. And somebody had sugar on his beard. Who took the laddoo?'),
], cast='bittu chompu', view='board', music='twist', act=dict(chompu=dict(chew=1.0), expr=dict(bittu='curious')))
series_intro(EP)
scene(EP, 'hooks', [
    ('nanu', '{kind_give} Coaches need hooks, child. So do ideas. We call those hooks conjunctions.'),
    ('myna', 'And adds one more. But turns the story round. Because tells us why.'),
    ('bittu', '{proud_point_up} I was hungry, but I ate nothing, because the laddoo was gone!'),
    ('rumi', '{joy_cheer} It runs!'),
], cast='rumi bittu nanu myna', view='board', music='teamwork', sfx=[(2, 1.0, 'click'), (2, 2.4, 'click'), (3, 0, 'toot')],
    panel=[(0, flip('AND', 'BUT', 'BECAUSE', head='HOOKS')), (2, pic('coaches', words=I, hooks=('but', 'because')))])
scene(EP, 'although', [
    ('rumi', '{curious_chin} Now one with although.'),
    ('myna', 'Although Chompu looks innocent, there is sugar on his beard.'),
    ('bittu', '{angry_hips} [gasps] You ate my laddoo!'),
], cast='rumi bittu chompu myna', music='reveal', sfx=[(2, -0.5, 'bleat')], act=dict(chompu=dict(face=-1, chew=0.6)),
    panel=pic('coaches', words=('CHOMPU LOOKS INNOCENT', 'SUGAR ON HIS BEARD'), hooks=('although',)))
scene(EP, 'why', [
    ('bittu', '{worried_fist} I am cross with you, because I was saving it for Rumi.'),
    ('rumi', '{kind_give} For me? Oh, Bittu!'),
    ('nanu', '{kind_give} There. We did not know why he was sad, until he said because.'),
], cast='rumi bittu nanu', music='calm', panel=flip('BECAUSE...', head='WHY?'))
scene(EP, 'share', [
    ('nanu', '{kind_give} And do not hook twenty coaches together. A sentence must stop, and breathe.'),
    ('rumi', '{kind_give} Bittu, I have one laddoo left, so we will break it in two.'),
    ('bittu', '{joy_up} So is my new favourite word!'),
], cast='rumi bittu nanu', music='home', panel=[(1, pic('coaches', words=('I HAVE ONE LADDOO', 'WE WILL SHARE IT'), hooks=('so',)))],
    sfx=[(2, 0.1, 'ding')])
scene(EP, 'quiz', [
    ('myna', 'Your turn. It was raining, dot dot dot, we danced. And, but, or because?'),
    ('rumi', '{joy_give} But! Unless you love rain. Then it is because!'),
], cast='rumi bittu myna', view='board', gap=1.8, sfx=[(1, -0.2, 'ding')], music='playful',
    panel=[(0, pic('coaches', words=('IT WAS RAINING', 'WE DANCED'), hooks=('?',))), (1, pic('coaches', words=('IT WAS RAINING', 'WE DANCED'), hooks=('but',)))])
scene(EP, 'heart', [
    ('narrator', 'Because is a kind word, little one. Next time you are cross, say because, and tell them why. '
                 'Then watch what happens.'),
], cast='rumi bittu', music='wise', tod='sunset', panel=flip('BECAUSE...', head='A KIND WORD'), post=0.8)
ending(EP, 'sunset')
