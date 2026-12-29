"""Words and timing of the gecko short. One narrator (Heart, American).

Each beat: (id, [(sentence, speed)], gap before the beat, gap after). *stars* mark the yellow words in the captions."""
NAME = 'gecko'                                   # voice/gecko/: Heart (the founder's pick, 2026-12-23), acted with a smile by act.py
JOIN = ('cliffhanger', 'f2', 'f4', 'f6', 'd3', 'w1', 'w2', 'r1')   # beats said in one breath
TITLE = ["How Nature Built It", 'GECKO!']        # the title card
# [mood] before a line: how she says it (MOODS in act.py). She talks to the child who is watching.
BEATS = [
    ('c1', ["[excited] Uh-oh! Look! He's *sliding* down the wall!", "[excited] Whoa, *again!*"], 0.9, 0.35),
    ('c2', ["[curious] See that yummy *moth*, up by the light?", "[warm] He just *can't* reach it."], 0.1, 0.35),
    ('cliffhanger', ["[excited] Quick!", "[curious] Can *you* fix him, before the moth flies *away?*"], 0.1, 1.2),
    ('intro', [], 0, 0),                                   # the 5.5 s Ways of Science intro
    ('t1', ["[excited] Ooh, let's build a *gecko!*"], 0.9, 0.9),
    ('f1', ["[warm] Hmm. His feet are much too *smooth*.", "[curious] What would *you* give him?"], 0.2, 1.5),
    ('f2', ["[excited] *Glue?*", "[excited] Uh-oh!", "[excited] Oh no, now he's *stuck!*"], 0.35, 0.8),
    ('f3', ["[excited] So let's give each toe a soft *pad*,", "[excited] with *thousands* of tiny, tiny *hairs!*"], 0.2, 0.3),
    ('f4', ["[curious] And guess what?", "[excited] They hold on *tight*, with *no glue* at all!"], 0.1, 0.5),
    ('f5', ["[curious] And when he wants to let go?", "[warm] He just *curls* up his toes."], 0.1, 0.25),
    ('f6', ["[warm] *Peel*, and *stick*.", "[excited] *Peel*, and *stick!*", "[curious] Can *you* do it with your *fingers?*"], 0.1, 1.5),
    ('e1', ["[curious] Oh! It's so *dark!* Where did the *moth* go?"], 0.3, 0.7),
    ('e2', ["[excited] Let's give him great *big eyes*,", "[excited] that open *wide* at night!"], 0.2, 0.7),
    ('d1', ["[excited] Uh-oh! There's *dust* in his eye!", "[warm] And he has *no eyelids*, so he can't *blink*."], 0.3, 0.3),
    ('d2', ["[curious] Hmm, what would *you* do?"], 0.1, 1.5),
    ('d3', ["[excited] He *licks* it clean!", "[excited] *Slurp!*"], 0.1, 0.9),
    ('k1', ["[hush] Shh! Can you see who's *watching* him?", "[excited] A *cat!* And she's caught his *tail!*"], 0.5, 0.6),
    ('k2', ["[excited] So let's give him a tail that *pops* right *off!*"], 0.1, 0.8),
    ('k3', ["[excited] Look! It *wiggles*, and it *wiggles!*", "[hush] The cat watches the *tail*,", "[excited] and off he *goes!*"], 0.1, 0.5),
    ('k4', ["[warm] Don't worry, little one.", "[warm] He'll grow a *new* one."], 0.2, 0.8),
    ('w1', ["[excited] Now, are you ready? *Up*,", "[curious] *up*,", "[excited] *up!*"], 0.2, 0.9),
    ('w2', ["[excited] *Snap!*", "[excited] Yum! Dinner time!"], 0.15, 0.8),
    ('r1', ["[excited] Sticky *toes!*", "[excited] Big *eyes!*", "[excited] A tongue for a *wiper!*", "[excited] And a tail he can *leave behind!*"], 0.4, 0.4),
    ('r2', ["[excited] And *you* just built a *gecko!*"], 0.1, 1.5),
    ('h1', ["[hush] Do you want to know a *secret?*", "[warm] Nobody built him in a *day*.", "[warm] Nature took *millions* and *millions* of years."], 0.4, 0.5),
    ('h2', ["[warm] So tonight, look up at your *wall*, little one.", "[curious] Who knows?", "[curious] Somebody *amazing* may be looking back at *you!*"], 0.2, 4.2),
]
INTRO = 5.5
