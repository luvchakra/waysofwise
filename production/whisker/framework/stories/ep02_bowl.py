"""Episode 2: The Emptiness of the Bowl (friendship). Megh is called Raakh until she says her name.
Remade 2026-12-22 (the founder: Whisker as a big brother, heart to heart, talking to the children, not preachy). Whisker
gives no lesson: he remembers how Tiger himself came to the alley, and Tiger finds the answer in the empty bowl.
Voices: ElevenLabs (tts='eleven')."""
from whisker import rules
from whisker.engine import *

S = SPOTS
EP = Episode(
    id='ep02', title="Who's Hiding Behind the Cooler?",
    nugget="Shhh... new friends come out on tiptoe.",
    nugget_sub='Sometimes the kindest thing to bring is a quiet place beside you.',
    source='Tao Te Ching, chapter 11', tod='morning', rain=False, seed=2, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', "[warmly] Have you ever wanted a friend so, so much... and they just wouldn't come out and play? [softly] That happened to Tiger."),
    ('co2', 'tiger', '[pleading] Hello? I brought you a biscuit! And a feather! Please come out?'),
    ('co3', 'tiger', "[sad] She doesn't like me... does she?"),
    ('co4', 'narrator', '[whispers] But behind the old water cooler, two green eyes were watching him. And they were keeping a secret.'),
    # three days of trying
    ('n1', 'narrator', '[warmly] There was a new cat in the alley. She was thin and grey, and she slept behind the broken water cooler. Everyone called her Raakh. It means ash. [softly] Nobody had asked for her real name.'),
    ('t1', 'tiger', "[excited] A new friend! Oh, I've got so many ideas. Come on, come and see!"),
    ('t2', 'tiger', "[excited] Hi, hi, hi! I'm Tiger! I brought you a biscuit! Do you like biscuits? Everybody likes biscuits!"),
    ('t3', 'tiger', "[excited] You should sit in the sun! No, not there, HERE! And I know eleven jokes, and the best rooftop, and..."),
    ('t4', 'tiger', "[playful] Look, a feather! Catch it! [softly] Don't you... want to?"),
    ('n2', 'narrator', "[softly] And on the third day, the grey cat went even further in, where Tiger couldn't see her at all."),
    # heart to heart
    ('t5', 'tiger', "[sad] Whisker? I don't think I'm very good at friends."),
    ('w1', 'whisker', '[gently] Oh, come and sit down. That sounds like a heavy thing to carry. What happened?'),
    ('t6', 'tiger', "[upset] I gave her everything! Biscuits, jokes, my best feather. And she hid from me. [voice breaking] What's wrong with me?"),
    ('w2', 'whisker', "[warmly] Nothing is wrong with you. You've got a very big heart, Tiger. It goes boom, boom, boom. [chuckles] I can hear it from here."),
    ('t7', 'tiger', '[giggles] It does go boom.'),
    ('w3', 'whisker', '[softly] Do you remember when you were new here? You hid too. Behind that blue drum. For five whole days.'),
    ('t8', 'tiger', '[surprised] Did I? What did you do?'),
    ('w4', 'whisker', "[softly] I wanted to say hello so badly. But you looked so scared. So I put my bowl down, and I lay near it, and I waited. [chuckles] It was really hard!"),
    ('t9', 'tiger', '[thoughtful] I remember that bowl. [curious] It was empty.'),
    ('w5', 'whisker', '[chuckles] I had no food left. [warmly] But you came out anyway. And you put something in it. Do you remember what?'),
    ('t10', 'tiger', '[in awe] My bottle cap. My shiny one!'),
    ('w6', 'whisker', "[softly] I've still got it. See?"),
    ('t11', 'tiger', "[thoughtful] So you left a space for me. [softly] And I was so full of talking... I didn't leave any space for her."),
    ('w7', 'whisker', "[warmly] You were just excited. I love that about you. Go and see how she is. I'll be right here."),
    # leaving a space
    ('n3', 'narrator', '[softly] So the next morning, Tiger brought no biscuit. No jokes. No feather. Just Tiger.'),
    ('t12', 'tiger', '[softly] Good morning.'),
    ('n4', 'narrator', '[whispers] And then came the hardest thing in the whole world. Not saying anything else.'),
    ('t13', 'tiger', "[whispers] My paws are so itchy. I really want to tell her about the rooftop! [softly] Will you wait with me?"),
    ('n5', 'narrator', '[softly] So they waited. The sun walked slowly across the bricks. And then... a grey nose. A grey paw. And a small grey cat, lying down in the sun. Not close. [warmly] But not far.'),
    ('n6', 'narrator', '[warmly] Very gently, she pushed something towards Tiger. A little piece of fried dough. It was the only thing she had.'),
    ('t14', 'tiger', '[surprised] For me? [softly] Thank you.'),
    ('m1', 'megh', "[shyly] You were very loud before. [softly] Today I wasn't scared."),
    ('t15', 'tiger', "[gently] I'm sorry I was so loud. I was just so happy you came."),
    ('m2', 'megh', '[softly] Nobody was ever happy that I came.'),
    ('m3', 'megh', "[shyly] My name isn't Raakh. [happy] It's Megh. It means cloud."),
    ('t16', 'tiger', "[in awe] Megh. [warmly] That's the most beautiful name in the whole alley."),
    ('t17', 'tiger', "[excited] Whisker! Whisker! She told me her name! And I didn't even ask!"),
    ('w8', 'whisker', "[warmly] Oh, I'm so happy for you! How does it feel?"),
    ('t18', 'tiger', "[happy] Like I'm the bowl. [giggles] And somebody put a shiny thing in me!"),
    ('w9', 'whisker', '[warmly] Is there somebody quiet near you, little one? Maybe just go and sit beside them today. You never know what they might share.'),
])
EP.story_end_after = 't18'

