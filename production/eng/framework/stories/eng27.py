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
more(EP, 'try', [
    ('myna', 'Try an easy one. The platform is wet, and Aunty is shaking her umbrella.'),
    ('bittu', '{joy_up} It has been raining!'),
    ('myna', 'Did I say so?'),
    ('bittu', '{thinking_chin} No. You only said wet, and umbrella. The rain, I put in by myself.'),
    ('rumi', '{joy_give} But careful! What if Nanu was washing the platform?'),
    ('bittu', '{shock_give} Then Aunty was standing much too close.'),
], cast='rumi bittu myna', view='board', music='playful', sfx=[(4, 2.0, 'gulp'), (5, 0.2, 'boing')],
    panel=[(0, flip('WET PLATFORM', 'AN UMBRELLA', head='CLUES')), (1, flip('IT RAINED?', head='GOOD GUESS')), (4, flip('IT RAINED?', 'OR A BUCKET?', head='CHECK IT!'))])
more(EP, 'kinds', [
    ('rumi', '{thinking_point_up} There are three places to look. What people do. What they say. And what they do not say.'),
    ('bittu', '{curious_chin} How can I hear what somebody does not say?'),
    ('myna', 'You listen for the hole, dear. If I ask, did you like my song? And you answer, it was very long?'),
    ('bittu', '{worried_cover_eyes} Oh. You heard the hole.'),
], cast='rumi bittu myna', view='board', music='calm', sfx=[(3, 0.2, 'boing')], panel=[(0, flip('DOES', 'SAYS', 'DOES NOT SAY', head='LOOK HERE')), (2, flip('IT WAS...', 'VERY LONG', head='THE HOLE'))])
scene(EP, 'clues', [
    ('bittu', '{thinking_chin} Clue one, salty tea. Clue two, he keeps looking down the track.'),
    ('rumi', '{shock_give} [whispers] Clue three. There is an old photograph in his pocket.'),
    ('bittu', '{worried_fist} When I miss Mummy, even laddoos taste of nothing.'),
    ('rumi', '{kind_give} So Nanu is missing somebody.'),
], cast='rumi bittu', view='board', music='calm', sfx=[(3, 0, 'ding')],
    panel=[(0, pic('tea')), (1, pic('photo')), (3, pic('equation', parts=(('', 'salty tea, old photo'), ('+', 'missing hurts'), ('=', 'he misses someone'))))])
more(EP, 'wrong', [
    ('bittu', '{joy_point_up} I know! He is missing his lunch! Let us give him mine!'),
    ('narrator', 'So Bittu carried his whole tiffin across the platform, with both hands, and he put it on Nanu\'s knee.'),
    ('nanu', '{worried_give} Thank you, child. You are very kind. I am fine.'),
    ('rumi', '{kind_give} [whispers] He did not open it. So it is not lunch.'),
    ('bittu', '{thinking_fist} [whispers] The guess was wrong.'),
    ('rumi', '{kind_give} [whispers] That is all right. A wrong guess is a clue, too. We just look again.'),
], cast='rumi bittu nanu', music='calm', sfx=[(1, 0.2, 'footsteps')],
    panel=[(0, flip('MISSING LUNCH?', head='GUESS ONE')), (4, flip('NOT LUNCH', 'LOOK AGAIN', head='GUESS ONE', mood='delayed'))])
scene(EP, 'ask', [
    ('bittu', '{kind_give} [gently] Nanu? Are you missing somebody?'),
    ('nanu', '{worried_relax} My friend Joseph. He drove the evening engine. Today is his birthday.'),
], cast='rumi bittu nanu', music='home', panel=pic('photo'), act=dict(expr=dict(nanu='kind', rumi='kind')))
more(EP, 'joseph', [
    ('nanu', '{kind_relax} Every evening, for thirty years, he blew his whistle twice at the bend. Once for the signal, and once for me.'),
    ('bittu', '{curious_give} And now?'),
    ('nanu', '{worried_relax} Now he lives by the sea, with his daughter. The new engine blows only once.'),
    ('narrator', 'So that was why he looked down the track, every evening, at the very same time.'),
    ('rumi', '{kind_give} Nanu, does he know that you still listen for it?'),
    ('nanu', '{thinking_chin} I never told him. I suppose I left that part between the lines.'),
    ('bittu', '{joy_give} Then he will have to guess! Unless you call him.'),
], cast='rumi bittu nanu', music='wise', sfx=[(0, 4.0, 'whistle'), (0, 6.2, 'whistle')], panel=pic('photo'))
scene(EP, 'writer', [
    ('myna', 'A fine writer seldom says, he was sad. She only shows you the salt.'),
    ('rumi', '{curious_point_up} Your turn! She read the letter, and danced around the kitchen. What was in it?'),
    ('bittu', '{joy_up} Good news! Nobody dances for a bill.'),
], cast='rumi bittu myna', view='board', gap=1.4, music='playful', sfx=[(2, -0.2, 'ding')],
    panel=[(0, flip('HE WAS SAD', head='TELLING')), (1, flip('SHE DANCED', 'WITH THE LETTER', head='YOUR TURN')), (2, flip('GOOD NEWS!', head='YOUR TURN', mood='happy'))])
more(EP, 'number', [
    ('bittu', '{joy_point_up} Nanu! Here is the telephone. And here is your little book of numbers.'),
    ('nanu', '{worried_shrug} He may be busy. He may be asleep. It has been a long time, child.'),
    ('rumi', '{kind_give} That is three reasons. So I think that you want to very much.'),
    ('nanu', '{joy_relax} [laughs] I must be careful. You two can read me now.'),
], cast='rumi bittu nanu', music='home', sfx=[(3, 3.0, 'click')], panel=pic('photo'))
scene(EP, 'call', [
    ('nanu', '{joy_up} [laughing] Joseph! You old steam kettle! Happy birthday!'),
    ('bittu', '{joy_cheer} Now he is fine. Really fine.'),
], cast='rumi bittu nanu', music='triumph', sfx=[(None, 0.0, 'ting')], panel=pic('photo'))
more(EP, 'twice', [
    ('narrator', 'They talked until the lamps were lit. And then, from far away, down the telephone, came a sound.'),
    ('nanu', '{joy_up} His whistle! He kept it! He is blowing it in the kitchen!'),
    ('rumi', '{joy_cheer} [laughs] Twice! Once for the signal, and once for you!'),
    ('bittu', '{proud_hips} And I will make you a new tea. With sugar. I have checked.'),
], cast='rumi bittu nanu', music='home', sfx=[(1, 0, 'whistle'), (2, 0.6, 'whistle')], panel=[(0, pic('photo')), (3, pic('tea'))])
scene(EP, 'heart', [
    ('narrator', 'People do not always say the whole of it. Who around you said fine today, little one? '
                 'And what was hiding between the lines?'),
], cast='rumi bittu nanu', music='wise', panel=flip('I AM FINE', head='ARE YOU?'), post=0.8)
ending(EP, 'sunset')
