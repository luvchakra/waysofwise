"""The Ways of Science, Season 1, Episode 10: Is the Moon Following Us? (the Moon, its phases, stars and the Pole Star).
Season 1 finale. Script: production/sci/SEASON1.md (2026-12-18)."""
import math
from sci.engine import *
from sci.kit import *

EP = Episode(
    id='sci10', title='Is the Moon Following Us?', subtitle='The Ways of Science · Episode 10',
    nugget="The Moon doesn't shine. It borrows light from the Sun.",
    nugget_sub='Its shape seems to change because we see more or less of its sunny side.',
    source='', tod='morning', rain=False, seed=20)
bind(EP)
school(EP, ("Class 6 Science · Curiosity", "Chapter 12: Beyond Earth"))
EP.season_thanks = 'Thank you for asking Kyun with Mili, Gappu, Chipku and Dabba.'
EP.season_next = 'Stay curious. See you in Season {n}.'
EP.poster_t = 14.0

EP.lines([
    # 1 cold open
    ('d1', 'dabba', "[scared]Power cut! Switching to torch mode."),
    ('a1', 'aai', "[kind]Let's all go up to the terrace till the light comes back. It's cooler up there."),
    ('g1', 'gappu', "[wonder]Didi, look! The Moon! It followed our car all the way from the market yesterday. Every time we turned, it was still there!"),
    # 2 kyun
    ('m1', 'mili', "[curious]Question number ten. The last question of the season! Kyun does the Moon follow us?"),
    # 3 wall's-eye view
    ('c1', 'chipku', "[joy]Arre! Power cut, terrace, Moon. Perfect for science. Gappu, look at the water tank. Now look at the Moon. And walk."),
    ('g2', 'gappu', "[surprised]The tank slid behind me. But the Moon stayed in the same place!"),
    ('c2', 'chipku', "[sure]Things close to you seem to slide past. Things very, very far away seem to stay still. The Moon is about three lakh eighty-four thousand kilometres away."),
    ('d2', 'dabba', "Fact loaded. Driving to the Moon at car speed would take about half a year. No toilet breaks."),
    ('g3', 'gappu', "[disappointed]So it isn't following me."),
    ('c3', 'chipku', "[kind]It's just too far away to get left behind."),
    ('m2', 'mili', "[thinking]And why does it look like a squashed roti tonight? Last week it was a thin banana!"),
    ('c4', 'chipku', "[smug]Dabba, torch. You're the Sun. Gappu, you are the Earth. Mili, hold up a laddoo. That's the Moon."),
    ('g4', 'gappu', "[joy]I'm the Earth!"),
    ('c5', 'chipku', "[sure]The Moon makes no light of its own. The Sun lights up one half of it. Always half. Now, Mili, walk the Moon around the Earth."),
    ('m3', 'mili', "When the laddoo is behind Gappu, away from the torch, he sees the whole bright face."),
    ('d3', 'dabba', "Full moon. Purnima."),
    ('m4', 'mili', "And when it's between Gappu and the torch, he sees only the dark side."),
    ('d4', 'dabba', "New moon. Amavasya."),
    ('g5', 'gappu', "[wonder]And in between, a little slice! A banana moon!"),
    ('c6', 'chipku', "[sure]The Moon never really changes shape. We just see more or less of its sunny side. These are the phases of the Moon."),
    # 4 the twist
    ('m5', 'mili', "[wonder]And the stars? Are they far away too?"),
    ('c7', 'chipku', "[wonder]Much, much farther. Every star is a sun. Some are even bigger than our Sun, but they're so far away, they look like tiny dots."),
    ('d5', 'dabba', "Fact loaded. Our Sun is a star too. The star nearest to us."),
    ('c8', 'chipku', "Join the dots, and you get pictures. See those seven bright stars? The Saptarishi. Follow the two stars at the end of the pot, upwards, and you reach Dhruv Tara. The Pole Star. It always sits in the north."),
    ('g6', 'gappu', "[excited]Like the magnet in Dabba's toolbox! It points north too!"),
    ('m6', 'mili', "[proud]Gappu remembered science!"),
    # 5 wonder words
    ('d6', 'dabba', "Wonder Words! Phases of the Moon: the changing shapes of the bright part we see. Star: a huge ball of hot gas that makes its own light. Constellation: a group of stars that makes a picture in the sky."),
    # 6 try it at home
    ('m7', 'mili', "[excited]Try it at home! Look at the Moon every night for a month, and draw its shape in your Kyun Diary. Can you guess when the next full moon will be?"),
    ('a2', 'aai', "[kind]Lights are back! Everybody downstairs. Gappu, your laddoo is waiting."),
    ('g7', 'gappu', "[joy]The Moon laddoo!"),
    # 7 end
    ('c9', 'chipku', "[sure]The Moon doesn't shine. It borrows light from the Sun. [kind]Stay curious. This was The Ways of Science."),
])

