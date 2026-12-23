"""Advanced 4: simile, metaphor, personification. Something growls behind the curtain."""
from eng.kit import *

EP = story('eng24', 'As Brave as a Lion', tod='night',
           nugget='Paint it with words!',
           sub='Simile: as brave as a lion. Metaphor: she is a lion. Personification: the wind whispered.',
           quotes=[('Simile and metaphor', 'Class 7 English (Poorvi), "Try Again"'),
                   ('Simile, metaphor and personification', 'Class 8 English (Poorvi), "Harvest Hymn"')])

scene(EP, 'cold', [
    ('narrator', 'Tonight, Rumi had to read her own poem to the whole station. Her knees were shaking.'),
    ('rumi', '{worried_fist} My tummy is a washing machine.'),
    ('bittu', '{shock_up} What? Where do you put the soap?'),
], cast='rumi bittu', music='playful', panel=flip('TONIGHT AT 8', 'A POEM', 'BY RUMI', head='POETRY NIGHT'))
scene(EP, 'cliffhanger', [
    ('narrator', 'Then, from behind the curtain, came a low, deep growl. Was there really a lion at Shabdpur?'),
], cast='rumi', view='board', music='twist', act=dict(expr=dict(rumi='shock')), panel=flip('G R R R R R', head='???', mood='cancelled', wobble=1.0))
series_intro(EP)
scene(EP, 'roar', [
    ('bittu', '{joy_up} [roaring] Roar! I am a lion!'),
    ('rumi', '{joy_give} [laughs] You growl like a lion with a cold!'),
    ('myna', 'Stop there! You have each painted a picture with words.'),
], cast='rumi bittu myna', music='reveal', panel=pic('lion'))
more(EP, 'curtain', [
    ('rumi', '{curious_chin} But Bittu, why were you hiding behind the curtain?'),
    ('bittu', '{worried_relax} I was guarding it. You said that you were frightened. A lion is good for that.'),
    ('narrator', 'Rumi looked at the brown blanket, and at the paper ears. And her knees shook a little less.'),
    ('rumi', '{kind_give} My poem is too plain, Bittu. It only says, I am scared. That is the whole poem.'),
    ('myna', 'Then let us give it some colours, dear. We have until eight o\'clock.'),
], cast='rumi bittu myna', music='home', panel=[(0, pic('lion')), (3, paper('I am scared.', title='My poem')), (4, flip('ONE HOUR', 'TO GO', head='POETRY NIGHT'))])
scene(EP, 'simile', [
    ('myna', 'Like a lion. As brave as a lion. Like and as are the brushes of a simile.'),
    ('rumi', '{curious_chin} And he is a lion? With no like, and no as?'),
    ('myna', 'That is a metaphor. It does not compare. It simply becomes.'),
    ('bittu', '{proud_hips} I have become.'),
], cast='rumi bittu myna', view='board', music='teamwork', sfx=[(3, 1.2, 'boing')],
    panel=[(0, flip('AS BRAVE AS', 'A LION', head='SIMILE')), (1, flip('HE IS A LION', head='METAPHOR'))])
more(EP, 'game', [
    ('rumi', '{joy_point_up} Let us play! As light as...'),
    ('bittu', '{joy_up} A feather! No, everybody says a feather. As light as my lunch box, after lunch!'),
    ('myna', 'Oh, I like that one. Nobody has ever said it before. As slow as...'),
    ('rumi', '{thinking_chin} As slow as the last minute of school.'),
    ('bittu', '{shock_up} That is very, very slow!'),
    ('myna', 'You see, the best simile is the one that only you could have found.'),
], cast='rumi bittu myna', view='board', music='playful', sfx=[(1, 4.0, 'boing'), (5, 0, 'ding')],
    panel=[(0, flip('AS LIGHT AS', '...', head='PLAY!')), (2, flip('AS SLOW AS', '...', head='PLAY!')), (5, flip('YOUR OWN', 'PICTURE', head='THE BEST'))])
scene(EP, 'moon', [
    ('nanu', '{kind_point_up} Look up. The moon is a silver coin.'),
    ('bittu', '{thinking_chin} No. The moon is like a biscuit that somebody has bitten.'),
    ('rumi', '{kind_relax} And the wind is whispering to it.'),
    ('myna', 'A whispering wind! When things act like people, that is personification.'),
], cast='rumi bittu nanu myna', view='board', music='calm',
    panel=[(0, pic('moon', coin=True)), (1, pic('moon')), (3, flip('THE WIND', 'WHISPERS', head='PERSONIFICATION'))])
