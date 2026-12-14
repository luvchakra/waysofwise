"""The Ways of English, Season 1, Episode 1: All Aboard the Sentence Express (what makes a sentence).
Script: /mnt/project-files/waysofwise-english/s1e01-all-aboard-the-sentence-express.md (Kunal: "render episode 1", 2026-12-14)."""
import math
from eng.engine import *

EP = Episode(
    id='eng01', title='All Aboard the Sentence Express', subtitle='The Ways of English · Episode 1',
    nugget="A sentence is a train of words: engine in front, guard's van at the back.",
    nugget_sub="Words in an order that makes sense. A capital letter at the start. A full stop at the end.",
    source='', tod='morning', rain=False, seed=21,
    # Checked 2026-12-14: neither book has a chapter on capital letters and full stops; sentence writing runs
    # through the lessons' "Let us write" exercises, so the card names the skill, not a chapter.
    quotes=[("Class 1 English · Mridang", "Let us write: simple sentences"),
            ("Class 3 English · Santoor", "Writing: making simple sentences")])
EP.source_head = 'Find this in your school books'
EP.syllabus = True
EP.season_thanks = 'Thank you for riding the Sentence Express with Rumi, Bittu and Myna Ma’am.'

EP.lines([
    # 1 cold open
    ('b1', 'bittu', "[excited]Attention please! Bittu will now read the notice! [proud]In his announcer voice!"),
    ('b2', 'bittu', "[excited]The nine fifteen train is late please wait in the reading room tea is free goats are not allowed on the platform thank you..."),
    ('a1', 'aunty', "[question]\"The train is late please\"? \"Wait in the reading room tea\"? [worried]Where am I supposed to sit? In the tea?"),
    ('r1', 'rumi', "[surprised]Bittu, look! All the little dots are gone!"),
    # 2 attention please
    ('b3', 'bittu', "[announce]Attention please! Today's question is arriving on platform number one!"),
    ('r2', 'rumi', "[curious]What makes a sentence a sentence? [question]And why do those tiny dots matter so much?"),
    # 3 word by word
    ('m1', 'myna', "[sarcastic]Ahem! AHEM! \"Wait in the reading room tea\"? [teacher]Not on my platform!"),
    ('b4', 'bittu', "[scared]Didi! The bird is talking!"),
    ('m2', 'myna', "[proud]I am a hill myna, young man. We copy voices. I simply copied the best one: Miss Pereira, who ran that Reading Room for forty years. [smug]I have read every book on that shelf. Twice."),
    ('r3', 'rumi', "[joy]Myna Ma'am! Can you help us fix the notice?"),
    ('m3', 'myna', "[sure]First, let's understand it. [teacher]Ahem! Chalo, word by word!"),
    ('m4', 'myna', "[teacher]A sentence is like a train. Bittu, bring your toy train."),
    ('m5', 'myna', "[teacher]First rule. A sentence must make complete sense. Flippy?"),
    ('m6', 'myna', "[question]Is that a sentence?"),
    ('r4', 'rumi', "[thinking]The reading room... what? It doesn't tell us anything yet."),
    ('m7', 'myna', "[sure]Exactly. It's a train with no destination. Add some words."),
    ('b5', 'bittu', "[joy]Now I know something! The reading room is open!"),
    ('m8', 'myna', "[teacher]Second rule. The words must go in the right order. Flippy, shuffle!"),
    ('b6', 'bittu', "[neutral]Late. Train. The. Is. [question]Is Flippy talking backwards?"),
    ('r5', 'rumi', "[excited]Wait, I can fix it! [sure]The... train... is... late."),
    ('m9', 'myna', "[joy]Splendid! Coaches in the right order, so the train makes sense."),
    ('m10', 'myna', "[teacher]Third rule. Every sentence starts with a capital letter. That's the engine. Big and strong, at the front."),
    ('r6', 'rumi', "[curious]And the little dot at the end?"),
    ('m11', 'myna', "[sure]The full stop. That's the guard's van. It tells the reader: this sentence is finished, take a breath."),
    ('n1', 'nanu', "[sure]And no train leaves my station without a guard's van."),
    ('b7', 'bittu', "[surprised]So when Chompu ate the full stops..."),
    ('r7', 'rumi', "[excited]...all the trains crashed into each other!"),
    ('m12a', 'myna', "[kind]Some trains end with a different van. A question ends with a question mark."),
    ('m12b', 'myna', "[excited]And a big feeling ends with an exclamation mark!"),
    ('b8', 'bittu', "[sure]The nine fifteen train is late. Please wait in the reading room. Tea is free. Goats are not allowed on the platform."),
    ('a2', 'aunty', "[joy]Oh! The tea is free! Not the room!"),
    ('r8', 'rumi', "[joy]Ooh, new word! \"Sentence.\" Into the wallet!"),
    # 4 the twist
    ('n2', 'nanu', "[kind]Your first real announcement, Bittu. Full stops and all."),
    ('b9', 'bittu', "[announce]Attention please. The nine fifteen train has arrived. It is going to Hilltop."),
    ('b10', 'bittu', "[excited]...and the driver is my friend and the engine is blue and I had a paratha for breakfast and also my tooth is a little bit loose and..."),
    ('n3', 'nanu', "[shock]FULL STOP, Bittu!"),
    ('b11', 'bittu', "[surprised]...Oh."),
    ('m13', 'myna', "[sarcastic]You see? Even announcers need a guard's van."),
    # 5 ticket words
    ('tw1', 'myna', "[teacher]Ticket Words! Sentence: a group of words that makes complete sense."),
    ('tw2', 'myna', "[teacher]Capital letter: the big letter at the start of a sentence. The engine."),
    ('tw3', 'myna', "[teacher]Full stop: the dot at the end that says this sentence is finished. The guard's van."),
    # 6 try it at home
    ('r9', 'rumi', "[excited]Write five words on five slips of paper, like my, cat, is, very and sleepy. Mix them up, then line them up into a sentence train on the floor. [joy]Don't forget a capital letter engine and a full stop guard's van!"),
    ('b12', 'bittu', "[joy]And read it out in your announcer voice!"),
    ('n4', 'nanu', "[sarcastic]And keep your goat away from the full stops."),
    # 7 end
    ('m14a', 'myna', "[sure]A sentence is a train of words: engine in front, guard's van at the back."),
    ('m14b', 'myna', "[kind]Mind your words, and your words will mind you. [sure]This was The Ways of English."),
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


def ramp(t0, t1):
    return lambda tl, d: smooth((tl - t0) / max(t1 - t0, 1e-3))


# ---- places on the platform
RUMI_AT, BITTU_AT, AUNTY_AT, NANU_AT = (270, 1872), (540, 1885), (800, 1850), (330, 1860)
GOAT_AT = (1075, 1610)          # Chompu at the notice board, facing it
FLIP_TOP = (930, 514)           # Myna Ma'am perched on top of Flippy
TOWER = (250, 578)              # her ledge on the clock tower
P = dict(set='platform', tod='morning')
KIDS = (430, 1450, 1.35)
FLIP_CU = (800, 690, 1.95)      # Flippy close-up
NOTICE_CU = (820, 1360, 2.3)
TOY = (190, 1905, 0.62)          # toy train on the platform floor
TOY_CU = (520, 1760, 1.55)


def rumi(arms='down', expr='neutral', look=(0.5, -0.2), at=RUMI_AT, **kw):
    return Actor('rumi', 'stand', at=at, scale=kw.pop('scale', 1.12), arms=arms, expr=expr, look=look, **kw)


def bittu(arms='down', expr='neutral', look=(-0.4, -0.3), at=BITTU_AT, **kw):
    return Actor('bittu', 'stand', at=at, scale=kw.pop('scale', 1.15), arms=arms, expr=expr, look=look, **kw)


def aunty(arms='down', expr='neutral', look=(-0.5, -0.1), at=AUNTY_AT, **kw):
    return Actor('aunty', 'stand', at=at, scale=kw.pop('scale', 1.0), arms=arms, expr=expr, look=look, **kw)


def nanu(arms='down', expr='kind', look=(0.5, -0.1), at=NANU_AT, **kw):
    return Actor('nanu', 'stand', at=at, scale=kw.pop('scale', 1.0), arms=arms, expr=expr, look=look, **kw)


def myna(at=FLIP_TOP, scale=0.55, **kw):
    return Actor('myna', 'sit', at=at, scale=scale, **kw)


def chompu(at=GOAT_AT, scale=0.78, face=-1, **kw):
    return Actor('chompu', 'stand', at=at, scale=scale, face=face, **kw)


SUITCASE = ('suitcase', 975, 1858, 0.78)


def toy(words=('the', 'train', 'is', 'late'), **k):
    return ('toy_train', TOY[0], TOY[1], TOY[2], dict(words=words, coaches=k.pop('coaches', 4), **k))


ROW = lambda *r: tuple(r)

# ================================================================ 1. cold open
EP.shot('open', dur=7.0, **P, music='calm', flip=ROW('9:15  HILLTOP', 'DELAYED'), flip_mood='delayed',
        cam=move((540, 1060, 1.0), (640, 1300, 1.2)), sfx=[(0.3, 'birds'), (2.5, 'birds')],
        actors=[Actor('nanu', 'walk', at=(820, 1800), to=(-200, 1800), move=(0.6, 4.6), scale=1.0, hold='flag_green',
                      arms=((0.12, 0.08), (0.3, -0.6)), expr='kind', look=(-0.6, 0)),
                Actor('chompu', 'walk', at=(1350, 1640), to=GOAT_AT, move=(3.6, 6.4), scale=0.78)])
EP.shot('nibble', dur=4.2, **P, notice_dots=lambda tl, d: tl < 1.6, cam=move(NOTICE_CU, (840, 1380, 2.5)),
        flip=ROW('9:15  HILLTOP', 'DELAYED'), flip_mood='delayed',
        sfx=[(0.3, 'chew'), (1.6, 'chew'), (3.0, 'chew')],
        actors=[chompu(chew=1.0, head_down=-0.1, paper=lambda tl, d: 0.5 if tl > 1.6 else 0.0, eye=0.6)])
EP.shot('bittu_reads', lines=['b1', 'b2'], pre=0.4, post=0.6, **P, notice_dots=False, music='playful',
        flip=ROW('9:15  HILLTOP', 'DELAYED'), flip_mood='delayed',
        cam=move((560, 1380, 1.15), (560, 1430, 1.3)), sfx=[(0.1, 'toot')],
        props_front=[SUITCASE],
        actors=[chompu(chew=1.0, paper=0.4, eye=0.6),
                rumi(arms='down', expr='curious', look=(0.7, -0.3)),
                bittu(arms=pick('b2', 'point_up', 'down'), hold='whistle', expr=pick('b2', 'proud', 'tense'),
                      look=(0.7, -0.6), turn=0.3,
                      lean=lambda tl, d: 0.08 * math.sin(tl * 7) * smooth((tl - T('b2', -1.5, end=True)) / 1.0),
                      sweat=after('b2', 0, 1, -2.0, 1.0, end=True)),
                aunty(arms='hips', expr='worried', look=(-0.2, -0.6))])
EP.shot('aunty_tea', lines=['a1'], pre=0.3, post=0.5, **P, notice_dots=False,
        cam=move((780, 1420, 1.45), (800, 1440, 1.6)), props_front=[SUITCASE],
        actors=[chompu(chew=1.0, paper=0.4, eye=0.6),
                bittu(hold='whistle', expr='tense', look=(0.6, -0.4)),
                aunty(arms=pick('a1', 'shrug', 'fan', 2.5), wave=1.0, expr=pick('a1', 'curious', 'worried', 2.5),
                      look=(-0.3, -0.5), turn=-0.2)])
EP.shot('dots_gone', lines=['r1'], pre=0.3, post=1.4, **P, notice_dots=False,
        cam=move((760, 1450, 1.35), (900, 1420, 1.7)), sfx=[(at('r1', 0.4, end=True), 'bleat')],
        actors=[chompu(chew=lambda tl, d: 0.0 if tl > T('r1', 0.3, end=True) else 1.0, paper=0.3,
                       bleat=lambda tl, d: 0.9 if T('r1', 0.4, end=True) < tl < T('r1', 1.2, end=True) else 0.0,
                       eye=0.7, look=(1, 0)),
                rumi(at=(560, 1872), arms='point_r', expr='shock', look=(0.9, -0.6), turn=0.4),
                bittu(at=(330, 1885), hold='whistle', expr='shock', look=(0.9, -0.4))])

# ================================================================ 2. attention please
EP.shot('question', lines=['b3', 'r2'], pre=0.4, post=0.8, **P, notice_dots=False, music='reveal',
        flip=ROW('TODAY\'S QUESTION', 'PLATFORM 1'), flip_k=ramp(0.2, 1.6), sfx=[(0.1, 'toot'), (0.2, 'flap')],
        cam=move((640, 1330, 1.12), (560, 1380, 1.22)),
        actors=[bittu(at=(820, 1512), scale=1.0, hold='whistle', arms=pick('r2', 'point_up', 'hips'), expr='proud',
                      look=(-0.6, -0.2), jump=lambda tl, d: 0.25 * abs(math.sin(tl * 5)) if tl < 1.2 else 0),
                rumi(at=(420, 1872), arms=pick('r2', 'down', 'chin'), hold='wallet', expr=pick('r2', 'happy', 'curious'),
                     look=(0.4, -0.6), tilt=0.05)])
EP.shot('title', dur=7.0, **P, notice_dots=False, music='intro', flip=ROW('SENTENCE', 'EXPRESS'),
        flip_k=ramp(0.6, 2.4), sfx=[(0.6, 'flap')], cam=move((540, 1000, 1.0), (540, 1060, 1.06)),
        actors=[rumi(at=(300, 1872), hold='wallet', expr='curious', look=(0.6, -0.8)),
                bittu(at=(560, 1885), hold='whistle', expr='curious', look=(0.5, -0.8)),
                myna(at=TOWER, look=(0.5, 0.3))])

# ================================================================ 3. word by word
EP.shot('myna_lands', lines=['m1'], pre=1.6, post=0.4, **P, notice_dots=False, music='playful',
        flip=ROW('SENTENCE', 'EXPRESS'), cam=move((620, 860, 1.05), (800, 700, 1.4)),
        actors=[Actor('myna', 'fly', at=TOWER, to=FLIP_TOP, move=(0.1, 1.4), scale=0.55,
                      flap=lambda tl, d: 1.0 if tl < 1.45 else 0.0, wing_up=pick('m1', 0.0, 0.7, 2.2))])
EP.shot('bird_talks', lines=['b4'], pre=0.2, post=0.4, **P, notice_dots=False, cam=fixed(*KIDS),
        actors=[rumi(expr='shock', look=(0.6, -0.9)),
                bittu(arms='cover_eyes', expr='shock', look=(0.6, -0.9), jump=ease(0, 0.4, 0.1, 0.4)),
                myna(look=(-0.6, 0.6))])
EP.shot('myna_intro', sub='low', lines=['m2'], pre=0.3, post=0.6, **P, notice_dots=False, flip=ROW('SENTENCE', 'EXPRESS'),
        cam=move((880, 560, 2.2), (900, 540, 2.45)),
        actors=[myna(specs=after('m2', 0, 1, 5.5, 0.6), bow=pick('m2', 0.0, 0.3, 0.1),
                     wing_up=lambda tl, d: 0.6 if T('m2', 1.2) < tl < T('m2', 6.0) else 0.0, look=(-0.5, 0.4))])
EP.shot('help', lines=['r3', 'm3'], pre=0.3, post=0.6, **P, notice_dots=False, flip=ROW('SENTENCE', 'EXPRESS'),
        cam=move((620, 1180, 1.05), (640, 1120, 1.12)),
        actors=[rumi(arms=pick('m3', 'pray', 'cheer'), wave=1.0, expr='joy', look=(0.7, -0.9)),
                bittu(hold='whistle', expr='curious', look=(0.6, -0.9)),
                myna(wing_up=pick('m3', 0.0, 0.8, 1.2), look=(-0.7, 0.7), specs=1.0)])
EP.shot('flippy_se', sub='low', dur=3.2, **P, notice_dots=False, flip=ROW('ALL ABOARD THE', 'SENTENCE', 'EXPRESS'),
        flip_k=ramp(0.2, 1.8), sfx=[(0.2, 'flap')], cam=move(FLIP_CU, (800, 680, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6))])
EP.shot('toy_train', lines=['m4'], pre=0.3, post=1.6, **P, notice_dots=False,
        flip=ROW('ALL ABOARD THE', 'SENTENCE', 'EXPRESS'), cam=move((540, 1420, 1.1), TOY_CU),
        sfx=[(at('m4', 0.4, end=True), 'toot')],
        props_front=[toy(words=('', '', '', ''), van_dot=False,
                         show=lambda tl, d: 1 if tl > T('m4', 0.3, end=True) else 0)],
        actors=[rumi(expr='happy', look=(0.5, 0.3)),
                bittu(at=(760, 1885), arms=pick('m4', 'down', 'give', 0.2, end=True), expr='joy', look=(-0.6, 0.5))])

# -- rule 1: complete sense
EP.shot('rule1', sub='low', lines=['m5', 'm6'], pre=0.3, post=0.6, **P, notice_dots=False,
        flip=pick('m5', ROW('ALL ABOARD THE', 'SENTENCE', 'EXPRESS'), ROW('THE READING', 'ROOM'), 0.0, end=True),
        flip_k=lambda tl, d: 1.0 if tl < T('m5', 0.1, end=True) else smooth((tl - T('m5', 0.1, end=True)) / 1.2), flip_head='RULE 1',
        sfx=[(at('m5', 0.1, end=True), 'flap')], cam=move(FLIP_CU, (800, 700, 2.05)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m5', 0.0, 0.7, 0.5))])
EP.shot('no_sense', lines=['r4'], pre=0.3, post=0.5, **P, notice_dots=False, flip=ROW('THE READING', 'ROOM'),
        flip_head='RULE 1', cam=move(KIDS, (420, 1440, 1.45)),
        actors=[rumi(arms='chin', expr='thinking', look=(0.6, -0.9), tilt=0.06),
                bittu(hold='whistle', arms='shrug', expr='curious', look=(0.6, -0.9))])
EP.shot('add_words', lines=['m7', 'b5'], pre=0.3, post=0.6, **P, notice_dots=False,
        flip=pick('m7', ROW('THE READING', 'ROOM'), ROW('THE READING', 'ROOM', 'IS OPEN'), 0.2, end=True),
        flip_k=lambda tl, d: 1.0 if tl < T('m7', 0.2, end=True) else smooth((tl - T('m7', 0.2, end=True)) / 1.0),
        flip_head='RULE 1', sfx=[(at('m7', 0.2, end=True), 'flap'), (at('b5', 0.1), 'ting')],
        cam=move((720, 900, 1.15), (640, 1050, 1.05)),
        actors=[rumi(expr='happy', look=(0.6, -0.9)),
                bittu(hold='whistle', arms=pick('b5', 'down', 'cheer'), wave=1.0, expr=pick('b5', 'curious', 'joy'),
                      look=(0.6, -0.9), jump=lambda tl, d: 0.3 * abs(math.sin(tl * 5)) if tl > T('b5') else 0),
                myna(specs=1.0, look=(-0.7, 0.7))])

# -- rule 2: order
EP.shot('rule2', sub='low', lines=['m8'], pre=0.3, post=1.2, **P, notice_dots=False,
        flip=pick('m8', ROW('THE READING', 'ROOM', 'IS OPEN'), ROW('LATE TRAIN', 'THE IS'), -0.2, end=True),
        flip_k=lambda tl, d: 1.0 if tl < T('m8', -0.2, end=True) else smooth((tl - T('m8', -0.2, end=True)) / 1.2), flip_head='RULE 2', flip_wobble=1.0,
        sfx=[(at('m8', -0.2, end=True), 'flap')], cam=move(FLIP_CU, (800, 700, 2.0)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.6)])
EP.shot('backwards', lines=['b6'], pre=0.3, post=0.5, **P, notice_dots=False, flip=ROW('LATE TRAIN', 'THE IS'),
        flip_head='RULE 2', cam=move((640, 1200, 1.1), (600, 1300, 1.25)),
        actors=[rumi(expr='curious', look=(0.6, -0.9)),
                bittu(arms=pick('b6', 'down', 'shrug', 2.8), expr=pick('b6', 'tense', 'curious', 2.8), look=(0.6, -0.9),
                      tilt=lambda tl, d: 0.1 * math.sin(tl * 4) if tl < T('b6', 2.8) else 0.08)])
CARDS = lambda tl, d: [smooth((tl - T('r5', 1.6 + 0.9 * i)) / 0.3) for i in range(4)]
EP.shot('fix_order', lines=['r5', 'm9'], pre=0.3, post=0.6, **P, notice_dots=False, flip=ROW('LATE TRAIN', 'THE IS'),
        cam=move((480, 1600, 1.3), TOY_CU),
        sfx=[(at('r5', 1.6 + 0.9 * i), 'click') for i in range(4)] + [(at('m9', 0.1), 'ting')],
        props_front=[toy(shown=CARDS, van_dot=False)],
        actors=[rumi(at=(240, 1700), scale=1.0, arms='give', expr='joy', look=(0.6, 0.6)),
                bittu(at=(860, 1885), hold='whistle', expr='curious', look=(-0.7, 0.4))])

# -- rule 3: capital letter, the engine
EP.shot('capital', lines=['m10'], pre=0.3, post=1.0, **P, notice_dots=False, flip=ROW('LATE TRAIN', 'THE IS'),
        cam=move(TOY_CU, (440, 1780, 1.75)),
        sfx=[(at('m10', 2.2), 'flap'), (at('m10', 2.3), 'click')],
        props_front=[toy(words=pick('m10', ('the', 'train', 'is', 'late'), ('The', 'train', 'is', 'late'), 2.3),
                         engine_word=lambda tl, d: ('T', smooth((tl - T('m10', 2.3)) / 0.3)) if tl > T('m10', 2.3) else None,
                         van_dot=False, bounce=lambda tl, d: 1.0 if T('m10', 2.3) < tl < T('m10', 2.9) else 0.0)],
        actors=[myna(at=(980, 1660), scale=0.5, specs=1.0, look=(-0.6, 0.6), wing_up=0.6)])
EP.shot('fullstop', lines=['r6', 'm11'], pre=0.3, post=0.8, **P, notice_dots=False, flip=ROW('LATE TRAIN', 'THE IS'),
        cam=move((620, 1760, 1.6), (720, 1780, 1.8)),
        sfx=[(at('m11', 0.5), 'pop')],
        props_front=[toy(words=('The', 'train', 'is', 'late'), engine_word='T',
                         van_dot=lambda tl, d: tl > T('m11', 0.5))],
        actors=[rumi(at=(330, 1700), scale=1.0, arms='point_r', expr='curious', look=(0.6, 0.6)),
                myna(at=(1010, 1660), scale=0.5, specs=1.0, look=(-0.6, 0.6), wing_up=pick('m11', 0.0, 0.7, 0.4))])
EP.shot('nanu_van', lines=['n1'], pre=0.2, post=0.4, **P, notice_dots=False, flip=ROW('THE TRAIN', 'IS LATE.'),
        cam=move((540, 1360, 1.15), (560, 1340, 1.2)),
        actors=[Actor('nanu', 'walk', at=(-150, 1880), to=(1250, 1880), move=(0.0, 5.0), scale=1.05, hold='flag_green',
                      arms=((0.12, 0.08), (0.3, -0.6)), expr='proud', look=(0.6, 0)),
                rumi(at=(330, 1700), scale=1.0, expr='happy', look=(0.4, 0.2)),
                bittu(at=(860, 1700), scale=1.0, hold='whistle', expr='happy', look=(-0.4, 0.2))])
EP.shot('crash', lines=['b7', 'r7'], pre=0.3, post=0.8, **P, notice_dots=False, flip=ROW('THE TRAIN', 'IS LATE.'),
        cam=move((520, 1720, 1.4), (520, 1760, 1.55), shake=lambda tl, d: 0.8 if T('r7', 0.4) < tl < T('r7', 1.6) else 0),
        sfx=[(at('r7', 0.5), 'thud'), (at('r7', 0.9), 'boing')],
        props_front=[toy(words=('The', 'train', 'is', 'late'), engine_word='T', van_dot=False,
                         bounce=lambda tl, d: 3.0 if T('r7', 0.4) < tl < T('r7', 1.8) else 0.0)],
        actors=[bittu(at=(860, 1885), hold='whistle', arms=pick('b7', 'down', 'chin'), expr='thinking', look=(-0.7, 0.4)),
                rumi(at=(240, 1700), scale=1.0, arms=pick('r7', 'down', 'up'), expr=pick('r7', 'curious', 'shock'),
                     look=(0.6, 0.6))])
EP.shot('other_vans', sub='low', lines=['m12a', 'm12b'], pre=0.3, post=0.8, **P, notice_dots=False,
        flip=pick('m12b', ROW('IS THE TRAIN', 'LATE?'), ROW('THE TRAIN', 'IS HERE!'), 0.0),
        flip_k=lambda tl, d: smooth((tl - (T('m12a', 1.8) if tl < T('m12b') else T('m12b', 0.1))) / 1.0) if tl > T('m12a', 1.8) else 0.0,
        flip_head='OTHER VANS', sfx=[(at('m12a', 1.8), 'flap'), (at('m12b', 0.1), 'flap')],
        cam=move(FLIP_CU, (800, 700, 2.0)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=pick('m12b', 0.3, 1.0), flap=pick('m12b', 0.0, 0.3))])
EP.shot('fix_notice', dur=3.4, **P, notice_dots=lambda tl, d: tl > 1.8, cam=move(NOTICE_CU, (800, 1350, 2.4)),
        sfx=[(0.4, 'chalk'), (1.8, 'ting')],
        actors=[rumi(at=(650, 1872), arms='point_up', expr='happy', look=(0.6, -0.9), turn=0.5)])
EP.shot('reread', lines=['b8'], pre=0.3, post=0.6, **P, notice_dots=True, music='calm',
        notice_hi=lambda tl, d: min(3, int(max(0, tl - T('b8')) / max(EP.L['b8']['dur'] / 4, 0.1))),
        cam=move((640, 1420, 1.2), (700, 1400, 1.3)), props_front=[SUITCASE],
        actors=[bittu(at=(470, 1885), hold='whistle', expr='proud', look=(0.8, -0.7), turn=0.3),
                rumi(at=(240, 1872), expr='happy', look=(0.6, -0.4)),
                aunty(expr='curious', look=(-0.3, -0.6))])
EP.shot('tea_free', lines=['a2', 'r8'], pre=0.3, post=0.9, **P, notice_dots=True,
        cam=move((620, 1440, 1.2), (480, 1460, 1.3)), props_front=[SUITCASE],
        sfx=[(at('r8', 1.2), 'pop'), (at('r8', 1.4), 'ting')],
        actors=[aunty(arms=pick('a2', 'cheer', 'hips', 0.0, end=True), wave=1.0, expr='joy', look=(-0.5, -0.4),
                      jump=lambda tl, d: 0.2 * abs(math.sin(tl * 4)) if tl < T('a2', 0.0, end=True) else 0),
                bittu(at=(470, 1885), hold='whistle', expr='happy', look=(0.6, -0.3)),
                rumi(at=(240, 1872), hold='wallet', arms=pick('r8', 'down', 'give', 1.0), expr='joy', look=(0.5, 0.2))])

# ================================================================ 4. the twist
TRAIN = dict(train_x=lambda tl, d: lerp(1300, 420, smooth(min(tl / 4.6, 1.0))), train_moving=lambda tl, d: 1.0 - smooth(tl / 4.6))
EP.shot('train_in', dur=5.6, **P, notice_dots=True, **TRAIN, music='playful', flip=ROW('9:15  HILLTOP', 'ARRIVING'),
        flip_mood='on_time', flip_k=ramp(0.4, 1.8),
        sfx=[(0.0, 'chug'), (0.4, 'flap'), (2.2, 'horn'), (4.8, 'whistle')],
        cam=move((640, 1150, 1.0), (560, 1250, 1.1)),
        actors=[rumi(at=(240, 1872), hold='wallet', expr='joy', look=(0.6, -0.4)),
                bittu(at=(470, 1885), hold='whistle', expr='joy', arms='cheer', wave=1.0, look=(0.6, -0.4),
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 5))),
                nanu(at=(780, 1860), hold='flag_green', arms=((0.12, 0.08), (2.3, 0.2)), expr='proud', look=(0.4, -0.2))])
