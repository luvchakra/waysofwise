"""The Ways of Science, Season 1, Episode 1: Is Dabba Alive? (living and non-living things).
Script: /mnt/project-files/waysofwise-science/s1e01-is-dabba-alive.md (the founder, 2026-12-14)."""
import math
from sci.engine import *

EP = Episode(
    id='sci01', title='Is Dabba Alive?', subtitle='The Ways of Science · Episode 1',
    nugget="Does it eat? Does it grow? Does it... burp?",
    nugget_sub="Move, eat, breathe, grow, sense, get rid of waste, make young ones.",
    source='', tod='morning', rain=False, seed=11, title_hold=2.4,
    quotes=[("Class 3 EVS · Our Wondrous World", "Plants and Animals"),
            ("Class 6 Science · Curiosity", "Chapter 10: Living Creatures: Exploring their Characteristics")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True
EP.poster_t = 8.0          # Mili, Gappu and a smiling Dabba in the kitchen

EP.lines([
    # storybook narration (production/sci/narration/narration.py, the founder 2026-12-19: "child story feel")
    ('n1', 'narrator', "[kind]Shall I tell you a story? All week, Mili had been building something secret."),
    ('n2', 'narrator', "[curious]High up on the wall, behind the tube light, somebody had heard every word."),
    ('n3', 'narrator', "[kind]So the great test began. Seven signs of life, and one cardboard robot."),
    ('n8', 'narrator', "[kind]That night, while everyone slept, something wonderful happened."),
    ('n9', 'narrator', "[kind]Have you ever felt a little different from everyone else? Dabba did, just then."),
    ('n10', 'narrator', "[kind]Here is a little secret. Being loved doesn't depend on what you're made of. Dabba is loved. And so are you."),
    ('n11', 'narrator', "[joy]Now it's your turn, little scientist!"),
    # cold-open cliffhanger (rule: setup -> GOOD cliffhanger -> intro), Chipku unseen behind the tube light
    ('c0', 'chipku', "[smug]A talking box with a laddoo on its face. Is it alive? [curious]Hmm... time I came down from this wall."),
    # 1 cold open
    ('m1', 'mili', "[excited]Done! Gappu, meet Dabba. The first robot of Gulmohar Society!"),
    ('d1', 'dabba', "[neutral]Hello. I am Dabba. Ding. Fact loaded: I am made of one delivery box, one tiffin, and four toy-car wheels."),
    ('g1', 'gappu', "[surprised]He talks! Didi, he TALKS! [question]Is he alive?"),
    ('m2', 'mili', "[curious]Hmm... is he?"),
    ('g2', 'gappu', "[sure]He must be hungry. Dabba, eat!"),
    ('d2', 'dabba', "[shock]ERROR. Laddoo on face. Cannot see."),
    ('a1', 'aai', "[kind]Gappu! Not on the phone!"),
    # 2 why
    ('m3', 'mili', "[curious]Question number one. How do we know if something is alive? [question]Why is a cat alive, but a car is not?"),
    # 3 wall's-eye view
    ('c1', 'chipku', "[joy]Arre! Somebody said \"alive\"? That's my favourite topic. Because I am VERY alive."),
    ('g3', 'gappu', "[scared]Didi, the chhipkali is talking!"),
    ('c2', 'chipku', "[sarcastic]Excuse me. Chipku. I've lived behind that tube light for three years. [sure]Very old, for a lizard. So show some respect."),
    ('m4', 'mili', "[joy]Chipku! Can you help us? Is Dabba alive?"),
    ('c3', 'chipku', "[sure]Scientists don't guess. They check. Chalo, wall's-eye view!"),
    ('d3', 'dabba', "[neutral]Fact loaded. Living things show seven signs. Let us test."),
    ('c4', 'chipku', "Sign one. Living things move. [joy]Watch."),
    ('g4', 'gappu', "[excited]Dabba moves too!"),
    ('d4', 'dabba', "Movement: yes. Direction: questionable."),
    ('m5', 'mili', "[curious]But a car moves too. And a car isn't alive. So moving alone isn't enough."),
    ('c5', 'chipku', "[sure]Exactly. Sign two. Living things need food for energy. I eat mosquitoes. [joy]Crunchy."),
    ('g5', 'gappu', "[disgusted]Chee!"),
    ('d5', 'dabba', "I need a battery. Is that food?"),
    ('m6', 'mili', "[thinking]Sort of... it gives you energy. But your body doesn't use it to grow or repair itself. Half a point."),
    ('c6', 'chipku', "Sign three. Living things breathe. In goes the air, out goes the used air."),
    ('d6', 'dabba', "[disappointed]I do not breathe. I do not have a nose. I have a tiffin."),
    ('c7', 'chipku', "Sign four. Living things grow. [proud]When I hatched, I was this big. Now look at me."),
    ('g6', 'gappu', "[sure]I grew too! Aai says I grow out of my chappals every Diwali."),
    ('d7', 'dabba', "I have not grown. Still one box."),
    ('c8a', 'chipku', "Sign five. Living things sense and respond."),
    ('c8b', 'chipku', "See? Light changes, I change."),
    ('m7', 'mili', "[curious]Dabba, what happens if I clap?"),
    ('d8', 'dabba', "...I heard nothing. My microphone is a bottle cap."),
    ('c9', 'chipku', "Sign six. Living things get rid of waste."),
    ('g7', 'gappu', "[question]What's waste?"),
    ('c10', 'chipku', "[sarcastic]Look behind the fridge. That's my waste. I'm not proud."),
    ('g8', 'gappu', "[shock]Chhee chhee chhee!"),
    ('c11', 'chipku', "[sure]And sign seven. Living things make young ones. Gecko eggs. Kittens. Babies. Even mango trees make seeds that become more mango trees."),
    ('d9', 'dabba', "[worried]I have never made a small Dabba. Life-o-meter score: one and a half out of seven."),
    # 4 the twist
    ('g9', 'gappu', "[sure]Then these are not alive. They don't move, eat, breathe... zero!"),
    ('c12', 'chipku', "[smug]Are you sure? Put them in water tonight and look tomorrow."),
    ('g10', 'gappu', "[shock]They grew tails!"),
    ('m8', 'mili', "[joy]They're sprouting! So the seeds were alive all along. Just... sleeping."),
    ('d10', 'dabba', "Fact loaded. A dry seed is alive, but resting. Water wakes it up."),
    ('g11', 'gappu', "[question]Can we eat them?"),
    ('c13', 'chipku', "[sarcastic]He just found out they're alive, and his first question is \"can we eat them?\" [kind]Actually, yes. Sprouted chana is very good for you."),
    ('d11', 'dabba', "[disappointed]So I am... non-living."),
    ('m9', 'mili', "[kind]You're non-living, Dabba. But you're ours."),
    ('d12', 'dabba', "[joy]Fact loaded. I am non-living. And very loved."),
    # 5 wonder words
    ('d13', 'dabba', "Wonder Words! Living: shows the signs of life. Non-living: doesn't. Respond: to change what you do when something around you changes."),
    # 6 try it at home
    ('m10', 'mili', "[excited]Soak a few chana or moong in water overnight, and put them on a wet cloth. Check them every morning. Draw what you see in your own Why Diary!"),
    ('a2', 'aai', "[kind]And then we'll eat them. With a little lemon."),
    ('g12', 'gappu', "[joy]YES!"),
    # 7 syllabus
    ('c14', 'chipku', "[sure]Alive isn't one thing. It's a whole checklist. [kind]Stay curious. This was The Ways of Science."),
])


# ---- timing helpers: times measured from when a line starts or ends, worked out after the voices are made
def _shot_of(lid):
    return next(s for s in EP.shots if lid in s.line_ids)


def T(lid, dt=0.0, end=False):
    l = EP.L[lid]
    return l['at'] - _shot_of(lid).start + dt + (l['dur'] if end else 0)


def after(lid, a, b, dt=0.0, span=0.5, end=False):
    return lambda tl, d: lerp(a, b, smooth((tl - T(lid, dt, end)) / span))


def pick(lid, a, b, dt=0.0, end=False):
    return lambda tl, d: a if tl < T(lid, dt, end) else b


def at(lid, dt=0.0, end=False):   # an sfx time
    return lambda: T(lid, dt, end)


def over(lid, a, b):   # eased across the whole line
    return lambda tl, d: lerp(a, b, smooth((tl - T(lid)) / max(EP.L[lid]['dur'], 0.1)))


# ---- places in the Joshis' kitchen
MILI_AT, GAPPU_AT, DABBA_AT = (300, 1872), (575, 1885), (835, 1880)
CH = (950, 440)                       # Chipku on the wall above the fridge, right of the tube light
K = dict(set='kitchen', bowl=False, rain=False)
KB = dict(K, bowl=True)   # after the chana are soaked: the bowl on the sill
WIDE_K = (540, 1160, 1.0)
KIDS = (430, 1460, 1.4)
DAB = (800, 1560, 1.9)
ON_CH = (CH[0] + 10, CH[1] + 60, 2.5)
SMEAR = lambda tl, d: 1.0             # Dabba's screen after the laddoo


def sq(p):
    """Kitchen spots pulled in towards the middle, so the whole family fits inside the Instagram safe zone."""
    return (560 + (p[0] - 560) * 0.82, p[1])


def mili(arms='down', expr='neutral', look=(0.5, -0.2), at=MILI_AT, **kw):
    kw.setdefault('turn', 0.25)
    return Actor('mili', 'stand', at=sq(at), scale=1.15, arms=arms, expr=expr, look=look, **kw)


def gappu(arms='down', expr='neutral', look=(0.4, -0.3), at=GAPPU_AT, **kw):
    kw.setdefault('turn', 0.2)
    return Actor('gappu', 'stand', at=sq(at), scale=1.12, arms=arms, expr=expr, look=look, **kw)


def dabba(eyes='normal', at=DABBA_AT, **kw):
    kw.setdefault('look', (-0.5, 0))
    return Actor('dabba', 'stand', at=sq(at), scale=0.8, eyes=eyes, **kw)


def chipku(at=CH, scale=0.62, **kw):
    kw.setdefault('look', (0, 0.4))
    return Actor('chipku', 'wall', at=at, scale=scale, **kw)


def meter(marks, k=7, focus=None, score=0.0):
    return dict(k=k, marks=list(marks), focus=focus, score=score)


N = None
M1 = [1, N, N, N, N, N, N]
M2 = [1, 0.5, N, N, N, N, N]
M3 = [1, 0.5, 0, N, N, N, N]
M4 = [1, 0.5, 0, 0, N, N, N]
M5 = [1, 0.5, 0, 0, 0, N, N]
M6 = [1, 0.5, 0, 0, 0, 0, N]
M7 = [1, 0.5, 0, 0, 0, 0, 0]


def meter_shot(name, marks, focus, sfx_t=0.4, dur=1.8, prev=None):
    """Dabba's screen fills the frame and one more box gets its mark."""
    def m(tl, d):
        mk = list(marks if tl >= sfx_t else (prev or marks))
        return meter(mk, focus=focus)
    EP.shot(name, dur=dur, set='screen', mode='meter', meter=m, sfx=[(sfx_t, 'ding')],
            cam=move((540, 960, 1.0), (540, 960, 1.04)))


# ================================================================ 1. cold open
EP.shot('reveal', lines=['n1', 'm1', 'd1'], pre=0.9, post=0.5, music='playful', **K,
        cam=move((540, 1200, 1.0), (560, 1330, 1.12)), sfx=[(at('m1', -0.6), 'whir'), (at('d1', 1.7), 'ding')],
        actors=[dabba(eyes=lambda tl, d: 'closed' if tl < T('m1', -0.4) else 'happy', arms=pick('d1', 'down', 'wave'),
                      wave=lambda tl, d: math.sin(tl * 6) * 0.5 + 0.5,
                      on=lambda tl, d: smooth((tl - T('m1', -0.6)) / 0.5)),
                gappu(expr=pick('d1', 'curious', 'shock'), look=(0.6, -0.3)),
                mili(arms=lambda tl, d: 'down' if tl < T('m1') else 'up' if tl < T('d1') else 'hips',
                     expr=pick('m1', 'happy', 'joy'), look=(0.7, -0.1),
                     jump=lambda tl, d: 0.2 * abs(math.sin(tl * 5)) if T('m1') < tl < T('m1', 1.4) else 0)])
EP.shot('alive', lines=['g1', 'm2'], pre=0.3, post=0.6, **K, cam=move(KIDS, (420, 1480, 1.55)),
        actors=[dabba(look=(-0.6, 0.1)),
                gappu(arms=pick('m2', 'up', 'down'), expr=pick('m2', 'shock', 'curious'), look=(0.7, -0.4),
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 6)) if tl < T('m2') - 0.3 else 0),
                mili(arms=pick('m2', 'hips', 'chin'), expr=pick('m2', 'happy', 'thinking'), look=(0.6, -0.5), tilt=0.05)])
