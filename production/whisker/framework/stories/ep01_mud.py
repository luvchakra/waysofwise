"""Episode 1: Waiting for the Mud to Settle. Rebuilt with the series rules (Kunal 2026-12-20).

Kunal 2026-12-20: "make the communication between Whisker and Tiger more heart to heart. Make Whisker less preachy ...
let Tiger speak his heart and his feeling to the audience ... give some time to build the characters ... have a
narrator who is able to basically talk about the entire story ... So the narrator should get more time."
So: cold open -> cliffhanger -> series intro -> title; the narrator introduces the lane, Whisker, Tiger and Bruno;
Tiger talks straight to the children (lines 'tf*', he looks into the camera); Whisker shares his own story and asks
gentle questions instead of giving sayings. The story ends on Tiger's own moment ('t9'); the closing message plays
only with the player's Message toggle on. Voices: the series' own (whisker/voices.py), no ElevenLabs.
The pre-2026-12-20 version of this file (the old reference story) is in git history.
"""
import math
import os as _os
import numpy as np
import soundfile as _sf
import whisker.engine as _eng
from whisker import voices as _voices
from whisker import rules
from whisker.engine import *

S = SPOTS
REEL = _os.environ.get('WHISKER_REEL') == '1'   # the admin-download Reel copy (2:59 at most)

# ------------------------------------------------------------------ voice clips: trim the trailing silence (as ep37)
_synth0 = _voices.synth


def _synth_trim(text, vkey, out_path=None):
    path, dur = _synth0(text, vkey, out_path)
    if not path:   # scene_check --estimate: no audio, just a guessed length
        return path, dur
    x, sr = _sf.read(path)
    x = np.abs(x if x.ndim == 1 else x.mean(1))
    idx = np.where(x > 0.02 * x.max())[0]
    return path, min(dur, idx[-1] / sr + 0.3)


_voices.synth = _synth_trim

if REEL:   # the 2:59 Reel copy: voices 1.1x faster, pitch kept (as ep37)
    _voices.SLOW, _voices.EDGE_SLOW = 1.0, 0
    import subprocess as _sp
    _synth1 = _voices.synth

    def _synth_fast(text, vkey, out_path=None):
        path, dur = _synth1(text, vkey, out_path)
        fast = path[:-4] + '_x110.wav'
        if not _os.path.exists(fast):
            _sp.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', path, '-af', 'atempo=1.1', fast], check=True)
        return fast, dur / 1.1

    _voices.synth = _synth_fast

# Website copy: roomy storybook pauses (Kunal 2026-12-19 "make the pace of the video slower"); Reel copy: tight.
_eng.EXTRA_PRE, _eng.EXTRA_POST, _eng.EXTRA_GAP = (0.2, 0.3, 0.4) if REEL else (0.6, 1.0, 0.9)

EP = Episode(
    id='ep01', title='Waiting for the Mud to Settle',
    nugget='Muddy water clears when you leave it alone.',
    nugget_sub="Patience isn't doing nothing. It's letting your mind settle until the right action shows itself.",
    source='Tao Te Ching, chapter 15', tod='dusk', rain=True, seed=1,
    title_hold=3.5 if REEL else None,
    rules=True)

