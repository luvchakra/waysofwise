"""Advanced 6: point of view. One crash, three stories, and a witness with a beard."""
from eng.kit import *

EP = story('eng26', 'Who Is Telling This Story?',
           nugget='Ask who is holding the pen!',
           sub='First person says I and knows only one heart. Third person says he, she, they and can look from outside.',
           quotes=[('Narrator and point of view', 'Secondary English, reading stories, Classes 9 to 12'),
                   ('Reading literary passages', 'Class 12 English Core')])

scene(EP, 'cold', [
    ('narrator', 'Crash! A tiffin lay open on the platform. And three friends told three different stories.'),
    ('aunty', '{shock_up} [gasps] I was attacked by a monster!'),
    ('bittu', '{shock_point_up} I saw white lightning!'),
    ('rumi', '{smug_shrug} I saw a very small goat.'),
], cast='rumi bittu aunty', music='playful', sfx=[(None, 0.1, 'thud')],
    panel=[(0, pic('tiffin_spill')), (1, pic('eyes', who='aunty')), (2, pic('eyes', who='bittu')), (3, pic('eyes', who='rumi'))])
scene(EP, 'cliffhanger', [
    ('narrator', 'Nobody was lying. So how could every story be different? And one more witness had not spoken yet.'),
], cast='rumi bittu aunty', view='board', music='twist', panel=flip('AUNTY', 'BITTU', 'RUMI', '? ? ?', head='WITNESSES', mood='delayed'))
series_intro(EP)
scene(EP, 'first', [
    ('myna', 'Ask who is telling it. I saw, I felt, I ran. That is the first person.'),
    ('rumi', '{curious_chin} So we are inside one head?'),
    ('myna', 'Exactly. You feel everything they feel. But you know only what they know.'),
], cast='rumi bittu myna', view='board', music='calm', panel=flip('I SAW', 'I FELT', 'I RAN', head='FIRST PERSON'))
scene(EP, 'third', [
    ('rumi', '{joy_point_up} Now from outside! Aunty gripped her saree. She did not notice the small white tail.'),
    ('myna', 'She. He. They. That is the third person. The storyteller stands outside, and may see it all.'),
    ('bittu', '{curious_give} And you? You open the tiffin. You smell lunch.'),
    ('myna', 'Second person. Rare, and rather bossy.'),
], cast='rumi bittu aunty myna', view='board', music='teamwork',
    panel=[(0, flip('SHE GRIPPED', 'SHE DID NOT SEE', head='THIRD PERSON')), (2, flip('YOU OPEN', 'YOU SMELL', head='SECOND PERSON'))])
scene(EP, 'goat', [
    ('bittu', '{curious_chin} And what would Chompu say?'),
    ('myna', '[dramatically] I was hungry. A silver tower fell from the sky, full of lunch. I thought it was my birthday.'),
    ('aunty', '{joy_give} [laughs] Oh, the poor darling! In his story, I am the hero!'),
], cast='bittu aunty chompu myna', music='reveal', sfx=[(0, 1.6, 'bleat')], panel=pic('eyes', who='rumi'), act=dict(chompu=dict(chew=0.8)))
scene(EP, 'quiz', [
    ('rumi', '{curious_point_up} Your turn! They missed the bus, and they laughed all the way home. Which person is that?'),
    ('bittu', '{proud_hips} Third! Because of they.'),
], cast='rumi bittu', view='board', gap=2.0, music='playful', sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('THEY MISSED', 'THE BUS', head='YOUR TURN')), (1, flip('THEY MISSED', 'THE BUS', 'THIRD PERSON', head='YOUR TURN', mood='happy'))])
scene(EP, 'pen', [
    ('nanu', '{kind_give} So before you believe a story, ask who is holding the pen.'),
], cast='rumi bittu nanu', music='home')
scene(EP, 'heart', [
    ('narrator', 'When two friends quarrel, each one holds half a story. Could you tell the other half, little one, '
                 'starting with I? And who am I? I am the one telling this. I am your narrator.'),
], cast='rumi bittu', music='wise', tod='sunset', panel=flip('I ...', head='THE OTHER HALF'), post=0.8)
ending(EP, 'sunset')
