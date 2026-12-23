"""Intermediate 4: prepositions. The wind takes Bittu's cap on a journey."""
from eng.kit import *

EP = story('eng14', 'Over the Bridge, Through the Tunnel',
           nugget='Where is it? Ask the tiny words!',
           sub='On, under, beside, over, through, between: prepositions are small, and they show the way.',
           quotes=[('Prepositions', 'Class 7 English (Poorvi), "The Day the River Spoke"'),
                   ('Prepositions of place and movement', 'Middle school English grammar, Classes 6 to 8')])

scene(EP, 'cold', [
    ('narrator', "Whoosh! The wind snatched Bittu's cap, and ran away with it."),
    ('bittu', '{shock_up} My cap! It went over there! Under that! Near the thing!'),
    ('nanu', '{curious_give} Under what, child? Near which thing?'),
], cast='rumi bittu nanu', music='playful', sfx=[(None, 0.1, 'whoosh')], panel=[(0, pic('cap_fly', way='over'))])
scene(EP, 'cliffhanger', [
    ('narrator', 'One small word was missing, and the whole station was looking in the wrong place. So where was the cap?'),
], cast='rumi bittu nanu', view='board', music='twist', act=dict(expr=dict(bittu='worried')),
    panel=flip('LOST: ONE CAP', 'WHERE? ? ?', head='NOTICE', mood='cancelled'))
series_intro(EP)
scene(EP, 'place', [
    ('rumi', '{joy_point_up} You need prepositions, Bittu! Little words that tell us where.'),
    ('myna', 'On the hut. Under the hut. Beside the hut. Change one word, and the cap jumps!'),
], cast='rumi bittu myna', view='board', music='teamwork',
    panel=[(0, pic('cap_place', word='on')), (1, pic('cap_place', word='on'))], gap=0.0)
more(EP, 'below', [
    ('rumi', '{thinking_chin} Then let us ask properly. Bittu, when you last saw it, was the cap above the roof, or below it?'),
    ('bittu', '{thinking_point_up} Above! It went up, up, up, past the clock.'),
    ('nanu', '{kind_give} Past the clock. Good word, child. Past means it went by, and did not stop.'),
    ('bittu', '{joy_up} And then along the platform, and around the lamp, and between two very surprised ladies!'),
    ('rumi', '{joy_cheer} Now I can see it! It is like a map, but made of words!'),
], cast='rumi bittu nanu', music='playful', sfx=[(1, 1.0, 'whoosh'), (3, 0.6, 'whoosh')],
    panel=[(0, flip('ABOVE', 'BELOW', head='WHERE?')), (2, flip('PAST', 'ALONG', 'AROUND', 'BETWEEN', head='WHICH WAY?'))])
scene(EP, 'fly', [
    ('rumi', '{curious_point_up} I saw it! It flew over the bridge!'),
    ('bittu', '{shock_up} And through the tunnel!'),
    ('rumi', '{joy_give} And stopped between two coaches!'),
    ('nanu', '{kind_give} Good. Into the tunnel means it went in. In the tunnel means it is still there.'),
], cast='rumi bittu nanu', view='board', sfx=[(None, 0.1, 'whoosh'), (1, -0.2, 'whoosh')],
    panel=[(0, pic('cap_fly', way='over')), (1, pic('cap_fly', way='through')), (2, pic('cap_fly', way='between')),
           (3, flip('INTO = GOING IN', 'IN = INSIDE NOW', head='PREPOSITIONS'))])
more(EP, 'run', [
    ('narrator', 'Off they went, along the platform, down the steps, across the yard, and up the other side.'),
    ('rumi', '{joy_point_r} Behind the water tank! No. Under the cart! No.'),
    ('bittu', '{worried_up} Inside the letterbox? Nanu, could it be inside the letterbox?'),
    ('nanu', '{smug_give} Only if it posted itself, child.'),
    ('bittu', '{worried_fist} It is the cap you gave me, Nanu. On my very first day.'),
], cast='rumi bittu nanu', music='teamwork', sfx=[(None, 0.1, 'footsteps'), (3, 2.0, 'boing')],
    panel=[(0, flip('ALONG', 'DOWN', 'ACROSS', 'UP', head='THE CHASE')), (4, pic('cap_place', word='on'))])