EP.lines([
    # Cold open
    ('co1', 'narrator', '[wonder]Have you ever been so cross that your whiskers tingled, and your tummy felt hot and fizzy? Tiger has.'),
    ('co2', 'tiger', '[upset]Bruno took my fish head! The one the auntie threw down for me!'),
    # Cliffhanger
    ('co3', 'narrator', '[thinking]Tiger wanted to charge in, claws out. But his oldest friend was about to ask him to do the strangest thing. To sit down, and stare into a muddy puddle.'),
    # Meet the lane
    ('n1', 'narrator', 'Behind the tea stall, there is a narrow little lane. The rain had stopped, but the lane still dripped. Drip. Drip.'),
    ('n2', 'narrator', 'And here, on a flattened cardboard box beside the old blue drum, lives Whisker.'),
    ('n3', 'narrator', 'Whisker is the oldest cat in the lane. His steps are slow, and he loves nothing more than a warm, dry box.'),
    ('n4', 'narrator', '[small]He looks asleep. He almost never is. Whisker hears everything.'),
    ('n5', 'narrator', 'And this, is Tiger. Small and stripy, quick as a sparrow, with feelings as big as a buffalo.'),
    ('tf1', 'tiger', "[excited]Hi! I'm Tiger! Every evening, the auntie upstairs throws me a fish head. It's the best part of my whole day!"),
    ('n6', 'narrator', 'But there is one more cat in this lane. Bruno.'),
    ('n7', 'narrator', '[small]Bruno is big and dark, with a scar on his nose. He is not mean, exactly. He is just always hungry.'),
    # The fish head
    ('n8', 'narrator', '[thinking]That evening, down came the fish head. But before Tiger could even blink...'),
    ('t1', 'tiger', "[upset]Hey! That's mine!"),
    ('n9', 'narrator', "Bruno didn't even look up. He just sat there, munching."),
    ('t2', 'tiger', "[upset]Whisker! Whisker! Bruno took my fish head! [whine]And now he's just sitting there, eating it!"),
    ('tf2', 'tiger', "[angry]Do you know how that feels? My ears went hot! My tail went all fluffy! [small]But... he's so much bigger than me."),
    # Whisker listens
    ('w1', 'whisker', "[small]Oh, little brother. Your whole tail is shaking. That fish head was the best part of your day, wasn't it?"),
    ('t3', 'tiger', '[whine]It was mine. Tell me what to do, Whisker!'),
    ('n10', 'narrator', '[thinking]Whisker did not tell Tiger to calm down. He just looked at a puddle.'),
    # The puddle
    ('w2', 'whisker', '[small]Come and sit with me a moment. Look in here. What do you see?'),
    ('t4', 'tiger', "[whine]Mud. Just mud. I can't see anything!"),
    ('w3', 'whisker', '[small]Me neither. Can you make it clear?'),
    ('t5', 'tiger', "[upset]Clear! Clear! Be clear! [whine]It's not working!"),
    ('n11', 'narrator', '[sure]The harder Tiger splashed, the muddier the water got. Have you ever tried so hard to fix something, that it only got messier?'),
    ('w4', 'whisker', '[small]I know that feeling too. Shall we just sit for a bit? Together?'),
    # Sitting still
    ('n12', 'narrator', 'So Tiger sat. And Whisker sat beside him.'),
    ('tf3', 'tiger', '[small]Sitting still is so hard. My paws want to run. Will you sit still with me? Just for a moment?'),
    ('n13', 'narrator', '[wonder]A crow landed on the wall. The tea stall tap dripped. And slowly, very slowly, the mud began to sink.'),
    ('t6', 'tiger', '[wonder]Whisker... I can see myself!'),
    ('n14', 'narrator', '[wonder]There, in the clear water, was a small striped face. Calm at last.'),
    # Whisker remembers
    ('w5', 'whisker', '[small]You know, when I was your age, a big tom cat took my fish too. I ran at him, all claws.'),
    ('w6', 'whisker', '[small]I came home with no fish, and a sore nose for a week. I felt so silly.'),
    ('t7', 'tiger', '[small]Really? You did that? [sad]But... I still lost my fish head.'),
    ('w7', 'whisker', "[small]You did. And that's sad. I'm sorry, little one."),
    # Clear water
    ('w8', 'whisker', "[thinking]Now that the water's clear... what do you notice? About Bruno? About the auntie?"),
    ('t8', 'tiger', "[thinking]Bruno always comes after the rain. The auntie always throws at the same time. [excited]Tomorrow, I'll wait under the window. Before she throws. Not after!"),
    ('w9', 'whisker', '[small]Now that sounds like a clear water idea.'),
    ('tf4', 'tiger', "[excited]Did you see that? When I was all muddy inside, I couldn't think. Now I have a plan!"),
    # The next evening
    ('n15', 'narrator', 'The next evening, Bruno strolled into the lane, just as he always did, after the rain.'),
    ('n16', 'narrator', '[wonder]But the spot under the window was already taken. By a small striped cat, sitting perfectly still. Eyes calm, like a puddle after rain.'),
    ('t9', 'tiger', "[excited]I did it! I waited, and I didn't get muddy inside at all!"),
    # Message (with the Message toggle on)
    ('sn2', 'narrator', '[small]So next time you feel hot and fizzy inside, little one, sit for a while. Breathe. And let your mud settle.'),])

