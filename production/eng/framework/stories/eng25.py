"""Advanced 5: reading a poem. Robert Frost, 'The Road Not Taken' (1915, public domain)."""
from eng.kit import *

EP = story('eng25', 'Two Roads at Shabdpur', tod='sunset',
           nugget='A poem has an upstairs!',
           sub='Read what happens. Then ask what it stands for. Two roads can be a walk in a wood, and also a choice.',
           quotes=[('The poem read here', 'Robert Frost, "The Road Not Taken" (1915)'),
                   ('Reading poems: symbol and theme', 'Secondary English, Classes 9 to 12')])

scene(EP, 'cold', [
    ('narrator', 'Rumi had two tickets in her hand, for the very same morning, and only one of her.'),
    ('bittu', '{curious_give} Music school, or star camp? Easy. Cut yourself in half!'),
    ('rumi', '{worried_shrug} Nanu, what if I choose the wrong one?'),
], cast='rumi bittu nanu', music='calm', panel=flip('MUSIC SCHOOL', 'STAR CAMP', 'BOTH AT 9:00', head='DEPARTURES', mood='delayed'))
scene(EP, 'cliffhanger', [
    ('narrator', 'Nanu gave no answer. He only opened an old, old book, at a yellow wood. What was waiting inside it?'),
], cast='rumi bittu nanu', view='board', music='twist', panel=pic('roads'), act=dict(expr=dict(rumi='curious', bittu='curious', nanu='kind')))
series_intro(EP)
scene(EP, 'read', [
    ('nanu', '{kind_book} [softly] Two roads diverged in a yellow wood, and sorry I could not travel both.'),
    ('rumi', '{shock_give} He is stuck! Just like me!'),
    ('bittu', '{thinking_chin} Diverged?'),
    ('nanu', '{kind_give} It means they parted, and went different ways.'),
], cast='rumi bittu nanu', place='room', view='board', music='wise',
    panel=[(0, paper('Two roads diverged', 'in a yellow wood,', 'And sorry I could not', 'travel both...', size=36)), (3, pic('roads'))])
more(EP, 'poet', [
    ('rumi', '{curious_chin} Who was he, Nanu? The man in the wood?'),
    ('nanu', '{kind_book} A poet called Robert Frost. He had a friend who loved long walks, and who always worried afterwards.'),
    ('bittu', '{curious_give} Worried about what?'),
    ('nanu', '{smug_give} That the other path had nicer flowers. So Frost wrote this, partly to tease him.'),
    ('rumi', '{joy_give} [laughs] A whole poem, to tease a friend? Bittu, be careful. I can write poems.'),
    ('bittu', '{shock_cover_eyes} Please do not write about my nose.'),
], cast='rumi bittu nanu', place='room', music='home', sfx=[(5, 0.2, 'boing')], panel=[(0, paper('The Road', 'Not Taken', title='1915')), (3, pic('roads'))])
more(EP, 'yellow', [
    ('rumi', '{curious_chin} And why is the wood yellow? Is it painted?'),
    ('myna', 'Look out of the window in your head, dear. When do the leaves turn yellow?'),
    ('rumi', '{joy_point_up} In autumn! So the year is getting old. He cannot stand there for ever.'),
    ('bittu', '{thinking_chin} One little word, and it told you what time of the year it was.'),
], cast='rumi bittu myna', place='room', view='board', music='discovery', sfx=[(2, 0.2, 'ding')], panel=[(0, flip('YELLOW WOOD', head='WHY YELLOW?')), (2, flip('AUTUMN', head='A CLUE'))])
scene(EP, 'floors', [
    ('myna', 'A poem is a house with two floors, dears. Downstairs, a man, a wood, two paths. And upstairs?'),
    ('rumi', '{thinking_chin} Upstairs, it is not about walking. It is about choosing.'),
    ('myna', 'So the road is a symbol. One thing, standing for something bigger.'),
], cast='rumi bittu myna', place='room', view='board', music='discovery', sfx=[(1, 2.0, 'ding')],
    panel=[(0, flip('UPSTAIRS: ?', 'DOWNSTAIRS:', 'A MAN, TWO ROADS', head='A POEM')), (1, flip('UPSTAIRS:', 'A CHOICE', 'DOWNSTAIRS:', 'A MAN, TWO ROADS', head='A POEM'))])
