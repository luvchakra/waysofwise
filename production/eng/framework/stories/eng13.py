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
more(EP, 'jar', [
    ('narrator', 'Out they came, L and Y, two little letters, holding on to the tail of every word they met.'),
    ('bittu', '{joy_up} Me, me! Soft! Give me soft!'),
    ('myna', 'Softly.'),
    ('bittu', '{curious_give} Loud! Brave! Happy!'),
    ('myna', 'Loudly. Bravely. And happily. Look, the Y in happy steps aside, and lets an I come in.'),
    ('rumi', '{kind_give} How polite. I mean, how politely!'),
], cast='rumi bittu myna', view='board', music='playful', sfx=[(2, 0, 'pop'), (4, 0, 'pop'), (4, 1.0, 'pop')],
    panel=[(0, flip('SOFT + LY', 'SOFTLY', head='ADVERBS')), (4, flip('LOUDLY', 'BRAVELY', 'HAPPILY', head='ADVERBS'))])
scene(EP, 'run', [
    ('bittu', '{angry_up} Not so quickly! That was my homework!'),
], cast='rumi bittu chompu', enter=dict(chompu=0), sfx=[(None, 0.1, 'bleat'), (0, 1.4, 'chew')],
    act=dict(chompu=dict(chew=1.0, paper=1.0)))
scene(EP, 'back', [
    ('rumi', '{smug_give} You did say quickly. Words are like reins, Bittu. Hold them carefully.'),
    ('bittu', '{thinking_chin} Then... politely, the goat gave it back.'),
    ('rumi', '{joy_cheer} [laughs] Partly. He gave it back partly.'),
], cast='rumi bittu chompu', sfx=[(1, 2.4, 'bleat')], act=dict(chompu=dict(paper=0.7)), panel=paper('My []', 'by [] Bittu', title='Homework'))
more(EP, 'rein', [
    ('rumi', '{thinking_chin} Let us try again, but gently. One word at a time. Chompu, please walk to the bench. Calmly.'),
    ('bittu', '{shock_up} [whispers] He is doing it. He is doing it calmly!'),
    ('rumi', '{joy_give} Now sit. Carefully.'),
    ('bittu', '{worried_fist} And now, Chompu, please spit out my homework. Completely.'),
    ('narrator', 'Chompu thought about it for a long, long time. Then he swallowed. Completely.'),
], cast='rumi bittu chompu', music='calm', sfx=[(4, 2.8, 'gulp'), (4, 4.0, 'bleat')],
    panel=[(0, flip('CALMLY', head='HOW?')), (2, flip('CAREFULLY', head='HOW?')), (3, flip('COMPLETELY', head='HOW?'))])
scene(EP, 'three', [
    ('myna', 'Adverbs answer three questions. How? Slowly. When? Yesterday. Where? Somewhere.'),
    ('rumi', '{thinking_chin} And does fast become fastly?'),
    ('myna', '{shock} Never! Run fast. Work hard. Those two travel without a tail.'),
], cast='rumi bittu myna', view='board', music='calm',
    panel=[(0, flip('HOW? SLOWLY', 'WHEN? YESTERDAY', 'WHERE? SOMEWHERE', head='ADVERBS', chars=17)),
           (2, flip('RUN FAST', 'WORK HARD', 'NO LY!', head='CAREFUL', mood='delayed'))])
more(EP, 'often', [
    ('rumi', '{curious_point_up} There is one more kind, Ma\'am. How often?'),
    ('myna', 'Sharp ears, dear. Always, usually, sometimes, never. They tell us how often a thing happens.'),
    ('bittu', '{proud_hips} I always finish my milk.'),
    ('rumi', '{smug_hips} Bittu.'),
    ('bittu', '{thinking_chin} I usually finish my milk.'),
    ('rumi', '{smug_shrug} Bittu.'),
    ('bittu', '{worried_shrug} I sometimes finish my milk. When somebody is looking.'),
    ('myna', 'There. Now it is a true sentence. One tiny adverb can keep us honest.'),
], cast='rumi bittu myna', view='board', music='playful', sfx=[(6, 2.4, 'boing')],
    panel=[(0, flip('ALWAYS', 'USUALLY', 'SOMETIMES', 'NEVER', head='HOW OFTEN?'))])
scene(EP, 'again', [
    ('bittu', '{smug_give} [whispers] Yesterday, the goat crept silently into the shop. Suddenly, he sneezed!'),
    ('rumi', '{joy_cheer} [laughs] Loudly! And then?'),
    ('bittu', '{joy_up} Then everybody ran everywhere!'),
], cast='rumi bittu chompu', music='triumph', sfx=[(1, -0.5, 'bleat'), (2, 1.2, 'claps')], act=dict(chompu=dict(eye=1.0)))
more(EP, 'shopkeeper', [
    ('bittu', '{thinking_chin} The shopkeeper shouted angrily. The goat looked at him sadly. Then he said...'),
    ('rumi', '{curious_give} Yes? What did he say? Go on!'),
    ('bittu', '{kind_give} [softly] He said, quietly, I am sorry. I was only hungry. I will come back tomorrow, and help you honestly.'),
    ('rumi', '{kind_relax} Oh. Bittu. An hour ago, he walked and he ate. Now I want to give him a hug.'),
    ('bittu', '{proud_hips} It is the same goat. I only told you how.'),
], cast='rumi bittu chompu', music='home', panel=flip('ANGRILY', 'SADLY', 'HONESTLY', head="BITTU'S STORY"))
more(EP, 'move', [
    ('myna', 'And here is a secret, dears. Many adverbs have wheels. They can roll along the sentence.'),
    ('rumi', '{thinking_point_up} Slowly, the train left. The train slowly left. The train left slowly.'),
    ('bittu', '{joy_up} It works in all three! Look, he sits wherever he likes!'),
    ('myna', 'Put him in front when you want us to wait for it. Suddenly...'),
    ('bittu', '{shock_up} Suddenly what? Ma\'am! Suddenly what?'),
    ('myna', 'Exactly, dear.'),
], cast='rumi bittu myna', view='board', music='reveal',
    panel=[(0, flip('SLOWLY, IT LEFT', 'IT SLOWLY LEFT', 'IT LEFT SLOWLY', head='ON WHEELS')), (3, flip('SUDDENLY...', head='WAIT FOR IT', mood='delayed'))])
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
