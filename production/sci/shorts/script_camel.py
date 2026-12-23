"""Words and timing of the camel short (same rules as script_gecko.py)."""
NAME = 'camel'
JOIN = ('cliffhanger', 'f2', 'f3', 'f4', 'n3', 'b2', 'w1', 'r1')
TITLE = ["How Nature Built It", 'CAMEL!']
BEATS = [
    ('c1', ["[excited] Uh-oh! Look! She's *sinking* in the sand!", "[excited] Oh no, *deeper!*"], 0.9, 0.35),
    ('c2', ["[curious] See that yummy green *bush*, far, far away?", "[warm] She just *can't* get to it."], 0.1, 0.35),
    ('cliffhanger', ["[excited] Quick!", "[curious] Can *you* fix her, before the sand *swallows* her up?"], 0.1, 1.2),
    ('intro', [], 0, 0),
    ('t1', ["[excited] Ooh, let's build a *camel!*"], 0.9, 0.9),
    ('f1', ["[warm] Hmm. Her feet are as thin as *sticks*.", "[curious] What would *you* give her?"], 0.2, 2.2),
    ('f2', ["[excited] *Rain boots?*", "[excited] Uh-oh!", "[excited] Oh no, now they're *full* of sand!"], 0.35, 0.8),
    ('f3', ["[excited] So let's give her big, *wide* feet,", "[excited] as soft as *cushions!*"], 0.2, 0.4),
    ('f4', ["[warm] *Squish*, and *spread*.", "[excited] *Squish*, and *spread!*", "[curious] Can *you* spread your *fingers* like that?"], 0.1, 2.2),
    ('n1', ["[hush] Shh! Can you hear that *whoosh?*", "[excited] It's a *sandstorm!* There's sand up her *nose!*"], 0.3, 0.3),
    ('n2', ["[curious] Hmm, what would *you* do?"], 0.1, 2.2),
    ('n3', ["[excited] Let's give her a nose that can *shut!*", "[warm] *Open*, and *shut*.", "[excited] *Open*, and *shut!*"], 0.1, 0.4),
    ('n4', ["[excited] And long, long *eyelashes*,", "[warm] to keep the sand *out* of her eyes."], 0.1, 0.8),
    ('b1', ["[warm] Phew! It's such a *long* way to walk.", "[curious] And there's *nothing* to eat. Listen to her *tummy!*"], 0.3, 0.8),
    ('b2', ["[excited] So let's give her a great big *hump!*", "[curious] Is it full of *water?*", "[excited] *Nope!*"], 0.1, 0.3),
    ('b3', ["[excited] It's full of *fat*. It's her very own *lunch box!*"], 0.1, 0.8),
    ('m1', ["[excited] Look! She made it to the *bush!*", "[excited] Ouch! It's all *thorns!*"], 0.3, 0.6),
    ('m2', ["[excited] So let's give her a *tough*, tough *mouth*.", "[warm] Now the thorns don't bother her *one bit*."], 0.1, 0.3),
    ('w1', ["[excited] *Crunch*,", "[excited] *crunch*,", "[excited] *crunch!* Yum! Dinner time!"], 0.15, 0.8),
    ('r1', ["[excited] Squishy *feet!*", "[excited] A nose that *shuts!*", "[excited] Curtains for her *eyes!*", "[excited] And a *lunch box* on her back!"], 0.4, 0.4),
    ('r2', ["[excited] And *you* just built a *camel!*"], 0.1, 1.5),
    ('h1', ["[hush] Do you want to know a *secret?*", "[warm] Nobody built her in a *day*.", "[warm] Nature took *millions* and *millions* of years."], 0.4, 0.5),
    ('h2', ["[warm] So when the way feels *long*, little one,", "[warm] think of the camel.", "[warm] One soft *step*, and then *another*.", "[warm] You'll get there *too*."], 0.2, 4.2),
]
INTRO = 5.5
