"""Intermediate 10: reading for clues, with everything learnt so far. The suitcase has vanished."""
from eng.kit import *

EP = story('eng20', 'The Mystery of the Lost Suitcase', tod='night',
           nugget='Every word is a little lamp!',
           sub='Read slowly, underline the clues, and ask what each word tells you: who, where, how and why.',
           quotes=[('Reading a story for clues', 'Class 8 English (Poorvi), "The Case of the Fifth Word"'),
                   ('Voice, prepositions and adverbs together', 'Middle school English, Classes 6 to 8')])
EP.season_thanks = 'Thank you for riding with Rumi, Bittu and all of Shabdpur Junction.'
EP.season_next = 'The train climbs higher now. See you in Advanced.'
NOTE = ('I was carried by nobody.', 'I am beside the thing', 'that rings.', 'Come quickly!')

scene(EP, 'cold', [
    ('narrator', "The last train had gone, the lamps were low, and Aunty's suitcase had vanished."),
    ('aunty', '{worried_up} [crying] My Raja! Stolen! Kidnapped!'),
    ('rumi', '{shock_give} Look, a note! And it is signed... Raja.'),
], cast='rumi bittu aunty', music='twist', panel=[(2, paper(*NOTE, title='Dear Aunty,', size=33))])
scene(EP, 'cliffhanger', [
    ('narrator', 'A letter from a suitcase? Read it slowly, little one. Can you find him before Rumi does?'),
], cast='rumi bittu aunty', view='board', act=dict(expr=dict(rumi='curious', bittu='shock', aunty='worried')))
series_intro(EP)
scene(EP, 'one', [
    ('rumi', '{thinking_chin} Clue one. I was carried by nobody. That is passive voice!'),
    ('bittu', '{thinking_fist} Carried by nobody. So nobody carried him!'),
    ('rumi', '{joy_cheer} Then he rolled! Raja has wheels!'),
], cast='rumi bittu aunty', view='board', music='playful', sfx=[(2, 0, 'ding')], panel=paper(*NOTE, title='Dear Aunty,', hi=0, size=33))
scene(EP, 'two', [
    ('rumi', '{curious_point_up} Clue two. Beside. A preposition! Beside the thing that rings.'),
    ('aunty', '{curious_give} The telephone?'),
    ('bittu', '{smug_hips} The telephone is beside your handbag, Aunty. In your hand.'),
    ('nanu', '{shock_point_up} The station bell!'),
], cast='rumi bittu aunty nanu', view='board', sfx=[(3, -0.1, 'bell')], panel=paper(*NOTE, title='Dear Aunty,', hi=1, size=33))
scene(EP, 'three', [
    ('bittu', '{joy_up} Clue three! Quickly. That is an adverb.'),
    ('rumi', '{joy_cheer} [shouting] So run!'),
], cast='rumi bittu aunty', music='teamwork', sfx=[(1, 0.4, 'footsteps')], panel=flip('RUN!', 'QUICKLY!', head='CLUE THREE', mood='delayed'))
scene(EP, 'bell', [
    ('aunty', '{joy_up} [gasps] Raja! And... is that a goat, asleep on his head?'),
    ('bittu', '{joy_give} [whispers] Quietly, Aunty. Also an adverb.'),
], cast='rumi bittu aunty', view='board', music='triumph', sfx=[(None, 0.1, 'bell'), (0, 2.6, 'bleat')], panel=pic('bell', goat=True, ring=0.3))
scene(EP, 'myna', [
    ('rumi', '{curious_chin} But suitcases cannot write.'),
    ('myna', 'No. But a proud old teacher can. I wanted to see how far my little class had come.'),
    ('nanu', '{proud_give} Ten lessons ago, that note was only ink. Tonight, it was a map.'),
], cast='rumi bittu nanu myna', music='calm', panel=pic('bell', goat=True, ring=0.0))
scene(EP, 'heart', [
    ('narrator', 'You found him too, didn\'t you? Every word you learn is a little lamp, little one. '
                 'Keep them lit. The next train climbs up into the big hills, and we will want you with us.'),
], cast='rumi bittu aunty nanu', music='wise', panel=pic('train'), post=0.8)
ending(EP, 'night')
