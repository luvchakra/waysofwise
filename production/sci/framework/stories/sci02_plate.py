"""The Ways of Science, Season 1, Episode 2: Gappu's Rainbow Plate (food and nutrients, a balanced diet).
Script: production/sci/SEASON1.md (2026-12-18)."""
import math
from sci.engine import *
from sci.kit import *

EP = Episode(
    id='sci02', title="Gappu's Rainbow Plate", subtitle='The Ways of Science · Episode 2',
    nugget="How many colours can you munch today?",
    nugget_sub='Energy food, body-building food, protective food, a little fat, roughage and water.',
    source='', tod='morning', rain=False, seed=12, title_hold=2.4)   # shorter: the series intro now comes first
bind(EP)
school(EP, ("Class 6 Science · Curiosity", "Chapter 3: Mindful Eating: A Path to a Healthy Body"))
EP.poster_t = 6.0

EP.lines([
    # storybook narration (the founder, 2026-12-19: "add a narration throughout which makes it sound like a story")
    ('n1', 'narrator', "[kind]Sunday morning in Gulmohar Society. The kitchen smelled of ghee and sugar, and Gappu had a very big plan."),
    ('n2', 'narrator', "[curious]High up on the kitchen wall, behind the old tube light, somebody was listening."),
    ('n3', 'narrator', "[kind]So, one team at a time, the plate began to fill."),
    ('n4', 'narrator', "Dabba rolled a little closer. The plate needed one more helper."),
    ('n5', 'narrator', "[excited]Now Mili had an idea."),
    ('n6', 'narrator', "[joy]One by one, the bowls filled up. Yellow, green, white and brown. A rainbow, on a plate."),
    ('n7', 'narrator', "[smug]But Gappu was not ready to give up. He had a secret weapon. A packet of chips."),
    ('n8', 'narrator', "[curious]Gappu rubbed a chip on the paper, and held it up to the window."),
    ('n9', 'narrator', "[thinking]Everyone stared at the shiny patch, and thought very hard."),
    ('n10', 'narrator', "[kind]That afternoon, the kitchen became a little science lab."),
    # 1 cold open
    ('g1', 'gappu', "[excited]Aai! Today I want laddoo for breakfast, laddoo for lunch, and laddoo for dinner!"),
    ('a1', 'aai', "[kind]And what will your body do with all those laddoos, Gappu?"),
    ('g2', 'gappu', "[sure]Be happy!"),
    # cold-open cliffhanger (the founder, 2026-12-19: a sitcom-style setup that ends on a small cliffhanger, then the intro)
    ('d0', 'dabba', "[excited]Ding ding ding! Warning! Warning! Laddoo overload detected!"),
    ('g0', 'gappu', "[surprised]Laddoo... overload? Didi, what is going to happen to me?"),
    # 2 why
    ('m1', 'mili', "[curious]Question number two. Why can't we eat only our favourite food? [question]What does food even do inside us?"),
    # 3 wall's-eye view
    ('c1', 'chipku', "[joy]Arre! Somebody said food? Gappu, I eat only mosquitoes. Every single day."),
    ('g3', 'gappu', "[question]And you're fine?"),
    ('c2', 'chipku', "[sarcastic]I'm a gecko, beta. Don't copy my menu. [sure]A human body needs a whole team on the plate."),
    ('d1', 'dabba', "[neutral]Ding. Fact loaded. Food carries nutrients. Different foods carry different ones. Scanning Gappu's plate."),
    ('d2', 'dabba', "Laddoo. Carbohydrates and fat: lots. Energy: very high. Everything else: almost zero."),
    ('m2', 'mili', "[thinking]So a laddoo is just fuel. Like petrol. But a scooter needs more than petrol."),
    ('c3', 'chipku', "[sure]Team one: energy foods. Roti, rice, poha, potatoes. Carbohydrates. They keep you running."),
    ('g4', 'gappu', "[joy]I love running!"),
    ('c4', 'chipku', "Team two: body-building foods. Dal, milk, dahi, eggs, peanuts. Proteins. They help you grow, and fix you when you get hurt."),
    ('m3', 'mili', "[surprised]That's why Aai puts dal in everything!"),
    ('a2', 'aai', "[kind]Every single day."),
    ('c5', 'chipku', "Team three: protective foods. Fruits and vegetables. Vitamins and minerals. They help your body fight germs."),
    ('g5', 'gappu', "[disgusted]Even karela?"),
    ('c6', 'chipku', "[smug]Especially karela."),
    ('d3', 'dabba', "Also roughage, from whole grains and vegetables. It keeps food moving through you. And water. Lots of water."),
    ('g6', 'gappu', "[question]What about fat? Is fat bad?"),
    ('c7', 'chipku', "[kind]A little fat is part of the team. Ghee, oil, nuts. It gives energy. Too much is the problem."),
    ('m4', 'mili', "[excited]Then let's build Gappu a team plate!"),
    ('d4', 'dabba', "[joy]Ding! Roti. Dal. Sabzi. Dahi. One guava. Every team is here. This is a balanced diet."),
    ('g7', 'gappu', "[worried]Where is my laddoo?"),
    ('a3', 'aai', "[kind]After lunch. One."),
    # 4 the twist
    ('g8', 'gappu', "[sure]But chips are healthy! Chips are made of potato. Potato is team one!"),
    ('c8', 'chipku', "[smug]Let's ask a piece of paper. Rub a chip on it, and hold it up to the light."),
    ('g9', 'gappu', "[surprised]The paper went see-through!"),
    ('d5', 'dabba', "Fact loaded. A patch that lets light through means fat. That chip went swimming in oil."),
    ('m5', 'mili', "[thinking]So it's not just what a food is made of. It's also how it's cooked."),
    ('c9', 'chipku', "[sure]Boiled potato. Roasted potato. Fried chips. Same potato, three very different plates."),
    # 5 wonder words
    ('d6', 'dabba', "Wonder Words! Nutrients: the useful things in food. Balanced diet: food from every team, in the right amount. Roughage: the fibre that keeps your tummy moving."),
    # 6 try it at home
    ('m6', 'mili', "[excited]Try it at home! Rub a few foods on paper: a peanut, a cucumber slice, a chip. Hold it to the light. Which ones leave an oily patch? Write it in your Why Diary!"),
    ('a4', 'aai', "[kind]And wash your hands before you touch the roti."),
    ('g10', 'gappu', "[joy]Can the peanut be my test AND my snack?"),
    # 7 end
    ('c10', 'chipku', "[sure]A good plate is a rainbow, not a mountain. [kind]Stay curious. This was The Ways of Science."),
])

