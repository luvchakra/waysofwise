"""Words and timing of the woodpecker short (same rules as script_gecko.py)."""
NAME = 'woodpecker'
JOIN = ('c1', 'cliffhanger', 'f2', 'f4', 'n3', 't3', 'w1', 'r1')
TITLE = ["How Nature Built It", 'WOODPECKER!']
BEATS = [
    ('c1', ["[excited] *Boing!* Look! Her beak is all *bendy!*", "[excited] Oh no, *boing* again!"], 0.9, 0.35),
    ('c2', ["[curious] There's a yummy *grub*, deep inside that tree.", "[warm] She just *can't* get in."], 0.1, 0.35),
    ('cliffhanger', ["[excited] Quick!", "[curious] Can *you* fix her, before her beak ties itself in a *knot?*"], 0.1, 1.2),
    ('intro', [], 0, 0),
    ('t1', ["[excited] Ooh, let's build a *woodpecker!*"], 0.9, 0.9),
    ('f1', ["[warm] Hmm. Her beak is as soft as *noodles*.", "[curious] What would *you* give her?"], 0.2, 2.2),
    ('f2', ["[excited] A big *hammer?*", "[excited] Uh-oh!", "[excited] Oh no, it's much too *heavy!*"], 0.35, 0.8),
    ('f3', ["[excited] So let's give her a strong, *pointy* beak!"], 0.2, 0.4),
    ('f4', ["[excited] *Tap*, *tap*, *tap*, *tap!*", "[curious] Can *you* tap on your *knees*, just like that?"], 0.1, 2.2),
    ('n1', ["[excited] Uh-oh! Every time she taps, she *slips!*", "[warm] She can't hold *on*."], 0.3, 0.3),
    ('n2', ["[curious] Hmm, what would *you* do?"], 0.1, 2.2),
    ('n3', ["[excited] Let's give her two toes in *front*,", "[excited] and two toes at the *back!*"], 0.1, 0.4),
    ('n4', ["[excited] And a stiff, strong tail, to *lean* on.", "[warm] Now she sits on it, like a little *stool*."], 0.1, 0.8),
    ('b1', ["[excited] She can tap *thousands* of times a day!", "[curious] But wait. Doesn't her head *hurt?*"], 0.3, 1.2),
    ('b2', ["[excited] *Nope!* Her brain is tiny, and as light as a *feather*.", "[warm] But your head is not like hers, so please *don't* try it!"], 0.1, 0.8),
    ('t1b', ["[curious] Look! There is the *grub*. But the hole is too *deep!*"], 0.3, 0.5),
    ('t2', ["[excited] So let's give her a long, long *tongue!*", "[curious] And where does she *keep* it?"], 0.1, 1.3),
    ('t3', ["[excited] All the way round the *back* of her head!"], 0.1, 0.5),
    ('w1', ["[excited] In it goes, and *slurp!*", "[excited] Yum! *Lunch* time!"], 0.15, 0.8),
    ('r1', ["[excited] A *pointy* beak!", "[excited] Grippy *toes!*", "[excited] A tail for a *stool!*", "[excited] And a tongue round the *back!*"], 0.4, 0.4),
    ('r2', ["[excited] And *you* just built a *woodpecker!*"], 0.1, 1.5),
    ('h1', ["[hush] Do you want to know a *secret?*", "[warm] Nobody built her in a *day*.", "[warm] Nature took *millions* and *millions* of years."], 0.4, 0.5),
    ('h2', ["[warm] Do you see that little round door? She made that *home*, tap by tap.", "[warm] So when something feels too *hard*, little one,", "[warm] give it just *one* more little tap."], 0.2, 4.2),
]
INTRO = 5.5
