"""Episode 1: Waiting for the Mud to Settle. Remade 2026-12-22 (the founder: "Whisker is more like a big brother figure to
Tiger ... they are able to talk heart to heart ... not a preachy, message-oriented video, but a story that is able to
make a connection with the children"). Nobody gives advice: Whisker asks, listens, tells his own story and stays.
Both of them turn to the children and talk to them (shots 'tiger_asks', 'whisker_too', 'end': looking at the camera).
Voices: ElevenLabs (tts='eleven')."""
from whisker import rules
from whisker.engine import *

S = SPOTS
EP = Episode(
    id='ep01', title="Grrr! Who Took My Fish?",
    nugget="Even a muddy puddle needs a little nap.",
    nugget_sub="And it's much nicer to wait with a friend beside you.",
    source='Tao Te Ching, chapter 15', tod='dusk', rain=False, seed=1, rules=True, tts='eleven')

EP.lines([
    # cold open -> cliffhanger -> series intro -> title
    ('co1', 'narrator', '[warmly] Have you ever been so angry that your ears went hot, and your tummy went tight? [softly] One rainy evening, that happened to a little cat called Tiger.'),
    ('co2', 'tiger', '[upset] Whisker! Whisker! Bruno took my fish!'),
    ('co3', 'tiger', "[angry] I'm going to get it back. Right now! And I'm NOT scared of him!"),
    ('co4', 'narrator', '[worried] But Bruno was three times as big as Tiger. [whispers] What do you think happened next?'),
    # Tiger tells Whisker; Whisker sees the feeling first
    ('n1', 'narrator', '[warmly] The rain had just stopped, and the whole alley went drip... drip... drip. On his favourite piece of cardboard, Whisker was almost asleep.'),
    ('t1', 'tiger', '[breathless] Whisker, wake up! The auntie threw a fish down for me. For ME! And Bruno just... took it!'),
    ('w1', 'whisker', "[softly] Oh no. Come here, little one. You're shaking."),
    ('t2', 'tiger', "[angry] I'm not shaking! I'm ANGRY!"),
    ('w2', 'whisker', "[gently] I know. I'd be angry too."),
    ('n2', 'narrator', '[amused] And there was Bruno, up the lane, enjoying every single bite.'),
    ('t3', 'tiger', "[upset] I'm going to scratch his ears! I'm going to... [softly] he's really big, isn't he?"),
    ('w3', 'whisker', "[chuckles] He is quite big, yes. [warmly] Before you go, will you sit with me for a minute? You don't have to say anything."),
    # the puddle
    ('t4', 'tiger', "[sighs] Okay. One minute. [annoyed] Why is this puddle so yucky? I can't even see my face!"),
    ('t5', 'tiger', '[frustrated] Go away, mud! Go! Away!'),
    ('n3', 'narrator', '[amused] Splash, splash, splash! And do you know what? The more Tiger splashed, the muddier it got.'),
    ('t6', 'tiger', "[sad] It's not working. [voice breaking] Nothing is working today."),
    # heart to heart
    ('w4', 'whisker', '[softly] Hey. What hurts the most, Tiger? Is it really the fish?'),
    ('t7', 'tiger', '[softly] I was saving half of it... for you.'),
    ('w5', 'whisker', '[surprised] For me?'),
    ('t8', 'tiger', "[sad] You always share with me. I wanted to share with you. Just once. [voice breaking] And now I've got nothing to give."),
    ('w6', 'whisker', "[warmly] Oh, Tiger. You came running to me when you were hurting. That's not nothing. That means everything to me."),
    ('w7', 'whisker', "[softly] Can I tell you something? When I was small, a big cat took my dinner too. I was so angry, I ran straight at him. [chuckles] And that's how I got this ear."),
    ('t9', 'tiger', '[surprised] Your ear? Did it hurt?'),
    ('w8', 'whisker', "[gently] It did. But afterwards, I sat all alone. And that hurt more. [warmly] So I'm sitting here, with you."),
    # waiting together
    ('n4', 'narrator', '[softly] So they sat together, side by side. A crow came home. The tap went drip... drip. And slowly, very slowly, the mud went down to sleep.'),
    ('t10', 'tiger', '[in awe] Whisker, look! I can see me! [giggles] And I can see you!'),
    ('w9', 'whisker', "[warmly] There you are. I missed you."),
    ('t11', 'tiger', "[thoughtful] My tummy isn't hot any more. I'm still a bit sad. But I'm not all... splashy."),
    # to the children
    ('t12', 'tiger', '[curious] Do you get splashy inside, sometimes? [softly] What does it feel like, for you?'),
    ('w10', 'whisker', "[warmly] It happens to me too, you know. Even now that I'm all grown up."),
    # Tiger's own idea
    ('t13', 'tiger', "[thoughtful] Hmm. The auntie always throws the fish when the lamps come on. [excited] So tomorrow, I could get there first!"),
    ('w11', 'whisker', "[proudly] Now, that is a clever idea. And you thought of it all by yourself."),
    # the next evening
    ('n5', 'narrator', '[warmly] The next evening, when the lamps came on, somebody small and stripy was already sitting under the window.'),
    ('b1', 'bruno', "[grumbling] Oi. That's my spot."),
    ('t14', 'tiger', '[nervous] Hello, Bruno. [confidently] I got here first today.'),
    ('b2', 'bruno', '[grunts] Hmph. [reluctantly] So you did, kid. So you did.'),
    ('n6', 'narrator', "[whispers] Tiger's legs were wobbling the whole time. [warmly] But he stayed."),
    ('t15', 'tiger', '[excited] Whisker! I got it! [warmly] Half for me... and half for you.'),
    ('w12', 'whisker', "[touched] This is the best fish I've ever had. [chuckles] And I haven't even tasted it yet."),
    ('t16', 'tiger', "[happy] And look! My puddle's all clear."),
    ('w13', 'whisker', "[warmly] And if you ever feel splashy inside, little one, come and sit with us. We'll wait with you."),
])
EP.story_end_after = 't16'