LADDOOS = ('laddoo', 'laddoo', 'laddoo')
TEAM = ('roti', 'dal', 'sabzi', 'dahi', 'guava')
T_ = dict(set='table')

# ================================================================ 1. cold open
EP.shot('laddoos', lines=['n1', 'g1', 'a1', 'g2'], pre=0.8, post=0.5, music='morning', **K, sfx=[(at('g2', end=True), 'tada')],
        cam=move((560, 1220, 1.0), (560, 1300, 1.06)),
        actors=[dabba(at=(690, 1880), eyes='happy', look=(-0.5, -0.3)),
                aai(at=(900, 1872), arms=pick('a1', 'hips', 'down'), look=(-0.8, -0.2)),
                gappu(at=(480, 1885), hold='laddoo', arms=pick('g2', 'up', 'cheer'), expr='joy', look=(0.6, -0.4),
                      jump=bounce(0.25, 6, 0, 2.0)),
                mili(at=(220, 1872), expr=pick('g2', 'curious', 'smug'), arms='hips', look=(0.6, -0.1))])

# cliffhanger (rule: setup -> GOOD cliffhanger -> intro): Dabba's alarm goes off, Gappu is worried
screen('alarm', ['d0'], mode='checks', music='none',
       checks=lambda tl, d: checks('WARNING: LADDOO OVERLOAD', [('Laddoo for breakfast', 'LOTS'), ('Laddoo for lunch', 'LOTS'),
                                                               ('Laddoo for dinner', 'LOTS')], k=min(3, tl * 1.8)),
       sfx=[(0.1, 'blip'), (0.35, 'blip'), (0.6, 'blip'), (1.0, 'ding')])
