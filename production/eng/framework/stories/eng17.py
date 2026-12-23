"""Intermediate 7: direct and reported speech. Bittu carries the right words and the wrong news."""
from eng.kit import *

EP = story('eng17', '"I\'m Late!" Said the Train',
           nugget='Carry the news, not just the words!',
           sub='Direct: "I am late," said the train. Reported: the train said that it was late. I, am, here and today all change.',
           quotes=[('Direct and indirect speech', 'Class 8 English (Poorvi), "The Case of the Fifth Word"'),
                   ('Reported speech', 'Class 7 English (Poorvi), "Rani Abbakka"')])

scene(EP, 'cold', [
    ('narrator', 'Flippy the board blinked, and clacked, and wobbled. He had something important to say.'),
    ('bittu', '{shock_up} [shouting] Aunty! Flippy says, I am late!'),
    ('aunty', '{curious_hips} You are late? Late for what, child?'),
], cast='bittu aunty', music='playful', panel=[(0, flip('THE TRAIN SAYS', 'I AM LATE!', mood='delayed', wobble=1.0))])
scene(EP, 'cliffhanger', [
    ('narrator', 'Poor Bittu! He carried exactly the right words, and still brought the wrong news. What went wrong?'),
], cast='bittu aunty', view='board', music='twist', act=dict(expr=dict(bittu='thinking', aunty='curious')))
series_intro(EP)
scene(EP, 'direct', [
    ('rumi', '{joy_point_up} If you use the exact words, put them in quotation marks. That is direct speech.'),
    ('myna', 'If you only carry the news, that is reported speech. I becomes it. Am becomes was.'),
    ('bittu', '{proud_hips} The train said that it was late!'),
    ('aunty', '{joy_give} Ah! Now I understand.'),
], cast='rumi bittu aunty myna', view='board', music='teamwork', sfx=[(2, 0.2, 'ding')],
    panel=[(0, flip('"I AM LATE,"', 'SAID THE TRAIN', head='DIRECT')),
           (1, flip('THE TRAIN SAID', 'THAT IT WAS', 'LATE', head='REPORTED'))])
more(EP, 'marks', [
    ('bittu', '{curious_chin} What are those tiny things? They look like two pairs of eyebrows.'),
    ('rumi', '{joy_give} [laughs] Quotation marks! They hug the words that somebody really said.'),
    ('myna', 'And look, a comma first. The train said, comma, open the marks, I am late.'),
    ('aunty', '{proud_hips} So if I say, bring me a cushion, you must put the whole of me inside the marks.'),
    ('bittu', '{worried_give} Aunty, I do not think that you will fit.'),
], cast='rumi bittu aunty myna', view='board', music='playful', sfx=[(4, 1.8, 'boing')],
    panel=[(0, paper('The train said,', '"I am late!"', title='Direct'))])
scene(EP, 'tea', [
    ('aunty', '{smug_give} Now tell Nanu this. I want my tea here, today!'),
    ('bittu', '{thinking_chin} Nanu, Aunty said that she wanted her tea there, that day.'),
    ('nanu', '{joy_give} [laughs] Perfect! Here became there, and today became that day.'),
    ('aunty', '{worried_shrug} Lovely grammar. But where is my tea?'),
], cast='bittu aunty nanu', sfx=[(3, 2.4, 'boing')],
    panel=[(0, flip('I WANT MY TEA', 'HERE, TODAY!', head='AUNTY')), (2, flip('HERE > THERE', 'TODAY > THAT DAY', 'WANT > WANTED', head='REPORTED'))])
more(EP, 'list', [
    ('rumi', '{joy_point_up} Let us make a list of the words that change on the way. Now becomes then.'),
    ('bittu', '{proud_point_up} Tomorrow becomes the next day!'),
    ('nanu', '{kind_give} This becomes that. My becomes his, or hers.'),
    ('bittu', '{thinking_chin} It is like when I carry water in my hands. A little bit always changes.'),
    ('rumi', '{kind_relax} Oh, Bittu. That was nearly a poem.'),
], cast='rumi bittu nanu', view='board', music='teamwork',
    panel=[(0, flip('NOW      THEN', head='ON THE WAY')), (1, flip('NOW      THEN', 'TOMORROW NEXT DAY', 'THIS     THAT', head='ON THE WAY', chars=17))])