more(EP, 'station', [
    ('nanu', '{kind_give} This station is full of them. Listen. The old bench groans when Aunty sits down.'),
    ('bittu', '{joy_give} The kettle grumbles! The stairs complain!'),
    ('rumi', '{thinking_chin} And the clock clears its throat, before it strikes.'),
    ('narrator', 'And just then, the big clock did clear its throat. It was ten minutes to eight.'),
    ('rumi', '{worried_fist} [quietly] Nanu, does a poet stop being afraid, one day?'),
    ('nanu', '{kind_give} No, child. A poet looks at the fear, and says, what are you like?'),
], cast='rumi bittu nanu', view='board', music='calm', sfx=[(3, 1.0, 'click')],
    panel=[(0, flip('THE BENCH', 'GROANS', head='ALIVE!')), (2, flip('THE CLOCK CLEARS', 'ITS THROAT', head='ALIVE!')), (5, flip('WHAT ARE YOU', 'LIKE?', head='ASK IT'))])
more(EP, 'write', [
    ('rumi', '{thinking_book} Then I will ask it. Fear, what are you like? Are you big?'),
    ('bittu', '{curious_give} What does it say?'),
    ('rumi', '{curious_relax} It says... that it only sounds big. Because the hall is so empty.'),
    ('narrator', 'And she wrote something down, very fast, and she would not let anybody see it.'),
], cast='rumi bittu', music='wise', tod='night', sfx=[(3, 0.6, 'chalk')], panel=paper('Fear, what are', 'you like?', title='My poem'))
scene(EP, 'quiz', [
    ('bittu', '{smug_point_up} Your turn! Rumi is a star. Simile or metaphor?'),
    ('myna', 'Metaphor. No like, no as. And quite true.'),
], cast='rumi bittu myna', view='board', gap=2.0, music='playful', sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('RUMI IS', 'A STAR', head='YOUR TURN')), (1, flip('METAPHOR!', head='YOUR TURN', mood='happy'))])
more(EP, 'stage', [
    ('narrator', 'Eight o\'clock. The lamps were lit, and every bench was full. Rumi walked out, and she could not find one single word.'),
    ('rumi', '{worried_fist} [whispers] It is gone. The whole poem is gone.'),
    ('bittu', '{kind_give} [whispers] Rumi. What is it like?'),
    ('rumi', '{thinking_chin} [whispers] It is small. It is squeaky. It is... a mouse.'),
    ('narrator', 'And she stopped reading from the paper, and she told them what it was like.'),
], cast='rumi bittu', music='calm', sfx=[(None, 0.1, 'bell')], panel=paper('I am scared.', title='My poem'))
scene(EP, 'poem', [
    ('rumi', '{kind_book} [softly] My fear was a mouse in a very big hall. It squeaked like a door, and then, not at all.'),
    ('aunty', '{joy_up} [cheering] Wonderful! Wonderful!'),
], cast='rumi bittu aunty', music='home', sfx=[(1, -0.2, 'claps')],
    panel=paper('My fear was a mouse', 'in a very big hall.', 'It squeaked like a door,', 'and then, not at all.', size=33), post=0.7)
more(EP, 'after', [
    ('aunty', '{kind_give} Child, I have a mouse like that. I have had it for sixty years.'),
    ('rumi', '{shock_give} You? You are not afraid of anything!'),
    ('aunty', '{smug_fan} I am as brave as a teapot, my dear. Very loud, and quite easily broken.'),
    ('bittu', '{joy_up} A simile! Aunty did a simile!'),
], cast='rumi bittu aunty', music='home', sfx=[(3, 0, 'ding')], panel=flip('AS BRAVE AS', 'A TEAPOT', head='BY AUNTY', mood='happy'))
scene(EP, 'heart', [
    ('narrator', 'When a feeling is too big to explain, little one, give it a picture. '
                 'How is your heart tonight? As light as what?'),
], cast='rumi bittu', music='wise', panel=pic('moon'), post=0.8)
ending(EP, 'night')