EYES = (0, 0)                              # looking straight out at the children
W_AT, T_AT = (300, 1790), (462, 1800)      # snuggled side by side on the cardboard
TO_T, TO_W = (0.8, 0.2), (-0.8, -0.3)
DOWN_W, DOWN_T = (0.7, 0.7), (0.3, 0.8)
W_CURL = lambda **k: Actor('whisker', 'curl', at=S['CARD'], **k)
W = lambda **k: Actor('whisker', 'sit', at=W_AT, **k)
T = lambda **k: Actor('tiger', 'sit', at=T_AT, **k)
FISH = lambda x, y, s=1.0, **k: ('fresh_fish', x, y, s, k)
TEAR = ('tear', T_AT[0] + 24, T_AT[1] - 104, 0.8)
on = lambda spot, char, z: frame_on(spot, char, zoom=z)
two = lambda z0=2.05, z1=2.2: move((405, 1665, z0), (405, 1670, z1))
close_w = lambda z0=2.9, z1=3.2: move((W_AT[0] + 15, W_AT[1] - 165, z0), (W_AT[0] + 15, W_AT[1] - 170, z1))
close_t = lambda z0=3.7, z1=4.1: move((T_AT[0] + 8, T_AT[1] - 110, z0), (T_AT[0] + 8, T_AT[1] - 112, z1))
SAD = dict(brows=-1.0, smile=-1.6)

# ---- cold open
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.2, music='twist', cam=move((590, 1540, 1.6), (590, 1640, 3.2)), mud=0.85,
        actors=[Actor('tiger', 'sit', at=S['TSTAND'], look=(0.5, -0.4), mood='alert', brows=1.1, fur_spiky=1)])