NIGHT = dict(set='terrace', tod='night', board=0.0)
MOON_PH = 0.38                       # a waxing gibbous moon in the evening sky
MOON_XY = (700, 260)              # over the sky's own night moon, so there is only one
SKY = [('stars', 0, 0, 1.0), ('moon', MOON_XY[0], MOON_XY[1], 1.0, dict(phase=MOON_PH))]
TANK = ('water_tank', 230, 1430, 1.0)
DARK = dict(set='kitchen', bowl=False, light=0.0, tod='night')


def n_kid(name, x, **kw):
    kw.setdefault('look', (0.5, -0.4))
    fn = {'mili': mili, 'gappu': gappu}[name]
    return fn(at=(x, kw.pop('y', 1800)), scale=kw.pop('scale', 1.0), **kw)


def chipku_n(**kw):
    kw.setdefault('look', (-0.3, 0.4))
    return chipku(at=kw.pop('at', (980, 1330)), scale=kw.pop('scale', 0.5), ang=0.0, **kw)


# ================================================================ 1. cold open: power cut
EP.shot('powercut', lines=['d1'], pre=1.2, post=0.3, music='tension', **DARK, cam=fixed(*DAB),
        sfx=[(0.5, 'click'), (at('d1', 0.5, end=True), 'blip')],
        props_front=[('torch_beam', 760, 1640, 0.9, dict(ang=math.pi + 0.15, k=lambda tl, d: smooth((tl - T('d1', 0.4, end=True)) / 0.2)))],
        actors=[dabba(eyes=lambda tl, d: 'wide' if tl > 0.5 else 'normal', look=(-0.4, -0.3))])
EP.shot('upstairs', lines=['a1'], pre=0.2, post=0.4, **DARK, cam=move((560, 1300, 1.05), (560, 1260, 1.1)),
        props_front=[('torch_beam', 760, 1640, 0.8, dict(ang=math.pi + 0.3))],
        actors=[aai(arms='point_up', look=(-0.7, -0.4)), dabba(at=(760, 1885), eyes='normal', look=(-0.4, -0.3)),
                gappu(at=(470, 1890), expr='worried', look=(0.6, -0.3)), mili(at=(230, 1880), expr='curious', look=(0.6, -0.3))])
EP.shot('moon', lines=['g1'], pre=0.8, post=0.4, **NIGHT, cam=move((540, 1200, 1.0), (620, 900, 1.05)), music='calm',
        props_back=SKY + [TANK],
        actors=[n_kid('gappu', 520, arms='point_up', expr='joy', look=(0.6, -0.9), jump=bounce(0.15, 6, 0, 1.4)),
                n_kid('mili', 300, expr='curious', look=(0.7, -0.9)),
                aai(at=(860, 1790), scale=1.0, look=(-0.3, -0.7), expr='kind'),
                dabba(at=(700, 1800), scale=0.62, look=(0.4, -0.7))])

# ================================================================ 2. kyun?
diary('diary', 'm1', ('Q10. Kyun does the', 'Moon follow us?'), 'moon', sfx_n=2)
EP.shot('title', dur=6.8, music='intro', **NIGHT, cam=move((540, 1220, 1.0), (540, 1300, 1.08)),
        props_back=SKY + [TANK],
        actors=[n_kid('mili', 340, arms='book', book=True, expr='curious', look=(0.6, -0.9)),
                n_kid('gappu', 560, expr='curious', look=(0.6, -0.9)), dabba(at=(760, 1800), scale=0.62, look=(0.4, -0.7))])

# ================================================================ 3. near things slide, far things stay
EP.shot('walk', lines=['c1', 'g2'], pre=0.3, post=0.4, **NIGHT, cam=move((540, 1200, 1.0), (540, 1200, 1.0)),
        props_back=SKY + [TANK],
        actors=[chipku_n(smile=0.7),
                Actor('gappu', 'walk', at=(380, 1800), to=(820, 1800), move=(lambda: T('c1', 0.2, end=True), lambda: T('g2')),
                      scale=1.0, arms='down', expr=pick('g2', 'curious', 'shock'), look=(0.6, -0.8), turn=0.3)])
EP.shot('far', lines=['c2', 'd2'], pre=0.3, post=0.4, **NIGHT, cam=move((900, 1250, 1.8), MOON_XY + (1.6,), 0, 3.0),
        props_back=SKY + [TANK], sfx=[(at('d2'), 'ding')],
        actors=[chipku_n(smile=0.6)])
EP.shot('not_me', lines=['g3', 'c3'], pre=0.2, post=0.5, **NIGHT, cam=move((700, 1450, 1.3), (760, 1430, 1.4)),
        props_back=SKY,
        actors=[chipku_n(smile=pick('c3', 0.3, 0.8)),
                n_kid('gappu', 680, arms='shrug', expr=pick('c3', 'worried', 'happy'), look=(0.6, -0.3))])

