"""The Ways of Science, Season 1, Episode 5: Where Did the Puddle Go? (evaporation, condensation, states of water).
Script: production/sci/SEASON1.md (2026-12-18)."""
import math
from sci.engine import *
from sci.kit import *

EP = Episode(
    id='sci05', title='Where Did the Puddle Go?', subtitle='The Ways of Science · Episode 5',
    nugget='Water never disappears. It just changes form.',
    nugget_sub='Solid ice, liquid water, invisible water vapour. Heating and cooling turn one into another.',
    source='', tod='morning', rain=False, seed=15)
bind(EP)
school(EP, ("Class 6 Science · Curiosity", "Chapter 8: A Journey through States of Water"))
EP.poster_t = 3.0

EP.lines([
    # 1 cold open
    ('g1', 'gappu', "[excited]A puddle! Dabba, my boat is ready. Paper boat race!"),
    ('d1', 'dabba', "[worried]Warning. I am cardboard. I will cheer from far away."),
    ('g2', 'gappu', "[shock]Didi! The puddle is gone! Somebody stole it!"),
    # 2 kyun
    ('m1', 'mili', "[curious]Question number five. Kyun did the puddle disappear? Where did all the water go?"),
    # 3 wall's-eye view
    ('g3', 'gappu', "[sure]Chipku drank it."),
    ('c1', 'chipku', "[sarcastic]A whole puddle? I'm eleven centimetres, beta. [sure]No. The sun did it."),
    ('c2', 'chipku', "The sun warmed the water. Tiny bits of it escaped into the air, as a gas you can't see. Water vapour."),
    ('d2', 'dabba', "Fact loaded. Liquid water turning into vapour is called evaporation."),
    ('m2', 'mili', "[thinking]Like wet clothes drying on the line!"),
    ('c3', 'chipku', "[sure]Exactly. And they dry faster when it's sunny, when it's windy, and when they're spread out wide."),
    ('g4', 'gappu', "[question]Can water go back the other way?"),
    ('c4', 'chipku', "[smug]Let's ask Aai's nimbu paani. Straight from the fridge."),
    ('g5', 'gappu', "[shock]The glass is leaking! It's crying!"),
    ('m3', 'mili', "[curious]But water can't get out through glass..."),
    ('d3', 'dabba', "Fact loaded. Water vapour in the air touches the cold glass, cools down, and turns back into tiny drops. This is condensation."),
    ('c5', 'chipku', "[sure]The water on the outside came from the air. Not from the glass."),
    ('g6', 'gappu', "[wonder]There's water in the air? I'm breathing water?"),
    ('c6', 'chipku', "[kind]A little bit. Invisible water."),
    ('m4', 'mili', "[excited]And ice is water too. Solid water!"),
    ('d4', 'dabba', "Three forms. Solid ice keeps its shape. Liquid water takes the shape of the cup. Vapour, a gas, spreads everywhere."),
    # 4 the twist
    ('g7', 'gappu', "[question]So where does the puddle water go? Into the sky forever?"),
    ('c7', 'chipku', "[wonder]Look up. High in the sky it's cold. The vapour cools into tiny drops. Millions of them together make..."),
    ('g8', 'gappu', "[joy]A cloud!"),
    ('c8', 'chipku', "[sure]And when the drops get big and heavy, they fall down as rain. Into puddles. For your boat."),
    ('m5', 'mili', "[wonder]So it goes round and round. The puddle came from a cloud, and it's going back to one."),
    ('d5', 'dabba', "Fact loaded. This is the water cycle. The water you drink may once have been in a dinosaur's puddle."),
    ('g9', 'gappu', "[disgusted]Chhee!"),
    # 5 wonder words
    ('d6', 'dabba', "Wonder Words! Evaporation: liquid water becoming vapour. Condensation: vapour becoming liquid water. Water cycle: water going from the Earth to the sky and back."),
    # 6 try it at home
    ('m6', 'mili', "[excited]Try it at home! Wet two hankies. Fold one up, and spread the other one flat, in the same sunny spot. Which dries first? Write your guess, then check, in your Kyun Diary!"),
    ('a1', 'aai', "[kind]And then put them both in the wash."),
    # 7 end
    ('c9', 'chipku', "[sure]Water never disappears. It just changes form. [kind]Stay curious. This was The Ways of Science."),
])

TR = dict(set='terrace', tod='morning', board=0.0)
PUD = (600, 1700)
TER_WIDE = (540, 1300, 1.0)
CH_P = (760, 1330)          # Chipku on the parapet


def gappu_r(**kw):
    kw.setdefault('look', (0.6, 0.2))
    return gappu(at=kw.pop('at', (360, 1800)), scale=kw.pop('scale', 1.0), **kw)


def mili_r(**kw):
    kw.setdefault('look', (0.6, 0.1))
    return mili(at=kw.pop('at', (170, 1790)), scale=kw.pop('scale', 1.0), **kw)


