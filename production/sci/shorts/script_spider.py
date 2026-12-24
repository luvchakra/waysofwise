"""Words and timing of the spider short (same rules as script_gecko.py)."""
NAME = 'spider'
JOIN = ('c1', 'cliffhanger', 'f2', 'f4', 'n4', 'v3', 'r1')
TITLE = ["How Nature Built It", 'SPIDER!']
BEATS = [
    ('c1', ["[excited] Whoops! Look! She's *falling* off the leaf!", "[excited] Oh no, not *again!*"], 0.9, 0.35),
    ('c2', ["[curious] She wants to build a *home*, right up there.", "[warm] But she has *nothing* to hold on to."], 0.1, 0.35),
    ('cliffhanger', ["[excited] Quick!", "[curious] Can *you* fix her, before she goes *bump* again?"], 0.1, 1.2),
    ('intro', [], 0, 0),
    ('t1', ["[excited] Ooh, let's build a *spider!*"], 0.9, 0.9),
    ('f1', ["[warm] Hmm. She needs something to *climb* on.", "[curious] What would *you* give her?"], 0.2, 2.2),
    ('f2', ["[excited] A ball of *wool?*", "[excited] Uh-oh!", "[excited] Oh no, she's all *tangled* up!"], 0.35, 0.8),
    ('f3', ["[excited] So let's give her *silk*, that comes out of her own *tummy!*", "[warm] It's thinner than your *hair*, and so, so *strong*."], 0.2, 0.5),
    ('f4', ["[curious] Round, and *round*, and *round* she goes.", "[excited] Ta-da! A *web!*"], 0.1, 0.8),
    ('n1', ["[excited] Uh-oh! The web is *sticky*. Now she's *stuck!*"], 0.3, 0.3),
    ('n2', ["[curious] Hmm, what would *you* do?"], 0.1, 2.2),
    ('n3', ["[excited] Let's give her hairy little feet that *don't* stick!", "[curious] How many feet? *Count* with me!"], 0.1, 0.4),
    ('n4', ["[excited] One, two, three, *four*,", "[excited] five, six, seven, *eight!*"], 0.1, 0.8),
    ('v1', ["[warm] She has lots of *eyes*, too. But she can't see very *well*.", "[curious] So how will she know when somebody *comes?*"], 0.3, 1.4),
    ('v2', ["[hush] Shh! She *feels* it, with her toes."], 0.1, 0.4),
    ('v3', ["[hush] *Wiggle*, *wiggle*, *wiggle*.", "[excited] Somebody is at the *door!*"], 0.1, 0.8),
    ('w1', ["[curious] Is it a *fly?*", "[excited] No! It's only a little *leaf!* Hello, leaf!"], 0.15, 0.8),
    ('r1', ["[excited] Strong, strong *silk!*", "[excited] Eight tiptoe *feet!*", "[excited] And a web that is a *doorbell!*"], 0.4, 0.4),
    ('r2', ["[excited] And *you* just built a *spider!*"], 0.1, 1.5),
    ('h1', ["[hush] Do you want to know a *secret?*", "[warm] Nobody built her in a *day*.", "[warm] Nature took *millions* and *millions* of years."], 0.4, 0.5),
    ('h2', ["[warm] Sometimes the wind *breaks* her web.", "[warm] She takes a little rest, and she makes a *new* one.", "[warm] You can always start *again*, too, little one."], 0.2, 4.2),
]
INTRO = 5.5
