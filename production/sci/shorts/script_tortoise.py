"""Words and timing of the tortoise short (same rules as script_gecko.py)."""
NAME = 'tortoise'
JOIN = ('c1', 'cliffhanger', 'f2', 'f4', 'n1', 'n3', 'n4', 's2', 'g2', 'r1')
TITLE = ["How Nature Built It", 'TORTOISE!']
BEATS = [
    ('c1', ["[excited] *Bonk!* Look! A mango fell on his *head!*", "[excited] Oh no, he's as soft as *dough!*"], 0.9, 0.35),
    ('c2', ["[curious] Can you see who is *coming?*", "[warm] It's a very, very *hungry* fox."], 0.1, 0.35),
    ('cliffhanger', ["[excited] Quick!", "[curious] Can *you* fix him, before the fox gets *here?*"], 0.1, 1.2),
    ('intro', [], 0, 0),
    ('t1', ["[excited] Ooh, let's build a *tortoise!*"], 0.9, 0.9),
    ('f1', ["[warm] Hmm. He has nowhere to *hide*.", "[curious] What would *you* give him?"], 0.2, 2.2),
    ('f2', ["[excited] An *umbrella?*", "[excited] Uh-oh!", "[excited] Oh no, it's *flying* away!"], 0.35, 0.8),
    ('f3', ["[excited] So let's give him a *shell*, as strong as a *roof!*", "[warm] And guess what? It's made from his own *bones*."], 0.2, 0.4),
    ('f4', ["[excited] *Knock*, knock, *knock!*", "[curious] Can *you* knock on the *floor?*"], 0.1, 2.2),
    ('n1', ["[hush] Shh! The fox is *here*.", "[curious] But his nose is still *outside!* What would *you* do?"], 0.3, 2.2),
    ('n3', ["[excited] Pull in your *head!*", "[excited] Pull in your *legs!*", "[excited] And *shut* the door!"], 0.1, 0.5),
    ('n4', ["[warm] Sniff, sniff. Nobody *home*.", "[excited] Bye bye, *fox!*"], 0.2, 0.9),
    ('q1', ["[curious] Can he take his shell *off*, like a *coat?*", "[warm] No! It *grows* with him, all his *life*."], 0.2, 0.7),
    ('s1', ["[warm] Now he is *hungry*. But he has no *teeth!*"], 0.3, 0.9),
    ('s2', ["[excited] So let's give him a *beak!*", "[excited] *Snip*, snip, *snip!*"], 0.1, 1.0),
    ('g1', ["[excited] Uh-oh! He's upside *down!*", "[curious] How can he get *up* again?"], 0.4, 1.8),
    ('g2', ["[excited] Stretch your *neck*, and *push!*", "[excited] Rock, and rock, and *flop!*"], 0.1, 0.9),
    ('r1', ["[excited] A shell like a *roof!*", "[excited] A head that *hides!*", "[excited] A beak that goes *snip!*", "[excited] And a neck that *pushes!*"], 0.4, 0.4),
    ('r2', ["[excited] And *you* just built a *tortoise!*"], 0.1, 1.5),
    ('h1', ["[hush] Do you want to know a *secret?*", "[warm] Nobody built him in a *day*.", "[warm] Nature took *millions* and *millions* of years."], 0.4, 0.5),
    ('h2', ["[warm] When it's all too *loud*, he goes inside for a little *while*.", "[warm] You can do that, *too*.", "[warm] And when you *peep* out, little one, I'll be right *here*."], 0.2, 4.2),
]
INTRO = 5.5