W_CURL = lambda **k: Actor('whisker', 'curl', at=S['CARD'], **k)
W_SIT = lambda **k: Actor('whisker', 'sit', at=S['WSIT'], **k)
T_SIT = lambda **k: Actor('tiger', 'sit', at=S['TSIT'], **k)
T_STAND = lambda **k: Actor('tiger', 'sit', at=S['TSTAND'], **k)
DOWN_W, DOWN_T = (0.6, 0.7), (-0.6, 0.7)
TO_KIDS = dict(look=(0, 0), blink=True)           # Tiger looks out of the screen, at the children
ANGRY = dict(mood='alert', brows=1, fur_spiky=1)
nudge = lambda c, dx: (c[0] - dx, c[1], c[2])    # move the camera left so a curled cat's long body stays in
TIGER_CU = lambda z=2.4: frame_on(S['TSTAND'], 'tiger', zoom=z)

# ================================================================== cold open -> cliffhanger -> series intro
EP.shot('cold_cross', lines=['co1'], pre=0.4, post=0.3, music='playful', mud=0.85,
        cam=move(TIGER_CU(2.1), TIGER_CU(2.5)),
        actors=[T_STAND(look=(0.4, 0.1), brows=ease(0, 1.2, 1.5, 3.0), fur_spiky=ease(0, 1, 1.5, 3.0), mood='alert')])
EP.shot('cold_bruno', lines=['co2'], pre=0.2, post=0.3, mud=0.85,
        cam=move((600, 1000, 2.5), (600, 1000, 2.8)),
        actors=[Actor('bruno', 'eat', at=S['BRUNO_SPOT'], face=-1, scale=0.4)])
EP.shot('cliffhanger', lines=['co3'], pre=0.3, post=1.0, music='tension', mud=0.95,
        cam=move((660, 1600, 1.15), (686, 1700, 1.4)),
        actors=[W_SIT(look=DOWN_W, eye=0.55, smile=0.3, head_dy=6), T_SIT(look=DOWN_T, brows=0.6, mood='alert')],
        sfx=[(0.2, 'drips'), (lambda: LT('co3') + EP.L['co3']['dur'] + 0.1, 'slide_down')])
EP.shot('intro_slot', dur=rules.INTRO_DUR, music='none', mud=0.85, cam=fixed(*WIDE))

# ================================================================== title, then meet the lane
EP.shot('title', dur=4.0, cam=move((540, 760, 1.02), (540, 940, 1.02)), actors=[W_CURL()], mud=0.85, rays=0.3,
        music='intro')
EP.shot('wide', lines=['n1'], pre=0.6, post=0.6, cam=move(WIDE, (540, 1300, 1.2)), mud=0.85,
        actors=[W_CURL()], sfx=[(0.3, 'drips'), (2.0, 'tap')])
EP.shot('card', lines=['n2', 'n3'], pre=0.3, gap=0.6, post=0.5, mud=0.85,
        cam=move((380, 1590, 1.75), frame_on(S['CARD'], 'whisker', 'curl', 2.6)),
        actors=[W_CURL()])
EP.shot('whisker_eye', lines=['n4'], pre=0.4, post=0.7, mud=0.85,
        cam=move(nudge(frame_on(S['CARD'], 'whisker', 'curl', 2.3), 70), nudge(frame_on(S['CARD'], 'whisker', 'curl', 2.5), 70)),
        actors=[W_CURL(eye_open_r=ease(0, 0.6, 1.4, 2.0))])
EP.shot('tiger_hello', lines=['n5'], pre=0.2, post=0.4, music='playful', mud=0.85,
        cam=move((380, 1520, 1.35), (500, 1560, 1.6)), sfx=[(0.05, 'footsteps')],
        actors=[W_CURL(eye_open_r=0.5),
                Actor('tiger', 'run', at=S['ENTRY_LEFT'], to=S['TSTAND'], move=(0, 2.0), then='sit', look=(0.6, 0), smile=1)])
EP.shot('tiger_aside1', lines=['tf1'], pre=0.3, post=0.6, mud=0.85,
        cam=move(TIGER_CU(2.3), TIGER_CU(2.6)),
        actors=[T_STAND(smile=1, brows=0.2, tail=0.9, **TO_KIDS)])