EP.shot('hungry', lines=['g2'], pre=0.3, post=0.3, **K, cam=move((600, 1480, 1.2), (650, 1520, 1.3)),
        actors=[dabba(look=(-0.7, 0.2)),
                Actor('gappu', 'walk', at=sq(GAPPU_AT), to=sq((635, 1885)), move=(0.6, 1.8), scale=1.12, hold='laddoo',
                      arms='offer', expr='happy', look=(0.8, -0.2), turn=0.4),
                mili(expr='curious', look=(0.8, -0.1))])
EP.shot('smear', dur=1.5, **K, cam=fixed(800, 1600, 2.0), sfx=[(0.6, 'boing'), (0.8, 'blip')],
        actors=[dabba(look=(-0.4, 0.2), smear=ease(0, 1, 0.55, 0.8), eyes=lambda tl, d: 'x' if tl > 0.8 else 'normal',
                      bump=ease(0, 0.4, 0.55, 0.75)),
                gappu(at=(635, 1885), hold=lambda tl, d: 'laddoo' if tl < 0.6 else None, arms='offer', expr='joy',
                      look=(0.8, -0.3), turn=0.4, lean=ease(0, 0.12, 0.2, 0.6))])
EP.shot('error', lines=['d2'], pre=0.2, post=0.4, set='screen', talker='dabba', mode='eyes', eyes='x', smear=1.0,
        cam=move((540, 960, 1.0), (540, 960, 1.06), shake=0.4), sfx=[(0.1, 'blip')])
