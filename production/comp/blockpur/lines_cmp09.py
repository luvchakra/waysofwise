"""Every spoken line of The Ways of Computers S1 E9 "Hardware or Software?" (Blockpur), in order.

(line id, who, text). Text in [brackets] is an Eleven v3 audio tag: it shapes the voice and never shows on screen.
Teaches: the difference between the machine you touch (hardware) and the instructions inside it (software).
Scenes: real shop cold open (the shop computer won't start; Kabir opens the case and every part looks fine; Pixel,
faint on the screen: "the body is fine, the thinking is broken"; cliffhanger: they shrink and fall into the computer,
toward a dark, silent Forge) -> intro -> inside: wires, fans, chips, all still -> Mausa-ji: hardware vs software ->
Chutki: hands and the harmonium song -> the torn Recipe Scroll, written again neatly -> the Forge lights up ->
shop -> Tech Words -> try it -> heart-to-heart.
Staging: in the shop nobody stands in front of the PC screen (Mausa-ji on the desk left, Chutki under, Kabir right).
"""
LINES = [
    # ---- cold open: the shop, a computer that won't start
    ('n1', 'narrator', "[curious] One morning, Kabir pressed the power button on the shop computer. And nothing happened. Well, almost nothing."),
    ('k1', 'kabir', "[worried] The fan is spinning. The lights are on. But the screen just stays black!"),
    ('c1', 'chutki', "[helpfully] Did you try pressing it harder?"),
    ('k2', 'kabir', "[determined] Let's look inside. Bug number nine: what's broken if nothing's broken?"),
    ('n2', 'narrator', "[curious] Kabir opened the case. Wires. Fans. Little green boards with shiny chips. Everything was in its place."),
    ('m1', 'mausa', "[puzzled] Every part looks perfect. Not one wire is loose."),
    ('p1', 'pixel', "[faintly] Kabir... the body is fine. Something inside the thinking is broken..."),
    ('c2', 'chutki', "[scared] Pixel's voice is so small! Bhaiya, the screen is pulling us in again!"),
    ('cz', 'chutki', "[screaming] We're SHRINKING! We're falling into the computer! And it's so dark down there!"),
    # ---- inside the computer
    ('n3', 'narrator', "[curious] Inside the computer, everything you could touch was there. The wires, the fans, the little chips. But nothing was moving. And the Forge was dark and silent."),
    ('j1', 'jeebo', "[sadly] Jee... Jeebo cannot work. No instructions came today."),
    ('k3', 'kabir', "[confused] But everything is here! The chips, the wires, Jeebo... what's missing?"),
    ('m2', 'mausa', "[wisely] Children, a computer has two halves. The body you can touch, that is hardware. Wires, chips, the screen, the keyboard."),
    ('m3', 'mausa', "[wisely] And the instructions that tell it what to do, those are software. You cannot touch software. But without it, the hardware just sits and waits."),
    ('c3', 'chutki', "[thinking] So hardware is like my hands. And software is like the song I'm playing on the harmonium!"),
    ('m4', 'mausa', "[delighted] Shabash! Hands with no song make no music. A song with no hands, nobody hears."),
    # ---- the torn scroll
    ('n4', 'narrator', "[curious] Pixel led them deeper, to the very first room in the Forge, where the Starting Scroll was kept."),
    ('p2', 'pixel', "[weakly] This scroll tells everything how to wake up. Look at it."),
    ('k4', 'kabir', "[gasping] It's torn in half! The words are all jumbled!"),
    ('g1', 'gadbad', "[giggling] Gad-bad! We were playing tug of war!"),
    ('c4', 'chutki', "[firmly] Gadbads! That's not a toy! That's the computer's thinking!"),
    ('g2', 'gadbad', "[sadly] Gad... bad... sorry..."),
    # ---- writing it again
    ('n5', 'narrator', "[warmly] So they sat down together, and wrote the Starting Scroll again, neatly, one line at a time."),
    ('k5', 'kabir', "[reading] Step one: wake up the fans. Step two: wake up the screen. Step three: wake up Pixel."),
    ('j2', 'jeebo', "[hopeful] Step four: give Jeebo instructions! Jee!"),
    ('c5', 'chutki', "[cheerfully] And step five: no tug of war with the scroll!"),
    ('n6', 'narrator', "[excited] And as the last word was written, the Forge lit up. Whoosh. The fans hummed. The chips sparkled. And Pixel glowed bright again."),
    ('p3', 'pixel', "[brightly] I'm back! Thank you, friends! The hardware was fine all along. It was the software that needed fixing."),
    ('g3', 'gadbad', "[sheepishly] Gad-bad... can we help next time? Without pulling?"),
    ('k6', 'kabir', "[kindly] Okay. But hands off the scroll."),
    # ---- back at the shop
    ('n7', 'narrator', "[warmly] Pop! Back in the shop, the screen came on with a happy little chime. And Rafiq Chacha came in with his radio."),
    ('r1', 'rafiq', "[sadly] My radio plays nothing but crackle. Is it broken inside?"),
    ('k7', 'kabir', "[thinking] Chacha, the radio is the hardware. Maybe it just needs the right station. That's like its software!"),
    ('r2', 'rafiq', "[delighted] Arre wah! Old songs! You fixed it without a single screwdriver!"),
    ('c6', 'chutki', "[proudly] Sometimes you fix the hands. Sometimes you fix the song."),
    ('m5', 'mausa', "[warmly] Very wise. And now I will fix my software. With a nap."),
    # ---- Tech Words
    ('p4', 'pixel', "[excited] Tech Words!"),
    ('p5', 'pixel', "[clearly] Hardware: the parts of a computer you can touch."),
    ('p6', 'pixel', "[clearly] Software: the instructions that tell the hardware what to do."),
    ('p7', 'pixel', "[clearly] Program: one set of instructions, like a game or a drawing app."),
    ('p8', 'pixel', "[clearly] Start up: when a computer wakes up and follows its first instructions."),
    # ---- try it at home
    ('nt', 'narrator', "[warmly] Now here's a game for you."),
    ('k8', 'kabir', "[excited] Hardware or software? Look around your home. A TV is hardware. The cartoon on it is software. A phone is hardware. The game on it is software. How many can you find?"),
    ('c7', 'chutki', "[giggling] My tummy is hardware. My appetite is software!"),
    ('m6', 'mausa', "[dryly] And both are always hungry."),
    # ---- heart-to-heart and sign-off
    ('nh', 'narrator', "[softly] You have hardware too. Your hands, your feet, your eyes. And you have something like software: everything you've learned, from tying your laces to saying sorry. The best part? You can keep adding new software every single day, just by learning. What's one new thing you learned today?"),
    ('m7', 'mausa', "[warmly] Hardware you can touch. Software tells it what to do. This was The Ways of Computers."),
]
