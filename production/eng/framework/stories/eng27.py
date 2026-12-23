"""Advanced 7: inference and tone. Nanu says he is fine."""
from eng.kit import *

EP = story('eng27', 'Reading Between the Lines', tod='sunset',
           nugget='Read the tea, not just the words!',
           sub='Inference: a clue, plus what you already know, makes a good guess. Guess softly, then check.',
           quotes=[('Inference in stories and passages', 'Class 12 English Core, reading literary passages'),
                   ('Irony and hidden meaning', 'Class 8 English (Poorvi), "Spectacular Wonders"')])

scene(EP, 'cold', [
    ('narrator', 'Nanu said that he was fine. But he had just put salt in his tea. Twice.'),
    ('bittu', '{joy_cheer} He said fine! So he is fine. Can we play now?'),
    ('rumi', '{thinking_chin} Wait, Bittu.'),
], cast='rumi bittu nanu', music='calm', act=dict(expr=dict(nanu='worried')), panel=pic('tea'))
scene(EP, 'cliffhanger', [
    ('narrator', 'Look closely, little one. At his tea. At his hands. At his eyes. What is Nanu not telling us?'),
], cast='rumi bittu nanu', view='board', music='twist', act=dict(expr=dict(nanu='worried', rumi='curious', bittu='curious')))
series_intro(EP)
scene(EP, 'infer', [
    ('myna', 'Good readers do this with books, dears. It is called inference.'),
    ('rumi', '{curious_point_up} A clue, plus what I already know, makes a good guess.'),
    ('myna', 'A guess, mind you. Not a fact. Not yet.'),
], cast='rumi bittu myna', view='board', music='discovery',
    panel=pic('equation', parts=(('', 'a clue'), ('+', 'what I know'), ('=', 'a good guess'))))
scene(EP, 'clues', [
    ('bittu', '{thinking_chin} Clue one, salty tea. Clue two, he keeps looking down the track.'),
    ('rumi', '{shock_give} [whispers] Clue three. There is an old photograph in his pocket.'),
    ('bittu', '{worried_fist} When I miss Mummy, even laddoos taste of nothing.'),
    ('rumi', '{kind_give} So Nanu is missing somebody.'),
], cast='rumi bittu', view='board', music='calm', sfx=[(3, 0, 'ding')],
    panel=[(0, pic('tea')), (1, pic('photo')), (3, pic('equation', parts=(('', 'salty tea, old photo'), ('+', 'missing hurts'), ('=', 'he misses someone'))))])
scene(EP, 'ask', [
    ('bittu', '{kind_give} [gently] Nanu? Are you missing somebody?'),
    ('nanu', '{worried_relax} My friend Joseph. He drove the evening engine. Today is his birthday.'),
], cast='rumi bittu nanu', music='home', panel=pic('photo'), act=dict(expr=dict(nanu='kind', rumi='kind')))
scene(EP, 'writer', [
    ('myna', 'A fine writer seldom says, he was sad. She only shows you the salt.'),
    ('rumi', '{curious_point_up} Your turn! She read the letter, and danced around the kitchen. What was in it?'),
    ('bittu', '{joy_up} Good news! Nobody dances for a bill.'),
], cast='rumi bittu myna', view='board', gap=1.4, music='playful', sfx=[(2, -0.2, 'ding')],
    panel=[(0, flip('HE WAS SAD', head='TELLING')), (1, flip('SHE DANCED', 'WITH THE LETTER', head='YOUR TURN')), (2, flip('GOOD NEWS!', head='YOUR TURN', mood='happy'))])
scene(EP, 'call', [
    ('nanu', '{joy_up} [laughing] Joseph! You old steam kettle! Happy birthday!'),
    ('bittu', '{joy_cheer} Now he is fine. Really fine.'),
], cast='rumi bittu nanu', music='triumph', sfx=[(None, 0.0, 'ting')], panel=pic('photo'))
scene(EP, 'heart', [
    ('narrator', 'People do not always say the whole of it. Who around you said fine today, little one? '
                 'And what was hiding between the lines?'),
], cast='rumi bittu nanu', music='wise', panel=flip('I AM FINE', head='ARE YOU?'), post=0.8)
ending(EP, 'sunset')