EP.shot('aai_calls', lines=['a1'], pre=0.3, post=0.6, **K, cam=move((560, 1420, 1.3), (560, 1440, 1.22)),
        actors=[dabba(smear=1.0, eyes='x'),
                gappu(at=(635, 1885), arms=pick('a1', 'offer', 'cover_eyes', 0.2), expr=pick('a1', 'happy', 'shock', 0.2),
                      look=(-0.9, -0.4), turn=-0.3, hold=None),
                mili(arms='cover_eyes', expr='worried', look=(-0.9, -0.3))])

# cliffhanger: the camera drifts up to the tube light, where somebody unseen has been listening
EP.shot('cliffhanger', lines=['c0'], pre=0.4, post=0.9, **K, music='none', sfx=[(0.2, 'tiptoe'), (at('c0', end=True), 'slide_down')],
        cam=move((700, 700, 1.4), (780, 470, 1.9)), actors=[])
EP.shot('intro_slot', dur=5.5, music='none', set='kitchen', cam=fixed(540, 1200, 1.0))   # eleven/intro.mp4 goes here
EP.shot('title', dur=4.3, music='intro', **K, cam=move((540, 1120, 1.0), (540, 1220, 1.08)),
        actors=[dabba(eyes='normal', look=(-0.3, -0.4)), gappu(expr='curious', look=(0.2, -0.8)),
                mili(arms='book', book=True, expr='curious', look=(0.2, -0.8))])