TRAIN_IN = dict(train_x=420, train_moving=0.0, flip=ROW('9:15  HILLTOP', 'ARRIVED'), flip_mood='on_time')
EP.shot('first_card', lines=['n2'], pre=0.3, post=0.5, **P, notice_dots=True, **TRAIN_IN,
        cam=move((620, 1400, 1.25), (640, 1420, 1.35)),
        actors=[bittu(at=(470, 1885), arms=pick('n2', 'down', 'give', 1.6), hold=pick('n2', 'whistle', 'notice', 1.6),
                      expr='joy', look=(0.7, -0.6), turn=0.3),
                nanu(at=(760, 1860), arms='give', expr='kind', look=(-0.7, 0.3), turn=-0.3)])
EP.shot('announce', lines=['b9'], pre=0.3, post=0.3, **P, notice_dots=True, **TRAIN_IN,
        cam=move((540, 1380, 1.2), (520, 1420, 1.35)),
        actors=[bittu(at=(470, 1885), arms='book', hold='notice', expr='proud', look=(0.0, 0.2)),
                nanu(at=(760, 1860), expr='proud', look=(-0.7, 0.2)),
                Actor('chompu', 'walk', at=(1250, 1880), to=(660, 1880), move=(0.8, 5.0), scale=0.7, face=-1)])