scene(EP, 'at', [
    ('bittu', '{thinking_chin} Are we at the station, or in the station?'),
    ('myna', 'Meet me at the station: that is a point on the map. Sit in the waiting room: now you are inside.'),
    ('nanu', '{proud_give} And I have been on this platform for forty years.'),
], cast='rumi bittu nanu myna', view='board', music='calm',
    panel=[(0, flip('AT = A POINT', 'IN = INSIDE', 'ON = ON TOP', head='AT, IN OR ON?'))])
more(EP, 'time', [
    ('rumi', '{curious_point_up} Do they work for time as well?'),
    ('myna', 'They do, dear, and the very same way. At for a point. At nine o\'clock. On for a day. On Monday. In for something bigger. In January.'),
    ('bittu', '{thinking_chin} So the cap flew off at four o\'clock, on Sunday, in the winter.'),
    ('myna', 'Three small words, and we know exactly when.'),
    ('nanu', '{kind_give} And I started work here at six in the morning, on a Tuesday, in the rain. I remember, because I had no cap either.'),
], cast='rumi bittu nanu myna', view='board', music='calm', sfx=[(4, 2.4, 'bell')],
    panel=[(0, flip('AT  9 O\'CLOCK', 'ON  MONDAY', 'IN  JANUARY', head='WHEN?'))])
more(EP, 'cap', [
    ('bittu', '{curious_give} You had no cap? Not even a small one?'),
    ('nanu', '{kind_give} Not for a whole year. Then the old station master took off his own, and put it on my head. It came down over my ears.'),
    ('rumi', '{kind_relax} And that is the one you gave to Bittu?'),
    ('nanu', '{kind_give} The very same. So you see why it goes flying, child. It is still looking for a head big enough.'),
    ('bittu', '{proud_hips} [softly] Then we must find it. Come on!'),
], cast='rumi bittu nanu', music='home', panel=pic('cap_place', word='on'))
scene(EP, 'found', [
    ('bittu', '{worried_shrug} Then where is it now?'),
    ('rumi', '{smug_give} Look behind you. Beside the bench. Above the beard.'),
    ('bittu', '{joy_up} [laughs] It is on Chompu, between his ears!'),
], cast='rumi bittu chompu', music='reveal', sfx=[(1, 2.6, 'bleat'), (2, -0.2, 'ding')],
    front=[('worncap', 872, 1372, 1.35)], panel=pic('cap_place', word='behind'), act=dict(chompu=dict(face=1)), xs=[225, 480, 740])
more(EP, 'chompu', [
    ('narrator', 'Chompu stood very still, with his chin up. He looked, for the first time in his life, like a station master.'),
    ('nanu', '{joy_give} [laughs] Attention, everybody! The goat is in charge!'),
    ('bittu', '{kind_give} Chompu, may I have it back? From off your head, and onto mine?'),
    ('rumi', '{joy_give} Off, and onto! You used two at once!'),
    ('bittu', '{joy_up} And now it is on me, and I am under it, and everything is where it should be.'),
], cast='rumi bittu nanu chompu', music='triumph', sfx=[(0, 3.0, 'bleat'), (1, 0, 'whistle')], panel=flip('OFF', 'ONTO', head='WELL DONE!', mood='happy'))
scene(EP, 'quiz', [
    ('rumi', '{curious_point_up} Your turn! Where is the cap this time?'),
    ('bittu', '{joy_up} [excited] Under the hut! I win! Can I have it back, please?'),
], cast='rumi bittu', view='board', gap=1.8, sfx=[(1, -0.2, 'ding')], panel=pic('cap_place', word='under', label='?'))
scene(EP, 'heart', [
    ('narrator', 'Big words like to show off, but small words show the way. Where are you right now, little one? '
                 'On something soft? Beside someone you love?'),
], cast='rumi bittu nanu', music='wise', tod='sunset', panel=flip('ON', 'BESIDE', 'WITH', head='SMALL WORDS'), post=0.8)
ending(EP, 'sunset')