# ================================================================ 2. why?
EP.shot('diary', lines=['m3'], pre=0.5, post=1.2, set='diary', music='calm', fade=True, sub='low',
        k=lambda tl, d: smooth((tl - 0.3) / max(T('m3', end=True) - 0.3, 0.1)), doodles=after('m3', 0, 1, -1.6, 1.2, end=True),
        text=('Q1. How do we know', 'if something is alive?', 'Cat - alive', 'Car - not alive.'),
        cam=move((540, 960, 1.0), (540, 1000, 1.08)), sfx=[(0.6, 'chalk'), (3.0, 'chalk'), (6.0, 'chalk')])
# ================================================================ 3. wall's-eye view
EP.shot('chipku_in', lines=['n2', 'c1'], pre=1.4, post=0.5, music='reveal', **K, sfx=[(at('c1', -1.3), 'tap'), (at('c1', -1.0), 'tap')],
        cam=FnCam(lambda tl, d: move((860, 420, 2.0), ON_CH, 0, 1.6).at(tl - T('c1', -1.6), d)),
        actors=[Actor('chipku', 'wall', at=(860, 300), to=CH, move=(at('c1', -1.4), at('c1', -0.3)), scale=0.62, walk=lambda tl, d: 1 - smooth((tl - T('c1', -0.5)) / 0.3),
                      look=(0, 0.5), smile=0.7, brows=0.4)])
