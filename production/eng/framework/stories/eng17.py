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
scene(EP, 'tea', [
    ('aunty', '{smug_give} Now tell Nanu this. I want my tea here, today!'),
    ('bittu', '{thinking_chin} Nanu, Aunty said that she wanted her tea there, that day.'),
    ('nanu', '{joy_give} [laughs] Perfect! Here became there, and today became that day.'),
    ('aunty', '{worried_shrug} Lovely grammar. But where is my tea?'),
], cast='bittu aunty nanu', sfx=[(3, 2.4, 'boing')],
    panel=[(0, flip('I WANT MY TEA', 'HERE, TODAY!', head='AUNTY')), (2, flip('HERE > THERE', 'TODAY > THAT DAY', 'WANT > WANTED', head='REPORTED'))])
scene(EP, 'spice', [
    ('rumi', '{worried_give} Yesterday I said I was tired. By evening, the whole station thought I had fainted!'),
    ('nanu', '{kind_give} Everybody adds a little spice when they carry words. Please, do not.'),
    ('bittu', '{proud_hips} Nanu said that we must not add spice to the tea.'),
], cast='rumi bittu nanu', music='calm', sfx=[(2, 2.6, 'boing')], panel=flip('SHE IS TIRED', 'SHE IS ILL', 'SHE FAINTED!!', head='GOSSIP', mood='cancelled'))
scene(EP, 'quiz', [
    ('myna', 'Your turn. Rumi said, I am happy. How will you report it?'),
    ('rumi', '{joy_cheer} Rumi said that she was happy. And she still is!'),
], cast='rumi bittu myna', view='board', gap=2.2, sfx=[(1, -0.2, 'ding')], music='playful',
    panel=[(0, flip('RUMI SAID,', '"I AM HAPPY."', head='YOUR TURN')), (1, flip('RUMI SAID THAT', 'SHE WAS HAPPY', head='YOUR TURN', mood='happy'))])
scene(EP, 'heart', [
    ('narrator', "Words bend when they travel. So if you carry somebody's words, little one, carry them gently, "
                 'and set them down just as they were.'),
], cast='rumi bittu aunty', music='wise', tod='sunset', panel=flip('CARRY GENTLY', head='WORDS'), post=0.8)
ending(EP, 'sunset')