EYES = (0, 0)
C = S['COOLER']
COOLER = ('cooler', C[0], C[1], 1.0)
PEEK, HIDDEN = (745, 1610), (850, 1590)
TALK = (520, 1730)
W_AT, T_AT = (300, 1790), (490, 1800)
TO_T, TO_W = (0.8, 0.2), (-0.8, -0.3)
PAIR = (410, 1665)
W = lambda **k: Actor('whisker', 'sit', at=W_AT, **k)
T = lambda **k: Actor('tiger', 'sit', at=T_AT, **k)
NP = dict(puddle_on=False)
on = lambda spot, char, z: frame_on(spot, char, zoom=z)
two = lambda z0=2.0, z1=2.15, dy=0: move((PAIR[0], PAIR[1] + dy, z0), (PAIR[0], PAIR[1] + dy, z1))
close_w = lambda z0=2.9, z1=3.2: move((W_AT[0] + 15, W_AT[1] - 165, z0), (W_AT[0] + 15, W_AT[1] - 170, z1))
close_t = lambda z0=3.7, z1=4.1, at=T_AT: move((at[0] + 8, at[1] - 110, z0), (at[0] + 8, at[1] - 112, z1))
TEAR = ('tear', T_AT[0] + 24, T_AT[1] - 104, 0.8)
SAD = dict(brows=-1.0, smile=-1.6)


