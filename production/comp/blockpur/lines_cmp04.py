"""Every spoken line of The Ways of Computers S1 E4 "Ye Button Kya Karta Hai?" (Blockpur), in order.

(line id, who, text). Text in [brackets] is an Eleven v3 audio tag: it shapes the voice and never shows on screen.
Teaches: input and output devices, and what icons and buttons mean. Ask first when you're not sure.
Scenes: real shop cold open (a new machine full of buttons, a runaway printer; cliffhanger: Mausa-ji buried in paper,
a red button blinking) -> intro -> Blockpur: the Button Bazaar, every button a little door (doors in, doors out),
icons are signs on the doors -> the red button -> back in the shop -> Tech Words -> try it -> heart-to-heart.
Staging: in the shop nobody stands in front of the PC screen (Mausa-ji on the desk left, Chutki under, Kabir right).
"""
LINES = [
    # ---- cold open: Fix-It Point, a new machine
    ('n1', 'narrator', "[playfully] Some people see a button and think, I wonder what that does? Chutki is one of those people."),
    ('k1', 'kabir', "[excited] Rafiq Chacha sent it for repairs. A printer, a scanner AND a copier, all in one box!"),
    ('c1', 'chutki', "[amazed] Look at all the buttons! Bhaiya, what does this one do?"),
    ('k2', 'kabir', "[quickly] Chutki, wait, don't..."),
    ('c2', 'chutki', "[giggling] Too late! Ooh, it's humming! And this one? And THIS one?"),
    ('m1', 'mausa', "[alarmed] Arre, arre! Why is it printing? Who told it to print?"),
    ('k3', 'kabir', "[worried] Bug number four. What does each button actually do?"),
    ('n2', 'narrator', "[mysteriously] The printer printed. And printed. And would not stop. Paper everywhere, on the floor, on the desk, on Mausa-ji."),
    ('m2', 'mausa', "[muffled] Help! I am under a mountain of paper!"),
    ('cz', 'chutki', "[scared] Bhaiya... the big red button just started blinking. Should I press it?"),
    # ---- into Blockpur
    ('p1', 'pixel', "[urgently] Nobody press anything! Come inside. I'll show you what every button means."),
    # ---- the Button Bazaar
    ('n3', 'narrator', "[warmly] In Blockpur, every button had a little door behind it. Some doors let things in. Some doors let things out."),
    ('j1', 'jeebo', "[cheerfully] Jee! Welcome to the Button Bazaar! Jeebo keeps every door."),
    ('p2', 'pixel', "[excited] Watch this. Kabir, type your name on the keyboard."),
    ('k4', 'kabir', "[typing] K, A, B, I, R."),
    ('j2', 'jeebo', "[cheerfully] Jee! Five letters coming IN through the keyboard door!"),
    ('m3', 'mausa', "[wisely] The keyboard is an input. Input means something goes INTO the computer."),
    ('c3', 'chutki', "[curious] And the mouse? The clicky one, not you, Mausa-ji."),
    ('m4', 'mausa', "[dryly] Thank you for clearing that up. Yes, the mouse is an input too. So is a microphone, and a camera."),
    ('n4', 'narrator', "[curious] Then Pixel led them to the other side of the bazaar, where the doors opened outwards."),
    ('p3', 'pixel', "[playfully] These are the doors coming OUT. The screen shows you things. The speaker lets you hear things."),
    ('j3', 'jeebo', "[proudly] And the printer puts things on paper. Jee!"),
    ('k5', 'kabir', "[thoughtful] So the printer is an output. And Chutki's buttons kept telling it, print, print, print."),
    ('c4', 'chutki', "[sheepishly] Oops. I made a paper mountain."),
    # ---- the signs on the doors
    ('n5', 'narrator', "[curious] Above every door hung a tiny picture. A little speaker. A little printer. A little house."),
    ('p4', 'pixel', "[excited] These little pictures are called icons. They are signs that tell you what a button does."),
    ('c5', 'chutki', "[guessing] A speaker picture means sound! A house picture means... go home?"),
    ('m5', 'mausa', "[warmly] Very good. Read the little picture before you press. It is like reading the sign before you open a door."),
    ('g1', 'gadbad', "[giggling] Gad-bad! Press everything! Press everything!"),
    ('j4', 'jeebo', "[alarmed] Jee! The Gadbads are pressing all the print buttons!"),
    ('k6', 'kabir', "[determined] Chutki, look for the stop sign! The square one!"),
    ('c6', 'chutki', "[proudly] Found it! A square means stop!"),
    ('j5', 'jeebo', "[relieved] Jee. Printing stopped. Phew."),
    ('g2', 'gadbad', "[sadly] Gad... bad..."),
    # ---- the blinking red button
    ('n6', 'narrator', "[gently] And the blinking red button? Chutki remembered it. And this time, she decided to ask first."),
    ('c7', 'chutki', "[carefully] Mausa-ji, what does the red button do? I want to know before I press it."),
    ('m6', 'mausa', "[proudly] That is the cleverest question of the day. The red light only means the paper tray is empty. Nothing to press."),
    ('k7', 'kabir', "[laughing] It was asking for more paper! After all that printing!"),
    # ---- back at the shop
    ('n7', 'narrator', "[warmly] Pop! Back in the shop, the printer was quiet, and Mausa-ji climbed out of the paper, one sheet at a time."),
    ('m7', 'mausa', "[huffing] I have had enough printing for one lifetime."),
    ('c8', 'chutki', "[cheekily] Mausa-ji, can I press just ONE more button? The one with the little house?"),
    ('k8', 'kabir', "[laughing] Read the sign first!"),
    ('c9', 'chutki', "[proudly] I did! It takes the screen home. See?"),
    # ---- Tech Words
    ('p5', 'pixel', "[excited] Tech Words!"),
    ('p6', 'pixel', "[clearly] Input: something that goes into the computer, like a keyboard or a mouse."),
    ('p7', 'pixel', "[clearly] Output: something that comes out, like a screen, a speaker or a printer."),
    ('p8', 'pixel', "[clearly] Icon: a little picture that tells you what a button does."),
    ('p9', 'pixel', "[clearly] Device: one machine, like a printer or a phone."),
    # ---- try it at home
    ('nt', 'narrator', "[warmly] Now here's a game for you."),
    ('k9', 'kabir', "[excited] Find a remote at home. Look at each little picture, and guess what it does, before you press it. Then ask a grown-up if you were right!"),
    ('c10', 'chutki', "[giggling] I guessed eight out of ten!"),
    ('m8', 'mausa', "[dryly] And the other two turned on the fan."),
    # ---- heart-to-heart and sign-off
    ('nh', 'narrator', "[softly] Being curious is wonderful. Never stop wondering what a button does. But Chutki learned something today: it's smart to look at the little picture first, and to ask a grown-up when you're not sure. Asking isn't being scared. Asking is being clever. Tomorrow, look at a remote or a phone at home, and try to guess what each button does before you press it."),
    ('m9', 'mausa', "[warmly] Inputs go in. Outputs come out. And when in doubt, ask. This was The Ways of Computers."),
]
