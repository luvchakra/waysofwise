"""Every spoken line of The Ways of Computers S1 E6 "The Giant Laddoo Problem" (Blockpur), in order.

(line id, who, text). Text in [brackets] is an Eleven v3 audio tag: it shapes the voice and never shows on screen.
Teaches: breaking a big problem into small parts (decomposition).
Scenes: real shop cold open (Mausa-ji's birthday is tomorrow; the kids promise the biggest laddoo in Blockpur) -> in
Blockpur, Jeebo builds a laddoo as tall as a house; it starts to roll; cliffhanger: rolling straight at the Output
Window -> intro -> stop it, then the real problem: how to make a birthday laddoo at all -> Kabir feels stuck ->
"one bite at a time": four small jobs on the Job Board -> a perfect laddoo -> shop -> Tech Words -> try it ->
heart-to-heart.
Staging: in the shop nobody stands in front of the PC screen (Mausa-ji on the desk left, Chutki under, Kabir right).
"""
LINES = [
    # ---- cold open: the shop, a secret plan
    ('n1', 'narrator', "[playfully] Have you ever tried to eat a laddoo bigger than your whole house? Neither had Kabir. But that was about to be the problem."),
    ('c1', 'chutki', "[whispering] Bhaiya, Mausa-ji's birthday is tomorrow! What do we give him?"),
    ('k1', 'kabir', "[whispering] His favourite thing in the world. A laddoo!"),
    ('c2', 'chutki', "[excited] Not just a laddoo. The BIGGEST laddoo in all of Blockpur!"),
    ('m1', 'mausa', "[suspicious] Why are you two whispering? And why do you keep looking at me?"),
    ('k2', 'kabir', "[innocently] No reason! Bug number six. How do you make something really, really big?"),
    ('n2', 'narrator', "[playfully] So the children slipped into Blockpur, and asked Jeebo for help. That was their first mistake."),
    ('j1', 'jeebo', "[cheerfully] Jee! Biggest laddoo! Building now!"),
    ('c3', 'chutki', "[amazed] It's as tall as a house!"),
    ('k3', 'kabir', "[worried] Jeebo... why is it wobbling?"),
    ('cz', 'chutki', "[screaming] It's ROLLING! Straight at the Output Window!"),
    # ---- stop the laddoo
    ('n3', 'narrator', "[excited] Down the hill it went, bigger than a bus, with Jeebo rolling after it."),
    ('p1', 'pixel', "[urgently] Kabir! Tell Jeebo something! Anything!"),
    ('k4', 'kabir', "[shouting] Jeebo! Build a wall! Right there!"),
    ('j2', 'jeebo', "[strained] Jee! Wall... built!"),
    ('n4', 'narrator', "[relieved] Thump. The giant laddoo bumped into the wall, and stopped. And then it fell apart into a thousand crumbs."),
    ('c4', 'chutki', "[sadly] Our laddoo... it's just crumbs now."),
    # ---- feeling stuck
    ('n5', 'narrator', "[gently] Kabir looked at the crumbs. Mausa-ji's birthday was tomorrow. The job felt too big. He didn't know where to start, and his tummy felt tight and worried."),
    ('k5', 'kabir', "[quietly] I don't know how to do it. It's too much. Mixing, rolling, sweets, decorating... and only one night."),
    ('p2', 'pixel', "[kindly] Kabir, it's okay to feel stuck. Let's ask someone wise."),
    ('m2', 'mausa', "[warmly] Beta, how do you eat a laddoo?"),
    ('k6', 'kabir', "[confused] Um... one bite at a time?"),
    ('m3', 'mausa', "[smiling] Exactly. And that is how you MAKE one too. Break the big job into small jobs."),
    # ---- the Job Board
    ('n6', 'narrator', "[warmly] So they made a Job Board. One big job at the top. Four small jobs underneath."),
    ('c5', 'chutki', "[excited] Job one: mix the besan and the ghee. That's me!"),
    ('k7', 'kabir', "[determined] Job two: roll it into balls. I'll do that."),
    ('j3', 'jeebo', "[cheerfully] Job three: shape them nice and round. Jee! Jeebo is good at round."),
    ('p3', 'pixel', "[brightly] Job four: decorate! I'll make them sparkle!"),
    ('m4', 'mausa', "[chuckling] And my job? I am the taster."),
    ('c6', 'chutki', "[giggling] Mausa-ji, it's YOUR birthday. You're not allowed to know!"),
    ('n7', 'narrator', "[curious] One little job at a time, the impossible thing became easy. Mix. Roll. Shape. Sparkle."),
    ('g1', 'gadbad', "[giggling] Gad-bad! Do all the jobs at once!"),
    ('k8', 'kabir', "[firmly] No thank you, Gadbads. One job at a time works better."),
    ('g2', 'gadbad', "[sadly] Gad... bad..."),
    # ---- the birthday
    ('n8', 'narrator', "[warmly] The next morning, on a little plate, sat a little tower of perfect laddoos. Not as big as a house. Just big enough for a mouse."),
    ('c7', 'chutki', "[cheerfully] Happy birthday, Mausa-ji!"),
    ('m5', 'mausa', "[touched] For me? Oh, children. These are the best laddoos in all of Blockpur. And in all of the bazaar too."),
    ('k9', 'kabir', "[proudly] We broke it into four small jobs. And each one was easy!"),
    # ---- back at the shop
    ('n9', 'narrator', "[warmly] Pop! Back in the shop, Rafiq Chacha had come with a big box."),
    ('r1', 'rafiq', "[kindly] Happy birthday, old friend. I also made laddoos. Twenty of them, all by myself!"),
    ('k10', 'kabir', "[curious] Chacha, how did you make twenty?"),
    ('r2', 'rafiq', "[laughing] Same way. First all the mixing. Then all the rolling. Small jobs, beta!"),
    ('c8', 'chutki', "[excited] Computers do that too! Mausa-ji said so!"),
    ('m6', 'mausa', "[happily] Today I have so many laddoos, I will need to break eating them into small jobs too."),
    # ---- Tech Words
    ('p4', 'pixel', "[excited] Tech Words!"),
    ('p5', 'pixel', "[clearly] Decompose: breaking a big problem into smaller parts."),
    ('p6', 'pixel', "[clearly] Task: one small job that is part of a bigger one."),
    ('p7', 'pixel', "[clearly] Plan: the list of tasks, in order."),
    ('p8', 'pixel', "[clearly] Team: friends who each take a task."),
    # ---- try it at home
    ('nt', 'narrator', "[warmly] Now here's a game for you."),
    ('k11', 'kabir', "[excited] Pick one big job, like tidying your room. Break it into three small jobs. Books on the shelf. Toys in the box. Clothes in the basket. Then do just one!"),
    ('c9', 'chutki', "[proudly] I did the toys!"),
    ('m7', 'mausa', "[dryly] Into my cabinet, I notice."),
    # ---- heart-to-heart and sign-off
    ('nh', 'narrator', "[softly] When something feels too big, like a messy room or a long homework, it's normal to feel stuck. Kabir felt stuck too. Computers have a trick for this, and it works for people as well: break the big thing into small pieces, and do just one piece. Then the next. Tonight, pick one big job, and break it into three small ones. You'll be surprised how light it feels."),
    ('m8', 'mausa', "[warmly] One bite at a time. One job at a time. This was The Ways of Computers."),
]