EP.shot('scared', lines=['g3'], pre=0.2, post=0.4, **K, cam=move((460, 1240, 1.0), (460, 1300, 1.08)),
        actors=[chipku(smile=0.6), dabba(look=(-0.4, -0.6)),
                gappu(at=(470, 1890), arms='cover_eyes', expr='shock', look=(0.3, -0.9), shake=0.3),
                mili(expr='curious', look=(0.4, -0.9))])
EP.shot('respect', lines=['c2'], pre=0.2, post=0.5, **K, cam=move(ON_CH, (CH[0] + 10, CH[1] + 40, 2.8)),
        actors=[chipku(smile=lambda tl, d: 0.2 if tl < T('c2', 3.2) else 0.65, brows=-0.3, look=(0.1, 0.6))])
EP.shot('help', lines=['m4', 'c3'], pre=0.3, post=0.3, **K, cam=move((500, 1150, 0.85), (600, 940, 1.1)),
        sfx=[(at('c3', 0.2, end=True), 'whoosh')],
        actors=[chipku(smile=0.6, wave=pick('c3', 0.0, 1.0)), dabba(look=(-0.4, -0.6)),
                gappu(at=(470, 1890), arms='down', expr='curious', look=(0.3, -0.9)),
                mili(arms='point_up', expr='joy', look=(0.4, -0.9))])
EP.shot('seven', lines=['n3', 'd3'], pre=0.3, post=0.4, set='screen', talker='dabba', mode=pick('d3', 'eyes', 'meter', 1.2),
        meter=lambda tl, d: meter([N] * 7, k=max(0, (tl - T('d3', 1.2)) * 3.5)), eyes='normal',
        cam=fixed(540, 960, 1.0), sfx=[(at('d3', 0.1), 'ding'), (at('d3', 1.3), 'blip')], music='playful')

# ---- sign 1: move
EP.shot('sign1', lines=['c4'], pre=0.2, post=0.1, **K, cam=fixed(*ON_CH),
        actors=[chipku(smile=0.7, brows=0.3)])
EP.shot('run_up', dur=1.6, **K, cam=move(ON_CH, (CH[0], CH[1] - 140, 2.2)), sfx=[(0.1, 'tap'), (0.3, 'tap'), (0.5, 'tap')],
        actors=[Actor('chipku', 'wall', at=CH, to=(CH[0] + 30, CH[1] - 300), move=(0.1, 1.1), scale=0.62, walk=1.0,
                      smile=0.8)])
EP.shot('moves_too', lines=['g4'], pre=0.2, post=0.1, **K, cam=fixed(560, 1460, 1.3),
        actors=[dabba(at=(560, 1880), look=(0.6, 0)),
                gappu(at=(330, 1890), arms='cheer', expr='joy', look=(0.7, -0.3), jump=lambda tl, d: 0.3 * abs(math.sin(tl * 6))),
                ])
EP.shot('roll', dur=2.4, **K, cam=move((620, 1480, 1.3), (760, 1480, 1.3), shake=lambda tl, d: 0.8 if 1.6 < tl < 2.0 else 0),
        sfx=[(0.1, 'whir'), (1.6, 'thud')],
        actors=[Actor('dabba', 'stand', at=sq((560, 1880)), to=sq((860, 1880)), move=(0.2, 1.6), scale=0.8, 
                      roll=lambda tl, d: lerp(0, 300 / 34, smooth((tl - 0.2) / 1.4)), bump=lambda tl, d: max(0, 1 - abs(tl - 1.7) * 4),
                      eyes=lambda tl, d: 'x' if tl > 1.6 else 'wide', tilt=lambda tl, d: 0.15 * max(0, 1 - abs(tl - 1.75) * 3))])
EP.shot('direction', lines=['d4'], pre=0.2, post=0.4, **K, cam=fixed(*DAB),
        actors=[dabba(at=(860, 1880), eyes='x', head_tilt=0.2, tilt=0.06)])
EP.shot('car', lines=['m5'], pre=0.3, post=0.3, **K, cam=move(KIDS, (400, 1440, 1.55)),
        actors=[dabba(at=(860, 1880), look=(-0.6, 0)),
                gappu(at=(560, 1885), expr='curious', look=(-0.6, -0.4), turn=-0.2),
                mili(arms='chin', expr='thinking', look=(0.5, -0.4))])