more(EP, 'ask', [
    ('aunty', '{curious_give} Bittu, one more message. Ask Nanu, where is my biscuit?'),
    ('bittu', '{thinking_fist} Nanu, Aunty asked where... is... was... her biscuit was!'),
    ('nanu', '{joy_give} Beautiful! A question went in, and a quiet sentence came out. Where her biscuit was.'),
    ('aunty', '{worried_shrug} That is very clever. But I am still asking.'),
    ('narrator', 'And behind the bench, a small white goat stopped chewing, and hoped that nobody would report him.'),
], cast='bittu aunty nanu', music='playful', sfx=[(4, 1.0, 'chew'), (4, 4.6, 'bleat')],
    panel=[(0, flip('"WHERE IS', 'MY BISCUIT?"', head='AUNTY ASKS')), (2, flip('SHE ASKED WHERE', 'HER BISCUIT WAS', head='REPORTED'))])
scene(EP, 'spice', [
    ('rumi', '{worried_give} Yesterday I said I was tired. By evening, the whole station thought I had fainted!'),
    ('nanu', '{kind_give} Everybody adds a little spice when they carry words. Please, do not.'),
    ('bittu', '{proud_hips} Nanu said that we must not add spice to the tea.'),
], cast='rumi bittu nanu', music='calm', sfx=[(2, 2.6, 'boing')], panel=flip('SHE IS TIRED', 'SHE IS ILL', 'SHE FAINTED!!', head='GOSSIP', mood='cancelled'))
more(EP, 'trail', [
    ('rumi', '{thinking_chin} Let us follow it back. I told Aunty, I am tired. What did you tell the porter, Aunty?'),
    ('aunty', '{worried_fan} I said that you were... rather unwell. I was worried about you!'),
    ('bittu', '{worried_shrug} And the porter told me that Rumi was ill. So I told everybody that she had fallen down.'),
    ('rumi', '{shock_up} Two people brought me soup! One of them brought me a doctor!'),
    ('bittu', '{worried_pray} [quietly] I am sorry, Rumi. I wanted it to be an important message.'),
    ('rumi', '{kind_give} It was important, Bittu. It was mine. That is why it had to be true.'),
], cast='rumi bittu aunty', music='calm', sfx=[(3, 1.0, 'boing')],
    panel=[(0, flip('TIRED', head='THE TRAIL')), (1, flip('TIRED', 'UNWELL', head='THE TRAIL')), (2, flip('TIRED', 'UNWELL', 'ILL', 'FELL DOWN', head='THE TRAIL', mood='delayed'))])
scene(EP, 'quiz', [
    ('myna', 'Your turn. Rumi said, I am happy. How will you report it?'),
    ('rumi', '{joy_cheer} Rumi said that she was happy. And she still is!'),
], cast='rumi bittu myna', view='board', gap=2.2, sfx=[(1, -0.2, 'ding')], music='playful',
    panel=[(0, flip('RUMI SAID,', '"I AM HAPPY."', head='YOUR TURN')), (1, flip('RUMI SAID THAT', 'SHE WAS HAPPY', head='YOUR TURN', mood='happy'))])
more(EP, 'pilot', [
    ('narrator', 'Then the telephone rang. The late train was sending a message, and this time, it really mattered.'),
    ('nanu', '{worried_give} The driver says, I am stopping at the bridge. There is a cow on the line. Tell Hilltop station. Bittu, run!'),
    ('bittu', '{thinking_fist} He is stopping. At the bridge. A cow. No soup. No fainting. Only a cow.'),
    ('rumi', '{joy_cheer} Go on, Bittu! Carry it carefully!'),
    ('bittu', '{proud_point_up} Hilltop! The driver said that he was stopping at the bridge, and that there was a cow on the line!'),
    ('nanu', '{proud_give} Every word arrived. And so did the cow. Safely.'),
], cast='rumi bittu nanu', music='triumph', sfx=[(None, 0.1, 'bell'), (3, 0, 'footsteps'), (5, 0.2, 'ding')],
    panel=[(0, flip('"I AM STOPPING', 'AT THE BRIDGE"', head='THE DRIVER')), (4, flip('HE SAID THAT', 'HE WAS STOPPING', head='REPORTED', mood='happy'))])
scene(EP, 'heart', [
    ('narrator', "Words bend when they travel. So if you carry somebody's words, little one, carry them gently, "
                 'and set them down just as they were.'),
], cast='rumi bittu aunty', music='wise', tod='sunset', panel=flip('CARRY GENTLY', head='WORDS'), post=0.8)
ending(EP, 'sunset')