EP.shot('nibble2', dur=2.4, **P, notice_dots=True, **TRAIN_IN, cam=fixed(560, 1560, 2.0),
        sfx=[(0.5, 'chew'), (1.4, 'pop')],
        actors=[bittu(at=(470, 1885), arms='book', hold='notice', expr='proud', look=(0.0, 0.2)),
                chompu(at=(660, 1880), scale=0.7, chew=1.0, head_down=-0.3, paper=ease(0, 0.3, 0.6, 1.2))])
EP.shot('run_on', lines=['b10'], pre=0.1, post=0.1, **P, notice_dots=True, **TRAIN_IN,
        cam=move((520, 1400, 1.2), (480, 1320, 1.75)),
        actors=[bittu(at=(470, 1885), arms='book', hold='notice', expr='happy', look=(0.0, 0.2),
                      lean=lambda tl, d: 0.06 * math.sin(tl * 6), sweat=after('b10', 0, 1, -2.0, 1.0, end=True)),
                chompu(at=(660, 1880), scale=0.7, chew=1.0, paper=0.3)])
EP.shot('full_stop', lines=['n3', 'b11'], pre=0.0, post=0.4, **P, notice_dots=True, **TRAIN_IN,
        cam=move((620, 1400, 1.3), (600, 1420, 1.2), shake=lambda tl, d: 0.7 if tl < 1.3 else 0),
        sfx=[(0.0, 'whistle')],
        actors=[nanu(at=(860, 1860), hold='flag_red', arms=((0.12, 0.08), (2.6, 0.2)), expr='angry', look=(-0.8, 0.2),
                     turn=-0.4),
                bittu(at=(470, 1885), arms='book', hold='notice', expr=pick('b11', 'shock', 'worried'), look=(0.8, -0.3),
                      jump=ease(0, 0.5, 0.05, 0.3)),
                chompu(at=(660, 1880), scale=0.7, chew=1.0, paper=0.3)])