meter_shot('meter1', M1, 0, prev=[N] * 7)

# ---- sign 2: food
EP.shot('food', lines=['c5', 'g5'], pre=0.2, post=0.2, **K, cam=move(ON_CH, (CH[0], CH[1] + 120, 1.9)),
        sfx=[(at('c5', -0.5, end=True), 'pop'), (at('g5', end=True), 'wahwah')],
        actors=[chipku(smile=lambda tl, d: 1.0 if tl > T('c5', -1.2, end=True) else 0.5,
                       mouth=lambda tl, d: 0.9 if 0 < tl - T('c5', -1.0, end=True) < 0.25 else 0.0, eye_open_k=1.0)])
EP.shot('battery', lines=['d5', 'm6'], pre=0.2, post=0.4, **K, cam=move((620, 1470, 1.35), (560, 1440, 1.4)),
        actors=[dabba(at=(860, 1880), look=(-0.6, -0.2), head_tilt=0.15),
                gappu(at=(560, 1885), expr='worried', look=(-0.5, -0.8), turn=-0.2),
                mili(arms='chin', expr='thinking', look=(0.7, -0.2))])
meter_shot('meter2', M2, 1, prev=M1)

# ---- sign 3: breathe
EP.shot('breathe', lines=['c6', 'd6'], pre=0.2, post=0.4, **K,
        cam=FnCam(lambda tl, d: ON_CH if tl < T('d6', -0.2) else DAB),
        actors=[chipku(puff=lambda tl, d: 0.5 + 0.5 * math.sin(tl * 2.4), smile=0.5),
                dabba(at=(860, 1880), eyes=pick('d6', 'normal', 'droop'), look=(-0.4, -0.6))])
meter_shot('meter3', M3, 2, prev=M2)

# ---- sign 4: grow
EP.shot('grow', lines=['c7'], pre=0.2, post=0.3, **K, cam=move((CH[0], CH[1] + 40, 3.4), (CH[0], CH[1] + 60, 2.3), 0.5, 2.5),
        actors=[chipku(scale=lambda tl, d: lerp(0.22, 0.62, smooth((tl - T('c7', 1.6)) / 1.8)), smile=0.8, brows=0.2)])
EP.shot('chappals', lines=['g6', 'd7'], pre=0.2, post=0.4, **K, cam=move((560, 1460, 1.3), (620, 1500, 1.35)),
        actors=[dabba(at=(860, 1880), eyes=pick('d7', 'normal', 'droop'), look=(-0.6, -0.2)),
                gappu(at=(560, 1885), arms='up', expr='proud', look=(0.3, -0.8), jump=after('g6', 0.3, 0, 0, 0.6)),
                mili(expr='happy', look=(0.6, -0.1))])
meter_shot('meter4', M4, 3, prev=M3)

# ---- sign 5: sense and respond
EP.shot('sense', lines=['c8a'], pre=0.2, post=0.2, **K, cam=fixed(*ON_CH), actors=[chipku(pupil=0.1, smile=0.4)])
EP.shot('lights', dur=3.8, **K, light=lambda tl, d: 0.0 if 0.6 < tl < 2.4 else 1.0,
        cam=fixed(CH[0], CH[1] + 20, 3.2), sfx=[(0.6, 'click'), (2.4, 'click')],
        actors=[chipku(pupil=lambda tl, d: smooth((tl - 0.7) / 0.5) * (1 - smooth((tl - 2.5) / 0.4)) * 0.95 + 0.05, smile=0.3)])
EP.shot('change', lines=['c8b'], pre=0.1, post=0.3, **K, cam=fixed(*ON_CH), actors=[chipku(pupil=0.05, smile=0.8)])
EP.shot('clap', lines=['m7', 'd8'], pre=0.2, post=0.4, **K, cam=move((560, 1420, 1.25), (640, 1460, 1.3)),
        sfx=[(at('m7', 0.3, end=True), 'clap')],
        actors=[dabba(at=(860, 1880), eyes='normal', look=(-0.6, -0.1)),
                gappu(at=(560, 1885), expr='curious', look=(0.6, -0.2)),
                mili(arms=lambda tl, d: 'clap' if T('m7', 0.1, end=True) < tl < T('m7', 0.6, end=True) else 'hips',
                     expr='curious', look=(0.7, -0.1))])
