"""Every spoken line of The Ways of Computers S1 E3 "Where Did My Drawing Go?" (Blockpur), in order.

(line id, who, text). Text in [brackets] is an Eleven v3 audio tag: it shapes the voice and never shows on screen.
ALL-CAPS words are stressed by the voice and stay in caps in the captions.
Teaches: RAM (memory that forgets when the power goes off), storage (the Sandook Vault that keeps), and Save.
"""
LINES = [
    # ---- cold open: Fix-It Point, an evening, Chutki's peacock
    ('n1', 'narrator', "[warmly] One evening at Fix-It Point, Chutki drew the most beautiful peacock of her whole life."),
    ('c1', 'chutki', "[proudly] Bhaiya, look! My peacock has a HUNDRED feathers!"),
    ('k1', 'kabir', "[impressed] Whoa. Chutki, that's really, really good."),
    ('m1', 'mausa', "[kindly] Magnificent. Have you saved it?"),
    ('c2', 'chutki', "[confused] Saved it? From what?"),
    ('k2', 'kabir', "[curious] Bug number three. Where do things go when the power goes off?"),
    ('n2', 'narrator', "[mysteriously] And just then, the fan slowed down. The lights blinked. And the screen went... black."),
    ('c3', 'chutki', "[scared] Bhaiya? I can't see anything!"),
    ('k3', 'kabir', "[relieved] It's okay, it's back. The power's back."),
    ('cz', 'chutki', "[heartbroken] My peacock... Bhaiya, where did my peacock GO?"),
    # ---- into Blockpur
    ('n3', 'narrator', "[gently] Chutki's eyes filled up. She had worked on that peacock for a whole hour."),
    ('p1', 'pixel', "[kindly] Don't cry, Chutki. Come with me. I'll show you where your peacock went."),
    ('m2', 'mausa', "[softly] Chalo. Let's find out together."),
    # ---- the Thinking Table
    ('n4', 'narrator', "[warmly] So Pixel took her hand and led her into Blockpur, to a little room called the Thinking Table, where everything you are working on sits for a while."),
    ('j1', 'jeebo', "[cheerfully] Jee! Welcome to the Thinking Table! Everything you are working on, Jeebo keeps right here."),
    ('p2', 'pixel', "[excited] It's super fast! Jeebo can grab anything on this table in a blink!"),
    ('c4', 'chutki', "[hopeful] Then my peacock was here?"),
    ('j2', 'jeebo', "[sadly] Jee. It was. Right here. Until..."),
    ('g1', 'gadbad', "[giggling] Gad-bad! Lights off!"),
    ('n5', 'narrator', "[curious] But the Thinking Table had a secret. When the light went out, everything on it was swept away."),
    ('c5', 'chutki', "[shocked] Everything's GONE! Just like my peacock!"),
    ('j3', 'jeebo', "[matter-of-fact] Jee. The Thinking Table only remembers while the light is on. Light off, table clean."),
    ('m3', 'mausa', "[wisely] Computers call this table the memory, or RAM. It is very quick. But it forgets everything when the power goes."),
    ('k4', 'kabir', "[curious] Then where do things stay? Somewhere must remember!"),
    ('p3', 'pixel', "[excited] Follow me! To the Sandook Vault!"),
    # ---- the Sandook Vault
    ('n6', 'narrator', "[warmly] Only the things put safely inside the Sandook Vault stayed. Light or no light."),
    ('m4', 'mausa', "[warmly] Whatever you put in a Sandook stays there, even when the power is off. Computers call this storage."),
    ('c6', 'chutki', "[curious] Then how do I put my peacock in a Sandook?"),
    ('p4', 'pixel', "[playfully] With a magic word!"),
    ('k5', 'kabir', "[excited] Save! The magic word is SAVE!"),
    # ---- draw it again, and save
    ('c7', 'chutki', "[determined] Okay. I'll draw it again. Even better this time."),
    ('n7', 'narrator', "[playfully] So Chutki learned a new magic word. Save. And she said it again, and again, and again."),
    ('c8', 'chutki', "[excited] Save! ...Save! ...SAVE!"),
    ('j4', 'jeebo', "[cheerfully] Jee! Saved, saved, and saved!"),
    ('g2', 'gadbad', "[giggling] Gad-bad! Lights off!"),
    ('c9', 'chutki', "[overjoyed] It's still there! My peacock is safe in the Sandook!"),
    ('m5', 'mausa', "[warmly] Saving is like putting your drawing in your school bag before the bell rings."),
    ('k6', 'kabir', "[thoughtful] So the Thinking Table is quick but forgetful. And the Sandook is a little slower, but it keeps things safe."),
    ('g3', 'gadbad', "[sadly] Gad... bad..."),
    # ---- back at the shop
    ('n8', 'narrator', "[warmly] Pop! Back in the shop, the lights were on, the fan was spinning, and Rafiq Chacha had come by."),
    ('r1', 'rafiq', "[kindly] Lost your drawing, beta? When I was your age, I lost my whole homework notebook in the rain."),
    ('c10', 'chutki', "[curious] What did you do?"),
    ('r2', 'rafiq', "[warmly] I wrote it all again. Better. And this time, I kept it in a plastic bag."),
    ('k7', 'kabir', "[amazed] Chacha, that's saving!"),
    ('p5', 'pixel', "[excited] Saving is everywhere! Photos saved on a phone. A game that saves your level. Even a recipe saved in Nani's diary!"),
    ('c11', 'chutki', "[proudly] From now on, I'll press Save every five minutes."),
    ('m6', 'mausa', "[dryly] Every five minutes. That is a LOT of saving."),
    ('c12', 'chutki', "[cheekily] Better safe than sorry, Mausa-ji!"),
    # ---- Tech Words
    ('p6', 'pixel', "[excited] Tech Words!"),
    ('p7', 'pixel', "[clearly] RAM: the quick memory that forgets when the power goes off."),
    ('p8', 'pixel', "[clearly] Storage: where a computer keeps things safe, even with the power off."),
    ('p9', 'pixel', "[clearly] Save: putting your work into storage."),
    ('p10', 'pixel', "[clearly] File: one saved thing, like one drawing or one story."),
    # ---- try it at home
    ('nt', 'narrator', "[warmly] Now here's a game for you."),
    ('k8', 'kabir', "[excited] Play Thinking Table! Put five toys on a table. Look for ten seconds, then cover them, and say what you remember. That's your RAM! Now write the list on paper. That's your storage!"),
    ('c13', 'chutki', "[giggling] Paper doesn't forget!"),
    ('m7', 'mausa', "[dryly] Unless Chutki turns it into a paper boat."),
    # ---- heart-to-heart and sign-off
    ('nh', 'narrator', "[softly] Losing something you made is a very sad feeling. It's okay to feel sad about it. Chutki did too. But now she knows that a computer has two kinds of remembering: a quick one that forgets, and a safe one that keeps. So when you make something you love, on paper or on a screen, keep it somewhere safe. And if it ever gets lost, remember: you made it once. You can make it again, even better."),
    ('m8', 'mausa', "[warmly] Quick memory forgets. Storage keeps. So save, save, save. This was The Ways of Computers."),
]
