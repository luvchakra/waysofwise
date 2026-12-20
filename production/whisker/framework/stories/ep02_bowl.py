"""Episode 2: The Emptiness of the Bowl (friendship). Rebuilt with the series rules (Kunal 2026-12-20).
Megh is called Raakh until she says her name.

Kunal 2026-12-20: Whisker and Tiger heart to heart, Whisker less preachy, Tiger speaks his feelings to the children,
time to build the characters, a narrator who carries the story. So: cold open -> cliffhanger -> series intro -> title;
the narrator introduces the new grey cat and Tiger's big, hurried heart; Tiger talks straight to the children ('tf*',
looking into the camera); Whisker shares how he hid when he was new, and asks instead of telling. The story ends on
Tiger's own moment ('tf5'); the closing message plays only with the player's Message toggle on. Voices: the series'
own (whisker/voices.py), no ElevenLabs. The pre-2026-12-20 version of this file is in git history.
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
    id='ep02', title='The Emptiness of the Bowl',
    nugget='Make room, and a friend will fill it.',
    nugget_sub="Friendship isn't what you pour into someone. It's the space you leave for them.",
    source='Tao Te Ching, chapter 11', tod='morning', rain=False, seed=2,
    title_hold=3.5 if REEL else None,
    rules=True)

EP.lines([
    # Cold open
    ('co1', 'narrator', "[small]Have you ever tried very, very hard to make a friend, and it just didn't work? That happened to Tiger."),
    ('co2', 'tiger', "[upset]I've given her everything! Food, toys, my best stories! And she still hides from me!"),
    # Cliffhanger
    ('co3', 'narrator', '[thinking]Tiger was ready to give up. But the answer was hiding in the last place anyone would look. In a plain, empty, old steel bowl.'),
    # Someone new
    ('n1', 'narrator', 'One morning, someone new came to our lane.'),
    ('n2', 'narrator', 'A thin grey cat, with a torn ear. She slipped in quietly, and hid behind the broken water cooler.'),
    ('n3', 'narrator', '[small]She watched everything. She said nothing.'),
    ('n4', 'narrator', 'The other cats called her Raakh. Ash. Because of her grey fur, and because nobody bothered to ask her real name.'),
    ('tf1', 'tiger', "[excited]A new cat! I'm going to be her best friend. I'm really good at being a friend!"),
    ('n5', 'narrator', '[small]Tiger has a very big heart. It is just that sometimes, his big heart is in a very big hurry.'),
    # Day one
    ('t1', 'tiger', 'Hi! I brought you half a biscuit! And I know all the best rooftops!'),
    ('n6', 'narrator', '[small]The grey cat looked at the biscuit. Then at Tiger. Then she pulled her tail in close.'),
    # Day two
    ('t2', 'tiger', "That's where the milkman spills. Stay away from the black dog. And you're sitting wrong! Sit in the sun!"),
    ('n7', 'narrator', '[small]Tiger talked, and talked, and talked. The grey cat only watched.'),
    # Day three
    ('t2b', 'tiger', 'Look, a feather! Come and play!'),
    ('n8', 'narrator', 'On the third day, Raakh slipped deeper behind the cooler, and would not come out at all.'),
    ('tf2', 'tiger', "[sad]I gave her my biscuit, my stories, even my feather. [small]Why doesn't she like me? Have you ever felt like that?"),
    # Whisker listens
    ('t3', 'tiger', "[upset]Whisker! I've given her everything! And she hides from me! [sad]Some cats just don't want friends."),
    ('w1', 'whisker', "[small]Oh, little brother. You really wanted her to like you, didn't you?"),
    ('t4', 'tiger', '[small]So much.'),
    # Whisker remembers
    ('w2', 'whisker', '[small]You know, when I first came to this lane, I hid too.'),
    ('t5', 'tiger', '[wonder]You? Hid? But you know everybody!'),
    ('w3', 'whisker', '[small]Not then. I was new, and scared. Everyone kept showing me things. Tricks, food, rooftops. I just needed a little room.'),
    ('t6', 'tiger', '[thinking]So what helped?'),
    ('w4', 'whisker', "[wonder]An old cat with a white chin. Every morning, she just lay down near me. She didn't ask for anything. And one day, I walked over to her."),
    # The bowl
    ('n9', 'narrator', 'Whisker nudged his old steel bowl between them. The empty one.'),
    ('w5', 'whisker', '[thinking]Do you know what I like best about this bowl?'),
    ('t7', 'tiger', 'The shiny steel?'),
    ('w6', 'whisker', "[small]The empty part in the middle. That's where the water goes. If it were all steel, there'd be no room for anything at all."),
    ('t8', 'tiger', '[thinking]So... I filled up all the room. With my biscuits, and my talking. There was no space left for her.'),
    ('w7', 'whisker', '[small]Maybe. What do you think would happen, if you left a little space?'),
    ('n10', 'narrator', '[thinking]Leave a space? It sounded like the wrong way round. But Tiger decided to try.'),
    # The next morning
    ('n11', 'narrator', 'The next morning, Tiger came with nothing at all. He lay down a few tails away, and said only...'),
    ('t9', 'tiger', 'Good morning.'),
    ('n12', 'narrator', '[small]And then came the hardest part of all. Waiting.'),
    ('tf3', 'tiger', "[whine]Waiting is so hard! My paws are itching! [small]But I'll stay. Will you be quiet with me? Shh..."),
    ('n13', 'narrator', 'Nothing happened. The sun crawled across the bricks. Near noon, a soft grey shape came out, and lay down. Not close. But not far.'),
    ('n14', 'narrator', '[wonder]Later, without a word, she nudged a scrap of fried dough toward Tiger. The only thing she had.'),
    ('tf4', 'tiger', "[wonder]She's sharing with me. Her only piece. [small]My heart feels all warm and floaty."),
    # Her name
    ('b1', 'bruno', 'Playing with the ash cat now?'),
    ('m1', 'megh', 'My name is Megh.'),
    ('n15', 'narrator', '[wonder]Megh. It means cloud. Soft, and grey, and quiet. Just like her.'),
    ('t10', 'tiger', "[excited]Whisker! She told me her name! I didn't even ask!"),
    ('w8', 'whisker', "[small]Maybe that's exactly why she told you."),
    ('tf5', 'tiger', '[small]I have a new friend. Her name is Megh.'),
    # Message (with the Message toggle on)
    ('sn1', 'narrator', '[sure]Sometimes, little one, the kindest gift is a quiet space beside someone. Try it, with someone shy.'),])

C = S['COOLER']
COOLER = ('cooler', C[0], C[1], 1.0)
PEEK, HIDDEN = (760, 1600), (850, 1590)
TALK = (560, 1730)
W_AT = (365, 1790)                              # Whisker sits a little in from the left edge (safe zones)
W_CARD = lambda **k: Actor('whisker', 'sit', at=W_AT, **k)
T_BY_W = (670, 1780)
BOWL = ('bowl', 520, 1835, 0.85)                # in front of the cats, so nobody hides it
PIGEON = ('pigeon', 130, 1505, 0.8)
NOPUD = dict(puddle_on=False)
TO_KIDS = dict(look=(0, 0))                     # Tiger looks out of the screen, at the children
T_CU = lambda at, z=2.4: frame_on(at, 'tiger', zoom=z)
nudge = lambda c, dx: (c[0] - dx, c[1], c[2])    # move the camera left so a curled cat's long body stays in
BY_W = lambda z=1.9: (520, 1650, z)              # Whisker and Tiger side by side, by the bowl

# ================================================================== cold open -> cliffhanger -> series intro
EP.shot('cold_try', lines=['co1'], pre=0.4, post=0.3, music='playful', **NOPUD,
        cam=move((680, 1540, 1.7), (700, 1540, 1.9)), props_front=[COOLER],
        actors=[Actor('megh', 'sit', at=PEEK, look=(-0.5, 0.3), eye=0.7, tilt=0.2),
                Actor('tiger', 'sit', at=TALK, look=(0.8, -0.2), smile=0.8, tilt=lambda tl, d: 0.12 * math.sin(tl * 3))])
EP.shot('cold_gave', lines=['co2'], pre=0.2, post=0.3, **NOPUD,
        cam=move(T_CU(TALK, 2.3), T_CU(TALK, 2.6)), props_front=[COOLER],
        actors=[Actor('tiger', 'sit', at=TALK, look=(0.7, 0), brows=1.1, mood='alert', fur_spiky=0.8)])
EP.shot('cliffhanger', lines=['co3'], pre=0.3, post=1.0, music='tension', **NOPUD,
        cam=move((480, 1560, 1.4), (470, 1700, 2.0)), props_front=[BOWL],
        actors=[W_CARD(look=(0.5, 0.6), eye=0.55, smile=0.3)],
        sfx=[(lambda: LT('co3') + EP.L['co3']['dur'] + 0.1, 'slide_down')])
EP.shot('intro_slot', dur=rules.INTRO_DUR, music='none', **NOPUD, cam=fixed(*WIDE))

# ================================================================== someone new
EP.shot('title', dur=4.2, cam=move((540, 760, 1.02), (540, 940, 1.02)), music='intro', **NOPUD, rays=0.3,
        props_back=[PIGEON], props_front=[COOLER],
        actors=[Actor('whisker', 'curl', at=S['CARD'])])
EP.shot('arrives', lines=['n1', 'n2'], pre=0.5, gap=0.7, post=0.5, **NOPUD, cam=move((640, 1450, 1.2), (780, 1500, 1.8)),
        props_front=[COOLER],
        actors=[Actor('megh', 'walk', at=(1150, 1700), to=PEEK, move=(0.5, 4.5), then='sit', look=(-0.6, 0.2), eye=0.7)])
EP.shot('raakh', lines=['n3', 'n4'], pre=0.4, gap=0.7, post=0.6, **NOPUD, cam=move((700, 1450, 1.5), (790, 1480, 2.2)),
        props_front=[COOLER], actors=[Actor('megh', 'sit', at=PEEK, look=(-0.6, 0.2), eye=0.7, tilt=0.15)])
EP.shot('decides', lines=['tf1'], pre=0.3, post=0.6, music='playful', **NOPUD,
        cam=move(T_CU(TALK, 2.4), T_CU(TALK, 2.7)),
        props_front=[COOLER], actors=[Actor('tiger', 'sit', at=TALK, smile=1, brows=0.3, tail=0.9, **TO_KIDS)])
EP.shot('hurry', lines=['n5'], pre=0.3, post=0.5, **NOPUD, cam=move((520, 1600, 1.6), (560, 1620, 1.8)),
        props_front=[COOLER], sfx=[(0.1, 'footsteps')],
        actors=[Actor('tiger', 'run', at=(240, 1700), to=TALK, move=(0.2, 1.6), then='sit', look=(0.8, 0), smile=1)])

# ================================================================== three days
EP.shot('day1', lines=['t1', 'n6'], pre=0.3, gap=0.6, post=0.5, card='Day one', **NOPUD,
        cam=move((680, 1540, 1.7), (690, 1540, 1.85)),
        props_back=[('biscuit', 690, 1660, 1.2)], props_front=[COOLER],
        actors=[Actor('megh', 'sit', at=PEEK, look=(-0.5, 0.3), eye=0.7, tilt=ease(0.2, 0.35, 4.0, 5.0)),
                Actor('tiger', 'sit', at=TALK, look=(0.8, 0), smile=1)])
EP.shot('day2', lines=['t2', 'n7'], pre=0.3, gap=0.6, post=0.5, card='Day two', **NOPUD,
        cam=move((690, 1540, 1.7), (700, 1520, 1.9)), props_front=[COOLER],
        actors=[Actor('megh', 'sit', at=PEEK, look=(-0.3, 0.6), eye=0.55, tilt=0.3),
                Actor('tiger', 'sit', at=TALK, look=(0.8, -0.2), smile=0.8, tilt=lambda tl, d: 0.12 * math.sin(tl * 3))])
EP.shot('day3', lines=['t2b', 'n8'], pre=0.3, gap=0.7, post=0.8, card='Day three', music='sad', **NOPUD,
        cam=move((690, 1540, 1.8), (720, 1520, 2.1)), props_front=[COOLER, ('feather', 655, 1775, 1.2)],
        actors=[Actor('megh', 'sit', at=PEEK, to=HIDDEN, move=(2.0, 3.5), look=(0.2, 0.6), eye=0.5),
                Actor('tiger', 'sit', at=TALK, look=(0.8, 0), smile=ease(1, 0, 2.5, 4))])
EP.shot('tiger_aside2', lines=['tf2'], pre=0.3, post=0.8, **NOPUD,
        cam=move(T_CU(TALK, 2.4), T_CU(TALK, 2.7)), props_front=[COOLER],
        actors=[Actor('tiger', 'sit', at=TALK, eye=0.8, smile=-0.4, brows=0.6, tilt=0.12, **TO_KIDS)])

# ================================================================== Whisker listens, and remembers
EP.shot('stomps', lines=['t3'], pre=0.3, post=0.5, **NOPUD, cam=move((430, 1610, 1.6), (480, 1640, 1.75)),
        props_back=[PIGEON],
        actors=[W_CARD(look=(-0.6, -0.8), eye=0.6, smile=0.3),
                Actor('tiger', 'walk', at=(820, 1700), to=T_BY_W, move=(0, 1.6), brows=1.2, mood='alert', fur_spiky=1)])
EP.shot('listens', lines=['w1', 't4'], pre=0.4, gap=0.7, post=0.6, music='calm', **NOPUD,
        cam=move(BY_W(1.9), BY_W(2.1)),
        actors=[W_CARD(look=(0.7, 0.1), eye=0.5, smile=0.3), Actor('tiger', 'sit', at=T_BY_W, look=(-0.6, 0.5), eye=0.8, head_dy=8)])
EP.shot('hid_too', lines=['w2', 't5'], pre=0.3, gap=0.6, post=0.5, **NOPUD,
        cam=move(BY_W(1.7), BY_W(1.8)),
        actors=[W_CARD(look=(0.7, 0), eye=0.55, smile=0.4), Actor('tiger', 'sit', at=T_BY_W, look=(-0.8, 0), eye=1, brows=-0.3)])
EP.shot('remember', lines=['w3', 't6', 'w4'], pre=0.3, gap=0.7, post=0.6, music='wise', **NOPUD,
        cam=move(frame_on(W_AT, 'whisker', zoom=2.2), frame_on(W_AT, 'whisker', zoom=2.45)),
        actors=[W_CARD(look=(0.6, -0.3), eye=0.5, smile=ease(0.2, 0.7, 8.0, 12.0)), Actor('tiger', 'sit', at=T_BY_W, look=(-0.8, 0))])

# ================================================================== the bowl
EP.shot('bowl', lines=['n9', 'w5', 't7'], pre=0.4, gap=0.6, post=0.4, **NOPUD,
        cam=move((520, 1640, 1.9), (520, 1660, 2.1)), props_front=[('bowl', ease(400, 520, 0.5, 2.5), 1835, 0.85)],
        actors=[W_CARD(look=(0.5, 0.6), eye=0.55, smile=0.3), Actor('tiger', 'sit', at=T_BY_W, look=(-0.6, 0.7), brows=0.3)])
EP.shot('space', lines=['w6', 't8'], pre=0.3, gap=0.8, post=0.6, **NOPUD,
        cam=move((520, 1660, 2.1), (530, 1650, 1.9)), props_front=[BOWL],
        actors=[W_CARD(look=(0.6, 0.4), eye=0.5, smile=0.4),
                Actor('tiger', 'sit', at=T_BY_W, look=(-0.6, 0.7), tilt=ease(0, 0.2, 3.0, 4.0), head_dy=6)])
EP.shot('try', lines=['w7', 'n10'], pre=0.3, gap=0.7, post=0.7, **NOPUD,
        cam=move((520, 1640, 1.9), (530, 1640, 1.75)), props_front=[BOWL],
        actors=[W_CARD(look=(0.7, 0), eye=0.5, smile=0.5),
                Actor('tiger', 'sit', at=T_BY_W, look=(-0.8, 0.3), tilt=0.2, head_dy=8, smile=ease(0, 0.6, 5.0, 7.0))])

# ================================================================== the next morning
EP.shot('next_morning', lines=['n11', 't9'], pre=0.6, gap=0.4, post=0.8, card='The next morning', fade=True, music='calm',
        **NOPUD, cam=move((640, 1500, 1.4), (680, 1560, 1.7)), props_front=[COOLER], rays=0.35,
        actors=[Actor('megh', 'sit', at=HIDDEN, eye=0.6), Actor('tiger', 'curl', at=(520, 1700), eye=0.8, head_lift=0.3)])
EP.shot('wait', lines=['n12'], pre=0.4, post=0.8, **NOPUD, cam=move((560, 1600, 1.8), (540, 1620, 2.0)),
        props_front=[COOLER], actors=[Actor('tiger', 'curl', at=(520, 1700), eye=0.8, head_lift=0.3)])
EP.shot('tiger_aside3', lines=['tf3'], pre=0.3, post=1.0, **NOPUD,
        cam=move(frame_on((520, 1700), 'tiger', 'curl', 2.6), frame_on((520, 1700), 'tiger', 'curl', 2.9)),
        props_front=[COOLER], actors=[Actor('tiger', 'curl', at=(520, 1700), eye=0.9, head_lift=0.6, **TO_KIDS)])
EP.shot('waiting', lines=['n13'], pre=0.6, post=1.0, **NOPUD, cam=move((660, 1560, 1.7), (650, 1560, 1.45)),
        props_front=[COOLER], rays=lambda tl, d: 0.2 + 0.25 * tl / d, sfx=[(1.0, 'bell'), (4.0, 'tap')],
        actors=[Actor('tiger', 'curl', at=(520, 1700), eye=0.8, head_lift=0.3),
                Actor('megh', 'walk', at=HIDDEN, to=(800, 1640), move=(6.0, 8.5), then='curl', eye=0.8, face=-1)])
EP.shot('dough', lines=['n14'], pre=0.4, post=1.0, **NOPUD, music='reveal',
        cam=move((660, 1600, 1.9), (650, 1620, 2.2)),
        props_back=[COOLER, ('dough', ease(700, 610, 1.0, 3.5), 1712, 1.3)],
        actors=[Actor('tiger', 'curl', at=(520, 1700), eye=0.9, head_lift=0.4, smile=ease(0, 1, 4, 5)),
                Actor('megh', 'curl', at=(800, 1640), eye=0.7, head_lift=0.3)])
EP.shot('tiger_aside4', lines=['tf4'], pre=0.3, post=0.9, **NOPUD,
        cam=move(frame_on((520, 1700), 'tiger', 'curl', 2.6), frame_on((520, 1700), 'tiger', 'curl', 2.9)),
        props_back=[COOLER, ('dough', 610, 1712, 1.3)],
        actors=[Actor('tiger', 'curl', at=(520, 1700), eye=1, head_lift=0.6, smile=1, **TO_KIDS)])

# ================================================================== her name
EP.shot('bruno', lines=['b1'], pre=0.3, post=0.3, music='tension', **NOPUD, cam=move((700, 1600, 1.5), (720, 1620, 1.55)),
        props_back=[COOLER],
        actors=[Actor('tiger', 'curl', at=(520, 1700), eye=1, head_lift=0.5, look=(0.9, 0)),   # Bruno speaks from off screen
                Actor('megh', 'curl', at=(800, 1640), eye=1, head_lift=0.5, look=(0.9, 0))], sfx=[(0.0, 'footsteps')])
EP.shot('name', lines=['m1', 'n15'], pre=0.5, gap=0.8, post=0.8, music='reveal', **NOPUD,
        cam=move(frame_on((720, 1660), 'megh', zoom=2.4), frame_on((720, 1660), 'megh', zoom=2.9)),
        props_back=[COOLER],
        actors=[Actor('megh', 'sit', at=(720, 1660), look=(0.8, 0), eye=0.85, smile=0.3)])
EP.shot('runs_back', lines=['t10'], pre=0.2, post=0.3, music='playful', **NOPUD, sfx=[(0.1, 'footsteps')],
        cam=move((520, 1620, 1.4), (430, 1640, 1.7)), props_back=[PIGEON],
        actors=[Actor('whisker', 'curl', at=S['CARD'], eye=0.3, eye_open_r=0.6),
                Actor('tiger', 'run', at=(900, 1700), to=(620, 1770), move=(0, 1.5), smile=1, look=(-0.8, 0))])
EP.shot('why', lines=['w8'], pre=0.4, post=0.8, **NOPUD,
        cam=move(nudge(frame_on(S['CARD'], 'whisker', 'curl', 2.3), 70), nudge(frame_on(S['CARD'], 'whisker', 'curl', 2.5), 70)),
        actors=[Actor('whisker', 'curl', at=S['CARD'], eye=0.0, eye_open_r=0.0, smile=1, head_lift=0.1)])
# The story ends here (EP.story_end_after = 'tf5'): Tiger and Megh side by side in the sun, the music swells for a few
# seconds so the story-only ending (Message off) closes smoothly. The Reel copy keeps a short hold.
EP.shot('friends', lines=['tf5'], pre=0.6, post=0.7 if REEL else 4.2, **NOPUD, tod='sunset',
        cam=move((660, 1520, 1.5), (665, 1540, 1.7)), props_back=[COOLER],
        actors=[Actor('tiger', 'sit', at=(600, 1700), eye=0.9, smile=0.8, **TO_KIDS),
                Actor('megh', 'sit', at=(730, 1690), look=(-0.6, 0), eye=0.8, smile=0.6)],
        sfx=[(lambda: LT('tf5'), 'cue:triumph'), (lambda: LT('tf5') + EP.L['tf5']['dur'] + 0.2, 'sparkle')])

# ================================================================== the closing message (Message toggle on)
EP.shot('message', lines=['sn1'], pre=0.5, post=1.0, **NOPUD, tod='sunset', music='wise',
        cam=move((640, 1460, 1.3), (640, 1470, 1.35)), props_back=[COOLER],
        actors=[Actor('tiger', 'sit', at=(600, 1700), look=(0.6, 0), eye=0.8, smile=0.6),
                Actor('megh', 'sit', at=(730, 1690), look=(-0.6, 0), eye=0.8, smile=0.6)])
EP.shot('end', dur=10.0, **NOPUD, tod='sunset', music='finale', cam=move((640, 1470, 1.35), (640, 1470, 1.4)),
        props_back=[COOLER],
        actors=[Actor('tiger', 'sit', at=(600, 1700), look=(0.6, 0), eye=0.8, smile=0.6),
                Actor('megh', 'sit', at=(730, 1690), look=(-0.6, 0), eye=0.8, smile=0.6)])

EP.story_end_after = 'tf5'


def LT(lid):
    """When a line starts, from the start of the shot that holds it."""
    for s in EP.shots:
        for i, t in getattr(s, 'line_at', ()):
            if i == lid:
                return t
    return 0.0


# The 2:59 Reel copy for admin downloads leaves out some of the storybook beats.
SITE_ONLY = ('cold_gave', 'hurry', 'tiger_aside2', 'wait', 'tiger_aside3', 'tiger_aside4', 'why')
SITE_LINES = {'n3', 'n6', 'n7', 'n9'}
if REEL:
    EP.shots = [x for x in EP.shots if x.name not in SITE_ONLY]
    for x in EP.shots:
        x.line_ids = [i for i in x.line_ids if i not in SITE_LINES]