EP.shot('cold2', lines=['co2'], pre=0.1, post=0.2, cam=move((420, 1560, 1.5), (450, 1580, 1.6)), mud=0.85,
        actors=[W_CURL(eye_open_r=0.0), Actor('tiger', 'run', at=(1000, 1640), to=(640, 1740), move=(0, 1.1), then='sit',
                                              look=TO_W, mood='alert', brows=1, fur_spiky=1)])
EP.shot('cliffhanger', lines=['co3', 'co4'], pre=0.2, gap=0.4, post=0.9, mud=0.85,
        cam=Cam((595, 1635, 3.4), (590, 1610, 2.2), 2.5, 7.0, shake=0.15), sfx=[(0.1, 'tiptoe')],
        actors=[Actor('tiger', 'sit', at=S['TSTAND'], look=EYES, mood='alert', brows=1.3, fur_spiky=1)])
EP.shot('intro_slot', dur=rules.INTRO_DUR, mud=0.85, actors=[W_CURL()], music='none')
EP.shot('title', dur=4.0, cam=move((540, 760, 1.02), (540, 940, 1.02)), actors=[W_CURL()], mud=0.85, rays=0.3, music='intro')

# ---- the story
EP.shot('wide', lines=['n1'], pre=0.3, post=0.3, cam=move(WIDE, (380, 1590, 1.75)), actors=[W_CURL()], mud=0.85,
        sfx=[(1.0, 'drips')])
EP.shot('runs_in', lines=['t1'], pre=0.3, post=0.2, cam=move((410, 1560, 1.45), (438, 1590, 1.6)), mud=0.85,
        actors=[W_CURL(eye_open_r=ease(0, 0.8, 0.4, 0.9)),
                Actor('tiger', 'run', at=(1000, 1640), to=(640, 1740), move=(0, 1.3), then='sit', look=TO_W, mood='alert',
                      brows=1, fur_spiky=1)])
# The founder 2026-12-22 (at 1:06): "the scene seems to be abruptly cut". One unbroken shot: Whisker gets up on "Oh no", Tiger
# walks over to him on "Come here, little one" and sits down beside him.
EP.shot('come_here', lines=['w1'], pre=0.9, post=0.7, mud=0.85, cam=move((483, 1590, 1.44), two().a, 0.8, 3.4),
        actors=[Actor('whisker', 'curl', at=S['CARD'], to=W_AT, rise=(0.35, 1.0), eye=0.9, head_lift=0.35, look=TO_T, brows=-0.5),
                Actor('tiger', 'walk', at=(640, 1740), to=T_AT, move=(2.2, 3.5), wait='sit', look=TO_W, face=-1, mood='alert',
                      brows=1.1, smile=-1.2, fur_spiky=1)])
EP.shot('angry', lines=['t2'], pre=0.0, post=0.0, mud=0.85, cam=Cam(*[(T_AT[0] + 8, T_AT[1] - 110, z) for z in (3.7, 4.0)], shake=0.25),
        actors=[T(look=(-0.5, -0.4), mood='alert', brows=1.4, smile=-1.6, fur_spiky=1, tilt=lambda tl, d: 0.03 * math.sin(tl * 20))])
EP.shot('i_know', lines=['w2'], pre=0.3, post=0.3, mud=0.85, cam=close_w(),
        actors=[W(look=TO_T, eye=0.8, brows=-0.5, smile=0.4, tilt=0.05)])
EP.shot('bruno_eats', lines=['n2'], pre=0.2, post=0.4, cam=move((440, 1000, 2.5), (430, 1000, 2.8)), mud=0.85, music='playful',
        props_front=[FISH(350, 1086, 0.42)],
        actors=[Actor('bruno', 'eat', at=(440, 1085), face=-1, scale=0.4)])
EP.shot('scratch', lines=['t3'], pre=0.0, post=0.2, mud=0.85, cam=close_t(3.5, 4.0),
        actors=[T(look=(0.5, -0.8), mood='alert', brows=ease(1.3, -0.7, 2.4, 3.6), smile=-1.4, fur_spiky=ease(1, 0, 2.4, 3.8),
                  head_dy=ease(0, 9, 2.4, 3.6))])
