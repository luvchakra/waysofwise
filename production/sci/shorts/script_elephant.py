"""Words and timing of the elephant short (same rules as script_gecko.py)."""
NAME = 'elephant'
JOIN = ('c1', 'cliffhanger', 'f2', 'f4', 'e3', 'd4', 'w1', 'r1')
TITLE = ["How Nature Built It", 'ELEPHANT!']
BEATS = [
    ('c1', ["[excited] *Boom!* Look! He is so, so *heavy!*", "[excited] *Ouch!* His poor little *feet!*"], 0.9, 0.35),
    ('c2', ["[curious] See that lovely cool *water*, over there?", "[warm] He just *can't* walk to it."], 0.1, 0.35),
    ('cliffhanger', ["[excited] Quick!", "[curious] Can *you* fix him, before he tips right *over?*"], 0.1, 1.2),
    ('intro', [], 0, 0),
    ('t1', ["[excited] Ooh, let's build an *elephant!*"], 0.9, 0.9),
    ('f1', ["[warm] Hmm. His feet are hard and *flat*.", "[curious] What would *you* give him?"], 0.2, 2.2),
    ('f2', ["[excited] *Roller skates?*", "[excited] Uh-oh!", "[excited] Oh no, he's rolling *away!*"], 0.35, 0.8),
    ('f3', ["[excited] So let's put a big, soft *cushion* in every heel.", "[curious] And guess what? He's walking on his *tiptoes!*"], 0.2, 0.4),
    ('f4', ["[warm] *Squish*, and *hush*.", "[excited] *Squish*, and *hush!*", "[curious] Can *you* walk on your *tiptoes?*"], 0.1, 2.2),
    ('e1', ["[excited] Phew! Now he is so *hot!*", "[warm] He is big and round, like an *oven*."], 0.3, 0.3),
    ('e2', ["[curious] Hmm, what would *you* do?"], 0.1, 2.2),
    ('e3', ["[excited] Let's give him great, big, floppy *ears!*", "[excited] *Flap*, *flap*, *flap!*"], 0.1, 0.3),
    ('e4', ["[warm] His ears are like two *fans*. Ahh, nice and *cool*."], 0.1, 0.8),
    ('d1', ["[excited] Look! He made it to the *water!*", "[excited] Oh dear! His mouth can't *reach* it."], 0.3, 0.6),
    ('d2', ["[excited] So let's give him a long, long, *long* nose!", "[curious] Is it a drinking *straw?*"], 0.1, 1.0),
    ('d4', ["[excited] *Nope!* He fills it *up*,", "[excited] and *squirts* it into his mouth!"], 0.1, 0.8),
    ('w1', ["[excited] Uh-oh! Now he is pointing it at *us!*", "[excited] *Splash!*"], 0.3, 1.2),
    ('r1', ["[excited] Cushions in his *heels!*", "[excited] Ears like *fans!*", "[excited] And a nose that can do *everything!*"], 0.4, 0.4),
    ('r2', ["[excited] And *you* just built an *elephant!*"], 0.1, 1.5),
    ('h1', ["[hush] Do you want to know a *secret?*", "[warm] Nobody built him in a *day*.", "[warm] Nature took *millions* and *millions* of years."], 0.4, 0.5),
    ('h2', ["[warm] He is the *biggest* one of all, little one,", "[warm] and still, he steps so *softly*.", "[warm] You can be *strong*, and *gentle*, too."], 0.2, 4.2),
]
INTRO = 5.5
