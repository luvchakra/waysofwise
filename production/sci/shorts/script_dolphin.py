"""Words and timing of the dolphin short (same rules as script_gecko.py)."""
NAME = 'dolphin'
JOIN = ('c1', 'cliffhanger', 'f2', 'f4', 'b3', 'e3', 'r1')
TITLE = ["How Nature Built It", 'DOLPHIN!']
BEATS = [
    ('c1', ["[excited] *Splish!* Look! He's *wiggling* and wiggling!", "[excited] Oh no, he's not going *anywhere!*"], 0.9, 0.35),
    ('c2', ["[curious] See his *friends*, far, far away?", "[warm] He just *can't* catch up."], 0.1, 0.35),
    ('cliffhanger', ["[excited] Quick!", "[curious] Can *you* fix him, before they swim out of *sight?*"], 0.1, 1.2),
    ('intro', [], 0, 0),
    ('t1', ["[excited] Ooh, let's build a *dolphin!*"], 0.9, 0.9),
    ('f1', ["[warm] Hmm. He is as lumpy as a *potato*.", "[curious] What would *you* give him?"], 0.2, 2.2),
    ('f2', ["[excited] A *rubber ring?*", "[excited] Uh-oh!", "[excited] Oh no, he's going round in *circles!*"], 0.35, 0.8),
    ('f3', ["[excited] So let's make him *smooth*, with a big, strong *tail!*"], 0.2, 0.4),
    ('f4', ["[warm] *Up*, and *down*.", "[excited] *Up*, and *down!*", "[curious] Can *you* do it with your *hand?*"], 0.1, 2.2),
    ('b1', ["[excited] Uh-oh! He needs to *breathe!*", "[warm] He isn't a *fish*, you see. He needs air, like *you*."], 0.3, 0.3),
    ('b2', ["[curious] Hmm, where would *you* put his nose?"], 0.1, 2.2),
    ('b3', ["[excited] On the *top* of his head!", "[excited] *Pfff!* In goes the *air!*"], 0.1, 0.8),
    ('e1', ["[hush] Shh! It is so *dark*, down here.", "[curious] He can't *see*. So how will he find his *way?*"], 0.4, 1.0),
    ('e2', ["[excited] Let's give him a *click!*", "[warm] The click bounces *back*, like a ball."], 0.1, 0.4),
    ('e3', ["[hush] *Click*, *click*, *click*.", "[excited] It's a big, big *rock!* Go *round* it!"], 0.1, 0.8),
    ('s1', ["[warm] Now he is *sleepy*. But who will tell him to *breathe?*"], 0.3, 0.8),
    ('s2', ["[excited] So only *half* of his brain goes to sleep!", "[warm] One eye *shut*, and one eye *open*.", "[curious] Can *you* do that?"], 0.1, 2.2),
    ('r1', ["[excited] A *swishy* tail!", "[excited] A nose on *top!*", "[excited] Clicks for the *dark!*", "[excited] And *half* a nap!"], 0.4, 0.4),
    ('r2', ["[excited] And *you* just built a *dolphin!*"], 0.1, 1.5),
    ('h1', ["[hush] Do you want to know a *secret?*", "[warm] Nobody built him in a *day*.", "[warm] Nature took *millions* and *millions* of years."], 0.4, 0.5),
    ('h2', ["[hush] Listen! Every dolphin has its own little *whistle*, just like a *name*.", "[warm] So if you ever feel *lost*, little one, listen.", "[warm] Somebody who *loves* you is calling yours."], 0.2, 4.2),
]
INTRO = 5.5