EP.shot('bruno_intro', lines=['n6', 'n7'], pre=0.3, gap=0.6, post=0.6, mud=0.85,
        cam=move((820, 1300, 1.3), (640, 1150, 1.9)),
        actors=[Actor('bruno', 'walk', at=S['ENTRY_RIGHT'], to=S['BRUNO_SPOT'], move=(0.3, 5.0), then='sit',
                      swagger=1, tail_up=0.9, scale=ease(0.55 / 1.05, 0.42 / 1.05, 0.3, 5.0))])

# ================================================================== the fish head
EP.shot('window', lines=['n8'], pre=0.4, post=0.3, music='tension', mud=0.85, glow=1.0,
        cam=move((300, 1050, 1.5), (420, 1250, 1.3)), sfx=[(1.2, 'whoosh')],
        actors=[Actor('bruno', 'sit', at=S['BRUNO_SPOT'], look=(-0.6, -0.6), scale=0.42),
                T_STAND(look=(-0.5, -0.9), smile=0.6)])
EP.shot('hey', lines=['t1'], pre=0.1, post=0.3, mud=0.85,
        cam=Cam(TIGER_CU(2.3), TIGER_CU(2.5), shake=0.3),
        actors=[T_STAND(look=(-0.2, -0.8), **ANGRY)])
EP.shot('bruno_eats', lines=['n9'], pre=0.2, post=0.5, mud=0.85, cam=move((600, 1000, 2.5), (600, 1000, 2.8)),
        actors=[Actor('bruno', 'eat', at=S['BRUNO_SPOT'], face=-1, scale=0.4)])
EP.shot('tiger_runs_in', lines=['t2'], pre=0.3, post=0.3, mud=0.85, ripple=0.3, sfx=[(0.05, 'footsteps')],
        cam=move((380, 1520, 1.35), (470, 1520, 1.35)),
        actors=[W_CURL(eye_open_r=0.4), Actor('tiger', 'run', at=(900, 1600), to=S['TSTAND'], move=(0, 1.3), then='sit',
                                            look=(-0.8, 0.2), **ANGRY)])
EP.shot('tiger_aside2', lines=['tf2'], pre=0.2, post=0.6, mud=0.85,
        cam=Cam(TIGER_CU(2.3), TIGER_CU(2.6), shake=0.15),
        actors=[T_STAND(mood='alert', look=(0, 0), brows=ease(1.2, 0, 3.6, 4.4), fur_spiky=ease(1, 0.3, 3.6, 4.4),
                        tilt=ease(-0.05, 0.12, 3.6, 4.4))])

# ================================================================== Whisker listens
EP.shot('listens', lines=['w1', 't3'], pre=0.4, gap=0.6, post=0.5, music='calm', mud=0.85,
        cam=move((505, 1610, 1.45), (505, 1615, 1.55)),
        actors=[W_CURL(eye=0.6, eye_open_r=0.6, head_lift=0.4, smile=0.3), T_STAND(look=(-0.8, 0.1), brows=0.8, mood='alert')])
EP.shot('looks', lines=['n10'], pre=0.3, post=0.5, mud=0.85, cam=move((520, 1560, 1.35), (640, 1640, 1.6)),
        actors=[W_CURL(eye=0.6, head_lift=0.4, look=(0.8, 0.6)), T_STAND(look=(-0.6, 0.6), brows=0.5)])

# ================================================================== the puddle
EP.shot('puddle_look', lines=['w2', 't4', 'w3'], cam=move((700, 1690, 1.62), (690, 1690, 1.75)), mud=0.85,
        actors=[W_SIT(look=DOWN_W, eye=0.55, smile=0.3, head_dy=6), T_SIT(look=DOWN_T, brows=0.4, mood='alert')])
EP.shot('slap', lines=['t5'], pre=0.2, post=1.4, set='puddle_top', cam=Cam((540, 960, 1.0), (540, 960, 1.08), shake=0.6),
        faces=(), mud=1.0, swirl=lambda tl, d: tl * 1.4, paw_hits=(0.15, 0.75, 1.35),
        sfx=[(0.15, 'splash'), (0.75, 'splash'), (1.35, 'splash')])
EP.shot('messier', lines=['n11'], pre=0.3, post=0.6, mud=1.0, cam=move((690, 1690, 1.6), (700, 1690, 1.5)),
        actors=[W_SIT(look=(0.7, 0), eye=0.55, smile=0.2), T_SIT(look=DOWN_T, brows=1, mood='alert', fur_spiky=0.6)])
