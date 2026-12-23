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
more(EP, 'aunty_tale', [
    ('aunty', '{proud_hips} Then I shall go first. I was walking along, minding my own business. I felt a cold wind on my ankle!'),
    ('bittu', '{curious_chin} That was his nose.'),
    ('aunty', '{shock_up} I heard breathing. I knew, in my heart, that it was a monster. So I screamed, and I threw my lunch!'),
    ('rumi', '{joy_give} [laughs] It is a wonderful story. I was really frightened, for a minute.'),
    ('myna', 'That is the gift of the first person, dears. You borrow somebody\'s heart, and you hear it thump.'),
], cast='rumi bittu aunty myna', music='playful', sfx=[(0, 4.4, 'whoosh'), (2, 4.6, 'thud')],
    panel=[(0, pic('eyes', who='aunty')), (4, flip('I FELT', 'I HEARD', 'I KNEW', head='FIRST PERSON'))])
scene(EP, 'third', [
    ('rumi', '{joy_point_up} Now from outside! Aunty gripped her saree. She did not notice the small white tail.'),
    ('myna', 'She. He. They. That is the third person. The storyteller stands outside, and may see it all.'),
    ('bittu', '{curious_give} And you? You open the tiffin. You smell lunch.'),
    ('myna', 'Second person. Rare, and rather bossy.'),
], cast='rumi bittu aunty myna', view='board', music='teamwork',
    panel=[(0, flip('SHE GRIPPED', 'SHE DID NOT SEE', head='THIRD PERSON')), (2, flip('YOU OPEN', 'YOU SMELL', head='SECOND PERSON'))])
more(EP, 'camera', [
    ('bittu', '{thinking_chin} So first person is looking out of one window. And third person is standing in the garden, looking at the whole house.'),
    ('myna', 'Bittu, dear, may I write that down?'),
    ('rumi', '{joy_point_up} Do me! Tell it from the garden!'),
    ('narrator', 'Rumi pointed at the goat, and giggled. Bittu was still looking up at the sky. And nobody noticed a paratha, rolling quietly away.'),
    ('bittu', '{shock_point_l} A paratha? Where? I did not know that!'),
    ('rumi', '{smug_give} Of course not. You were only in the story. The storyteller was outside.'),
], cast='rumi bittu myna', view='board', music='discovery', sfx=[(3, 5.8, 'whoosh')],
    panel=[(0, flip('ONE WINDOW', 'OR', 'THE GARDEN?', head='WHO SEES?')), (3, flip('RUMI POINTED', 'BITTU LOOKED', 'NOBODY NOTICED', head='THIRD PERSON'))])
more(EP, 'you', [
    ('bittu', '{joy_point_up} Now the bossy one! You walk down the steps. You step on a bun. You say, oh, dear!'),
    ('rumi', '{joy_give} [laughs] I can feel it, under my shoe!'),
    ('myna', 'That is why games and recipes love it. You take two eggs. You open the door. It puts you right in the middle.'),
    ('bittu', '{smug_give} You give Bittu your pudding.'),
    ('rumi', '{smug_shrug} You wish.'),
], cast='rumi bittu myna', view='board', music='playful', sfx=[(0, 4.4, 'gulp')], panel=flip('YOU WALK', 'YOU STEP', 'YOU SAY', head='SECOND PERSON'))
scene(EP, 'goat', [
    ('bittu', '{curious_chin} And what would Chompu say?'),
    ('myna', '[dramatically] I was hungry. A silver tower fell from the sky, full of lunch. I thought it was my birthday.'),
    ('aunty', '{joy_give} [laughs] Oh, the poor darling! In his story, I am the hero!'),
], cast='bittu aunty chompu myna', music='reveal', sfx=[(0, 1.6, 'bleat')], panel=pic('eyes', who='rumi'), act=dict(chompu=dict(chew=0.8)))
more(EP, 'swap', [
    ('nanu', '{smug_give} Now, a harder game. Each of you must tell it as somebody else. Bittu, you are Aunty.'),
    ('bittu', '{worried_fan} I am Aunty. I was tired. I had carried that tiffin up all the steps. I was bringing it for... for Bittu.'),
    ('narrator', 'And Bittu stopped. He looked at the empty tiffin, and he did not feel like laughing any more.'),
    ('bittu', '{worried_relax} [quietly] Aunty. Was it for me?'),
    ('aunty', '{kind_give} You said that you were tired of laddoos. So I made parathas.'),
    ('bittu', '{kind_give} I did not know that half of the story.'),
], cast='rumi bittu aunty nanu', music='wise', panel=[(0, flip('BE SOMEBODY', 'ELSE', head='A GAME')), (1, pic('eyes', who='aunty')), (3, pic('tiffin_spill'))])
scene(EP, 'quiz', [
    ('rumi', '{curious_point_up} Your turn! They missed the bus, and they laughed all the way home. Which person is that?'),
    ('bittu', '{proud_hips} Third! Because of they.'),
], cast='rumi bittu', view='board', gap=2.0, music='playful', sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('THEY MISSED', 'THE BUS', head='YOUR TURN')), (1, flip('THEY MISSED', 'THE BUS', 'THIRD PERSON', head='YOUR TURN', mood='happy'))])
scene(EP, 'pen', [
    ('nanu', '{kind_give} So before you believe a story, ask who is holding the pen.'),
], cast='rumi bittu nanu', music='home')
more(EP, 'share', [
    ('narrator', 'So Rumi fetched the plates, and Bittu picked up the tiffin, and wiped it until it shone.'),
    ('rumi', '{joy_give} There are three parathas left. And there are four of us.'),
    ('bittu', '{thinking_chin} In my story, I give half of mine to Aunty.'),
    ('aunty', '{joy_give} And in mine, I say no, thank you. And then I eat it.'),
], cast='rumi bittu aunty', music='home', tod='sunset', sfx=[(None, 0.2, 'footsteps')])
scene(EP, 'heart', [
    ('narrator', 'When two friends quarrel, each one holds half a story. Could you tell the other half, little one, '
                 'starting with I? And who am I? I am the one telling this. I am your narrator.'),
], cast='rumi bittu', music='wise', tod='sunset', panel=flip('I ...', head='THE OTHER HALF'), post=0.8)
ending(EP, 'sunset')