EP.shot('cliffhanger', lines=['g0'], pre=0.2, post=0.9, **K, sfx=[(at('g0', end=True), 'slide_down')],
        cam=move((540, 1420, 1.1), (520, 1460, 1.25)),
        actors=[dabba(look=(-0.5, -0.3)), gappu(at=(480, 1885), hold='laddoo', expr='shock', arms='up', look=(0.6, -0.4)),
                mili(at=(220, 1872), expr='curious', look=(0.6, -0.1))])
series_intro()

# ================================================================ 2. episode title, then why?
EP.shot('title', dur=4.3, music='intro', **K, cam=move((540, 1120, 1.0), (540, 1220, 1.08)),
        actors=[dabba(look=(-0.3, -0.4)), gappu(hold='laddoo', expr='happy', look=(0.2, -0.8)),
                mili(arms='book', book=True, expr='curious', look=(0.2, -0.8))])
diary('diary', 'm1', ("Q2. Why can't we eat", 'only laddoos?', 'What does food do?'), 'plate')

# ================================================================ 3. wall's-eye view
EP.shot('chipku_in', lines=['n2', 'c1'], pre=1.2, post=0.4, music='reveal', **K, sfx=[(0.3, 'tap'), (0.6, 'tap')],
        cam=move((860, 420, 2.0), ON_CH, 0, 1.4),
        actors=[Actor('chipku', 'wall', at=(860, 300), to=CH, move=(0.2, 1.2), scale=0.62, walk=ease(1, 0, 1.0, 1.3),
                      look=(0, 0.5), smile=0.7, brows=0.4)])
EP.shot('menu', lines=['g3', 'c2'], pre=0.2, post=0.4, **K, cam=move((560, 1200, 1.0), (620, 1000, 1.2)),
        actors=[chipku(smile=pick('c2', 0.4, 0.7, 2.0), brows=-0.3),
                dabba(look=(-0.4, -0.6)),
                gappu(at=(480, 1885), hold='laddoo', expr='curious', look=(0.4, -0.9)),
                mili(at=(220, 1872), expr='happy', look=(0.6, -0.9))])
screen('scan', ['d1', 'd2'], mode=pick('d1', 'eyes', 'checks', 3.0), music='playful',
       checks=lambda tl, d: checks('PLATE SCAN: LADDOO', [('Carbohydrates', 'LOTS'), ('Fat', 'LOTS'), ('Proteins', 0),
                                                         ('Vitamins', 0), ('Roughage', 0)],
                                   k=max(0, (tl - T('d2', 0.3)) * 1.6)),
       sfx=[(at('d1'), 'ding'), (at('d1', 3.0), 'blip')])
EP.shot('petrol', lines=['m2'], pre=0.2, post=0.3, **K, cam=move(KIDS, (420, 1460, 1.25)),
        actors=[dabba(at=(770, 1880), look=(-0.6, -0.1)), gappu(at=(560, 1885), hold='laddoo', expr='curious', look=(-0.6, -0.3), turn=-0.2),
                mili(arms='chin', expr='thinking', look=(0.5, -0.4))])

# ---- the three teams, built on the counter
EP.shot('team1', lines=['n3', 'c3', 'g4'], pre=0.2, post=0.3, **T_, music='teamwork', cam=fixed(*TABLE),
        props_back=[('thali', 540, 1200, 1.1, dict(items=('roti', 'rice'), k=lambda tl, d: smooth((tl - T('c3', 1.0)) / 1.0) * 2))],
        actors=[chipku_t(smile=0.7), gappu_t(arms=pick('g4', 'down', 'cheer'), expr=pick('g4', 'curious', 'joy'),
                                             jump=lambda tl, d: 0.25 * abs(math.sin(tl * 6)) if tl > T('g4') else 0)])