more(EP, 'symbols', [
    ('bittu', '{thinking_chin} One thing, standing for a bigger thing. Like the red flag, on the platform?'),
    ('myna', 'Just so. It is only a piece of cloth. But it says stop. It says danger.'),
    ('rumi', '{joy_point_up} And a white dove is peace. And a heart is love.'),
    ('bittu', '{kind_relax} And my mother\'s cup, on the shelf. When it is there, it means that she is at home.'),
    ('narrator', 'Myna Ma\'am did not correct him. There was nothing to correct.'),
    ('myna', 'That, dear, is exactly what a symbol is.'),
], cast='rumi bittu myna', place='room', view='board', music='calm',
    panel=[(0, flip('RED FLAG', 'STOP!', head='SYMBOL')), (2, flip('DOVE   PEACE', 'HEART  LOVE', head='SYMBOL')), (3, flip('MUMMY\'S CUP', 'HOME', head='SYMBOL'))])
scene(EP, 'last', [
    ('rumi', '{kind_book} I took the one less traveled by, and that has made all the difference.'),
    ('bittu', '{joy_point_up} So the quiet road was better!'),
    ('nanu', '{smug_give} Are you sure? Look higher up. He says both were worn about the same.'),
    ('rumi', '{shock_up} [gasps] So nobody could know! He just chose, and walked, and made it his.'),
], cast='rumi bittu nanu', place='room', view='board', music='reveal',
    panel=[(0, paper('I took the one', 'less traveled by,', 'And that has made', 'all the difference.', size=36)), (2, pic('roads', glow=1))])
more(EP, 'sigh', [
    ('bittu', '{curious_point_up} But look, he says that he will tell it with a sigh. Is it a happy sigh, or a sad sigh?'),
    ('nanu', '{joy_give} Ah! People have argued about that one sigh for a hundred years.'),
    ('rumi', '{thinking_chin} Maybe it is both. Like when you finish the last page of a good book.'),
    ('bittu', '{thinking_fist} Or the last laddoo.'),
    ('myna', 'And you may both be right, dears. In a poem, you bring your own lamp upstairs. Only point to the line that lit it.'),
], cast='rumi bittu nanu myna', place='room', view='board', music='discovery',
    panel=[(0, paper('I shall be telling', 'this with a sigh', title='R. Frost')), (4, flip('YOUR IDEA', 'THE LINE', 'THAT SHOWS IT', head='UPSTAIRS'))])
scene(EP, 'quiz', [
    ('myna', 'Your turn. In a story, the sun comes up after a sad night. What could that sunrise stand for?'),
    ('bittu', '{joy_up} Hope! Or breakfast.'),
], cast='rumi bittu myna', place='room', view='board', gap=2.4, music='playful', sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('SUNRISE = ?', head='YOUR TURN')), (1, flip('SUNRISE = HOPE', head='YOUR TURN', mood='happy'))])
more(EP, 'lists', [
    ('narrator', 'Then Rumi put her two tickets down on the bench, side by side, and she looked at them properly.'),
    ('rumi', '{worried_relax} If I choose the camp, I will miss the singing. If I choose the singing, I will miss the stars.'),
    ('nanu', '{kind_give} Yes. That is the true part. Every choice leaves something behind. You may be a little sad about it.'),
    ('rumi', '{curious_chin} And that does not mean that I chose wrong?'),
    ('nanu', '{kind_relax} It only means that both roads were beautiful.'),
    ('bittu', '{kind_give} And if you do not like the stars, come home. I will be here. I am also a symbol.'),
], cast='rumi bittu nanu', music='wise', panel=[(0, pic('roads')), (5, flip('BITTU', 'A GOOD FRIEND', head='SYMBOL', mood='happy'))], sfx=[(5, 4.4, 'boing')])
scene(EP, 'choose', [
    ('rumi', '{joy_cheer} Star camp. And I will sing all the way there.'),
], cast='rumi bittu nanu', music='home', sfx=[(0, 1.8, 'whistle')], panel=flip('STAR CAMP', 'ON TIME', head='DEPARTURES'))
scene(EP, 'heart', [
    ('narrator', 'There is not always a right road, little one. There is the road you walk with your whole heart. '
                 'Which small road did you choose today?'),
], cast='rumi bittu nanu', music='wise', panel=pic('roads', glow=1), post=0.8)
ending(EP, 'sunset')
