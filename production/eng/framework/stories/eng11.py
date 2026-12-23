"""Intermediate 1: silent letters. A tiny knock at the Reading Room door."""
from eng.kit import *

EP = story('eng11', "Knock Knock, Who's Silent?", tod='night',
           nugget='Psst! Some letters just listen.',
           sub='Knee, write, lamb, gnat, listen: say it the silly way once in your head, and you will never misspell it.',
           quotes=[('Silent letters, and words with ie and ei', 'Class 7 English (Poorvi), "Rani Abbakka"'),
                   ('Spelling and listening for sounds', 'Middle school English, Classes 6 to 8')])

scene(EP, 'cold', [
    ('narrator', 'One foggy night, somebody knocked on the Reading Room door. Knock. Knock. Knock.'),
    ('bittu', '{worried_fist} [whispers] Who is there?'),
    ('rumi', '{curious_give} Nobody! Just a note. I live in your knee, but you never hear me.'),
], cast='rumi bittu', place='room', music='twist', sfx=[(None, 0.1, 'knock')],
    panel=[(2, paper('I live in your knee,', 'but you never', 'hear me.', title='Knock knock!'))])
scene(EP, 'cliffhanger', [
    ('narrator', 'In your knee, little one? Now who could be hiding in there?'),
], cast='rumi bittu', place='room', view='board', act=dict(expr=dict(rumi='curious', bittu='shock')))
series_intro(EP)
scene(EP, 'knee', [
    ('rumi', '{joy_point_up} Look! Knee starts with a K. But we only say nee.'),
    ('bittu', '{thinking_chin} So the K just sits there? Like me in class?'),
    ('myna', 'He is a silent letter, dear. Long ago, people really did say k-nee.'),
    ('nanu', '{kind_give} Then tongues grew lazy, and the spelling was left behind, like a bag on the platform.'),
], cast='rumi bittu nanu myna', place='room', view='board', music='playful',
    panel=[(0, flip('KNEE', head='READING ROOM')), (2, flip('KNEE', 'KNIFE', 'KNOT', head='READING ROOM'))])
more(EP, 'lens', [
    ('narrator', 'So out came the big round magnifying glass, and the three of them went hunting along the shelves.'),
    ('bittu', '{curious_point_up} Here is one! Knock! There is a K, right at the front!'),
    ('rumi', '{joy_give} And here! Knot. Knit. Knuckle. They love standing next to an N.'),
    ('bittu', '{proud_hips} Then they are a team. K is very quiet, and N does all the talking.'),
    ('nanu', '{kind_give} [chuckles] I know a married couple like that.'),
], cast='rumi bittu nanu', place='room', music='discovery', sfx=[(4, 2.0, 'boing')],
    panel=[(0, flip('KNOCK', head='K HUNT')), (2, flip('KNOT', 'KNIT', 'KNUCKLE', head='K HUNT'))])
scene(EP, 'more', [
    ('myna', 'W hides in write. G hides in gnat. And B hides in lamb.'),
    ('bittu', '{joy_cheer} Lamb-b-b! He tickles my lips!'),
    ('rumi', '{worried_shrug} But how do I spell a letter I cannot hear?'),
    ('myna', 'Say it the silly way, once, inside your head. K-nife. Com-b. Lis-ten.'),
], cast='rumi bittu myna', place='room', view='board',
    panel=[(0, flip('WRITE', 'GNAT', 'LAMB', head='WHO IS HIDING?')), (3, flip('K-NIFE', 'COM-B', 'LIS-TEN', head='SAY IT SILLY'))])
more(EP, 'shop', [
    ('bittu', '{smug_hips} But if nobody says them, why not throw them all out? I have a dustbin.'),
    ('myna', 'Look carefully first, dear. W, R, I, T, E. Now throw out the W. What is left?'),
    ('rumi', '{shock_up} Rite! That is a different word! And if knot loses its K, it is only not.'),
    ('bittu', '{worried_shrug} So I would say, I can knot, and it would mean, I cannot.'),
    ('myna', 'You see, dear? The ear cannot tell them apart. The quiet letter helps the eye.'),
], cast='rumi bittu myna', place='room', view='board', music='playful', sfx=[(3, 2.6, 'boing')],
    panel=[(0, flip('WRITE', head='IN THE DUSTBIN?')), (2, flip('WRITE   RITE', 'KNOT    NOT', head='LOOK TWICE'))])