EP.shot('team2', lines=['c4', 'm3', 'a2'], pre=0.2, post=0.4, **T_, cam=fixed(*TABLE),
        props_back=[('thali', 540, 1200, 1.1, dict(items=('roti', 'rice', 'dal', 'dahi'),
                                                   k=lambda tl, d: 2 + smooth((tl - T('c4', 1.4)) / 1.0) * 2))],
        actors=[chipku_t(smile=0.6), mili_t(arms=pick('m3', 'down', 'point_r'), expr=pick('m3', 'curious', 'joy')),
                aai(at=(770, 2270), scale=1.3, look=(-0.6, 0.2), expr=pick('a2', 'kind', 'smug'))])
EP.shot('team3', lines=['c5', 'g5', 'c6'], pre=0.2, post=0.4, **T_, cam=fixed(*TABLE),
        sfx=[(at('g5', end=True), 'wahwah'), (at('c6', end=True), 'boing')],
        props_back=[('thali', 540, 1200, 1.1, dict(items=('roti', 'rice', 'dal', 'dahi', 'sabzi', 'guava'),
                                                   k=lambda tl, d: 4 + smooth((tl - T('c5', 1.2)) / 1.0) * 2))],
        actors=[chipku_t(smile=pick('c6', 0.5, 0.9), brows=pick('c6', 0.0, -0.4)),
                gappu_t(expr=pick('g5', 'curious', 'worried'), arms=pick('g5', 'down', 'cover_eyes'))])
EP.shot('roughage', lines=['n4', 'd3'], music='none', pre=0.2, post=0.4, **K, cam=fixed(*DAB),
        props_front=[('glass', 640, 1880, 0.9, dict(fill='#e8f4ff', level=0.8))],
        actors=[dabba(eyes='normal', look=(-0.6, -0.2), arms='up')])
EP.shot('fat', lines=['g6', 'c7'], pre=0.2, post=0.4, **K, cam=move((560, 1200, 1.0), (640, 1040, 1.2)),
        actors=[chipku(smile=0.6, brows=0.2), dabba(look=(-0.4, -0.6)),
                gappu(at=(480, 1885), expr='curious', arms='chin', look=(0.4, -0.9)),
                mili(at=(220, 1872), expr='curious', look=(0.6, -0.9))])
EP.shot('build', lines=['n5', 'm4'], sfx=[(at('m4'), 'slide_up')], pre=0.2, post=0.2, **K, cam=move(KIDS, (430, 1440, 1.25)),
        actors=[dabba(at=(770, 1880), eyes='happy'), gappu(at=(560, 1885), expr='worried', look=(-0.6, -0.3), turn=-0.2),
                mili(arms='up', expr='joy', look=(0.6, -0.3), jump=bounce(0.2, 6, 0, 1.2))])
EP.shot('plate_done', lines=['n6'], pre=0.3, post=0.6, **T_, music='triumph', cam=move((540, 1080, 1.15), (540, 1060, 1.25)), sfx=[(0.3, 'pop'), (0.8, 'pop'), (1.3, 'pop'), (1.8, 'pop'), (2.3, 'pop')],
        props_back=[('thali', 540, 1200, 1.1, dict(items=TEAM, k=lambda tl, d: min(5, tl * 2.1)))])
screen('balanced', ['d4'], mode=pick('d4', 'eyes', 'checks', 0.6), eyes='happy',
       checks=lambda tl, d: checks('TEAM PLATE', [('Energy: roti', 1), ('Body-building: dal, dahi', 1),
                                                  ('Protective: sabzi, guava', 1), ('Roughage + water', 1)],
                                   k=max(0, (tl - T('d4', 0.6)) * 1.3)),
       sfx=[(at('d4', 0.1), 'ding')])
EP.shot('one', lines=['g7', 'a3'], music='playful', sfx=[(at('g7', end=True), 'slide_down'), (at('a3', end=True), 'boing')], pre=0.2, post=0.6, **K, cam=move((620, 1400, 1.25), (680, 1440, 1.35)),
        actors=[aai(arms=pick('a3', 'down', 'point_up'), look=(-0.8, -0.1)),
                gappu(at=(600, 1885), expr=pick('a3', 'worried', 'happy'), look=(0.8, -0.4), arms=pick('a3', 'shrug', 'cheer'))])

