"""Words and timing of the penguin short (same rules as script_gecko.py)."""
NAME = 'penguin'
JOIN = ('c1', 'c2', 'cliffhanger', 'f2', 'n3', 's2', 'w1', 'r1')
TITLE = ["How Nature Built It", 'PENGUIN!']
BEATS = [
    ('c1', ["[excited] *Brrr!* Look! He's *shivering* on the ice!", "[excited] Oh no, his *knees* are knocking!"], 0.9, 0.35),
    ('c2', ["[curious] Can you hear that *wind?*", "[warm] It's the *coldest* place in the whole world."], 0.1, 0.35),
    ('cliffhanger', ["[excited] Quick!", "[curious] Can *you* fix him, before he turns into an *icicle?*"], 0.1, 1.2),
    ('intro', [], 0, 0),
    ('t1', ["[excited] Ooh, let's build a *penguin!*"], 0.9, 0.9),
    ('f1', ["[warm] Hmm. He has *nothing* on.", "[curious] What would *you* give him?"], 0.2, 2.2),
    ('f2', ["[excited] A woolly *jumper?*", "[excited] Uh-oh!", "[excited] Oh no, it's *frozen* stiff!"], 0.35, 0.8),
    ('f3', ["[excited] So let's give him a coat of tiny, tiny *feathers*,", "[warm] packed so tight, the wind *can't* get in."], 0.2, 0.4),
    ('f4', ["[curious] Can *you* give yourself a big, warm *hug?*"], 0.1, 2.2),
    ('n1', ["[excited] Listen! His *tummy* is rumbling.", "[warm] The fish are down *there*, under the ice."], 0.3, 0.3),
    ('n2', ["[curious] Hmm, what would *you* do?"], 0.1, 2.2),
    ('n3', ["[excited] Let's turn his wings into *flippers!*", "[excited] One, two, three, *splash!*"], 0.1, 0.5),
    ('n4', ["[excited] Look at him go! He's *flying*, under the *water!*"], 0.1, 0.8),
    ('s1', ["[warm] Now it is a long, long way *home*,", "[curious] and his legs are so *short*."], 0.3, 0.6),
    ('s2', ["[excited] So flop on your *tummy!*", "[excited] *Wheeeee!*"], 0.1, 0.9),
    ('g1', ["[hush] Shh! Look what is waiting at home. An *egg!*", "[curious] The ice is too cold. Where can he *keep* it?"], 0.4, 1.6),
    ('g2', ["[excited] On his *feet!*", "[warm] With a warm, soft tummy *blanket* on top."], 0.1, 0.8),
    ('w1', ["[excited] *Crack!*", "[excited] Hello, little *one!*"], 0.3, 0.9),
    ('r1', ["[excited] A coat of *feathers!*", "[excited] Flippers that *fly!*", "[excited] And a tummy that is a *sledge*, and a *blanket!*"], 0.4, 0.4),
    ('r2', ["[excited] And *you* just built a *penguin!*"], 0.1, 1.5),
    ('h1', ["[hush] Do you want to know a *secret?*", "[warm] Nobody built him in a *day*.", "[warm] Nature took *millions* and *millions* of years."], 0.4, 0.5),
    ('h2', ["[warm] When the big wind blows, they all stand *close* together.", "[warm] They take turns in the warm *middle*.", "[warm] Come here, little one. There's always *room* for you."], 0.2, 4.2),
]
INTRO = 5.5
