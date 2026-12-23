"""Intermediate 8: letters, formal and informal. A cross little letter with no name on it."""
from eng.kit import *

EP = story('eng18', 'Dear Station Master',
           nugget='Dear You, love Me!',
           sub='A formal letter needs an address, a date, a subject and a polite ask. A letter to a friend just needs you.',
           quotes=[('Writing a formal letter', 'Class 8 English (Poorvi), "Wisdom Paves the Way"'),
                   ('Writing an informal letter', 'Class 8 English (Poorvi), "Verghese Kurien"')])
A = 'Platform One, 4 January'

scene(EP, 'cold', [
    ('narrator', "A letter landed on Nanu's desk with an angry little thump."),
    ('nanu', '{shock_give} Hey! Fix the fan! It is too hot! Bye! ...No name. Which fan? Which room?'),
    ('rumi', '{curious_chin} And no date. Maybe it is a hundred years old.'),
], cast='rumi nanu', place='room', music='playful', sfx=[(None, 0.3, 'thud')],
    panel=[(0, paper('Fix the fan!', 'It is too hot!', 'Bye!', title='HEY!'))])
scene(EP, 'cliffhanger', [
    ('narrator', 'Somewhere on that platform sat one very hot person, and nobody knew who. How would help ever find them?'),
], cast='rumi nanu', place='room', view='board', music='twist', act=dict(expr=dict(rumi='curious', nanu='thinking')))
series_intro(EP)
scene(EP, 'me', [
    ('bittu', '{worried_shrug} [sheepishly] It was me. I was hot, and I was cross.'),
    ('nanu', '{kind_give} Then let us write it again, so that it can find its way.'),
], cast='rumi bittu nanu', place='room', music='calm')
scene(EP, 'top', [
    ('rumi', '{joy_point_up} At the top, where you are, and the date. Then who it is for.'),
    ('myna', 'Next, the subject. One line that says what it is all about.'),
], cast='rumi bittu myna', place='room', view='board', music='teamwork', sfx=[(1, 0, 'chalk')],
    panel=[(0, paper(A, 'To: The Station Master', size=34)), (1, paper(A, 'To: The Station Master', '[Subject:] The broken fan', size=34))])
scene(EP, 'body', [
    ('nanu', '{kind_give} Then tell me three things. What is wrong, since when, and what you would like me to do.'),
    ('bittu', '{proud_point_up} Dear Sir, the fan in the Reading Room has not worked since Monday. Kindly have it repaired.'),
    ('myna', 'Yours faithfully. And your name, dear! This time, your name.'),
], cast='rumi bittu nanu myna', place='room', view='board', sfx=[(1, 0, 'chalk'), (2, 0, 'stamp')],
    panel=[(0, flip('WHAT IS WRONG?', 'SINCE WHEN?', 'PLEASE DO...', head='THREE THINGS')),
           (1, paper('Dear Sir,', 'The fan has not worked', 'since Monday. Kindly', 'have it repaired.', size=34)),
           (2, paper('Dear Sir,', 'The fan has not worked', 'since Monday. Kindly', 'have it repaired.', '[Yours] [faithfully,] [Bittu]', size=32))])
scene(EP, 'fan', [
    ('nanu', '{proud_hips} A clear letter, and a cool breeze!'),
    ('bittu', '{joy_up} [excited] It works! My hair is flying!'),
], cast='rumi bittu nanu', place='room', music='triumph', sfx=[(None, 0.1, 'whoosh')], panel=pic('fan'))
scene(EP, 'friend', [
    ('rumi', '{curious_give} And to my best friend? Must I be yours faithfully?'),
    ('myna', 'Goodness, no! To a friend, write the way you talk. Dear Bittu. Lots of love.'),
], cast='rumi bittu myna', place='room', view='board',
    panel=[(0, paper('Dear Bittu,', 'Guess what I saw today!', 'Come soon.', 'Lots of love, Rumi', size=34))])
scene(EP, 'quiz', [
    ('rumi', '{curious_point_up} Your turn! You are writing to your headmistress. Is it lots of love, or yours faithfully?'),
    ('bittu', '{smug_hips} Yours faithfully. But I do love her a little.'),
], cast='rumi bittu', place='room', view='board', gap=1.8, music='playful', sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('LOTS OF LOVE?', 'OR YOURS', 'FAITHFULLY?', head='YOUR TURN'))])
scene(EP, 'heart', [
    ('narrator', 'Is there someone who would love a letter from you, little one? Two lines are enough. '
                 'Dear you. I was thinking of you.'),
], cast='rumi bittu nanu', place='room', music='wise', panel=paper('Dear you,', 'I was thinking', 'of you.'), post=0.8)
ending(EP, 'sunset')
