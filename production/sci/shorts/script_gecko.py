"""Words and timing of the gecko short. One narrator (Kokoro "Heart", American).

Each beat: (id, [(sentence, speed)], gap before the beat, gap after). *stars* mark the yellow words in the captions."""
VOICE, LANG = 'af_heart', 'en-us'          # Kunal's pick, 2026-12-23
S = 0.96
TITLE = ["How Nature Built It", 'GECKO!']        # the title card
BEATS = [
    ('c1', ["Oops! He's *sliding* down the wall!", "*Again!*"], 0.9, 0.35),
    ('c2', ["There's a yummy *moth*, up by the light.", "But he *can't* reach it."], 0.1, 0.35),
    ('cliffhanger', ["Can you *fix* him, before the moth flies *away?*"], 0.1, 1.2),
    ('intro', [], 0, 0),                                   # the 5.5 s Ways of Science intro
    ('t1', ["Let's build a *gecko!*"], 0.9, 0.9),
    ('f1', ["His feet are too *smooth*.", "What would *you* give him?"], 0.2, 1.3),
    ('f2', ["*Glue?*", "Uh-oh.", "Now he's *stuck!*"], 0.35, 0.8),
    ('f3', ["So we give each toe a soft *pad*,", "with *thousands* of tiny, tiny *hairs*."], 0.2, 0.3),
    ('f4', ["They hold on *tight*, with *no glue* at all."], 0.1, 0.5),
    ('f5', ["And when he wants to let go,", "he just *curls* up his toes."], 0.1, 0.25),
    ('f6', ["*Peel*, and *stick*.", "*Peel*, and *stick*."], 0.1, 0.7),
    ('e1', ["But now it's *dark*, and he can't *find* the moth."], 0.3, 0.6),
    ('e2', ["So we give him great *big eyes*,", "that open *wide* at night."], 0.2, 0.7),
    ('d1', ["But now there's *dust* in his eye.", "And he has *no eyelids*, so he can't *blink!*"], 0.3, 0.3),
    ('d2', ["What would *you* do?"], 0.1, 1.4),
    ('d3', ["He *licks* it clean!", "*Slurp!*"], 0.1, 0.9),
    ('k1', ["But now, a *cat* has seen him.", "And she's caught his *tail!*"], 0.5, 0.6),
    ('k2', ["So we give him a tail that *pops* right *off!*"], 0.1, 0.8),
    ('k3', ["It *wiggles*, and it *wiggles*.", "The cat watches the *tail*,", "and off he *goes*."], 0.1, 0.5),
    ('k4', ["Don't worry, little one.", "He'll grow a *new* one."], 0.2, 0.8),
    ('w1', ["Now he climbs *up*,", "*up*,", "*up*."], 0.2, 0.9),
    ('w2', ["*Snap!*", "Dinner time!"], 0.15, 0.8),
    ('r1', ["Sticky *toes*.", "Big *eyes*.", "A tongue for a *wiper*.", "And a tail he can *leave behind*."], 0.4, 0.4),
    ('r2', ["*You* just built a *gecko!*"], 0.1, 1.5),
    ('h1', ["But really, nobody built him in a *day*.", "Nature took *millions* and *millions* of years."], 0.4, 0.5),
    ('h2', ["So tonight, look up at your *wall*, little one.", "Somebody *amazing* may be looking back at *you*."], 0.2, 4.2),
]
INTRO = 5.5
