"""Episode 1: Waiting for the Mud to Settle. Reference story: copy this file to start a new one."""
import math
from whisker.engine import *

S = SPOTS
EP = Episode(
    id='ep01', title='Waiting for the Mud to Settle',
    nugget='Muddy water clears when you leave it alone.',
    nugget_sub="Patience isn't doing nothing. It's letting your mind settle until the right action shows itself.",
    source='Tao Te Ching, chapter 15', tod='dusk', rain=True, seed=1)

EP.lines([
    ('n1', 'narrator', 'The rain had stopped an hour ago. But the alley still dripped.'),
    ('n2', 'narrator', 'On a flattened cardboard box, beside the old blue drum, lay Whisker.'),
    ('t1', 'tiger', '[upset]Whisker! Bruno took my fish head! [whine]The one the auntie threw down for me!'),
    ('t2', 'tiger', "[upset]And now he's just sitting there, eating it!"),
    ('w1', 'whisker', 'And what will you do?'),
    ('t3', 'tiger', "[angry]Go get it back! Scratch his ears! [small]But... he's bigger than me. [whine]So tell me something wise. [excited]Quickly!"),
    ('w2', 'whisker', 'Look in here. What do you see?'),
    ('t4', 'tiger', '[whine]Mud. Nothing.'),
    ('w3', 'whisker', 'Then make it clear.'),
    ('t5', 'tiger', "[upset]It's not working!"),
    ('w4', 'whisker', 'Sit.'),
    ('n3', 'narrator', 'So Tiger sat. A crow landed on the wall. The tea stall tap dripped. And slowly, very slowly, the mud began to sink.'),
    ('t6', 'tiger', '[wonder]I can see myself.'),
    ('w5', 'whisker', "You couldn't make it clear. You could only stop making it muddy."),
    ('t7', 'tiger', '[sad]So... I lost it.'),
    ('w6', 'whisker', 'You lost a fish head. Had you run in angry, you would have lost a fish head, and an ear. Now look again, with clear water.'),
    ('t8', 'tiger', "[thinking]Bruno always comes after the rain. The auntie always throws at the same hour. [excited]Tomorrow, I'll wait under the window. [sure]Before she throws. Not after."),
    ('w7', 'whisker', "The river doesn't hurry, little one. Yet it reaches the sea."),
    ('n4', 'narrator', 'The next evening, Bruno found the spot already taken, by a small striped cat, sitting perfectly still. Eyes calm, as a puddle after rain.'),
    ('w8', 'whisker', 'Muddy water clears, when you leave it alone.'),
])

# reusable actors for this story
W_CURL = lambda **k: Actor('whisker', 'curl', at=S['CARD'], **k)
W_SIT = lambda **k: Actor('whisker', 'sit', at=S['WSIT'], **k)
T_SIT = lambda **k: Actor('tiger', 'sit', at=S['TSIT'], **k)
DOWN_W, DOWN_T = (0.6, 0.7), (-0.6, 0.7)

EP.shot('title', dur=4.0, cam=move((540, 760, 1.02), (540, 940, 1.02)), actors=[W_CURL()], mud=0.85, rays=0.3,
        music='intro')
EP.shot('wide', lines=['n1', 'n2'], pre=0.6, gap=0.6, cam=move(WIDE, (380, 1590, 1.75)), actors=[W_CURL()], mud=0.85)
EP.shot('tiger_runs_in', lines=['t1'], pre=0.3, post=0.3, cam=move((380, 1520, 1.35), (470, 1520, 1.35)), mud=0.85,
        ripple=0.3, music='tension', sfx=[(0.05, 'footsteps')],
        actors=[W_CURL(), Actor('tiger', 'run', at=S['ENTRY_LEFT'], to=S['TSTAND'], move=(0, 1.5), then='sit',
                                look=(-0.8, 0.2), mood='alert', brows=1, fur_spiky=1)])
EP.shot('bruno_eats', lines=['t2'], pre=0.2, post=0.5, cam=move((600, 1000, 2.5), (600, 1000, 2.8)), mud=0.85,
        actors=[Actor('bruno', 'eat', at=S['BRUNO_SPOT'], face=-1, scale=0.4)])
EP.shot('whisker_eye', lines=['w1'], pre=0.6, post=0.7, mud=0.85,
        cam=move(frame_on(S['CARD'], 'whisker', 'curl', 3.0), frame_on(S['CARD'], 'whisker', 'curl', 3.3)),
        actors=[W_CURL(eye_open_r=ease(0, 0.55, 0.3, 0.8))])
EP.shot('tiger_angry', lines=['t3'], pre=0.2, post=0.5, mud=0.85,
        cam=Cam(frame_on(S['TSTAND'], 'tiger', zoom=2.3), frame_on(S['TSTAND'], 'tiger', zoom=2.6), shake=0.3),
        actors=[W_CURL(eye_open_r=0.5), Actor('tiger', 'sit', at=S['TSTAND'], look=(-0.6, 0.1), mood='alert',
                                              brows=ease(1.2, 0, 2.4, 2.8), fur_spiky=1, tilt=ease(-0.05, 0.12, 2.4, 2.8))])
