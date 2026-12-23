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
more(EP, 'wrong', [
    ('bittu', '{joy_up} I want to drive! I was hungry, because I ate nothing, but the laddoo was gone!'),
    ('narrator', 'There was a crunch, and a clank, and the little train went round and round in a circle.'),
    ('rumi', '{curious_chin} It does not make sense. You were hungry because you ate nothing, yes. But the laddoo?'),
    ('nanu', '{kind_give} Wrong hook, child. The coaches are the same. The hook decides where the train is going.'),
    ('bittu', '{thinking_chin} So the smallest piece is the one that steers.'),
], cast='rumi bittu nanu', music='playful', sfx=[(1, 0.2, 'thud'), (1, 2.2, 'reverse')],
    panel=flip('BECAUSE?', 'BUT?', head='WRONG HOOK', mood='delayed', wobble=0.6))
scene(EP, 'although', [
    ('rumi', '{curious_chin} Now one with although.'),
    ('myna', 'Although Chompu looks innocent, there is sugar on his beard.'),
    ('bittu', '{angry_hips} [gasps] You ate my laddoo!'),
], cast='rumi bittu chompu myna', music='reveal', sfx=[(2, -0.5, 'bleat')], act=dict(chompu=dict(face=-1, chew=0.6)),
    panel=pic('coaches', words=('CHOMPU LOOKS INNOCENT', 'SUGAR ON HIS BEARD'), hooks=('although',)))
more(EP, 'court', [
    ('rumi', '{proud_hips} Chompu, you may speak, but please tell us the truth.'),
    ('bittu', '{angry_hips} Did you eat it, or did somebody put sugar on your beard?'),
    ('narrator', 'Chompu opened his mouth to answer. And out fell one small, round, golden crumb.'),
    ('rumi', '{joy_give} [laughs] He did not say yes, so he said it with a crumb.'),
    ('myna', 'And did you hear Bittu\'s hook? Or. It gives us a choice. Tea or milk. Truth or crumbs.'),
], cast='rumi bittu chompu myna', music='twist', sfx=[(2, 3.4, 'pop'), (3, 0, 'bleat')],
    panel=[(0, flip('AND', 'BUT', 'OR', 'SO', head='SMALL HOOKS')), (4, flip('TEA OR MILK?', head='A CHOICE'))])
scene(EP, 'why', [
    ('bittu', '{worried_fist} I am cross with you, because I was saving it for Rumi.'),
    ('rumi', '{kind_give} For me? Oh, Bittu!'),
    ('nanu', '{kind_give} There. We did not know why he was sad, until he said because.'),
], cast='rumi bittu nanu', music='calm', panel=flip('BECAUSE...', head='WHY?'))
more(EP, 'before', [
    ('rumi', '{kind_give} You kept it all day? Since the morning?'),
    ('bittu', '{worried_relax} When Mummy gave me two, I ate one, and I wrapped yours in my hanky. I looked at it after lunch. I looked at it before drawing.'),
    ('rumi', '{kind_relax} And you did not take even one bite?'),
    ('bittu', '{worried_shrug} I licked it. Once. Until I remembered that it was yours.'),
    ('nanu', '{kind_give} [chuckles] After, before, until, when. Look at all those hooks, child. You have told a long, true story, and not one piece fell off.'),
], cast='rumi bittu nanu', music='home', sfx=[(3, 1.6, 'boing')],
    panel=[(0, flip('WHEN', 'BEFORE', 'AFTER', 'UNTIL', head='TIME HOOKS'))])
scene(EP, 'share', [
    ('nanu', '{kind_give} And do not hook twenty coaches together. A sentence must stop, and breathe.'),
    ('rumi', '{kind_give} Bittu, I have one laddoo left, so we will break it in two.'),
    ('bittu', '{joy_up} So is my new favourite word!'),
], cast='rumi bittu nanu', music='home', panel=[(1, pic('coaches', words=('I HAVE ONE LADDOO', 'WE WILL SHARE IT'), hooks=('so',)))],
    sfx=[(2, 0.1, 'ding')])
more(EP, 'long', [
    ('bittu', '{joy_up} Listen! I ate and I ran and I fell and I laughed and I got up and I ate and I...'),
    ('rumi', '{worried_give} Bittu, breathe!'),
    ('narrator', 'Too late. The little train had grown so long that its head was chasing its own tail.'),
    ('nanu', '{kind_give} Two or three coaches, child. Then a full stop, and a new train.'),
    ('bittu', '{proud_point_up} I ate, and I ran. I fell, but I laughed. The end.'),
    ('rumi', '{joy_cheer} Now that one, I would like to read.'),
], cast='rumi bittu nanu', music='playful', sfx=[(0, 1.0, 'chug'), (2, 0.2, 'boing')],
    panel=[(0, flip('AND AND AND', 'AND AND AND', 'AND AND AND', head='TOO LONG', wobble=0.8)), (4, flip('I FELL, BUT', 'I LAUGHED.', head='JUST RIGHT', mood='happy'))])
more(EP, 'sorry', [
    ('bittu', '{thinking_chin} What about Chompu? He looks sad.'),
    ('rumi', '{kind_give} He is sorry, although he cannot say it.'),
    ('bittu', '{kind_give} All right. I am not cross any more, because you were hungry. But next time, ask. And if you ask, I will say yes.'),
    ('narrator', 'And Chompu, very gently, put his chin on Bittu\'s foot.'),
], cast='rumi bittu chompu', music='calm', sfx=[(3, 2.4, 'bleat')], panel=flip('IF YOU ASK,', 'I WILL SAY YES', head='A PROMISE'))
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