more(EP, 'island', [
    ('nanu', '{smug_give} And one of them got in by mistake. Look at island. Can you hear the S?'),
    ('rumi', '{curious_chin} Eye-land. No! There is no S at all.'),
    ('nanu', '{kind_give} Long ago, somebody thought the word came from Latin, and popped an S inside. It did not. But the S liked it there, and stayed.'),
    ('bittu', '{joy_cheer} [laughs] He got on the wrong train, and never got off!'),
], cast='rumi bittu nanu', place='room', music='calm', sfx=[(3, 0.2, 'toot')], panel=flip('ISLAND', head='WRONG TRAIN'))
scene(EP, 'bite', [
    ('rumi', '{shock_up} Chompu! He has eaten the K! Now our knight is only a night!'),
    ('bittu', '{thinking_chin} So the quiet one was doing a job, all along.'),
], cast='rumi bittu chompu', place='room', music='reveal', sfx=[(None, 0.1, 'chew'), (1, -0.4, 'bleat')],
    panel=paper('The brave', '[]NIGHT', 'rode home.', title='A story'), act=dict(chompu=dict(chew=1.0, paper=1.0)))
more(EP, 'fix', [
    ('narrator', 'Chompu looked at the ceiling. He looked at the lamp. He looked everywhere, except at Rumi.'),
    ('rumi', '{kind_give} Chompu, a knight wears armour, and rides out to help. A night is only dark. We need that K.'),
    ('bittu', '{thinking_chin} I will draw him a new one. A big one. With a little face, so that he does not feel left out.'),
    ('rumi', '{joy_cheer} Now the brave knight rides home again!'),
], cast='rumi bittu chompu', place='room', music='teamwork', sfx=[(0, 3.0, 'gulp'), (2, 1.0, 'chalk'), (3, 0.4, 'ding')],
    panel=[(0, paper('The brave', '[]NIGHT', 'rode home.', title='A story')), (3, paper('The brave', '[K]NIGHT', 'rode home.', title='A story'))])
scene(EP, 'seat', [
    ('bittu', '{worried_shrug} In class, I never put my hand up. Nobody even knows that I am there.'),
    ('rumi', '{kind_give} I know. You are the one who always saves me a seat.'),
    ('nanu', '{kind_give} You see? Take away the quiet one, and the whole word goes wrong.'),
], cast='rumi bittu nanu', place='room', music='calm', act=dict(expr=dict(nanu='kind')), panel=pic('moon'))
more(EP, 'hand', [
    ('bittu', '{thinking_fist} Nanu, what if I put my hand up, and my answer is wrong?'),
    ('nanu', '{kind_give} Then it is wrong, child, and the sun still comes up. But your friends will have heard your voice.'),
    ('rumi', '{kind_give} Start small. Just one word tomorrow. I will look at you when it is time.'),
    ('bittu', '{happy_up} One word. I can do one word. What if it is knuckle?'),
    ('rumi', '{joy_give} [laughs] Then it will be the best knuckle anybody ever said.'),
], cast='rumi bittu nanu', place='room', music='home', panel=pic('moon'))
scene(EP, 'quiz', [
    ('myna', 'Now you, my dear, at home. Who is asleep inside the word castle?'),
    ('bittu', '{joy_up} [excited] The T! Shh, do not wake him!'),
], cast='rumi bittu myna', place='room', view='board', gap=1.6, sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('CASTLE', head='YOUR TURN')), (1, flip('CASTLE', 'T IS ASLEEP', head='YOUR TURN', mood='happy'))])
scene(EP, 'heart', [
    ('narrator', 'Some friends are like that K. They hardly make a sound, and nothing is right without them. '
                 'Which quiet friend will you sit beside tomorrow, little one?'),
], cast='rumi bittu', place='room', music='wise', panel=pic('moon'), post=0.8)
ending(EP)