meter_shot('meter5', M5, 4, prev=M4)

# ---- sign 6: waste
EP.shot('waste', lines=['c9', 'g7', 'c10'], pre=0.2, post=0.2, **K, poop=1.0,   # cut to behind the fridge
        cam=FnCam(lambda tl, d: (CH[0], CH[1] + 60, 2.5) if tl < T('c10') else
               (740, lerp(1500, 1530, smooth((tl - T('c10')) / 1.5)), 2.6)),
        actors=[chipku(smile=pick('c10', 0.5, 0.3), brows=pick('c10', 0.0, 0.5))])
EP.shot('chhee', lines=['g8'], pre=0.1, post=0.3, **K, cam=fixed(500, 1500, 1.5), poop=1.0, sfx=[(at('g8', end=True), 'slide_down')],
        actors=[gappu(at=(560, 1885), arms='cover_eyes', expr='shock', look=(0.6, 0.3), shake=0.5,
                      jump=lambda tl, d: 0.15 * abs(math.sin(tl * 9))),
                mili(expr='joy', look=(0.6, 0))])
meter_shot('meter6', M6, 5, prev=M5)

# ---- sign 7: young ones
EP.shot('young', lines=['c11'], pre=0.2, post=0.3, **K, cam=move(ON_CH, (CH[0], CH[1] + 80, 2.2)),
        actors=[chipku(smile=0.6, brows=0.2, look=(0.2, 0.6))])
EP.shot('score', lines=['d9'], pre=0.3, post=1.0, set='screen', talker='dabba', 
        mode=pick('d9', 'eyes', 'meter', 2.4), eyes='droop', sfx=[(at('d9', 2.5), 'ding'), (at('d9', end=True), 'wahwah')], music='sad',
        meter=lambda tl, d: meter(M7, focus=6, score=smooth((tl - T('d9', 3.0)) / 0.6)), cam=fixed(540, 960, 1.0))

# ================================================================ 4. the twist
EP.shot('chana', lines=['g9', 'c12'], pre=0.3, post=0.5, **K, chana_pile=1.0, music='playful',
        cam=move((440, 1300, 1.3), (470, 1220, 1.2)),
        actors=[chipku(at=(480, 960), scale=0.5, smile=pick('c12', 0.3, 0.8), brows=pick('c12', 0.0, -0.4), look=(-0.3, 0.7)),
                gappu(at=(560, 1885), arms=pick('c12', 'point_l', 'hips'), expr=pick('c12', 'proud', 'worried'),
                      look=(-0.6, -0.3), turn=-0.3),
                mili(at=(760, 1880), expr='curious', look=(-0.6, -0.5), turn=-0.3)])
EP.shot('timelapse', lines=['n8'], pre=0.6, post=1.0, set='sill', card='Next morning...', fade=True, music='reveal', sub='low',
        day=lambda tl, d: smooth((tl - 0.45 * d) / (0.4 * d)), sprout=lambda tl, d: smooth((tl - 0.25 * d) / (0.65 * d)),
        cam=move((540, 980, 1.0), (540, 1000, 1.12)), sfx=[(0.2, 'whoosh'), (lambda: T('n8', -0.6, end=True), 'birds')])
EP.shot('tails', lines=['g10', 'm8', 'd10'], pre=0.3, post=0.5, **KB, sprout=1.0,
        cam=move((280, 1020, 1.18), (300, 1180, 1.05)), sfx=[(at('g10', 0.1), 'sparkle'), (at('d10', 0.05), 'ding')],
        actors=[dabba(at=(760, 1880), smear=0.0, eyes='happy', look=(-0.8, -0.6)),
                gappu(at=(470, 1885), arms='up', expr='shock', look=(-0.8, -0.9), turn=-0.4),
                mili(at=(230, 1880), arms=pick('m8', 'down', 'point_up'), expr='joy', look=(-0.4, -0.9))])
EP.shot('eat', lines=['g11', 'c13'], pre=0.2, post=0.4, **KB, sprout=1.0,
        cam=move((420, 1300, 1.3), (440, 1060, 1.1)),
        actors=[chipku(at=(480, 960), scale=0.5, smile=pick('c13', 0.2, 0.7, 3.6), brows=-0.4, look=(-0.3, 0.8)),
                gappu(at=(470, 1885), arms='chin', expr='curious', look=(-0.4, -0.6)),
                mili(at=(230, 1880), expr='happy', look=(0.6, -0.3))])