EP.shot('need_van', lines=['m13'], pre=0.3, post=1.4, **P, notice_dots=True, **TRAIN_IN,
        cam=move((820, 760, 1.4), (880, 620, 1.7)), sfx=[(at('m13', 0.5, end=True), 'bleat')],
        actors=[myna(specs=1.0, look=(-0.6, 0.6), wing_up=0.5),
                chompu(at=(660, 1880), scale=0.7, bleat=lambda tl, d: 0.9 if T('m13', 0.5, end=True) < tl < T('m13', 1.3, end=True) else 0.0)])

# ================================================================ 5. ticket words
TW = lambda tl, d: (ROW('SENTENCE') if tl < T('tw2') else ROW('CAPITAL', 'LETTER') if tl < T('tw3') else ROW('FULL STOP'))
TWK = lambda tl, d: smooth((tl - (T('tw1', 1.0) if tl < T('tw2') else T('tw2', 0.1) if tl < T('tw3') else T('tw3', 0.1))) / 0.9)
EP.shot('ticket_words', sub='low', lines=['tw1', 'tw2', 'tw3'], pre=0.4, post=1.0, **P, notice_dots=True, **dict(TRAIN_IN, flip=TW),
        flip_k=TWK, flip_head='TICKET WORDS', music='wise', fade=True,
        sfx=[(at('tw1', 1.0), 'flap'), (at('tw2', 0.1), 'flap'), (at('tw3', 0.1), 'flap')],
        cam=move(FLIP_CU, (800, 700, 2.0)),
        actors=[myna(specs=1.0, look=(0, 0.6), wing_up=0.4)])