EP.shot('sit', lines=['w4'], pre=0.4, post=0.8, mud=0.95, music='calm',
        cam=move(frame_on(S['WSIT'], 'whisker', zoom=2.4), frame_on(S['WSIT'], 'whisker', zoom=2.6)),
        actors=[W_SIT(eye=0.5, smile=0.3, look=(0.7, 0)), T_SIT()])

# ================================================================== sitting still
EP.shot('together', lines=['n12'], pre=0.4, post=0.8, mud=0.9, cam=move((690, 1640, 1.5), (690, 1660, 1.6)),
        actors=[W_SIT(look=DOWN_W, eye=0.3, smile=0.4, head_dy=6), T_SIT(look=DOWN_T, eye=0.8)])
EP.shot('tiger_aside3', lines=['tf3'], pre=0.3, post=0.9, mud=0.85,
        cam=move(frame_on(S['TSIT'], 'tiger', zoom=2.2), frame_on(S['TSIT'], 'tiger', zoom=2.45)),
        actors=[W_SIT(look=DOWN_W, eye=0.2, smile=0.4, head_dy=6), T_SIT(eye=0.85, smile=0.3, **TO_KIDS)])
EP.shot('calm', lines=['n13'], pre=0.8, post=1.0, cam=move((640, 1560, 1.35), (560, 1330, 1.05)),
        mud=ease(0.85, 0.35, 4.0, 10.6), crow=('land', 2.0), rays=0.22, sfx=[(2.4, 'crow'), (0.3, 'tap')],
        actors=[W_SIT(look=DOWN_W, eye=0.12, smile=0.4, head_dy=6), T_SIT(look=DOWN_T, eye=0.7)])
EP.shot('reflection', lines=['t6'], pre=2.8, post=0.9, set='puddle_top', fade=True, music='reveal',
        cam=move((560, 900, 1.0), (560, 900, 1.25)), faces=('tiger',), mud=ease(0.6, 0.0, 0, 2.8), swirl=0.3)
EP.shot('face', lines=['n14'], pre=0.3, post=1.0, set='puddle_top', cam=move((560, 900, 1.25), (560, 900, 1.35)),
        faces=('tiger',), mud=0.0, swirl=0.15)

# ================================================================== Whisker remembers
EP.shot('remember', lines=['w5', 'w6'], pre=0.4, gap=0.7, post=0.6, mud=0.0, music='wise',
        cam=move(frame_on(S['WSIT'], 'whisker', zoom=2.3), frame_on(S['WSIT'], 'whisker', zoom=2.55)),
        actors=[W_SIT(look=(0.6, -0.4), eye=0.6, smile=ease(0.2, 0.6, 4.0, 6.0)), T_SIT(look=(-0.8, 0))])
EP.shot('really', lines=['t7'], pre=0.3, post=0.5, mud=0.0, cam=move((690, 1680, 1.6), (680, 1680, 1.72)),
        actors=[W_SIT(look=(0.7, 0), eye=0.55, smile=0.5), T_SIT(look=(-0.8, 0), tilt=0.15, smile=ease(0.6, -0.3, 1.0, 2.0))])
EP.shot('bruno_licks', lines=['w7'], pre=0.4, post=0.8, mud=0.0, cam=move((600, 960, 2.6), (600, 960, 2.9)),
        actors=[Actor('bruno', 'lick', at=(600, 1075), scale=0.42, head_dx=-8, tilt=-0.15)])

# ================================================================== clear water
EP.shot('notice', lines=['w8'], pre=0.3, post=0.6, mud=0.0,
        cam=move((686, 1690, 1.35), (686, 1690, 1.45)),
        actors=[W_SIT(look=(0.7, 0), eye=0.55, smile=0.4), T_SIT(look=(-0.8, 0), tilt=-0.1)])
EP.shot('plan', lines=['t8'], pre=0.4, post=0.8, mud=0.0, music='playful',
        cam=move((686, 1690, 1.45), (700, 1680, 1.6)),
        actors=[W_SIT(eye=0.4, smile=0.4, look=(0.7, 0)), T_SIT(look=(-0.7, -1.0), tilt=0.1, smile=ease(0, 1, 6.0, 7.5))])
