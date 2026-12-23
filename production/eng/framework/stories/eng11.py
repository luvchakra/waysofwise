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
scene(EP, 'more', [
    ('myna', 'W hides in write. G hides in gnat. And B hides in lamb.'),
    ('bittu', '{joy_cheer} Lamb-b-b! He tickles my lips!'),
    ('rumi', '{worried_shrug} But how do I spell a letter I cannot hear?'),
    ('myna', 'Say it the silly way, once, inside your head. K-nife. Com-b. Lis-ten.'),
], cast='rumi bittu myna', place='room', view='board',
    panel=[(0, flip('WRITE', 'GNAT', 'LAMB', head='WHO IS HIDING?')), (3, flip('K-NIFE', 'COM-B', 'LIS-TEN', head='SAY IT SILLY'))])
scene(EP, 'bite', [
    ('rumi', '{shock_up} Chompu! He has eaten the K! Now our knight is only a night!'),
    ('bittu', '{thinking_chin} So the quiet one was doing a job, all along.'),
], cast='rumi bittu chompu', place='room', music='reveal', sfx=[(None, 0.1, 'chew'), (1, -0.4, 'bleat')],
    panel=paper('The brave', '[]NIGHT', 'rode home.', title='A story'), act=dict(chompu=dict(chew=1.0, paper=1.0)))
scene(EP, 'seat', [
    ('bittu', '{worried_shrug} In class, I never put my hand up. Nobody even knows that I am there.'),
    ('rumi', '{kind_give} I know. You are the one who always saves me a seat.'),
    ('nanu', '{kind_give} You see? Take away the quiet one, and the whole word goes wrong.'),
], cast='rumi bittu nanu', place='room', music='calm', act=dict(expr=dict(nanu='kind')), panel=pic('moon'))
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