EP.shot('one_minute', lines=['w3'], pre=0.0, post=0.4, mud=0.85, cam=two(2.0, 2.2),
        actors=[W(look=TO_T, eye=0.8, smile=0.7, tilt=0.06), T(look=TO_W, brows=-0.5, head_dy=8, smile=-0.6)])
EP.shot('yucky', lines=['t4'], pre=0.2, post=0.2, mud=0.9, cam=move((530, 1680, 1.55), (555, 1690, 1.7)),
        actors=[W(look=(0.7, 0.4), eye=0.8, smile=0.3), T(look=(0.7, 0.8), brows=0.7, head_dy=8)])
EP.shot('splashing', lines=['t5', 'n3'], pre=0.1, gap=0.2, post=0.5, set='puddle_top',
        cam=Cam((540, 960, 1.0), (540, 960, 1.08), shake=0.4), faces=(), mud=1.0, swirl=lambda tl, d: tl * 0.9,
        paw_hits=(0.3, 1.1, 1.9, 3.6, 4.3, 5.0), sfx=[(t, 'plop') for t in (0.3, 1.1, 1.9, 3.6, 4.3, 5.0)])
EP.shot('not_working', lines=['t6'], pre=0.4, post=0.8, mud=0.95, music='sad', cam=close_t(3.4, 4.1), props_front=[TEAR],
        actors=[T(look=(0.2, 0.9), eye=0.6, head_dy=8, tilt=0.06, **SAD)])
EP.shot('what_hurts', lines=['w4'], pre=0.3, post=0.3, mud=0.9, cam=close_w(2.8, 3.1),
        actors=[W(look=TO_T, eye=0.8, brows=-0.7, head_dy=6, tilt=0.08)])
EP.shot('for_you', lines=['t7'], pre=1.0, post=0.8, mud=0.9, cam=close_t(3.8, 4.2),
        actors=[T(look=lambda tl, d: (lerp(0.2, -0.8, smooth((tl - 2.4) / 0.8)), lerp(0.9, -0.3, smooth((tl - 2.4) / 0.8))), eye=0.7, head_dy=8, tilt=-0.05, **SAD)])
EP.shot('for_me', lines=['w5'], pre=0.1, post=0.5, mud=0.9, cam=close_w(3.1, 3.3),
        actors=[W(look=TO_T, eye=1.0, brows=-1.0, smile=-0.5, tilt=0.08)])
EP.shot('nothing_to_give', lines=['t8'], pre=0.1, post=0.6, mud=0.9, cam=close_t(3.6, 4.2), props_front=[TEAR],
        actors=[T(look=(-0.5, 0.3), eye=0.75, head_dy=8, tilt=-0.06, **SAD)])
EP.shot('everything', lines=['w6'], pre=0.2, post=0.7, mud=0.85, cam=two(2.05, 2.25),
        actors=[W(look=(0.8, 0.5), eye=0.7, brows=-0.5, smile=0.7, head_dy=8, head_dx=14, tilt=0.16),
                T(look=TO_W, eye=0.95, brows=-0.6, smile=ease(-1.2, 0.5, 4, 7), tilt=-0.14, head_dx=-6)])
EP.shot('when_small', lines=['w7'], pre=0.3, post=0.4, mud=0.6, tint=(1.08, 0.98, 0.78), card='Long ago...', music='playful', fade=True,
        cam=move((520, 1590, 1.6), (560, 1600, 1.75)), sfx=[(5.6, 'slide_down')],
        actors=[Actor('kaalu', 'sit', at=(700, 1700), look=(-0.8, 0.2), eye=0.7, brows=0.5),
                Actor('whisker', 'run', at=(90, 1690), to=(500, 1740), move=(4.2, 6.6), then='sit', scale=0.5, look=(0.8, -0.4),
                      brows=ease(1.2, -0.8, 6.0, 7.5), mood='alert', eye=1)])
