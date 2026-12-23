"""Intermediate 3: adverbs of manner, time and place. The shortest story in the world gets longer."""
from eng.kit import *

EP = story('eng13', 'Slowly, Suddenly, Somewhere',
           nugget='How? When? Where? Adverbs know!',
           sub='Slowly tells how. Yesterday tells when. Somewhere tells where. Many end in -ly, but fast and hard never do.',
           quotes=[('Adverbs in the story', 'Class 7 English (Poorvi), "The Day the River Spoke"'),
                   ('Adverbs of manner, time and place', 'Middle school English grammar, Classes 6 to 8')])

scene(EP, 'cold', [
    ('narrator', 'One sleepy afternoon, Bittu told the shortest story in the whole world.'),
    ('bittu', '{proud_hips} The goat walked. The goat ate. The end.'),
    ('rumi', "{smug_shrug} That's not a story. That's a yawn!"),
], cast='rumi bittu chompu', music='playful', act=dict(chompu=dict(eye=0.1)))
scene(EP, 'cliffhanger', [
    ('narrator', 'So Myna Ma\'am opened a little jar. And inside it, two letters were wriggling.'),
], cast='bittu myna', view='board', music='twist', panel=flip('? ?', head="MYNA'S JAR", mood='delayed', wobble=1.0))
series_intro(EP)
scene(EP, 'ly', [
    ('myna', 'L and Y, dears! They turn slow into slowly. They make adverbs.'),
    ('rumi', '{curious_point_up} So, slowly, the goat walked.'),
    ('bittu', '{shock_up} Look at him! He is doing it!'),
    ('rumi', '{joy_give} Now quickly!'),
], cast='rumi bittu myna', view='board', music='reveal',
    panel=[(0, flip('SLOW + LY', 'SLOWLY', head='ADVERBS')), (3, flip('QUICK + LY', 'QUICKLY', head='ADVERBS'))])
scene(EP, 'run', [
    ('bittu', '{angry_up} Not so quickly! That was my homework!'),
], cast='rumi bittu chompu', enter=dict(chompu=0), sfx=[(None, 0.1, 'bleat'), (0, 1.4, 'chew')],
    act=dict(chompu=dict(chew=1.0, paper=1.0)))
scene(EP, 'back', [
    ('rumi', '{smug_give} You did say quickly. Words are like reins, Bittu. Hold them carefully.'),
    ('bittu', '{thinking_chin} Then... politely, the goat gave it back.'),
    ('rumi', '{joy_cheer} [laughs] Partly. He gave it back partly.'),
], cast='rumi bittu chompu', sfx=[(1, 2.4, 'bleat')], act=dict(chompu=dict(paper=0.7)), panel=paper('My []', 'by [] Bittu', title='Homework'))
scene(EP, 'three', [
    ('myna', 'Adverbs answer three questions. How? Slowly. When? Yesterday. Where? Somewhere.'),
    ('rumi', '{thinking_chin} And does fast become fastly?'),
    ('myna', '{shock} Never! Run fast. Work hard. Those two travel without a tail.'),
], cast='rumi bittu myna', view='board', music='calm',
    panel=[(0, flip('HOW? SLOWLY', 'WHEN? YESTERDAY', 'WHERE? SOMEWHERE', head='ADVERBS', chars=17)),
           (2, flip('RUN FAST', 'WORK HARD', 'NO LY!', head='CAREFUL', mood='delayed'))])
scene(EP, 'again', [
    ('bittu', '{smug_give} [whispers] Yesterday, the goat crept silently into the shop. Suddenly, he sneezed!'),
    ('rumi', '{joy_cheer} [laughs] Loudly! And then?'),
    ('bittu', '{joy_up} Then everybody ran everywhere!'),
], cast='rumi bittu chompu', music='triumph', sfx=[(1, -0.5, 'bleat'), (2, 1.2, 'claps')], act=dict(chompu=dict(eye=1.0)))
scene(EP, 'quiz', [
    ('myna', 'Your turn, dears. Bittu sang loudly in the bath. Which word tells us how?'),
    ('bittu', '{proud_hips} Loudly! And beautifully. You forgot beautifully.'),
], cast='rumi bittu myna', view='board', gap=1.6, sfx=[(1, -0.2, 'ding')], music='playful',
    panel=[(0, flip('BITTU SANG', 'LOUDLY', 'IN THE BATH', head='YOUR TURN'))])
scene(EP, 'heart', [
    ('narrator', 'Tonight, little one, tell somebody about your day. Not only what you did. Tell them how. '
                 'Slowly. Softly. Truly.'),
], cast='rumi bittu', music='wise', tod='sunset', panel=flip('SLOWLY', 'SOFTLY', 'TRULY', head='TONIGHT'), post=0.8)
ending(EP, 'sunset')
