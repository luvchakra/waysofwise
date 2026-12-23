"""The Ways of Science, Advanced, Episode 9 (sci29): Why Does Diwali Keep Moving? (Moon phases and calendars)."""
from sci.engine import *
from sci.kit2 import *
from sci.kit2 import _shot

EP = Episode(
    id='sci29', title='Why Does Diwali Keep Moving?', subtitle='The Ways of Science · Advanced 9',
    nugget='Psst! Ask the Moon for the date.',
    nugget_sub='Twelve Moon months are about 11 days shorter than one year. So festivals move.',
    source='', tod='night', rain=False, seed=59, title_hold=2.4)
bind(EP)
school(EP, ('Class 8 Science · Curiosity', 'Chapter 11: Keeping Time with the Skies'))
EP.poster_t = 5.0

EP.lines([
    ('n1', 'narrator', "Gappu had a plan. He drew a big red circle on the calendar."),
    ('g1', 'gappu', "[proud]Last year's Diwali was here. So this year's Diwali is here too. Done!"),
    ('a1', 'aai', "[kind]Not this year, beta. It's on a different day."),
    ('g2', 'gappu', "[shock]Who MOVED Diwali?"),
    ('c0', 'chipku', "[curious]My birthday never moves. New Year never moves. But Diwali does. [smug]Hmm... it's following somebody. Look up."),
    ('m1', 'mili', "[curious]New question! Why does Diwali change its date?"),
    ('c1', 'chipku', "[joy]The Moon! Every night it looks a little different. New Moon. Half. Full. And back again."),
    ('d1', 'dabba', "From one new Moon to the next takes about twenty-nine and a half days."),
    ('x1', 'gappu', "But where does the rest of the Moon go? Does somebody eat it?"),
    ('x2', 'chipku', "[smug]No laddoo jokes, please. The Moon is a ball, and the Sun lights up one half of it. As it goes around us, we see a little more of the bright half, and then a little less."),
    ('x3', 'mili', "So it's always a whole Moon. We just can't see all of it!"),
    ('x4', 'dabba', "And it rises about fifty minutes later every day. Sometimes you can see it in the morning, on the way to school."),
    ('m2', 'mili', "That's almost a month! Is that where the word came from? Moon... month?"),
    ('c2', 'chipku', "[sure]Yes! Long before phones, people everywhere looked up, and counted by the Moon."),
    ('n2', 'narrator', "But there's a small problem. Shall we count together?"),
    ('d2', 'dabba', "Twelve Moon months make three hundred and fifty-four days. One trip around the Sun takes three hundred and sixty-five."),
    ('g3', 'gappu', "They don't match! Eleven days are missing!"),
    ('c3', 'chipku', "Diwali comes on the night of a new Moon. So each year, it slides about eleven days earlier."),
    ('m3', 'mili', "[worried]But then, one day, Diwali will be in the summer!"),
    ('c4', 'chipku', "[smug]Clever people thought of that. When the Moon falls too far behind, about every third year, they add one extra month."),
    ('g4', 'gappu', "[wonder]A whole bonus month?"),
    ('c5', 'chipku', "So Diwali jumps forward again, and always stays in autumn."),
    ('y1', 'dabba', "Many Indian calendars follow the Moon and the Sun together. They are called luni-solar calendars."),
    ('y2', 'gappu', "[smug]Luni-solar. That's my new favourite word."),
    ('x5', 'mili', "But some days never move. Makar Sankranti is almost always on the fourteenth of January. Why?"),
    ('x6', 'chipku', "[sure]Because that one follows the Sun, not the Moon. The Sun's calendar and our calendar agree."),
    ('x7', 'dabba', "Even they need help. The Earth takes six extra hours each year. So every fourth year, we add one day. The twenty-ninth of February."),
    ('x8', 'gappu', "[shock]Somebody born that day has a birthday only every four years? No cake for THREE YEARS?"),
    ('x9', 'aai', "[kind]I'm sure their mothers make them a cake anyway."),
    ('d3', 'dabba', "Eid follows the Moon only, with no extra month. So over the years, it visits every season."),
    ('n3', 'narrator', "Two ways of keeping time. One sky for everybody."),
    ('g5', 'gappu', "Aai, on Diwali night there's no Moon at all?"),
    ('a2', 'aai', "[kind]The darkest night of the month. That's why we light the lamps."),
    ('d4', 'dabba', "New Moon: the night we can't see the Moon. Lunar month: new Moon to new Moon. Solar year: one trip around the Sun."),
    ('m4', 'mili', "Draw the Moon every night for one month. When is it full? When does it hide? Then find it on your calendar."),
    ('n4', 'narrator', "[kind]On the darkest night, we don't wait for the Moon, my friend. We light one small lamp, and then another. You can be that lamp."),
    ('c6', 'chipku', "[sure]The Sun makes the year. The Moon makes the month."),
] + COMMON)

ST = ('moonless', 0, 0, 1.0)   # the painted Moon is hidden: this story places its own
kt('circle', ['n1', 'g1', 'a1', 'g2'], [aai(at=(825, 1872), arms='down', expr='kind', look=(-0.6, 0.0)), gappu(lambda tl, d: 'down' if tl < T('g1') else 'point_up' if tl < T('g2') else 'up', lambda tl, d: 'smug' if tl < T('g2') else 'shock', at=(545, 1885)),
                                        mili('down', 'happy', at=(280, 1872))], music='morning', sfx=[(at('g1', end=True), 'ting'), (at('g2', -0.1), 'boing')])