# ================================================================ 6. try it at home
EP.shot('at_home', lines=['r9', 'b12', 'n4'], pre=0.4, post=1.2, **P, notice_dots=True, music='playful',
        cam=move((540, 1540, 1.2), (540, 1600, 1.3)), sfx=[(at('b12', 0.1), 'toot'), (at('n4', 0.2, end=True), 'bleat')],
        props_front=[('toy_train', 120, 1905, 0.5, dict(words=('My', 'cat', 'is', 'very', 'sleepy'), coaches=5,
                                                          engine_word='M',
                                                          shown=lambda tl, d: [smooth((tl - T('r9', 4.0 + 0.6 * i)) / 0.3) for i in range(5)]))],
        actors=[rumi(at=(250, 1640), scale=1.0, arms=pick('r9', 'give', 'cheer', 8.0), wave=1.0, expr='joy', look=(0.6, 0.6)),
                bittu(at=(560, 1650), scale=1.0, hold='whistle', arms=pick('b12', 'down', 'point_up'), expr='joy', look=(0.3, 0.4)),
                nanu(at=(880, 1660), scale=0.95, expr=pick('n4', 'kind', 'smug'), look=(-0.5, 0.3)),
                chompu(at=(1080, 1700), scale=0.6, face=-1, bleat=lambda tl, d: 0.9 if T('n4', 0.2, end=True) < tl < T('n4', 1.0, end=True) else 0)])

# ================================================================ 7. end
EP.shot('end', lines=['m14a', 'm14b'], pre=0.8, post=3.0, set='endcard', tod='morning', music='wise', train_x=420,
        flip=ROW('MIND YOUR', 'WORDS'), flip_head='SHABDPUR JN.', notice_dots=True, sfx=[(0.4, 'flap')],
        cam=move((540, 1000, 1.0), (540, 980, 1.05)),
        actors=[myna(at=(540, 1500), scale=0.75, specs=1.0, look=(0, 0.2))])
