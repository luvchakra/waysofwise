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
scene(EP, 'fly', [
    ('rumi', '{curious_point_up} I saw it! It flew over the bridge!'),
    ('bittu', '{shock_up} And through the tunnel!'),
    ('rumi', '{joy_give} And stopped between two coaches!'),
    ('nanu', '{kind_give} Good. Into the tunnel means it went in. In the tunnel means it is still there.'),
], cast='rumi bittu nanu', view='board', sfx=[(None, 0.1, 'whoosh'), (1, -0.2, 'whoosh')],
    panel=[(0, pic('cap_fly', way='over')), (1, pic('cap_fly', way='through')), (2, pic('cap_fly', way='between')),
           (3, flip('INTO = GOING IN', 'IN = INSIDE NOW', head='PREPOSITIONS'))])
scene(EP, 'at', [
    ('bittu', '{thinking_chin} Are we at the station, or in the station?'),
    ('myna', 'Meet me at the station: that is a point on the map. Sit in the waiting room: now you are inside.'),
    ('nanu', '{proud_give} And I have been on this platform for forty years.'),
], cast='rumi bittu nanu myna', view='board', music='calm',
    panel=[(0, flip('AT = A POINT', 'IN = INSIDE', 'ON = ON TOP', head='AT, IN OR ON?'))])
scene(EP, 'found', [
    ('bittu', '{worried_shrug} Then where is it now?'),
    ('rumi', '{smug_give} Look behind you. Beside the bench. Above the beard.'),
    ('bittu', '{joy_up} [laughs] It is on Chompu, between his ears!'),
], cast='rumi bittu chompu', music='reveal', sfx=[(1, 2.6, 'bleat'), (2, -0.2, 'ding')],
    front=[('worncap', 872, 1372, 1.35)], panel=pic('cap_place', word='behind'), act=dict(chompu=dict(face=1)), xs=[225, 480, 740])
scene(EP, 'quiz', [
    ('rumi', '{curious_point_up} Your turn! Where is the cap this time?'),
    ('bittu', '{joy_up} [excited] Under the hut! I win! Can I have it back, please?'),
], cast='rumi bittu', view='board', gap=1.8, sfx=[(1, -0.2, 'ding')], panel=pic('cap_place', word='under', label='?'))
scene(EP, 'heart', [
    ('narrator', 'Big words like to show off, but small words show the way. Where are you right now, little one? '
                 'On something soft? Beside someone you love?'),
], cast='rumi bittu nanu', music='wise', tod='sunset', panel=flip('ON', 'BESIDE', 'WITH', head='SMALL WORDS'), post=0.8)
ending(EP, 'sunset')