EP.shot('did_it_hurt', lines=['t9'], pre=0.1, post=0.1, mud=0.7, music='calm', cam=close_t(3.6, 3.9),
        actors=[T(look=(-0.7, -0.9), eye=1, brows=-0.7, tilt=-0.08)])
EP.shot('with_you', lines=['w8'], pre=0.2, post=0.8, mud=0.7, cam=two(2.0, 2.25),
        actors=[W(look=(0.8, 0.4), eye=0.75, smile=0.6, brows=-0.4, tilt=ease(0, 0.14, 4, 7), head_dx=ease(0, 12, 4, 7)),
                T(look=TO_W, eye=1, brows=-0.4, smile=ease(0, 0.9, 5, 7), tilt=ease(0, -0.14, 5, 7))])
EP.shot('waiting', lines=['n4'], pre=0.8, post=1.0, cam=move((520, 1590, 1.5), (560, 1330, 1.05)), crow=('land', 3.0), rays=0.25,
        mud=ease(0.7, 0.25, 3.0, 12.0), sfx=[(5.5, 'drips')],
        actors=[W(look=DOWN_W, eye=0.5, smile=0.4), T(look=DOWN_T, eye=0.7, tilt=-0.12)])
EP.shot('reflection', lines=['t10', 'w9'], pre=1.8, gap=0.5, post=0.9, set='puddle_top', music='reveal', sfx=[(1.6, 'sparkle')],
        cam=move((500, 900, 1.0), (500, 900, 1.12)), faces=('tiger', 'whisker'), face_y=170, mud=ease(0.6, 0.0, 0, 2.4), swirl=0.3)
EP.shot('not_splashy', lines=['t11'], pre=0.2, post=0.4, mud=0.05, cam=two(2.1, 2.2),
        actors=[W(look=TO_T, eye=0.8, smile=0.6), T(look=(0.2, -0.6), eye=0.95, smile=0.3, tilt=0.08)])
EP.shot('tiger_asks', lines=['t12'], pre=0.2, post=2.0, mud=0.0, cam=close_t(3.4, 4.3),
        actors=[T(look=EYES, eye=1, smile=0.6, tilt=ease(0, 0.14, 2, 3.4))])
EP.shot('whisker_too', lines=['w10'], pre=0.1, post=0.6, mud=0.0, cam=close_w(2.8, 3.3),
        actors=[W(look=EYES, eye=0.9, smile=0.9, tilt=-0.06)])
EP.shot('idea', lines=['t13'], pre=0.3, post=0.2, mud=0.0, music='discovery', cam=close_t(3.5, 3.9), sfx=[(5.0, 'slide_up')],
        actors=[T(look=(-0.3, -0.9), eye=1, smile=ease(0.1, 1.2, 4.8, 5.6), brows=ease(0, -0.5, 4.8, 5.4), tilt=0.1)])
EP.shot('clever', lines=['w11'], pre=0.1, post=0.6, mud=0.0, cam=two(2.0, 2.2),
        actors=[W(look=TO_T, eye=0.85, smile=1), T(look=TO_W, eye=1, smile=1, tilt=-0.08)])
UW = S['UNDER_WIN']
T_WIN = lambda **k: Actor('tiger', 'sit', at=UW, scale=0.42 / 0.68, **k)
B_END = (455, 1385)
EP.shot('lamps', lines=['n5'], pre=0.6, post=0.5, mud=0.0, wet=0.5, tod='sunset', fade=True, card='The next evening...', music='twist',
        cam=move((480, 1150, 1.15), (UW[0] + 90, UW[1] - 130, 2.3), 1.0, 7.5), actors=[T_WIN(look=(0.3, -0.7), eye=0.95, smile=0.3)])