EP.shot('non_living', lines=['n9', 'd11'], pre=0.4, post=0.8, set='screen', talker='dabba', mode='eyes',
        eyes='droop', dim=ease(0, 0.55, 0.0, 1.4), cam=move((540, 960, 1.0), (540, 960, 1.1)), music='sad')
EP.shot('hug', lines=['m9', 'd12'], pre=0.4, post=1.0, **KB, sprout=1.0, music='finale',
        cam=move((680, 1520, 1.5), (700, 1480, 1.3)), sfx=[(at('d12', 0.1), 'ding')],
        actors=[dabba(at=(715, 1880), eyes=pick('d12', 'droop', 'happy'), dim=after('m9', 0.55, 0.0, 0.5, 1.0, end=True),
                      arms=pick('d12', 'down', 'hug'), look=(-0.6, -0.3)),
                mili(at=(525, 1872), arms='hug', expr=pick('d12', 'kind', 'joy'), look=(0.8, 0.2), turn=0.5, lean=0.08)])

# ================================================================ 5. wonder words
EP.shot('words', lines=['d13'], pre=0.4, post=1.4, set='screen', talker='dabba', mode=pick('d13', 'eyes', 'words', 1.0),
        words=lambda tl, d: min(3.0, max(0.0, (tl - T('d13', 1.0)) / max(EP.L['d13']['dur'] - 1.4, 1) * 3.0 + 0.3)),
        cam=fixed(540, 960, 1.0), music='playful',
        sfx=[(at('d13', 1.2), 'ding'), (lambda: T('d13', 1.2) + (EP.L['d13']['dur'] - 1.4) / 3, 'ding'),
             (lambda: T('d13', 1.2) + (EP.L['d13']['dur'] - 1.4) * 2 / 3, 'ding')])

# ================================================================ 6. try it at home
EP.shot('try', lines=['n11', 'm10', 'a2', 'g12'], pre=0.4, post=0.8, **KB, sprout=1.0, fade=True,
        cam=move((540, 1240, 1.05), (560, 1300, 1.12)), sfx=[(at('g12', 0.1), 'tada')],
        actors=[Actor('aai', 'stand', at=sq((880, 1872)), scale=1.08, hold=pick('a2', None, 'lemon'), arms=pick('a2', 'down', 'give'),
                      expr='kind', look=(-0.7, -0.1), turn=-0.3),
                dabba(at=(660, 1885), eyes='happy', look=(-0.5, -0.4)),
                gappu(at=(470, 1890), arms=pick('g12', 'down', 'cheer'), expr=pick('g12', 'curious', 'joy'), look=(0.6, -0.3),
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 6)) if tl > T('g12') else 0),
                mili(at=(230, 1880), arms='book', book=True, expr='happy', look=(0.6, 0.2))])

# ================================================================ 7. end card on the terrace
EP.shot('end', lines=['n10', 'c14'], pre=0.8, post=3.0, set='terrace', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[chipku(at=(250, 1480), scale=0.75, ang=0.0, smile=0.6, look=(0.4, 0.2))])


# ================================================================ big on-screen lists (rows appear as they are said)
EP.board(['sign1', 'run_up', 'moves_too', 'roll', 'direction', 'car', 'food', 'battery', 'breathe', 'grow', 'chappals',
          'sense', 'lights', 'change', 'clap', 'young'], 'Seven signs of life', [   # not in waste/chhee: the camera dives behind the fridge
    ('c4', 'move', '1. Move'),
    ('c5', 'food', '2. Need food'),
    ('c6', 'breathe', '3. Breathe'),
    ('c7', 'grow', '4. Grow'),
    ('c8a', 'sense', '5. Sense and respond'),
    ('c9', 'waste', '6. Get rid of waste'),
    ('c11', 'young', '7. Make young ones'),
])
EP.board(['tails'], 'A dry seed is...', [
    ('d10', 'alive', 'Alive, but resting'),
    ('d10', 'Water', 'Water wakes it up'),
])
EP.board(['try'], 'Try it at home!', [
    ('m10', 'Soak', 'Soak chana overnight'),
    ('m10', 'wet cloth', 'Put them on a wet cloth'),
    ('m10', 'Check', 'Check every morning'),
    ('m10', 'Draw', 'Draw it in your Why Diary'),
])
