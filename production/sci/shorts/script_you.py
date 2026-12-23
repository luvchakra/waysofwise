"""Words and timing of the "you" short, the human body (same rules as script_gecko.py)."""
NAME = 'you'
JOIN = ('cliffhanger', 'f2', 'j3', 'g3', 's3', 'w1', 'r1')
TITLE = ["How Nature Built It", 'WHO IS IT?']        # the surprise is kept for the end
BEATS = [
    ('c1', ["[excited] Uh-oh! Look! She's all *floppy!*", "[excited] Whoa, down she goes *again!*"], 0.9, 0.35),
    ('c2', ["[curious] See that yummy *mango*, up in the tree?", "[warm] She can't even stand *up*."], 0.1, 0.35),
    ('cliffhanger', ["[excited] Quick!", "[curious] Can *you* fix her? And can you guess *who* she is?"], 0.1, 1.2),
    ('intro', [], 0, 0),
    ('t1', ["[excited] Ooh, let's build *somebody special!*"], 0.9, 0.9),
    ('f1', ["[warm] Hmm. She's as wobbly as *jelly*.", "[curious] What would *you* give her?"], 0.2, 1.5),
    ('f2', ["[excited] A big *stick?*", "[excited] Uh-oh!", "[excited] Oh no, she *slid* right down it!"], 0.35, 0.8),
    ('f3', ["[excited] So let's give her strong, white *bones*,", "[excited] more than *two hundred* of them!"], 0.2, 0.7),
    ('j1', ["[excited] Hooray! She's standing *up!*", "[warm] But oh dear, she's as stiff as a *robot*."], 0.3, 0.3),
    ('j2', ["[curious] Hmm, what would *you* do?"], 0.1, 1.5),
    ('j3', ["[excited] Let's give her knees and elbows that *bend!*", "[warm] *Bend*, and *stretch*.", "[excited] *Bend*, and *stretch!*"], 0.1, 0.3),
    ('j4', ["[curious] Can *you* do it with *her?*"], 0.1, 1.6),
    ('g1', ["[excited] Now, *jump!* She's got the mango!", "[excited] Oops! It *slipped* right out of her hand!"], 0.3, 0.6),
    ('g2', ["[curious] Look at her hand. Something is *missing*.", "[curious] Can you see *what?*"], 0.1, 1.5),
    ('g3', ["[excited] A *thumb!*", "[excited] Now she can *grab* it, and hold on *tight!*"], 0.1, 0.8),
    ('s1', ["[warm] Phew! All that jumping made her so *hot*.", "[curious] How will she cool *down?*"], 0.3, 0.7),
    ('s2', ["[excited] Let's give her skin that makes tiny drops of *water!*", "[warm] That's *sweat*, and it cools her down."], 0.1, 0.8),
    ('w1', ["[excited] Now, are you ready? *Bite!*", "[excited] Yum! Sweet, juicy *mango!*"], 0.15, 0.8),
    ('r1', ["[excited] Strong *bones!*", "[excited] Bendy *knees!*", "[excited] Clever *thumbs!*", "[excited] And skin that keeps you *cool!*"], 0.4, 0.4),
    ('r2', ["[curious] So, *who* did you just build?", "[excited] You built *YOU!*"], 0.1, 1.5),
    ('h1', ["[hush] Do you want to know a *secret?*", "[warm] Nobody built you in a *day*.", "[warm] Nature took *millions* and *millions* of years."], 0.4, 0.5),
    ('h2', ["[warm] And in all that time, little one,", "[warm] there was never, *ever*,", "[warm] anybody just like *you*."], 0.2, 4.2),
]
INTRO = 5.5
