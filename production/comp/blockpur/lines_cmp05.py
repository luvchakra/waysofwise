"""Every spoken line of The Ways of Computers S1 E5 "Spot the Pattern, Catch the Thief" (Blockpur), in order.

(line id, who, text). Text in [brackets] is an Eleven v3 audio tag: it shapes the voice and never shows on screen.
Teaches: finding patterns to solve problems (and guessing what comes next).
Scenes: real shop cold open (Pixel on the screen: gems are vanishing from the Sandook Vault) -> into Blockpur, the
friends hide in the vault at night; footsteps, a shadow; cliffhanger: a fuzzy purple shape slips past and Pixel's light
goes out -> intro -> the Bug Book: Monday red, Tuesday blue... -> Chutki spots the pattern -> Friday night trap ->
a small Gadbad who only wanted something shiny -> shop -> Tech Words -> try it -> heart-to-heart.
Staging: in the shop nobody stands in front of the PC screen (Mausa-ji on the desk left, Chutki under, Kabir right).
"""
LINES = [
    # ---- cold open: the shop, Pixel calls for help
    ('n1', 'narrator', "[mysteriously] Somebody in Blockpur was stealing gems. Quietly. Every single night."),
    ('p1', 'pixel', "[worried] Kabir! Chutki! Another gem is gone from the Sandook Vault! That's four nights in a row!"),
    ('k1', 'kabir', "[curious] Four nights? Then tonight we'll be waiting. Bug number five: who is the gem thief?"),
    ('m1', 'mausa', "[firmly] Chalo. But we go quietly."),
    ('n2', 'narrator', "[softly] That night, in the Sandook Vault, the friends hid behind the chests. Nobody made a sound. Not even Chutki."),
    ('c1', 'chutki', "[whispering] Bhaiya... did you hear that?"),
    ('k2', 'kabir', "[whispering] Footsteps. Tiny ones."),
    ('cz', 'chutki', "[gasping] Something fuzzy just went past me! And Pixel's light went OUT!"),
    # ---- the Bug Book
    ('n3', 'narrator', "[warmly] In the morning, Pixel's light was back, a bit sleepy, and the thief was long gone. So Kabir took out his Bug Book."),
    ('p2', 'pixel', "[yawning] Sorry. Something fuzzy covered me up. Did anyone see who it was?"),
    ('k3', 'kabir', "[thinking] No. But we can write down what we DO know. Jeebo, which sandook lost a gem each night?"),
    ('j1', 'jeebo', "[cheerfully] Jee! Monday, the red sandook. Tuesday, the blue sandook."),
    ('j2', 'jeebo', "[cheerfully] Wednesday, the red sandook. Thursday, the blue sandook. Jee!"),
    ('k4', 'kabir', "[slowly] Red. Blue. Red. Blue. Hmm."),
    ('c2', 'chutki', "[excited] Red, blue, red, blue! It's a PATTERN! Like the beads on my bangle!"),
    ('m2', 'mausa', "[pleased] Shabash. When something repeats again and again, that is a pattern."),
    ('p3', 'pixel', "[excited] And if you know the pattern, you can guess what comes next!"),
    ('k5', 'kabir', "[thinking] Thursday was blue. So Friday will be..."),
    ('c3', 'chutki', "[shouting] RED!"),
    # ---- more patterns
    ('n4', 'narrator', "[curious] Now that Chutki had seen one pattern, she started seeing them everywhere."),
    ('c4', 'chutki', "[excited] The floor! Light block, dark block, light block! And Jeebo's wheels go clink, clank, clink, clank!"),
    ('j3', 'jeebo', "[proudly] Jee. Jeebo is a very musical robot."),
    ('m3', 'mausa', "[wisely] Computers love patterns. Finding them helps a computer guess what comes next, like the next word when you type."),
    # ---- the Friday trap
    ('n5', 'narrator', "[softly] So on Friday night, they waited beside the red sandook. And sure enough, a small Gadbad came tiptoeing in."),
    ('g1', 'gadbad', "[whispering] Gad... bad... shiny..."),
    ('k6', 'kabir', "[firmly] Got you! Why are you taking the gems?"),
    ('g2', 'gadbad', "[sadly] Gad-bad... shiny... pretty..."),
    ('j4', 'jeebo', "[translating] Jee. He says they are pretty, and he has nothing shiny of his own."),
    ('c5', 'chutki', "[softly] Oh. He just wanted something shiny to play with."),
    ('m4', 'mausa', "[gently] Then we will not be cross with him. We will help him."),
    ('p4', 'pixel', "[brightly] I can glow for him! A shiny friend is better than a shiny gem!"),
    ('g3', 'gadbad', "[happily] Gad-GAD!"),
    ('n6', 'narrator', "[warmly] So the gems went back into the sandooks. And from that night on, one little Gadbad had a glowing friend who visited every Friday."),
    # ---- back at the shop
    ('n7', 'narrator', "[warmly] Pop! Back in the shop, Rafiq Chacha was doing his weekly accounts."),
    ('r1', 'rafiq', "[thoughtful] Every Saturday, more people buy samosas. Every Monday, fewer. So I make more on Saturday!"),
    ('k7', 'kabir', "[amazed] Chacha, that's a pattern! You're guessing what comes next!"),
    ('r2', 'rafiq', "[laughing] Beta, I have been finding patterns since before computers were born."),
    ('c6', 'chutki', "[proudly] I can find patterns too. Chacha comes in, Mausa-ji hides. Chacha leaves, Mausa-ji comes out."),
    ('m5', 'mausa', "[dryly] That is not a pattern. That is common sense."),
    # ---- Tech Words
    ('p5', 'pixel', "[excited] Tech Words!"),
    ('p6', 'pixel', "[clearly] Pattern: something that repeats in the same way."),
    ('p7', 'pixel', "[clearly] Predict: using a pattern to guess what comes next."),
    ('p8', 'pixel', "[clearly] Data: facts we collect, like Kabir's list of nights."),
    ('p9', 'pixel', "[clearly] Clue: one piece of data that helps solve a problem."),
    # ---- try it at home
    ('nt', 'narrator', "[warmly] Now here's a game for you."),
    ('k8', 'kabir', "[excited] Be a pattern detective! Find three patterns in your room before bedtime. On a bedsheet, on the floor, or in a song!"),
    ('c7', 'chutki', "[excitedly] I found one in my socks! Stripe, spot, stripe, spot!"),
    ('m6', 'mausa', "[dryly] Or you are wearing two different socks."),
    # ---- heart-to-heart and sign-off
    ('nh', 'narrator', "[softly] Patterns are hiding everywhere. In the days of the week, in the tiles on the floor, in the songs you sing. When you learn to spot them, you can guess what comes next, just like Chutki did. And the little thief? He only wanted something shiny to play with. Sometimes, when we understand why someone did something, we can help them instead of just being cross. Can you find three patterns in your room before bedtime?"),
    ('m7', 'mausa', "[warmly] Spot the pattern, guess what comes next. This was The Ways of Computers."),
]
