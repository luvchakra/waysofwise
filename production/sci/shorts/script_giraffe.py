"""Words and timing of the giraffe short (same rules as script_gecko.py)."""
NAME = 'giraffe'
JOIN = ('cliffhanger', 'f2', 'f4', 'b3', 't3', 'd1', 'w1', 'r1')
TITLE = ["How Nature Built It", 'GIRAFFE!']
BEATS = [
    ('c1', ["[excited] Hop! Look! He's *jumping* for the leaves!", "[excited] Oh no, he *missed!*"], 0.9, 0.35),
    ('c2', ["[curious] See those yummy *leaves*, way up at the top?", "[warm] He's just too *small*."], 0.1, 0.35),
    ('cliffhanger', ["[excited] Quick!", "[curious] Can *you* fix him, before his tummy *rumbles* again?"], 0.1, 1.2),
    ('intro', [], 0, 0),
    ('t1', ["[excited] Ooh, let's build a *giraffe!*"], 0.9, 0.9),
    ('f1', ["[warm] Hmm. The leaves are up so *high*.", "[curious] What would *you* give him?"], 0.2, 2.2),
    ('f2', ["[excited] A *ladder?*", "[excited] Uh-oh!", "[excited] Oh no, it's *wobbling!*"], 0.35, 0.8),
    ('f3', ["[excited] So let's give him long, long *legs*,", "[excited] and a long, long, *long* neck!"], 0.2, 0.5),
    ('f4', ["[curious] And guess what?", "[excited] His neck has *seven* bones.", "[excited] And so does *yours!*"], 0.1, 0.4),
    ('f5', ["[curious] Can *you* stretch your neck up *tall?*"], 0.1, 2.2),
    ('b1', ["[excited] Uh-oh! He feels all *dizzy*.", "[warm] His head is so *high*, the blood can't climb *up* there."], 0.3, 0.3),
    ('b2', ["[curious] Hmm, what would *you* do?"], 0.1, 2.2),
    ('b3', ["[excited] Let's give him a big, strong *heart!*", "[excited] *Boom*, *boom!*", "[excited] *Boom*, *boom!*"], 0.1, 0.3),
    ('b4', ["[warm] It pushes the blood all the way to the *top*."], 0.1, 0.8),
    ('t1b', ["[excited] Now he can reach the *leaves!*", "[excited] Ouch! They're hiding behind *thorns!*"], 0.3, 0.6),
    ('t2', ["[excited] So let's give him a long, bendy *tongue*,", "[curious] and guess what *colour?*"], 0.1, 1.1),
    ('t3', ["[excited] *Purple!*", "[warm] It goes *round* the thorns, and *slurp!*"], 0.1, 0.8),
    ('d1', ["[curious] Now he's thirsty. But the water is so *low!*", "[excited] So he does the *splits!*"], 0.3, 0.9),
    ('w1', ["[excited] *Slurp*,", "[excited] *slurp*,", "[excited] *slurp!* Ahh, that's better!"], 0.1, 0.8),
    ('r1', ["[excited] Long *legs!*", "[excited] A long, long *neck!*", "[excited] A big, strong *heart!*", "[excited] And a purple *tongue!*"], 0.4, 0.4),
    ('r2', ["[excited] And *you* just built a *giraffe!*"], 0.1, 1.5),
    ('h1', ["[hush] Do you want to know a *secret?*", "[warm] Nobody built him in a *day*.", "[warm] Nature took *millions* and *millions* of years."], 0.4, 0.5),
    ('h2', ["[warm] So if something is too *high* for you today,", "[warm] don't you worry, little one.", "[warm] You're still *growing*, *too*."], 0.2, 4.2),
]
INTRO = 5.5
