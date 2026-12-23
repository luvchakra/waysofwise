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
more(EP, 'wheels', [
    ('narrator', 'So three detectives and one very upset aunty bent down, and looked at the platform.'),
    ('bittu', '{curious_point_r} Lines! Two thin lines, in the dust! They go past the bench, and round the letterbox.'),
    ('rumi', '{thinking_chin} Past. Round. He rolled slowly here, and here, he rolled fast. Look how straight it is.'),
    ('aunty', '{worried_pray} My brave Raja. All alone, in the dark, on such little wheels.'),
    ('bittu', '{kind_give} Do not cry, Aunty. We are hot on his trail. That is an idiom. Nobody is on fire.'),
], cast='rumi bittu aunty', music='twist', sfx=[(None, 0.2, 'footsteps'), (4, 3.6, 'boing')],
    panel=flip('PAST THE BENCH', 'ROUND THE BOX', head='THE TRAIL'))
scene(EP, 'two', [
    ('rumi', '{curious_point_up} Clue two. Beside. A preposition! Beside the thing that rings.'),
    ('aunty', '{curious_give} The telephone?'),
    ('bittu', '{smug_hips} The telephone is beside your handbag, Aunty. In your hand.'),
    ('nanu', '{shock_point_up} The station bell!'),
], cast='rumi bittu aunty nanu', view='board', sfx=[(3, -0.1, 'bell')], panel=paper(*NOTE, title='Dear Aunty,', hi=1, size=33))
more(EP, 'suspects', [
    ('rumi', '{thinking_point_up} Wait. Before we run, let us think. Who was here tonight?'),
    ('nanu', '{thinking_chin} I was lighting the lamps. Bittu was eating. Aunty was talking.'),
    ('aunty', '{angry_hips} I was discussing!'),
    ('bittu', '{curious_chin} And who was not here?'),
    ('rumi', '{shock_up} Chompu! I have not heard one single bleat since supper!'),
    ('narrator', 'Everybody listened. The night was very quiet. A little too quiet, for a station with a goat.'),
], cast='rumi bittu aunty nanu', view='board', music='twist', sfx=[(2, 0.2, 'boing')],
    panel=[(0, flip('NANU?', 'BITTU?', 'AUNTY?', head='WHO WAS HERE?')), (4, flip('CHOMPU ? ? ?', head='WHO WAS NOT?', mood='delayed'))])
scene(EP, 'three', [
    ('bittu', '{joy_up} Clue three! Quickly. That is an adverb.'),
    ('rumi', '{joy_cheer} [shouting] So run!'),
], cast='rumi bittu aunty', music='teamwork', sfx=[(1, 0.4, 'footsteps')], panel=flip('RUN!', 'QUICKLY!', head='CLUE THREE', mood='delayed'))
more(EP, 'dark', [
    ('narrator', 'They ran quickly, past the tickets, along the wall, and under the big dark arch. Then the lamp went out.'),
    ('bittu', '{worried_fist} [whispers] Rumi? I cannot see the words any more.'),
    ('rumi', '{kind_give} [whispers] You do not need to. You read them already. They are inside you now. What did the note say?'),
    ('bittu', '{thinking_chin} [whispers] Beside the thing that rings.'),
    ('rumi', '{curious_give} [whispers] Then put out your hand, and tell me what is there.'),
    ('bittu', '{shock_up} It is cold. It is round. It is... the bell!'),
], cast='rumi bittu', music='calm', sfx=[(None, 0.1, 'footsteps'), (0, 5.4, 'click'), (5, 2.6, 'bell')], panel=flip('', head='DARK', mood='delayed'))
scene(EP, 'bell', [
    ('aunty', '{joy_up} [gasps] Raja! And... is that a goat, asleep on his head?'),
    ('bittu', '{joy_give} [whispers] Quietly, Aunty. Also an adverb.'),
], cast='rumi bittu aunty', view='board', music='triumph', sfx=[(None, 0.1, 'bell'), (0, 2.6, 'bleat')], panel=pic('bell', goat=True, ring=0.3))
more(EP, 'reunion', [
    ('aunty', '{joy_give} Raja! Oh, my Raja! Not a scratch! Not one button is missing!'),
    ('bittu', '{curious_chin} And look, somebody has put a blanket over Chompu. And left a lamp.'),
    ('rumi', '{thinking_point_up} A thief does not bring a blanket. Whoever did this is kind, and careful, and very good at grammar.'),
    ('bittu', '{thinking_fist} Kind. Careful. Good at grammar. So it was not me.'),
    ('rumi', '{joy_give} [laughs] There is a feather on the note, Bittu. A small, black, shiny one.'),
], cast='rumi bittu aunty', music='discovery', sfx=[(None, 0.2, 'bleat'), (4, 2.4, 'ding')],
    panel=[(0, pic('bell', goat=True, ring=0.0)), (4, paper(*NOTE, title='Dear Aunty,', size=33))])
scene(EP, 'myna', [
    ('rumi', '{curious_chin} But suitcases cannot write.'),
    ('myna', 'No. But a proud old teacher can. I wanted to see how far my little class had come.'),
    ('nanu', '{proud_give} Ten lessons ago, that note was only ink. Tonight, it was a map.'),
], cast='rumi bittu nanu myna', music='calm', panel=pic('bell', goat=True, ring=0.0))
more(EP, 'classroom', [
    ('aunty', '{angry_hips} You took my Raja for a lesson?'),
    ('myna', 'I borrowed him, dear. And I asked him first. He did not say no.'),
    ('aunty', '{smug_fan} Hmm. Well. He has always wanted to be a teacher.'),
    ('bittu', '{kind_give} Ma\'am, when we started, I did not know what a preposition was. I thought it was a kind of soup.'),
    ('myna', 'And tonight, you found one in the dark, with your own hand. I have never been so proud of a goat, a girl, and a boy.'),
], cast='rumi bittu aunty myna', music='home', sfx=[(3, 3.4, 'boing'), (4, 3.4, 'bleat')], panel=flip('10 LESSONS', '1 SUITCASE', head='FOUND!', mood='happy'))
scene(EP, 'heart', [
    ('narrator', 'You found him too, didn\'t you? Every word you learn is a little lamp, little one. '
                 'Keep them lit. The next train climbs up into the big hills, and we will want you with us.'),
], cast='rumi bittu aunty nanu', music='wise', panel=pic('train'), post=0.8)
ending(EP, 'night')
