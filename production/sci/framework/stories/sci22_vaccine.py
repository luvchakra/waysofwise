"""The Ways of Science, Advanced, Episode 2 (sci22): Why Does a Vaccine Go Ouch? (immunity, vaccines, staying well)."""
from sci.engine import *
from sci.kit2 import *

EP = Episode(
    id='sci22', title='Why Does a Vaccine Go Ouch?', subtitle='The Ways of Science · Advanced 2',
    nugget='One small ouch. A thousand tiny guards.',
    nugget_sub='A vaccine shows your body what a germ looks like, so it can win before you fall ill.',
    source='', tod='morning', rain=False, seed=52, title_hold=2.4)
bind(EP)
school(EP, ('Class 8 Science · Curiosity', 'Chapter 3: Health: The Ultimate Treasure'))
EP.poster_t = 5.0

EP.lines([
    ('n1', 'narrator', "Today was vaccine day. And Gappu had disappeared."),
    ('m1', 'mili', "Gappu? [curious]Dabba, why do you have six fingers?"),
    ('d1', 'dabba', "I do not. The extra ones belong to the boy behind me."),
    ('g1', 'gappu', "[upset]I'm not going! I'm not even ill! Why should I get poked?"),
    ('c0', 'chipku', "[curious]That's a clever question, beta. Why give medicine to somebody who's well? [smug]Hmm... because it isn't medicine. It's a message."),
    ('m2', 'mili', "[curious]New question! What does a vaccine really do?"),
    ('c1', 'chipku', "Your body has guards. Millions of them. They swim in your blood, looking for trouble."),
    ('g2', 'gappu', "[wonder]I have an army?"),
    ('x1', 'dabba', "They are called white blood cells. Some catch germs. Some make tiny labels, called antibodies, that stick to a germ and shout, this one!"),
    ('x2', 'gappu', "[joy]Can I give them names? That one's Sharma ji."),
    ('x3', 'mili', "And your skin is the wall of the fort. So if you get a cut, wash it, and cover it!"),
    ('y1', 'gappu', "What about my nose? Does it have a guard too?"),
    ('y2', 'chipku', "[smug]Oh yes. Sticky snot catches dust and germs, and a sneeze throws them out. Achoo!"),
    ('y3', 'gappu', "[proud]My snot's a HERO!"),
    ('y4', 'dabba', "Please use a tissue, hero."),
    ('c2', 'chipku', "The best army. But when a brand new germ arrives, the guards don't know its face. They need days to learn. And in those days, you fall ill."),
    ('m3', 'mili', "What if somebody showed them a picture first?"),
    ('c3', 'chipku', "[joy]Arre wah! That IS a vaccine! It carries a weak germ, or just a tiny piece of one. It can't give you the illness. But the guards learn its face."),
    ('d2', 'dabba', "Guards trained. Badges ready."),
    ('n2', 'narrator', "So when the real germ comes, one day... watch what happens."),
    ('g3', 'gappu', "[joy]They got it! They remembered!"),
    ('c4', 'chipku', "[sure]They remember for years. Being ready like that is called immunity."),
    ('d3', 'dabba', "There was once a terrible illness called smallpox. Vaccines ended it, in the whole world."),
    ('g4', 'gappu', "The WHOLE world?"),
    ('x4', 'chipku', "It began long ago, with a doctor called Edward Jenner. He noticed that people who worked with cows, and caught a mild illness called cowpox, didn't get smallpox."),
    ('x5', 'mili', "The guards had already seen a cousin of the germ!"),
    ('x6', 'chipku', "[proud]Exactly. The word vaccine even comes from vacca. That's Latin for cow."),
    ('x7', 'gappu', "[wonder]Thank you, cows!"),
    ('a1', 'aai', "[kind]And guards need looking after. Good food, clean hands, playing outside, and sleep."),
    ('x8', 'mili', "Some germs travel in dirty water, some in a sneeze, and some with mosquitoes."),
    ('x9', 'gappu', "So I sneeze into my elbow, and I empty the water in the old bucket. [proud]I'm a guard too!"),
    ('x10', 'narrator', "That's right. When you stay well, you also keep your friends well, and your Nani, and the baby next door."),
    ('n3', 'narrator', "So Gappu went. He held Aai's hand. He looked at the ceiling. And..."),
    ('g5', 'gappu', "Ouch. [surprised]Oh. Is that all?"),
    ('m4', 'mili', "Your arm may feel sore, and you may feel warm for a day. That's the guards, practising!"),
    ('d4', 'dabba', "Germ: a tiny thing that can make you ill. Vaccine: a lesson for your body's guards. Immunity: being ready to fight a germ."),
    ('m5', 'mili', "Rub a little oil and haldi on your hands. Wash with water only. Then use soap, for twenty seconds. What changed?"),
    ('n4', 'narrator', "[kind]Being brave doesn't mean you're not scared, little one. It means you hold somebody's hand, and go anyway."),
    ('c5', 'chipku', "[sure]Learn the face first. Win the fight later."),
] + COMMON)

GX, GY = 480, 960
def army(**k):
    return [('guards', GX, GY, 0.92, k)]

