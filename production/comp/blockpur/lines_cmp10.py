"""Every spoken line of The Ways of Computers S1 E10 "The Stranger Who Said Hi" (Blockpur), in order.

(line id, who, text). Text in [brackets] is an Eleven v3 audio tag: it shapes the voice and never shows on screen.
Teaches: staying safe online, keeping personal details private, and telling a trusted grown-up.
Scenes: real shop cold open (a friendly message pops up on Chutki's game: "Hi! I love your drawings! What's your
school's name?"; Chutki starts typing; cliffhanger: inside, a shadow with a shiny smile appears at the Input Gate,
holding a bag of glittering gifts) -> intro -> the Stranger's sweet words and many questions -> Pixel's light flickers ->
Chutki stops, doesn't answer, runs to Mausa-ji -> Mausa-ji is proud, not angry -> block and close the gate -> the
Treasure Chest of things that are yours -> shop -> Tech Words -> try it -> heart-to-heart.
Care: calm, never scary. The Stranger is a featureless shadow with a shiny smile, no face, no menace beyond questions.
Staging: in the shop nobody stands in front of the PC screen (Mausa-ji on the desk left, Chutki under, Kabir right).
"""
LINES = [
    # ---- cold open: the shop, a friendly message
    ('n1', 'narrator', "[gently] One afternoon, Chutki was playing her drawing game on the shop computer, when a little message popped up."),
    ('c1', 'chutki', "[reading] Hi! I love your drawings! You are the best artist in the whole game!"),
    ('c2', 'chutki', "[delighted] Bhaiya, someone thinks I'm the best artist!"),
    ('k1', 'kabir', "[distracted] Mm-hmm. Nice. I'm fixing Chacha's radio."),
    ('c3', 'chutki', "[reading] It says, what's your school's name? I want to send you a prize!"),
    ('n2', 'narrator', "[gently] A prize! Chutki's fingers were already on the keys. S, T..."),
    ('cz', 'chutki', "[uneasy] Bhaiya... in the screen... someone's standing at the Input Gate. With a big bag of shiny gifts. And he's smiling at me."),
    # ---- the stranger at the gate
    ('n3', 'narrator', "[gently] Inside Blockpur, at the Input Gate, stood a shadow with a shiny smile. The stranger seemed so nice. He said lovely things. He offered gifts."),
    ('j1', 'jeebo', "[cheerfully] Jee! A visitor! Jeebo opens the gate?"),
    ('p1', 'pixel', "[slowly] Wait, Jeebo. Let's listen first."),
    ('n4', 'narrator', "[curious] But he also asked a lot of questions. Where do you live? What's your school? Are your parents home? Send me a photo?"),
    ('p2', 'pixel', "[uneasy] My light's flickering. It does that when something isn't right."),
    ('c4', 'chutki', "[unsure] He's being so nice to me. But why does he want to know where I live?"),
    ('n5', 'narrator', "[warmly] Chutki stopped typing. She didn't answer. Instead, she ran straight to Mausa-ji and told him everything."),
    ('c5', 'chutki', "[worried] Mausa-ji, a stranger in my game wants my school's name. I started typing. Am I in trouble?"),
    # ---- Mausa-ji is proud
    ('n6', 'narrator', "[softly] And Mausa-ji wasn't angry. Not even a little. He was proud."),
    ('m1', 'mausa', "[warmly] In trouble? Beta, you did the bravest thing of all. You stopped, and you came to tell me."),
    ('m2', 'mausa', "[gently] Some people online pretend to be friends, so they can find out things about you. Nice words and gifts can be a trick."),
    ('k2', 'kabir', "[protectively] Then we don't answer him. Ever."),
    ('m3', 'mausa', "[firmly] We don't answer. We block him. And we tell a grown-up, like Chutki just did."),
    # ---- closing the gate
    ('n7', 'narrator', "[warmly] So together, with Mausa-ji right beside her, Chutki pressed the button that said Block."),
    ('j2', 'jeebo', "[firmly] Jee! Gate closed. Stranger gone. Jeebo only opens for friends we really know."),
    ('p3', 'pixel', "[brightly] My light's steady again! Everything's safe."),
    ('g1', 'gadbad', "[giggling] Gad-bad! We told our names to everybody!"),
    ('c6', 'chutki', "[kindly] Gadbads, come here. Let me show you something."),
    # ---- the treasure chest
    ('n8', 'narrator', "[warmly] Pixel opened a small golden sandook. Inside, glowing softly, were four treasures."),
    ('p4', 'pixel', "[gently] Your name. Your school. Your home. Your photos. These are yours. You keep them safe, and only share them with grown-ups you trust."),
    ('k3', 'kabir', "[nodding] Like we lock the shop at night. We don't give the key to just anyone."),
    ('g2', 'gadbad', "[quietly] Gad... bad... we'll keep our treasures safe now."),
    # ---- back at the shop
    ('n9', 'narrator', "[warmly] Pop! Back in the shop, Rafiq Chacha had come for his radio."),
    ('r1', 'rafiq', "[seriously] Yesterday a message came on my phone. You won a lottery! Just send your bank number!"),
    ('c7', 'chutki', "[wisely] Chacha, did you answer?"),
    ('r2', 'rafiq', "[proudly] Never! I showed it to my son, and we blocked it."),
    ('k4', 'kabir', "[surprised] Even grown-ups get tricky messages?"),
    ('m4', 'mausa', "[warmly] Everybody does. That is why everybody needs someone to tell."),
    ('c8', 'chutki', "[proudly] I have you, Mausa-ji. And Bhaiya. And Chacha."),
    # ---- Tech Words
    ('p5', 'pixel', "[excited] Tech Words!"),
    ('p6', 'pixel', "[clearly] Online: when you use the internet, like a game or a message."),
    ('p7', 'pixel', "[clearly] Stranger: someone you don't know in real life, even if they are nice to you."),
    ('p8', 'pixel', "[clearly] Private: things that are yours to keep safe, like your name, school, home and photos."),
    ('p9', 'pixel', "[clearly] Block: a button that stops someone from sending you messages."),
    # ---- try it at home
    ('nt', 'narrator', "[warmly] Now here's something for you."),
    ('k5', 'kabir', "[gently] Make your own list of trusted grown-ups. Write down three people you can always tell, if anything online feels funny. Keep it by your bed."),
    ('c9', 'chutki', "[softly] Mine says Mummy, Papa, and Mausa-ji."),
    ('m5', 'mausa', "[touched] I am honoured to be on the list."),
    # ---- heart-to-heart and sign-off
    ('nh', 'narrator', "[softly] Some people online pretend to be friends so they can find out about you. It's not your fault if someone sends you a message like that. You don't have to answer, and you will never be in trouble for telling. Your name, your school, your home and your photos are yours to keep safe. If anything online ever makes your tummy feel funny, stop, and tell a grown-up you trust. Just like Chutki did. That's the bravest button of all."),
    ('m6', 'mausa', "[warmly] Stop. Don't answer. Tell someone you trust. This was The Ways of Computers."),
]