# ================================================================ 4. the twist: the paper test
EP.shot('chips', lines=['n7', 'g8', 'c8'], pre=0.3, post=0.4, **T_, cam=fixed(*TABLE), music='twist',
        props_back=[('chips', 540, 1190, 1.2)],
        actors=[chipku_t(smile=pick('c8', 0.4, 0.8), brows=-0.4),
                gappu_t(hold='chip', arms='give', expr='proud', look=(-0.6, -0.2))])
EP.shot('rub', lines=['n8'], pre=0.3, post=0.5, **T_, cam=fixed(540, 1050, 1.3), sfx=[(0.1, 'tiptoe'), (0.4, 'chalk'), (1.1, 'chalk')],
        props_back=[('paper', 540, 1200, 1.4, dict(grease=lambda tl, d: smooth((tl - 0.3) / 1.6)))])
EP.shot('see_through', lines=['g9', 'd5'], pre=0.3, post=0.4, set='table', music='discovery', light=0.25, cam=fixed(540, 1000, 1.2),
        sfx=[(0.1, 'click'), (at('g9'), 'sparkle'), (at('d5'), 'ding')],
        props_back=[('paper', 540, 1200, 1.4, dict(grease=1.0, lit=1.0))],
        actors=[gappu_t(expr='shock', arms='up', look=(-0.6, -0.4))])
EP.shot('cooked', lines=['n9', 'm5', 'c9'], music='none', pre=0.2, post=0.5, **K, cam=move((480, 1200, 1.0), (560, 1000, 1.2)),
        actors=[chipku(smile=0.7), dabba(eyes='happy'),
                gappu(at=(480, 1885), expr='thinking', arms='chin', look=(0.4, -0.9)),
                mili(at=(220, 1872), expr='thinking', arms='chin', look=(0.6, -0.6))])

# ================================================================ 5-7
words('d6', [('NUTRIENTS', 'the useful things in food'), ('BALANCED DIET', 'food from every team, in the right amount'),
             ('ROUGHAGE', 'the fibre that keeps your tummy moving')])
EP.shot('try', lines=['n10', 'm6', 'a4', 'g10'], pre=0.4, post=0.8, **K, fade=True, music='home',
        sfx=[(at('g10', end=True), 'boing')],
        cam=move((540, 1240, 1.05), (560, 1300, 1.12)),
        actors=[aai(arms=pick('a4', 'down', 'point_up'), look=(-0.7, -0.1)),
                dabba(at=(660, 1885), eyes='happy', look=(-0.5, -0.4)),
                gappu(at=(470, 1890), arms=pick('g10', 'down', 'cheer'), expr=pick('g10', 'curious', 'joy'), look=(0.6, -0.3),
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 6)) if tl > T('g10') else 0),
                mili(at=(230, 1880), arms='book', book=True, expr='happy', look=(0.6, 0.2))])
end('c10')

# ================================================================ big on-screen lists (rows appear as they are said)
EP.board(['team1', 'team2', 'team3', 'roughage', 'fat'], 'Nutrients on the plate', [
    ('c3', 'Team one', 'Energy: carbohydrates'),
    ('c4', 'Team two', 'Body-building: proteins'),
    ('c5', 'Team three', 'Protective: vitamins'),
    ('d3', 'roughage', 'Roughage and water'),
    ('c7', 'A little fat', 'A little fat'),
])
EP.board(['see_through', 'cooked'], 'The paper test', [
    ('d5', 'lets light', 'See-through patch = fat'),
    ('c9', 'Boiled', 'Boiled potato: no oil'),
    ('c9', 'Roasted', 'Roasted: a little oil'),
    ('c9', 'Fried', 'Fried chips: lots of oil'),
])
EP.board(['try'], 'Try it at home!', [
    ('m6', 'Rub', 'Rub food on paper'),
    ('m6', 'Hold it', 'Hold it to the light'),
    ('m6', 'oily patch', 'Oily patch? Fat!'),
    ('m6', 'Why Diary', 'Write it in your Why Diary'),
])