EP.shot('idea', lines=['w9'], pre=0.4, post=0.6, mud=0.0, tod='sunset',
        cam=move((690, 1690, 1.6), (680, 1680, 1.75)),
        actors=[W_SIT(look=(0.7, 0), eye=0.3, smile=0.9), T_SIT(look=(-0.8, 0), smile=1)])
EP.shot('tiger_aside4', lines=['tf4'], pre=0.2, post=0.8, mud=0.0, tod='sunset',
        cam=move(frame_on(S['TSIT'], 'tiger', zoom=2.2), frame_on(S['TSIT'], 'tiger', zoom=2.45)),
        actors=[W_SIT(eye=0.3, smile=0.8, look=(0.7, 0)), T_SIT(smile=1, brows=0.3, **TO_KIDS)])

# ================================================================== the next evening
EP.shot('next_evening', lines=['n15'], pre=0.6, post=0.4, mud=0.0, wet=0.6, rain=False, fade=True,
        card='The next evening...', music='finale', cam=move((700, 1350, 1.1), (560, 1250, 1.3)),
        actors=[Actor('bruno', 'walk', at=(1150, 1560), to=(620, 1400), move=(0.5, 5.5), then=None, swagger=1,
                      tail_up=0.9, scale=ease(0.55 / 1.05, 0.47 / 1.05, 0.5, 5.5))])
EP.shot('taken', lines=['n16'], pre=0.4, post=0.6, mud=0.0, wet=0.6, rain=False,
        cam=move((S['UNDER_WIN'][0] + 120, S['UNDER_WIN'][1] - 100, 2.0), (S['UNDER_WIN'][0] + 10, S['UNDER_WIN'][1] - 140, 3.0)),
        actors=[Actor('tiger', 'sit', at=S['UNDER_WIN'], scale=0.42 / 0.68, look=(0.6, 0), smile=0.5, eye=0.9, blink=False)])
# The story ends here (EP.story_end_after = 't9'): the music swells for a few seconds on a happy Tiger so the
# story-only ending (Message off) closes smoothly. The Reel copy keeps a short hold.
EP.shot('did_it', lines=['t9'], pre=0.3, post=0.7 if REEL else 4.2, mud=0.0, wet=0.6, rain=False, tod='sunset',
        cam=move((S['UNDER_WIN'][0] + 10, S['UNDER_WIN'][1] - 140, 3.0), (S['UNDER_WIN'][0] + 10, S['UNDER_WIN'][1] - 150, 3.3)),
        actors=[Actor('tiger', 'sit', at=S['UNDER_WIN'], scale=0.42 / 0.68, smile=1, tail=1, **TO_KIDS)],
        sfx=[(0.2, 'tada'), (lambda: LT('t9') + EP.L['t9']['dur'] + 0.2, 'sparkle'), (lambda: LT('t9'), 'cue:triumph')])

# ================================================================== the closing message (Message toggle on)
EP.shot('message', lines=['sn2'], pre=0.5, post=1.0, set='puddle_top', faces=('tiger', 'whisker'), face_y=820,
        mud=0.0, tod='sunset', tiger_eyes=0.85, music='wise', cam=move((560, 960, 1.0), (560, 960, 1.06)))
EP.shot('end', dur=10.0, set='puddle_top', faces=('tiger', 'whisker'), face_y=820, mud=0.0,
        tod='sunset', tiger_eyes=0.85, music='finale', cam=move((560, 960, 1.06), (560, 960, 1.1)))

EP.story_end_after = 't9'


def LT(lid):
    """When a line starts, from the start of the shot that holds it."""
    for s in EP.shots:
        for i, t in getattr(s, 'line_at', ()):
            if i == lid:
                return t
    return 0.0


# The 2:59 Reel copy for admin downloads leaves out some of the storybook beats.
SITE_ONLY = ('cold_bruno', 'whisker_eye', 'hey', 'looks', 'messier', 'together', 'face', 'bruno_licks', 'idea',
             'tiger_aside3', 'tiger_aside4')
SITE_LINES = {'n3', 'n7', 'w6'}
if REEL:
    EP.shots = [x for x in EP.shots if x.name not in SITE_ONLY]
    for x in EP.shots:
        x.line_ids = [i for i in x.line_ids if i not in SITE_LINES]