# ---- the phases, acted out with a torch and a laddoo
EP.shot('shape', lines=['m2', 'c4', 'g4'], pre=0.3, post=0.3, **NIGHT, cam=move((540, 1200, 1.0), (540, 1300, 1.1)),
        props_back=SKY,
        props_front=[('torch_beam', 900, 1540, 1.0, dict(ang=math.pi + 0.05, k=lambda tl, d: smooth((tl - T('c4', 1.2)) / 0.3)))],
        actors=[chipku_n(smile=0.8),
                dabba(at=(930, 1800), scale=0.62, eyes='happy', look=(-0.6, -0.2)),
                n_kid('gappu', 560, arms=pick('g4', 'down', 'cheer'), expr=pick('g4', 'curious', 'joy'), look=(0.2, -0.4)),
                n_kid('mili', 260, arms=pick('c4', 'chin', 'give', 4.0), hold=pick('c4', None, 'moon_laddoo', 4.0), expr='curious', look=(0.6, -0.3))])
EP.shot('half', lines=['c5'], pre=0.3, post=0.4, set='nightsky', tod='night', roofs=0, stars=0.6, cam=fixed(540, 960, 1.0),
        props_front=[('torch_beam', 1080, 960, 1.2, dict(ang=math.pi)), ('lit_ball', 540, 960, 4.0, dict(light_from=0.0))])


def phase(tl, d):
    if tl < T('m3', 2.0):
        return 0.5 * smooth(tl / 2.0) + 0.38 * (1 - smooth(tl / 2.0))
    if tl < T('m4', 2.0):
        return 0.5
    if tl < T('g5'):
        return lerp(0.5, 1.0, smooth((tl - T('m4', 2.0)) / 1.2)) % 1.0
    return lerp(0.0, 0.2, smooth((tl - T('g5')) / 1.0)) if tl < T('c6') else (0.2 + (tl - T('c6')) * 0.12) % 1.0


EP.shot('phases', lines=['m3', 'd3', 'm4', 'd4', 'g5', 'c6'], pre=0.3, post=0.6, gap=0.4, set='nightsky', tod='night', roofs=1,
        moon=phase, moon_xy=(540, 760), moon_r=260, cam=fixed(540, 960, 1.0), music='reveal',
        sfx=[(at('d3'), 'ding'), (at('d4'), 'ding')])

# ================================================================ 4. the twist: stars and the Pole Star
EP.shot('stars', lines=['m5', 'c7', 'd5'], pre=0.3, post=0.4, set='nightsky', tod='night', moon=MOON_PH, moon_xy=(900, 1250), moon_r=80,
        cam=move((540, 900, 1.0), (540, 800, 1.1)), sfx=[(at('d5'), 'ding')])
EP.shot('saptarishi', lines=['c8'], pre=0.3, post=0.8, set='nightsky', tod='night', moon=MOON_PH, moon_xy=(900, 1250), moon_r=80,
        dipper=lambda tl, d: smooth((tl - T('c8', 2.4)) / 1.2), pole=lambda tl, d: smooth((tl - T('c8', 6.4)) / 2.0),
        cam=move((520, 600, 1.15), (560, 500, 1.2)), sfx=[(at('c8', 2.4), 'ting'), (at('c8', 7.0), 'ting')])
EP.shot('north', lines=['g6', 'm6'], pre=0.2, post=0.6, **NIGHT, cam=move((480, 1350, 1.2), (500, 1380, 1.3)),
        props_back=SKY,
        actors=[n_kid('gappu', 560, arms='point_up', expr='joy', look=(0.4, -0.9), jump=bounce(0.2, 6, 0, 1.5)),
                n_kid('mili', 330, arms=pick('m6', 'down', 'cheer'), expr='proud', look=(0.7, -0.3))])

# ================================================================ 5-7
words('d6', [('PHASES OF THE MOON', 'the changing shapes of the bright part we see'),
             ('STAR', 'a huge ball of hot gas that makes its own light'),
             ('CONSTELLATION', 'a group of stars that makes a picture in the sky')])
EP.shot('try', lines=['m7', 'a2', 'g7'], pre=0.4, post=0.8, **NIGHT, fade=True, cam=move((540, 1250, 1.0), (560, 1300, 1.08)),
        props_back=SKY + [TANK], sfx=[(at('a2', -0.3), 'click')],
        actors=[aai(at=(880, 1790), scale=1.0, arms=pick('a2', 'down', 'point_r'), look=(-0.7, -0.1)),
                dabba(at=(680, 1800), scale=0.62, eyes='happy', look=(-0.5, -0.4)),
                n_kid('gappu', 480, arms=pick('g7', 'down', 'cheer'), expr='joy', look=(0.6, -0.3),
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 6)) if tl > T('g7') else 0),
                n_kid('mili', 260, arms='book', book=True, expr='happy', look=(0.6, 0.2))])
end('c9')