def chipku_p(**kw):
    kw.setdefault('look', (-0.3, 0.6))
    return chipku(at=kw.pop('at', CH_P), scale=kw.pop('scale', 0.5), ang=kw.pop('ang', 0.0), **kw)


# ================================================================ 1. cold open on the terrace after the rain
EP.shot('race', lines=['g1', 'd1'], pre=0.9, post=0.4, music='playful', **TR, cam=move(TER_WIDE, (560, 1380, 1.12)),
        props_back=[('puddle', PUD[0], PUD[1], 1.0, dict(k=1.0)), ('boat', 640, 1690, 1.0)],
        actors=[gappu_r(arms='cheer', expr='joy', jump=bounce(0.25, 6, 0, 2.0)),
                dabba(at=(960, 1770), scale=0.62, eyes=pick('d1', 'normal', 'wide'), look=(-0.6, 0.3))])
EP.shot('gone', lines=['g2'], pre=0.3, post=0.5, **TR, card='After lunch...', cam=move((540, 1400, 1.1), (560, 1500, 1.25)),
        sfx=[(0.3, 'whoosh')], props_back=[('sun', 860, 420, 1.2), ('puddle', PUD[0], PUD[1], 1.0, dict(k=0.0)), ('boat', 640, 1712, 1.0)],
        actors=[gappu_r(arms='up', expr='shock', look=(0.7, 0.5), jump=lambda tl, d: 0.2 if T('g2') < tl < T('g2', 0.5) else 0),
                mili_r(expr='curious', look=(0.8, 0.4))])

# ================================================================ 2. kyun?
diary('diary', 'm1', ('Q5. Kyun did the', 'puddle disappear?', 'Where did it go?'), 'puddle')
EP.shot('title', dur=6.8, music='intro', **TR, cam=move((540, 1220, 1.0), (540, 1300, 1.08)),
        props_back=[('sun', 860, 420, 1.2), ('puddle', PUD[0], PUD[1], 1.0, dict(k=0.0))],
        actors=[gappu_r(expr='curious', look=(0.6, 0.6)), mili_r(arms='book', book=True, expr='curious', look=(0.6, 0.6)),
                dabba(at=(900, 1780), scale=0.66, look=(-0.6, 0.3))])

# ================================================================ 3. wall's-eye view
EP.shot('drank', lines=['g3', 'c1'], pre=0.3, post=0.4, **TR, cam=move((560, 1450, 1.15), (700, 1400, 1.5)),
        props_back=[('sun', 860, 420, 1.2), ('puddle', PUD[0], PUD[1], 1.0, dict(k=0.0))],
        actors=[chipku_p(smile=pick('c1', 0.3, 0.7, 2.4), brows=pick('c1', 0.6, 0.0, 2.4)),
                gappu_r(arms='point_r', expr='sure', look=(0.8, -0.2)), mili_r(expr='smug')])
EP.shot('vapour', lines=['c2', 'd2'], pre=0.3, post=0.5, **TR, cam=move((600, 1300, 1.2), (600, 1250, 1.3)), music='calm',
        sfx=[(at('d2'), 'ding')],
        props_back=[('sun', 860, 420, 1.2),
                    ('puddle', PUD[0], PUD[1], 1.0, dict(k=lambda tl, d: 1 - smooth(tl / max(d, 1)))),
                    ('vapour', PUD[0], PUD[1] - 20, 1.4, dict(k=lambda tl, d: 1 - smooth((tl - d * 0.8) / (d * 0.2))))],
        actors=[chipku_p(smile=0.6)])
EP.shot('clothes', lines=['m2', 'c3'], pre=0.2, post=0.4, **TR, cam=move((540, 1150, 1.0), (540, 1100, 1.1)),
        props_back=[('sun', 860, 320, 1.2),
                    ('clothesline', 540, 900, 1.2, dict(wet_a=1.0, wet_b=lambda tl, d: 1 - smooth((tl - T('c3', 1.0)) / 3.0)))],
        actors=[chipku_p(smile=0.6), mili_r(arms='point_up', expr='joy', look=(0.6, -0.6))])

# ---- condensation: a cold glass on the counter
EP.shot('nimbu', lines=['g4', 'c4'], pre=0.3, post=0.3, set='table', cam=fixed(*TABLE),
        props_back=[('glass', 540, 1190, 1.3, dict(drops=0.0, ice=1.0))],
        actors=[chipku_t(smile=pick('c4', 0.4, 0.8)), gappu_t(expr='curious', arms='chin')])
EP.shot('sweat', lines=['g5', 'm3'], pre=1.8, post=0.4, set='table', cam=fixed(540, 1040, 1.6), sfx=[(1.0, 'tap')],
        props_back=[('glass', 540, 1190, 1.3, dict(drops=lambda tl, d: smooth(tl / 2.6), ice=1.0))],
        actors=[gappu_t(expr='shock', arms='up', look=(-0.6, -0.2)),
                mili_t(expr=pick('m3', 'curious', 'thinking'), arms='chin')])