def bowl_cap(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """The steel bowl; a = how much of the shiny bottle cap has arrived in it (0 = empty)."""
    PROPS['bowl'](ctx, x, y, s, t=t)
    if a <= 0.02:
        return
    cy = y - 38 * s - (1 - a) * 90 * s
    ellipse(ctx, x, cy, 22 * s, 9 * s)
    ctx.set_source(rad_grad(x - 6 * s, cy - 3 * s, 1, 26 * s, [(0, '#fff6c8'), (0.5, '#f2b52c'), (1, '#b3761a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(2.2 * s)
    ctx.stroke()
    k = 0.5 + 0.5 * math.sin(t * 3.4)      # a glint
    for dx, dy in ((1, 0), (0, 1)):
        ctx.move_to(x + 10 * s - dx * 16 * s * k, cy - 8 * s - dy * 16 * s * k)
        ctx.line_to(x + 10 * s + dx * 16 * s * k, cy - 8 * s + dy * 16 * s * k)
    setc(ctx, (1, 1, 0.9, 0.9 * a))
    ctx.set_line_width(3 * s)
    ctx.stroke()


PROPS['bowlcap'] = bowl_cap
BOWL_AT = (395, 1862)
BOWL = lambda a=0.0, s=1.0: ('bowlcap', *BOWL_AT, s, dict(a=a))
hid = lambda **k: Actor('megh', 'sit', at=PEEK, **{**dict(look=(-0.6, 0.2), eye=0.85, tilt=0.12), **k})

# ---- cold open
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.2, music='playful', **NP, cam=move((600, 1560, 1.5), (560, 1600, 2.0)), props_front=[COOLER],
        actors=[Actor('tiger', 'sit', at=TALK, look=(0.8, -0.1), eye=1, smile=0.4)])
EP.shot('cold2', lines=['co2'], pre=0.1, post=0.4, **NP, cam=move((620, 1590, 1.8), (630, 1590, 1.95)),
        props_front=[COOLER, ('biscuit', 640, 1765, 1.3), ('feather', 400, 1770, 1.0)],
        actors=[Actor('tiger', 'sit', at=TALK, look=(0.8, 0), eye=1, brows=-0.5, tilt=0.1)])
EP.shot('cold3', lines=['co3'], pre=0.3, post=0.5, **NP, cam=close_t(3.3, 3.9, TALK), props_front=[COOLER],
        actors=[Actor('tiger', 'sit', at=TALK, look=EYES, eye=0.8, head_dy=8, **SAD)])
EP.shot('cliffhanger', lines=['co4'], pre=0.2, post=0.9, **NP, sfx=[(0.1, 'tiptoe')], cam=move((760, 1500, 2.4), (760, 1505, 3.2)),
        props_front=[COOLER], actors=[hid(eye=1, look=(-0.6, 0.1))])
EP.shot('intro_slot', dur=rules.INTRO_DUR, **NP, music='none', props_front=[COOLER])
EP.shot('title', dur=4.2, cam=move((540, 760, 1.02), (540, 940, 1.02)), music='intro', **NP, rays=0.3, props_front=[COOLER],
        actors=[Actor('whisker', 'curl', at=S['CARD'])])

# ---- three days
EP.shot('raakh', lines=['n1'], pre=0.3, post=0.4, cam=move((590, 1450, 1.25), (770, 1500, 2.3)), **NP, props_front=[COOLER],
        actors=[hid()])
EP.shot('ideas', lines=['t1'], pre=0.1, post=0.2, **NP, cam=close_t(2.9, 3.6, TALK), props_front=[COOLER],
        actors=[Actor('tiger', 'sit', at=TALK, look=EYES, eye=1, smile=1.3, tilt=lambda tl, d: 0.09 * math.sin(tl * 4))])
EP.shot('day1', lines=['t2'], pre=0.4, post=0.3, card='Day one', **NP, cam=move((650, 1560, 1.7), (660, 1560, 1.85)),
        props_front=[COOLER, ('biscuit', 640, 1765, 1.4)],
        actors=[hid(look=(-0.5, 0.3)),
                Actor('tiger', 'run', at=(240, 1700), to=TALK, move=(0, 0.9), look=(0.8, 0), smile=1)])
EP.shot('day2', lines=['t3'], pre=0.3, post=0.3, card='Day two', **NP, cam=move((650, 1560, 1.7), (670, 1550, 1.9)), props_front=[COOLER],
        actors=[hid(look=(-0.3, 0.6), eye=0.6, brows=-0.5, tilt=0.2),
                Actor('tiger', 'sit', at=TALK, look=(0.8, -0.2), smile=1, tilt=lambda tl, d: 0.14 * math.sin(tl * 5))])
EP.shot('day3', lines=['t4', 'n2'], pre=0.3, gap=0.4, post=0.8, card='Day three', **NP, cam=move((650, 1560, 1.8), (660, 1560, 2.0)),
        props_front=[COOLER, ('feather', 640, 1790, 1.2)],
        actors=[Actor('megh', 'sit', at=PEEK, to=HIDDEN, move=(3.4, 5.0), look=(0.2, 0.6), eye=0.5, brows=-0.6),
                Actor('tiger', 'sit', at=TALK, look=(0.8, 0), smile=ease(1, 0, 2.5, 4), brows=ease(0, -0.9, 3, 4.5), head_dy=ease(0, 10, 3.4, 5))])

# ---- heart to heart
EP.shot('good_at_friends', lines=['t5'], pre=1.4, post=0.3, **NP, music='sad', cam=two(1.75, 1.95),
        actors=[W(look=TO_T, eye=0.85, brows=-0.6, tilt=0.06),
                Actor('tiger', 'walk', at=(960, 1760), to=T_AT, move=(0, 1.5), look=(-0.3, 0.7), eye=0.65, head_dy=12, **SAD)])
EP.shot('heavy', lines=['w1'], pre=0.0, post=0.2, **NP, cam=close_w(), actors=[W(look=TO_T, eye=0.8, brows=-0.7, smile=0.3, tilt=0.08)])
EP.shot('wrong_with_me', lines=['t6'], pre=0.0, post=0.8, **NP, cam=close_t(3.4, 4.2), props_front=[TEAR],
        actors=[T(look=(-0.6, 0.1), eye=0.85, head_dy=6, **SAD)])
EP.shot('boom', lines=['w2'], pre=0.2, post=0.2, **NP, cam=two(2.0, 2.2),
        actors=[W(look=(0.8, 0.5), eye=0.75, smile=0.8, tilt=ease(0, 0.18, 4, 6), head_dx=ease(0, 16, 4, 6), head_dy=ease(0, 14, 4, 6)),
                T(look=TO_W, eye=1, brows=-0.6, smile=ease(-1.2, 0.9, 6, 9))])
EP.shot('giggle', lines=['t7'], pre=0.0, post=0.4, **NP, cam=close_t(3.6, 3.8),
        actors=[T(look=TO_W, eye=0.9, smile=1.4, tilt=lambda tl, d: 0.07 * math.sin(tl * 9))])
EP.shot('remember', lines=['w3'], pre=0.2, post=0.2, **NP, cam=two(2.05, 1.95),
        actors=[W(look=(-0.8, 0.1), eye=0.7, smile=0.6), T(look=TO_W, eye=1, brows=-0.3)])
EP.shot('did_i', lines=['t8'], pre=0.0, post=0.2, **NP, cam=close_t(3.6, 3.9), actors=[T(look=(-0.7, -0.6), eye=1, brows=-0.7)])
# long ago: tiny Tiger peeps from behind the drum; Whisker lies by his empty bowl
WARM = (1.08, 0.98, 0.78)
EP.shot('long_ago', lines=['w4'], pre=0.3, post=0.6, **NP, music='calm', tint=WARM, card='Long ago...', fade=True,
        cam=move((430, 1610, 1.55), (420, 1640, 1.75)), props_front=[('drum', 250, 1765, 1.0), ('bowlcap', 490, 1835, 0.95, dict(a=0))],
        actors=[Actor('tiger', 'sit', at=(372, 1735), scale=0.72, look=(0.7, 0.4), eye=1, brows=-0.7),
                Actor('whisker', 'curl', at=(690, 1790), eye=0.7, head_lift=0.3, smile=0.4)])
EP.shot('it_was_empty', lines=['t9', 'w5'], pre=0.2, gap=0.4, post=0.6, **NP, cam=two(1.95, 2.1, 20),
        props_front=[BOWL()],
        actors=[W(look=TO_T, eye=0.8, smile=0.7), T(look=(-0.5, 0.7), eye=0.95, tilt=0.12)])
EP.shot('bottle_cap', lines=['t10'], pre=0.3, post=0.8, **NP, music='reveal', tint=WARM, sfx=[(1.4, 'sparkle')],
        cam=move((490, 1700, 1.9), (480, 1710, 2.1)), props_front=[('bowlcap', 455, 1835, 1.0, dict(a=ease(0, 1, 0.8, 1.6)))],
        actors=[Actor('tiger', 'sit', at=(330, 1780), scale=0.72, look=(0.6, 0.6), eye=1, smile=0.4),
                Actor('whisker', 'curl', at=(690, 1770), eye=0.9, head_lift=0.35, smile=0.8)])
EP.shot('still_got_it', lines=['w6', 't11'], pre=0.3, gap=0.8, post=0.6, **NP, cam=two(2.0, 2.15, 20),
        props_front=[BOWL(1.0)],
        actors=[W(look=(0.5, 0.6), eye=0.8, smile=0.8), T(look=(-0.5, 0.7), eye=0.95, brows=-0.3, head_dy=6)])
EP.shot('right_here', lines=['w7'], pre=0.2, post=0.7, **NP, cam=close_w(2.6, 3.0),
        actors=[W(look=TO_T, eye=0.75, smile=1, tilt=0.08)])
# ---- leaving a space
T_LIE = (430, 1720)
lying = lambda **k: Actor('tiger', 'curl', at=T_LIE, **{**dict(eye=0.9, head_lift=0.4), **k})
MG = (690, 1700)
EP.shot('just_tiger', lines=['n3', 't12'], pre=0.6, gap=0.4, post=0.7, card='The next morning', fade=True, music='morning', **NP,
        cam=move((560, 1500, 1.4), (560, 1570, 1.75)), props_front=[COOLER], rays=0.35, actors=[lying(smile=0.3)])
EP.shot('hardest', lines=['n4', 't13'], pre=0.3, gap=0.5, post=1.8, **NP, cam=move((400, 1630, 2.4), (395, 1650, 3.3)),
        actors=[lying(look=EYES, eye=1, smile=0.2)])
EP.shot('not_far', lines=['n5'], pre=0.6, post=0.9, **NP, cam=move((600, 1580, 1.75), (570, 1590, 1.85)), props_back=[COOLER], music='calm',
        rays=lambda tl, d: 0.2 + 0.3 * tl / d,
        actors=[lying(look=(0.6, 0)), Actor('megh', 'walk', at=(850, 1625), to=MG, move=(6.0, 10.0), then='curl', eye=0.8, face=-1)])
EP.shot('dough', lines=['n6', 't14'], pre=0.3, gap=0.5, post=0.6, **NP, cam=move((560, 1620, 1.85), (555, 1630, 2.05)),
        props_back=[COOLER], props_front=[('dough', ease(610, 555, 0.8, 3.0), 1765, 1.4)],
        actors=[lying(look=(0.6, 0.4), smile=ease(0, 0.8, 5, 7)), Actor('megh', 'curl', at=MG, eye=0.8, head_lift=0.35)])
MS, TS = (700, 1720), (430, 1740)
EP.shot('not_scared', lines=['m1', 't15'], pre=1.3, gap=0.5, post=0.4, **NP, props_back=[COOLER], music='home',
        cam=move((565, 1610, 1.9), (570, 1610, 2.15)),       # both get up in view, no jump from lying to sitting
        actors=[Actor('tiger', 'curl', at=T_LIE, to=TS, rise=(0.55, 1.2), look=(0.8, 0), eye=0.95, head_lift=0.4, brows=-0.5, smile=0.3),
                Actor('megh', 'curl', at=MG, to=MS, rise=(0.15, 0.85), look=(-0.7, 0.3), eye=0.8, head_lift=0.35, brows=-0.5, head_dy=6)])
EP.shot('nobody_ever', lines=['m2'], pre=0.3, post=0.9, **NP, props_back=[COOLER], cam=close_t(3.3, 3.7, MS),
        actors=[Actor('megh', 'sit', at=MS, look=(-0.3, 0.8), eye=0.65, brows=-0.9, smile=-1.2, head_dy=8)])
EP.shot('name', lines=['m3'], pre=0.4, post=0.6, **NP, sfx=[(3.4, 'sparkle')], props_back=[COOLER],
        cam=close_t(3.2, 3.8, MS),
        actors=[Actor('megh', 'sit', at=MS, look=(-0.5, 0), eye=ease(0.8, 1, 2, 4), smile=ease(0, 0.8, 2.5, 4))])
EP.shot('beautiful', lines=['t16'], pre=0.3, post=0.8, **NP, props_back=[COOLER], cam=move((565, 1610, 2.0), (565, 1610, 2.2)),
        actors=[Actor('tiger', 'sit', at=TS, look=(0.8, 0), eye=1, smile=0.9), Actor('megh', 'sit', at=MS, look=(-0.7, 0), eye=0.95, smile=0.7)])
EP.shot('told_me', lines=['t17', 'w8'], pre=0.3, gap=0.3, post=0.4, music='playful', **NP, cam=two(1.8, 2.1),
        actors=[W(look=TO_T, eye=0.9, smile=0.9), Actor('tiger', 'run', at=(1000, 1720), to=T_AT, move=(0, 1.2), smile=1, look=TO_W)])
EP.shot('like_the_bowl', lines=['t18'], pre=0.4, post=4.2, **NP, sfx=[(4.4, 'cue:triumph')], cam=move((PAIR[0], PAIR[1] + 20, 2.1), (PAIR[0] + 40, PAIR[1], 1.65)),
        props_front=[BOWL(1.0)],
        actors=[W(look=TO_T, eye=0.6, smile=1), T(look=EYES, eye=1, smile=1, tilt=lambda tl, d: 0.1 * math.sin(tl * 2.2))])
EP.shot('end', lines=['w9'], pre=0.6, post=3.5, **NP, tod='sunset', music='wise', cam=move((560, 1500, 1.4), (560, 1510, 1.5)), props_back=[COOLER],
        actors=[Actor('whisker', 'sit', at=(330, 1740), look=EYES, eye=0.8, smile=0.8),
                Actor('tiger', 'sit', at=(530, 1760), look=EYES, eye=0.9, smile=0.8),
                Actor('megh', 'sit', at=(690, 1750), look=EYES, eye=0.9, smile=0.6)])

# the 2:59 download copy: one loud day instead of three; the bowl, the waiting and the name stay
rules.reel_cut(EP, shots=('cold2', 'cold3', 'ideas', 'day1', 'day2', 'heavy', 'boom', 'giggle', 'did_i', 'right_here', 'dough',
                          'nobody_ever', 'beautiful'),
               lines=('n4',), hold={'like_the_bowl': 2.5, 'end': 2.0})
