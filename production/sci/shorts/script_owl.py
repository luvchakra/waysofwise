"""Words and timing of the owl short (same rules as script_gecko.py)."""
NAME = 'owl'
JOIN = ('c1', 'cliffhanger', 'f2', 'n3', 'e3', 'q3', 'w1', 'r1')
TITLE = ["How Nature Built It", 'OWL!']
BEATS = [
    ('c1', ["[excited] Oops! Look! She flew right into a *branch!*", "[excited] Ouch, *again!*"], 0.9, 0.35),
    ('c2', ["[curious] It's so *dark* in the forest tonight.", "[warm] She just *can't* see a thing."], 0.1, 0.35),
    ('cliffhanger', ["[excited] Quick!", "[curious] Can *you* fix her, before she bumps her head *again?*"], 0.1, 1.2),
    ('intro', [], 0, 0),
    ('t1', ["[excited] Ooh, let's build an *owl!*"], 0.9, 0.9),
    ('f1', ["[warm] Hmm. Her eyes are much too *tiny*.", "[curious] What would *you* give her?"], 0.2, 1.5),
    ('f2', ["[excited] A *torch?*", "[excited] Uh-oh!", "[excited] Oh no, now *everybody* is awake!"], 0.35, 0.8),
    ('f3', ["[excited] So let's give her great, *big* eyes,", "[excited] to drink up the *moonlight!*"], 0.2, 0.7),
    ('n1', ["[excited] Uh-oh! Now her eyes are *too* big.", "[warm] They're *stuck!* They can't look left, or right."], 0.3, 0.3),
    ('n2', ["[curious] Hmm, what would *you* do?"], 0.1, 1.5),
    ('n3', ["[excited] Let's give her a neck that *turns!*", "[curious] *Round*, and round,", "[excited] and almost all the way *round!*"], 0.1, 0.4),
    ('n4', ["[curious] Can *you* look behind you, without moving your *feet?*"], 0.1, 1.6),
    ('e1', ["[hush] Shh! Something is hiding under the *leaves*.", "[curious] She can't *see* it. So how will she *find* it?"], 0.4, 0.8),
    ('e2', ["[excited] Let's give her a face like a round, round *dish!*", "[warm] It catches every *tiny* little sound."], 0.1, 0.3),
    ('e3', ["[hush] *Tip*, *tap*, *tip*, *tap*.", "[excited] It's a *mouse!*"], 0.1, 0.7),
    ('q1', ["[excited] Off she goes! *Flap*, *flap*, *flap!*", "[excited] Oh no, that's much too *loud!* The mouse can *hear* her."], 0.3, 0.6),
    ('q2', ["[excited] So let's give her soft, *fluffy* feathers.", "[warm] Now listen."], 0.1, 0.2),
    ('q3', ["[hush] Not a *whoosh*.", "[hush] Not a *sound*."], 0.3, 0.8),
    ('w1', ["[excited] *Swoop!*", "[excited] Oh! The mouse *popped* into her hole!", "[warm] Not *tonight*, Owl!"], 0.15, 0.8),
    ('r1', ["[excited] Big *eyes!*", "[excited] A twisty *neck!*", "[excited] A face like a *dish!*", "[excited] And feathers as quiet as a *whisper!*"], 0.4, 0.4),
    ('r2', ["[excited] And *you* just built an *owl!*"], 0.1, 1.5),
    ('h1', ["[hush] Do you want to know a *secret?*", "[warm] Nobody built her in a *day*.", "[warm] Nature took *millions* and *millions* of years."], 0.4, 0.5),
    ('h2', ["[warm] So tonight, close your eyes and *listen*, little one.", "[curious] Who knows?", "[curious] Somebody *soft* may be flying by, to say *goodnight*."], 0.2, 4.2),
]
INTRO = 5.5
