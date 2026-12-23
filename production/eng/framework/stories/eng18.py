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
more(EP, 'cool', [
    ('bittu', '{worried_fist} It was so hot, Nanu. The pages were sticking to my nose. And nobody was listening.'),
    ('rumi', '{kind_give} So you wrote it with your cross face on.'),
    ('bittu', '{thinking_chin} I pressed so hard that the pencil broke. That is why it says bye.'),
    ('nanu', '{kind_give} It is all right to be cross, child. Write it cross, if you must. Then drink some water, and write it again.'),
    ('narrator', 'So Bittu drank some water. A whole glass, with both hands. And he picked up a brand new pencil.'),
], cast='rumi bittu nanu', place='room', music='home', sfx=[(4, 1.6, 'gulp')],
    panel=paper('Fix the fan!', 'It is too hot!', 'Bye!', title='HEY!'))
scene(EP, 'top', [
    ('rumi', '{joy_point_up} At the top, where you are, and the date. Then who it is for.'),
    ('myna', 'Next, the subject. One line that says what it is all about.'),
], cast='rumi bittu myna', place='room', view='board', music='teamwork', sfx=[(1, 0, 'chalk')],
    panel=[(0, paper(A, 'To: The Station Master', size=34)), (1, paper(A, 'To: The Station Master', '[Subject:] The broken fan', size=34))])
more(EP, 'subject', [
    ('bittu', '{proud_point_up} Subject. I am very hot, and my nose is sticky, and yesterday I had a mango.'),
    ('rumi', '{joy_give} [laughs] That is not a subject. That is a diary!'),
    ('myna', 'Think of Nanu, dear. He has thirty letters to open. What will help him to see yours quickly?'),
    ('bittu', '{thinking_chin} Subject. The fan in the Reading Room.'),
    ('myna', 'There. Seven words, and he already knows where to look.'),
    ('rumi', '{kind_relax} So a good letter thinks about the person who will open it.'),
], cast='rumi bittu myna', place='room', view='board', music='playful', sfx=[(0, 2.4, 'chalk'), (3, 1.0, 'stamp')],
    panel=[(0, paper('Subject: I am hot', 'and my nose is', 'sticky and...', title='Too long')), (3, paper('Subject: The fan', 'in the Reading Room', title='Just right'))])
scene(EP, 'body', [
    ('nanu', '{kind_give} Then tell me three things. What is wrong, since when, and what you would like me to do.'),
    ('bittu', '{proud_point_up} Dear Sir, the fan in the Reading Room has not worked since Monday. Kindly have it repaired.'),
    ('myna', 'Yours faithfully. And your name, dear! This time, your name.'),
], cast='rumi bittu nanu myna', place='room', view='board', sfx=[(1, 0, 'chalk'), (2, 0, 'stamp')],
    panel=[(0, flip('WHAT IS WRONG?', 'SINCE WHEN?', 'PLEASE DO...', head='THREE THINGS')),
           (1, paper('Dear Sir,', 'The fan has not worked', 'since Monday. Kindly', 'have it repaired.', size=34)),
           (2, paper('Dear Sir,', 'The fan has not worked', 'since Monday. Kindly', 'have it repaired.', '[Yours] [faithfully,] [Bittu]', size=32))])
more(EP, 'kindly', [
    ('bittu', '{curious_chin} Why must I say kindly? The fan is not going to hear me.'),
    ('nanu', '{smug_give} The fan will not. But the person who climbs the ladder will.'),
    ('rumi', '{joy_point_up} Fix it now! Or, could you please have it repaired? Which one would you climb a ladder for?'),
    ('bittu', '{thinking_fist} The second one. For the first one, I would hide.'),
    ('myna', 'Clear, short, and polite, dears. That is the whole secret of a formal letter.'),
], cast='rumi bittu nanu myna', place='room', view='board', music='calm', sfx=[(3, 1.6, 'boing')],
    panel=[(0, flip('FIX IT NOW!', head='LADDER?', mood='delayed')), (2, flip('COULD YOU', 'PLEASE...', head='LADDER!')), (4, flip('CLEAR', 'SHORT', 'POLITE', head='THE SECRET'))])
scene(EP, 'fan', [
    ('nanu', '{proud_hips} A clear letter, and a cool breeze!'),
    ('bittu', '{joy_up} [excited] It works! My hair is flying!'),
], cast='rumi bittu nanu', place='room', music='triumph', sfx=[(None, 0.1, 'whoosh')], panel=pic('fan'))
scene(EP, 'friend', [
    ('rumi', '{curious_give} And to my best friend? Must I be yours faithfully?'),
    ('myna', 'Goodness, no! To a friend, write the way you talk. Dear Bittu. Lots of love.'),
], cast='rumi bittu myna', place='room', view='board',
    panel=[(0, paper('Dear Bittu,', 'Guess what I saw today!', 'Come soon.', 'Lots of love, Rumi', size=34))])
more(EP, 'bag', [
    ('bittu', '{happy_up} I want to write another one! To Mummy. She works in the town all week.'),
    ('rumi', '{kind_give} Then no subject. No kindly. Only you.'),
    ('bittu', '{kind_book} Dear Mummy. Today I repaired a fan with a letter. I ate all my lunch. I did not, but I ate most of it.'),
    ('bittu', '{kind_relax} [softly] At night, I leave your side of the bed empty. Come on Saturday. Lots of love, your Bittu.'),
    ('narrator', 'Rumi did not say anything. She just moved her chair a little closer.'),
], cast='rumi bittu', place='room', music='wise', sfx=[(None, 0.4, 'chalk')],
    panel=[(0, paper('Dear Mummy,', title='')), (2, paper('Dear Mummy,', 'Today I repaired', 'a fan with a letter.'))])
more(EP, 'reply', [
    ('narrator', 'And on Friday evening, something thin and blue slid under the Reading Room door.'),
    ('bittu', '{joy_up} It is for me! It has my name on it! My whole name!'),
    ('nanu', '{kind_give} Read it, child. Read it slowly. Letters like to be read twice.'),
    ('bittu', '{kind_book} My dear Bittu. Keep my side warm. I am coming on the first train. All my love, Mummy.'),
    ('rumi', '{kind_relax} It has no subject. But I think I know what it is about.'),
], cast='rumi bittu nanu', place='room', music='home', sfx=[(None, 0.2, 'whoosh'), (3, 0, 'ting')],
    panel=[(1, paper('To Bittu,', 'Reading Room,', 'Shabdpur Junction')), (3, paper('My dear Bittu,', 'Keep my side warm.', 'All my love, Mummy'))])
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