kt('hiding', ['n1', 'm1', 'd1', 'g1'], [Actor('gappu', 'walk', at=(885, 1850), to=(490, 1885), move=(lambda: T('g1', -0.7), lambda: T('g1', -0.05)), scale=1.12, arms=pick('g1', 'down', 'fist'), expr='worried', look=(-0.4, -0.2)),
                                        dabba(eyes=pick('d1', 'wide', 'happy'), at=(740, 1885), look=(-0.6, -0.3)), mili(pick('g1', 'chin', 'hips'), 'curious', at=(235, 1872))],
   music='playful', sfx=[(at('d1', end=True), 'boing'), (at('g1', -0.6), 'footsteps')])
kt('cliffhanger', ['c0'], [], music='none', post=0.9, cam=move((700, 700, 1.4), (780, 470, 1.9)), sfx=[(0.1, 'tiptoe'), (at('c0', end=True), 'slide_up')])
series_intro()
title(kids(('cover_eyes', 'worried'), ('book', 'curious')))
diary('diary', 'm2', ('What does a vaccine', 'really do?'), 'vaccine', sfx_n=2)
xr('guards', ['c1', 'g2'], [('guards', 640, GY, 1.0, dict(germs=0))], music='reveal', sfx=[(at('g2', end=True), 'slide_up')])
xr('names', ['x1', 'x2'], [('guards', 640, GY, 1.0, dict(germs=0, badge=lambda tl, d: smooth((tl - T('x2', 1.4)) / 0.6)))], music='none', sfx=[(at('x2', 1.4), 'pop')])
kt('wall', ['x3'], kids(('down', 'happy'), ('point_up', 'happy'), 'happy'), music='playful')
kt('nose', ['y1', 'y2', 'y3', 'y4'], kids((pick('y3', 'chin', 'hips'), pick('y3', 'curious', 'proud')), ('down', 'happy'), 'happy', chip=True), chip=True, music='none', sfx=[(at('y2', end=True), 'boing'), (at('y4', end=True), 'wahwah')])
xr('strangers', ['c2', 'm3'], army(k=0.0), music='twist', sfx=[(at('c2', 2.2), 'slide_down')])
xr('picture', ['c3', 'd2'], [('syringe', 490, 640, 0.75, dict(k=rise('c3', 1.4, 2.0))), ('guards', GX, 1080, 0.72, dict(weak=1.0, badge=lambda tl, d: smooth((tl - T('c3', -1.4, end=True)) / 0.8)))],
   music='teamwork', cam=fixed(540, 960, 1.0), sfx=[(at('c3', -1.4, end=True), 'sparkle'), (at('d2', end=True), 'ding')])
xr('win', ['n2', 'g3', 'c4'], army(badge=1.0, k=lambda tl, d: smooth((tl - T('n2', -1.0, end=True)) / 1.6)), music='triumph', sfx=[(at('n2', -1.0, end=True), 'whoosh'), (at('g3', -0.1), 'tada')])
kt('world', ['zf', 'd3', 'g4'], kids((pick('g4', 'chin', 'up'), pick('g4', 'curious', 'shock')), ('down', 'happy'), 'happy'), music='none', sfx=[(at('g4', -0.1), 'boing')])
kt('cows', ['x4', 'x5', 'x6', 'x7'], kids((pick('x7', 'chin', 'cheer'), pick('x7', 'curious', 'joy')), (pick('x5', 'down', 'clap'), pick('x5', 'curious', 'joy')), 'happy', chip=True), chip=True, music='discovery', sfx=[(at('x7', end=True), 'tada')])
kt('care', ['a1'], [aai(at=(825, 1872), arms='hips', expr='kind', look=(-0.6, 0.0)), gappu('down', 'curious', at=(545, 1885)), mili('down', 'happy', at=(280, 1872))], board=True)
screen('travel', ['x8'], mode='checks', music='none', checks=lambda tl, d: checks('HOW GERMS TRAVEL', [('Dirty water', None), ('A sneeze', None), ('Mosquitoes', None)], k=min(3, 0.4 + 3 * tl / d)), sfx=[(0.8, 'ding'), (at('x8', end=True), 'ding')])
kt('guard_too', ['x9', 'x10'], kids(('hips', 'proud'), ('clap', 'happy'), 'happy'), music='home', sfx=[(at('x9', end=True), 'sparkle')])
kt('ouch', ['n3', 'g5', 'm4'], [aai(at=(825, 1872), arms='down', expr='kind', look=(-0.6, 0.1)), gappu(pick('g5', 'down', 'shrug', 0.8), pick('g5', 'worried', 'joy', 0.8), at=(560, 1885), look=(0.1, -0.6)), mili('clap', 'joy', at=(290, 1872))],
   music='calm', sfx=[(at('g5'), 'ting'), (at('g5', end=True), 'sparkle')])
wonder('d4', [('GERM', 'a tiny thing that can make you ill'), ('VACCINE', "a lesson for your body's guards"), ('IMMUNITY', 'being ready to fight a germ')])
kt('try', ['zt', 'm5'], board=True, actors=kids(('cheer', 'joy'), ('book', 'happy'), 'happy'), music='home', fade=True, post=0.8)
bye('n4', 'c5')
EP.board(['care'], 'Help your guards', [('a1', 'Good food', 'Good food'), ('a1', 'clean', 'Clean hands'), ('a1', 'playing', 'Playing outside'), ('a1', 'sleep', 'Lots of sleep')])
EP.board(['try'], 'Try it at home!', [('m5', 'oil', 'Oil and haldi on hands'), ('m5', 'water only', 'Wash with only water'), ('m5', 'soap', 'Now soap, 20 seconds'), ('m5', 'What changed', 'What changed?')])
