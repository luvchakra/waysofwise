"""Intermediate 2: synonyms and shades of meaning. A suitcase that will not move for a small word."""
from eng.kit import *

EP = story('eng12', 'Big, Huge, Gigantic',
           nugget='Climb the word stairs, one step at a time!',
           sub='Synonyms are words with nearly the same meaning: big, huge, gigantic. Nearly, not exactly. Pick the step that fits.',
           quotes=[('Synonyms in the story', 'Class 8 English (Poorvi), "A Tale of Valour" and "Spectacular Wonders"'),
                   ('Synonyms and antonyms', 'Class 8 English (Poorvi), "Verghese Kurien"')])
CASE = [('suitcase', 890, 1740, 0.95)]

scene(EP, 'cold', [
    ('narrator', "Aunty's suitcase was stuck in the train door, and the guard was looking at his watch."),
    ('bittu', '{happy_up} Aunty, he is big! Very, very, very big!'),
    ('aunty', '{shock_hips} [gasps] Big? Only big? My Raja is insulted. Now he will not move!'),
], cast='bittu aunty', music='playful', train_x=60, props=CASE, xs=[230, 520], sfx=[(2, -0.4, 'thud')])
scene(EP, 'cliffhanger', [
    ('narrator', 'One minute until the whistle. Can a better word really move a suitcase?'),
], cast='bittu aunty', view='board', panel=pic('case', wob=1.0), music='twist')
series_intro(EP)
scene(EP, 'syn', [
    ('rumi', '{joy_point_up} We need a synonym! A word with nearly the same meaning.'),
    ('myna', 'Nearly, dear. Not exactly. Words are a staircase. Climb gently.'),
    ('bittu', '{thinking_chin} Is he large?'),
    ('aunty', '{smug_hips} Warmer.'),
    ('bittu', '{curious_give} Huge?'),
    ('aunty', '{proud_give} Go on, go on!'),
], cast='rumi bittu aunty myna', view='board', music='teamwork', gap=0.0,
    panel=[(0, pic('steps', words=('big',))), (2, pic('steps', words=('big', 'large'), at=1)),
           (4, pic('steps', words=('big', 'large', 'huge'), at=2))])
scene(EP, 'push', [
    ('bittu', '{joy_cheer} [shouting] Gigantic! Enormous! He is a mountain with a handle!'),
    ('aunty', '{joy_up} [laughs] Now that is my Raja! Push!'),
], cast='bittu aunty', music='triumph', train_x=60, props=[('suitcase', ease(890, 905), 1740, ease(0.95, 1.0))], xs=[230, 520],
    panel=pic('steps', words=('big', 'large', 'huge', 'gigantic'), at=3), sfx=[(None, 0.1, 'ding'), (1, 1.6, 'pop'), (1, 2.0, 'whistle')])
scene(EP, 'raja', [
    ('rumi', '{curious_give} Aunty, why do you call him Raja?'),
    ('aunty', '{kind_give} He carried my books to college, and my saree to my wedding. To call him just a bag? Never!'),
    ('bittu', '{shock_up} [gasps] Sorry, your majesty.'),
], cast='rumi bittu aunty', place='coach', music='calm', panel=pic('case'), sfx=[(2, 1.0, 'boing')])
scene(EP, 'fit', [
    ('myna', 'Cool, cold, freezing. Glad, happy, overjoyed. Choose the step that fits.'),
    ('nanu', '{kind_give} And do not climb too high for small things. My tea is hot. It is not volcanic.'),
    ('bittu', '{smug_hips} But yesterday, you said it was volcanic!'),
], cast='rumi bittu nanu myna', view='board', sfx=[(2, 1.9, 'boing')],
    panel=[(0, pic('steps', words=('cool', 'cold', 'freezing'))), (1, pic('steps', words=('warm', 'hot', 'volcanic'), at=1))])
scene(EP, 'quiz', [
    ('rumi', '{curious_point_up} Your turn! Tired, sleepy, exhausted. Which one is the top step?'),
    ('aunty', '{worried_fan} Exhausted! That is me, after all this pushing.'),
], cast='rumi bittu aunty', view='board', gap=1.6, sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('TIRED', 'SLEEPY', 'EXHAUSTED', head='YOUR TURN')), (1, pic('steps', words=('sleepy', 'tired', 'exhausted'), at=2))])
scene(EP, 'heart', [
    ('narrator', "When someone asks how you are, little one, don't only say fine. Stand on your own staircase. "
                 'Which step are you on tonight?'),
], cast='rumi bittu nanu', music='wise', tod='sunset', panel=pic('steps', words=('fine', 'glad', 'happy', 'overjoyed')), post=0.8)
ending(EP, 'sunset')