EP.shot('my_spot', lines=['b1', 't14', 'b2'], pre=1.6, gap=0.6, post=0.6, mud=0.0, wet=0.5, tod='sunset',
        cam=move((400, 1240, 2.1), (380, 1250, 2.4)),
        actors=[T_WIN(look=(0.8, -0.5), eye=1, brows=-0.3),
                Actor('bruno', 'walk', at=(1050, 1500), to=B_END, move=(0, 2.0), then='sit', scale=0.52, look=(-0.8, 0.4),
                      brows=ease(0.9, 0, 6.5, 8), eye=0.8, swagger=1)])
EP.shot('he_stayed', lines=['n6'], pre=0.2, post=0.7, mud=0.0, wet=0.5, tod='sunset',
        cam=move((UW[0] + 30, UW[1] - 60, 3.2), (UW[0] + 30, UW[1] - 60, 3.6)),
        actors=[Actor('tiger', 'sit', at=UW, scale=0.42 / 0.68, look=EYES, eye=1, smile=ease(0, 0.9, 2.8, 4.2),
                      head_dx=lambda tl, d: 1.6 * math.sin(tl * 22) * max(0, 1 - tl / 3.5))])
# Tiger carries the two halves in by his mouth and lays them down in front of the two of them
_fx = lambda off, x1: (lambda tl, d: (960 + (T_AT[0] - 960) * min(tl / 1.6, 1) + off) * (1 - smooth((tl - 1.6) / 0.4)) + x1 * smooth((tl - 1.6) / 0.4))
_fy = lambda y1: (lambda tl, d: 1722 + (y1 - 1722) * smooth((tl - 1.6) / 0.4))
EP.shot('half_for_you', lines=['t15'], pre=2.2, post=0.2, mud=0.0, wet=0.5, tod='sunset', music='home',
        cam=move((445, 1650, 1.7), two(1.95, 2.1).b, 0.6, 3.2),
        props_front=[FISH(_fx(-128, 330), _fy(1848), 0.75, part='head'), FISH(_fx(-90, 440), _fy(1852), 0.75, part='tail')],
        actors=[W(look=(0.7, 0.1), eye=1, smile=0.8, brows=-0.6),
                Actor('tiger', 'walk', at=(960, 1770), to=T_AT, move=(0, 1.6), look=TO_W, eye=1, smile=1.2)])
EP.shot('best_fish', lines=['w12'], pre=0.3, post=0.6, mud=0.0, wet=0.5, tod='sunset', cam=close_w(2.6, 2.9),
        props_front=[FISH(330, 1848, 0.75, part='head')],
        actors=[W(look=(0.6, 0.3), eye=0.8, smile=1.2, brows=-0.7, tilt=0.08)])
EP.shot('all_clear', lines=['t16'], pre=0.4, post=4.2, mud=0.0, wet=0.5, tod='sunset', sfx=[(1.6, 'cue:triumph')],
        cam=move((430, 1665, 2.0), (450, 1640, 1.6)),
        props_front=[FISH(330, 1848, 0.75, part='head'), FISH(440, 1852, 0.75, part='tail')],
        actors=[W(look=TO_T, eye=0.6, smile=1, tilt=0.12), T(look=EYES, eye=1, smile=1.2, tilt=-0.14)])
EP.shot('end', lines=['w13'], pre=0.8, post=3.5, set='puddle_top', faces=('tiger', 'whisker'), face_y=820, mud=0.0,
        tod='sunset', tiger_eyes=0.85, music='wise', cam=move((560, 960, 1.0), (560, 960, 1.1)))

# the 2:59 download copy: no lane opening, no 'big cat' memory; the heart talk, the waiting and the fish stay
rules.reel_cut(EP, shots=('wide', 'angry', 'i_know', 'bruno_eats', 'tiger_asks', 'not_working', 'when_small', 'did_it_hurt', 'with_you',
                          'whisker_too', 'clever', 'he_stayed', 'best_fish'),
               hold={'all_clear': 2.5, 'end': 2.0})