EP.shot('puddle_look', lines=['w2', 't4', 'w3'], cam=move((700, 1690, 1.62), (690, 1690, 1.75)), mud=0.85,
        actors=[W_SIT(look=DOWN_W, eye=0.55, smile=0.3, head_dy=6), T_SIT(look=DOWN_T, brows=0.4, mood='alert')])
EP.shot('slap', lines=['t5'], pre=0.2, post=1.4, set='puddle_top', cam=Cam((540, 960, 1.0), (540, 960, 1.08), shake=0.6),
        faces=(), mud=1.0, swirl=lambda tl, d: tl * 1.4, paw_hits=(0.15, 0.75, 1.35),
        sfx=[(0.15, 'splash'), (0.75, 'splash'), (1.35, 'splash')])
EP.shot('sit', lines=['w4'], pre=0.4, post=0.8, mud=0.85, music='calm',
        cam=move(frame_on(S['WSIT'], 'whisker', zoom=2.4), frame_on(S['WSIT'], 'whisker', zoom=2.6)),
        actors=[W_SIT(eye=0.5, smile=0.2), T_SIT()])
EP.shot('calm', lines=['n3'], pre=0.8, post=1.0, cam=move((640, 1560, 1.35), (560, 1330, 1.05)),
        mud=ease(0.85, 0.35, 4.0, 10.6), crow=('land', 2.0), rays=0.22, sfx=[(2.4, 'crow'), (0.3, 'tap')],
        actors=[W_SIT(look=DOWN_W, eye=0.12, smile=0.4, head_dy=6), T_SIT(look=DOWN_T, eye=0.7)])
EP.shot('reflection', lines=['t6'], pre=2.8, post=0.9, set='puddle_top', fade=True, music='reveal',
        cam=move((560, 900, 1.0), (560, 900, 1.25)), faces=('tiger',), mud=ease(0.6, 0.0, 0, 2.8), swirl=0.3)
EP.shot('lesson1', lines=['w5'], pre=0.3, post=0.5, mud=0.0, music='wise', cam=move((690, 1680, 1.6), (680, 1680, 1.72)),
        actors=[W_SIT(look=(0.7, 0), eye=0.55, smile=0.4), T_SIT(look=(-0.8, 0), tilt=0.15)])
EP.shot('bruno_licks', lines=['t7'], pre=0.4, post=0.5, mud=0.0, cam=move((600, 960, 2.6), (600, 960, 2.9)),
        actors=[Actor('bruno', 'lick', at=(600, 1075), scale=0.42, head_dx=-8, tilt=-0.15)])
EP.shot('lesson2', lines=['w6'], pre=0.3, post=0.6, mud=0.0,
        cam=move((S['WSIT'][0] + 30, S['WSIT'][1] - 150, 2.5), (690, 1690, 1.6), 3.0, 8.0),
        actors=[W_SIT(look=(0.7, 0), eye=0.55, smile=0.3), T_SIT(look=(-0.8, 0), tilt=-0.1)])
EP.shot('plan', lines=['t8'], pre=0.4, post=0.8, mud=0.0,
        cam=move((S['TSIT'][0] - 60, S['TSIT'][1] - 200, 2.2), (235, 1000, 1.6), 1.2, 7.8),
        actors=[W_SIT(eye=0.4, smile=0.4), T_SIT(look=(-0.7, -1.0), tilt=0.1)])
EP.shot('river', lines=['w7'], pre=0.5, post=1.0, mud=0.0, tod='sunset',
        cam=move((S['CARD'][0] + 60, S['CARD'][1] - 160, 1.6), (S['CARD'][0] - 35, S['CARD'][1] - 68, 2.3)),
        actors=[W_CURL(eye=0.0, eye_open_r=0.0, smile=1.0, head_lift=0.1), Actor('tiger', 'sit', at=(640, 1760), look=(-0.8, 0.3), smile=0.5)])
EP.shot('next_evening', lines=['n4'], pre=0.6, post=1.2, mud=0.0, wet=0.6, rain=False, fade=True, card='The next evening...',
        music='finale',
        cam=FnCam(lambda tl, d: (
            lerp(lerp(560, 400, smooth(tl / 6)), S['UNDER_WIN'][0] + 10, smooth((tl - 8) / 3)),
            lerp(lerp(1200, 1250, smooth(tl / 6)), S['UNDER_WIN'][1] - 140, smooth((tl - 8) / 3)),
            lerp(lerp(1.1, 1.5, smooth(tl / 6)), 3.4, smooth((tl - 8) / 3)))),
        actors=[Actor('tiger', 'sit', at=S['UNDER_WIN'], scale=0.42 / 0.68, look=(0.6, 0), smile=0.5, eye=0.9, blink=False),
                Actor('bruno', 'walk', at=(1150, 1560), to=(560, 1380), move=(0, 5.5), then=None, swagger=1,
                      tail_up=0.9, scale=ease(0.55 / 1.05, 0.45 / 1.05, 0, 5.5))])


EP.shot('end', lines=['w8'], pre=0.8, post=3.5, set='puddle_top', faces=('tiger', 'whisker'), face_y=820, mud=0.0,
        tod='sunset', tiger_eyes=0.85, cam=move((560, 960, 1.0), (560, 960, 1.1)))