tr('cliffhanger', ['c0'], [ST, ('moon', 540, 700, 1.0, dict(phase=0.3))], [], base=NIGHT, music='none', post=0.9, cam=move((540, 1150, 1.0), (540, 900, 1.3)), sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_up')])
series_intro()
title([t_dabba(), t_gappu('chin', 'curious'), t_mili('book', 'curious', book=True)], base=NIGHT, props=[ST])
diary('diary', 'm1', ('Why does Diwali', 'change its date?'), 'diwali', sfx_n=2)
_shot('moons', ['c1', 'd1', 'm2', 'c2'], **SPACE, cam=fixed(540, 960, 1.0), props_back=[('moon_row', 490, 920, 1.0, dict(k=rise('c1', 0.6, 5.0, 0.0, 8.0)))], music='reveal', sfx=[(at('c1', 0.6), 'pop'), (at('c1', 2.2), 'pop'), (at('c1', 3.8), 'pop'), (at('c2', -0.1), 'ding')])
tr('eat', ['x1', 'x2', 'x3'], [ST, ('moon', 840, 620, 0.6, dict(phase=0.25))], [t_chipku(smile=0.8), t_gappu('chin', 'curious', x=560), t_mili(pick('x3', 'down', 'clap'), pick('x3', 'curious', 'joy'), x=280)], base=NIGHT, music='none')
tr('later', ['x4'], [ST, ('moon', lambda tl, d: 860 - 60 * tl / d, lambda tl, d: 760 - 140 * tl / d, 0.6, dict(phase=0.6))], [t_dabba('happy'), t_gappu('down', 'happy'), t_mili('down', 'happy')], base=NIGHT, sfx=[(at('x4', 0.1), 'ding')])
_shot('bars', ['n2', 'd2', 'g3', 'c3'], **SPACE, cam=fixed(540, 960, 1.0), props_back=[('year_bars', 500, 920, 0.95, dict(k=lambda tl, d: smooth((tl - T('d2')) / 5.0) + smooth((tl - T('g3', 0.9)) / 0.6)))], music='twist', sfx=[(at('g3', 0.9), 'slide_down')])
tr('bonus', ['m3', 'c4', 'g4', 'c5'], [ST, ('moon', 840, 620, 0.6, dict(phase=0.5))], [t_chipku(smile=0.8), t_gappu(pick('g4', 'down', 'up'), pick('g4', 'curious', 'joy'), x=560), t_mili(pick('c4', 'cover_eyes', 'down'), pick('c4', 'worried', 'curious'), x=280)], base=NIGHT,
   music='discovery', sfx=[(at('g4', -0.1), 'sparkle')])
tr('both', ['y1', 'y2'], [ST, ('moon', 840, 620, 0.6, dict(phase=0.5))], [t_dabba('happy'), t_gappu(pick('y2', 'down', 'hips'), pick('y2', 'curious', 'smug')), t_mili('down', 'happy')], base=NIGHT, music='none', sfx=[(at('y2', end=True), 'ting')])
screen('follow', ['x5', 'x6'], mode='checks', music='calm', checks=lambda tl, d: checks('WHO DO THEY FOLLOW?', [('Diwali', 'the Moon'), ('Eid', 'the Moon'), ('Makar Sankranti', 'the Sun')], k=(tl > 0.3) + (tl > 0.8) + (tl > T('x6', 0.6))), sfx=[(at('x6', 0.6), 'ding')])
kt('leap', ['x7', 'x8', 'x9'], [dabba(at=(225, 1880), look=(0.5, 0), eyes='happy'), aai(at=(825, 1872), arms='hips', expr='kind', look=(-0.6, 0.0)), gappu(pick('x8', 'chin', 'up'), pick('x8', 'curious', 'shock'), at=(530, 1885))], music='playful', sfx=[(at('x8', -0.1), 'boing'), (at('x9', end=True), 'sparkle')])
tr('eid', ['d3', 'n3'], [ST, ('moon', 540, 700, 0.9, dict(phase=0.08))], [t_dabba('happy'), t_gappu('down', 'happy'), t_mili('down', 'happy')], base=NIGHT, music='calm', sfx=[(at('d3'), 'ding')])
tr('lamps', ['g5', 'a2'], [ST], [aai(at=(850, 1790), scale=1.0, arms='down', expr='kind', look=(-0.6, 0)), t_gappu('chin', 'curious', x=560), t_mili('clap', 'joy', x=300)], base=NIGHT, music='home', post=1.2,
   props_front=[('diya', 180 + 180 * i, 1890, 0.62, dict(lit=(lambda i: lambda tl, d: smooth((tl - T('a2', 0.6 + 0.6 * i)) / 0.4))(i))) for i in range(5)], sfx=[(at('a2', 0.6), 'ting'), (at('a2', 1.8), 'ting'), (at('a2', 3.0), 'ting')])
wonder('d4', [('NEW MOON', "the night we can't see the Moon"), ('LUNAR MONTH', 'new Moon to new Moon'), ('SOLAR YEAR', 'one trip around the Sun')])
kt('try', ['zt', 'm4'], board=True, actors=kids(('cheer', 'joy'), ('book', 'happy'), 'happy'), music='playful', fade=True, post=0.8)
bye('n4', 'c6')
EP.board(['try'], 'Try it at home!', [('m4', 'Draw', 'Draw the Moon every night'), ('m4', 'full', 'When is it full?'), ('m4', 'hide', 'When does it hide?'), ('m4', 'calendar', 'Check your calendar')])