screen('condense', ['d3'], mode=pick('d3', 'eyes', 'big', 3.0), big=('CONDENSATION', 'vapour to water', 'on anything cold'),
       sfx=[(at('d3', 3.0), 'ding')])
EP.shot('air_water', lines=['c5', 'g6', 'c6'], pre=0.2, post=0.4, **K, cam=move((480, 1200, 1.0), (560, 1040, 1.2)),
        actors=[chipku(smile=pick('c6', 0.6, 0.9)), dabba(look=(-0.4, -0.6)),
                gappu(at=(480, 1885), expr=pick('g6', 'curious', 'shock'), arms=pick('g6', 'down', 'cover_eyes'), look=(0.4, -0.9)),
                mili(at=(220, 1872), expr='happy', look=(0.6, -0.6))])
EP.shot('ice', lines=['m4'], pre=0.3, post=0.3, set='table', cam=fixed(*TABLE),
        props_back=[('ice_tray', 380, 1190, 1.0, dict(melt=lambda tl, d: 0.3 * smooth(tl / d))), ('glass', 760, 1190, 1.1, dict(drops=1.0))],
        actors=[mili_t(expr='joy', arms='up')])
screen('forms', ['d4'], mode='checks', music='playful',
       checks=lambda tl, d: checks('THREE FORMS OF WATER', [('Solid: ice', 'keeps its shape'), ('Liquid: water', 'takes the cup\'s shape'),
                                                            ('Gas: vapour', 'spreads everywhere')],
                                   k=max(0, (tl - T('d4', 0.6)) / 1.8)))

# ================================================================ 4. the twist: the water cycle
EP.shot('sky', lines=['g7', 'c7', 'g8'], pre=0.3, post=0.4, **TR, cam=move((540, 1300, 1.0), (540, 700, 1.0), 0, 6.0), music='reveal',
        props_back=[('sun', 860, 320, 1.2),
                    ('cloud', 400, 360, lambda tl, d: 0.2 + 1.0 * smooth((tl - T('c7', 2.0)) / 4.0)),
                    ('vapour', 600, 1200, 2.0, dict(k=0.6))],
        actors=[chipku_p(smile=0.6, look=(0, -0.6)), gappu_r(expr=pick('g8', 'curious', 'joy'), arms=pick('g8', 'down', 'point_up'), look=(0.2, -0.9)),
                mili_r(expr='curious', look=(0.3, -0.9))])
EP.shot('rain', lines=['c8', 'm5'], pre=0.3, post=0.5, **TR, cam=move((540, 1250, 1.0), (560, 1350, 1.1)), sfx=[(0.3, 'tap'), (1.4, 'tap')],
        tint=(0.85, 0.9, 1.0),
        props_back=[('cloud', 400, 330, 1.2, dict(dark=0.6)), ('cloud', 820, 420, 1.0, dict(dark=0.7)),
                    ('puddle', PUD[0], PUD[1], 1.0, dict(k=lambda tl, d: smooth(tl / d))), ('boat', 640, 1690, 1.0)],
        props_front=[('rain', 0, 0, 1.0, dict(k=lambda tl, d: 1 - smooth((tl - d + 1.5) / 1.5)))],
        actors=[gappu_r(arms='cheer', expr='joy', jump=bounce(0.2, 6)), mili_r(expr='happy', look=(0.6, -0.6))])
screen('cycle', ['d5', 'g9'], mode=pick('g9', 'checks', 'eyes'), eyes='happy',
       checks=lambda tl, d: checks('THE WATER CYCLE', [('1. The sun warms water', ''), ('2. Vapour rises', ''),
                                                       ('3. It cools into clouds', ''), ('4. It falls as rain', '')],
                                   k=max(0, tl / 0.9)))

# ================================================================ 5-7
words('d6', [('EVAPORATION', 'liquid water becoming vapour'), ('CONDENSATION', 'vapour becoming liquid water'),
             ('WATER CYCLE', 'water going from the Earth to the sky and back')])
EP.shot('try', lines=['m6', 'a1'], pre=0.4, post=0.8, **TR, fade=True, cam=move((540, 1250, 1.0), (560, 1300, 1.08)),
        props_back=[('sun', 860, 320, 1.2), ('clothesline', 540, 960, 1.1, dict(wet_a=1.0, wet_b=1.0))],
        actors=[aai(at=(880, 1790), scale=1.0, arms=pick('a1', 'down', 'point_up'), look=(-0.7, -0.1)),
                dabba(at=(660, 1800), scale=0.66, eyes='happy', look=(-0.5, -0.4)),
                gappu_r(at=(430, 1805), expr='happy', look=(0.6, -0.3)),
                mili_r(arms='book', book=True, expr='happy', look=(0.6, 0.2))])
end('c9')
