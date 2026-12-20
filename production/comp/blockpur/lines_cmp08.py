"""Every spoken line of The Ways of Computers S1 E8 "Chutki Moves the Robot" (Blockpur), in order.

(line id, who, text). Text in [brackets] is an Eleven v3 audio tag: it shapes the voice and never shows on screen.
Teaches: giving exact directions, sequences, and repeating steps (loops).
Scenes: real shop cold open (Nani sends a special egg for the Blockpur hens; Pixel asks for a delivery) -> in Blockpur,
the Hole Field: Jeebo must carry the egg across; "Go there!" does nothing; "Forward!" makes him walk forward, and
forward; cliffhanger: Jeebo at the edge of a deep hole, egg in hand -> intro -> "Stop!" -> exact steps on a grid:
forward two, turn right, forward three -> "repeat forward four times" -> egg safe -> shop -> Tech Words -> try it ->
heart-to-heart.
Staging: in the shop nobody stands in front of the PC screen (Mausa-ji on the desk left, Chutki under, Kabir right).
"""
LINES = [
    # ---- cold open: the shop, a precious egg
    ('n1', 'narrator', "[warmly] One morning, Nani sent a very special parcel to Fix-It Point. Inside, wrapped in a soft cloth, was one golden egg."),
    ('c1', 'chutki', "[amazed] Nani says it's for the Blockpur hens. It's the egg that hatches the first chick of the year!"),
    ('p1', 'pixel', "[from the screen] Bring it in! But the hen house is across the Hole Field. Only Jeebo can carry it safely."),
    ('k1', 'kabir', "[confidently] Easy. Chutki, you can give Jeebo the directions."),
    ('c2', 'chutki', "[excited] Me? Yes! Bug number eight: how hard can it be to move a robot?"),
    ('m1', 'mausa', "[doubtfully] Famous last words. Chalo."),
    ('n2', 'narrator', "[playfully] The Hole Field was a field full of holes. Big ones. Deep ones. And Jeebo held the golden egg very, very carefully."),
    ('c3', 'chutki', "[pointing] Jeebo, go there!"),
    ('j1', 'jeebo', "[confused] Jee? Where is there?"),
    ('c4', 'chutki', "[impatiently] There! THERE! Okay... forward!"),
    ('j2', 'jeebo', "[marching] Jee! Forward. Forward. Forward. Forward..."),
    ('k2', 'kabir', "[alarmed] Chutki, he's not stopping!"),
    ('cz', 'chutki', "[screaming] Jeebo! The HOLE! You're right at the edge!"),
    # ---- stop
    ('c5', 'chutki', "[shouting] STOP!"),
    ('j3', 'jeebo', "[wobbling] Jee! Stopped. Toes over the edge. Egg is safe. Jeebo is a little scared."),
    ('n3', 'narrator', "[gently] Chutki's heart was thumping. She felt cross, and a little bit like crying."),
    ('c6', 'chutki', "[upset] Why won't he listen to me? He's being naughty!"),
    ('m2', 'mausa', "[kindly] He is not naughty, beta. He does exactly what you say. Go there makes sense to you and me. But Jeebo does not know where there is."),
    ('p2', 'pixel', "[gently] And forward doesn't say when to stop. He needs exact steps."),
    # ---- exact steps on the grid
    ('n4', 'narrator', "[curious] Pixel lit up the field like a grid of squares, so every step was one square."),
    ('k3', 'kabir', "[helpfully] Count the squares, Chutki. How many forward after the turn?"),
    ('c7', 'chutki', "[carefully] Two. Jeebo, back one. Then turn right. Forward two."),
    ('j4', 'jeebo', "[steady] Jee. Back one. Turn right. Forward two. Done."),
    ('c8', 'chutki', "[carefully] Turn left. Forward three."),
    ('j5', 'jeebo', "[steady] Jee. Left. Forward, forward, forward. Not one more."),
    ('m3', 'mausa', "[pleased] See? Clear steps, in the right order. That is called a sequence."),
    # ---- repeat
    ('n5', 'narrator', "[curious] Then she reached the long straight path, and noticed something."),
    ('c9', 'chutki', "[thinking] Forward, forward, forward, forward. Why say it four times?"),
    ('c10', 'chutki', "[proudly] Jeebo, repeat forward four times!"),
    ('j6', 'jeebo', "[delighted] Jee! Repeating! One, two, three, four. Jeebo likes repeating."),
    ('p3', 'pixel', "[excited] That's a loop! Computers use loops so they don't have to say the same thing again and again."),
    ('g1', 'gadbad', "[giggling] Gad-bad! Repeat forever! Forever!"),
    ('k4', 'kabir', "[laughing] Nope. Four times, then stop. A good loop knows when to stop."),
    ('g2', 'gadbad', "[sadly] Gad... bad..."),
    # ---- the egg arrives
    ('n6', 'narrator', "[gently] One last turn, one last step. And the golden egg reached the other side, safe and whole."),
    ('j7', 'jeebo', "[softly] Jee. Egg delivered."),
    ('n7', 'narrator', "[warmly] And just as Jeebo put it down... crack. A tiny blocky chick looked up and said, peep."),
    ('c11', 'chutki', "[overjoyed] The first chick of the year! Thank you, Jeebo! Sorry I called you naughty."),
    ('j8', 'jeebo', "[happily] Jee. Chutki gives very good directions now."),
    # ---- back at the shop
    ('n8', 'narrator', "[warmly] Pop! Back in the shop, Rafiq Chacha was lost on the phone."),
    ('r1', 'rafiq', "[flustered] My friend says come to his house, it's near the tree. Which tree? There are a hundred trees!"),
    ('c12', 'chutki', "[wisely] Chacha, ask him for exact steps. How many lanes, which way to turn, and where to stop."),
    ('r2', 'rafiq', "[impressed] Second lane, turn left, third house, blue door. Arre, now I can find it!"),
    ('m4', 'mausa', "[dryly] She learned it from a robot. I taught the robot."),
    # ---- Tech Words
    ('p4', 'pixel', "[excited] Tech Words!"),
    ('p5', 'pixel', "[clearly] Instruction: one exact step, like forward two."),
    ('p6', 'pixel', "[clearly] Sequence: steps in the right order."),
    ('p7', 'pixel', "[clearly] Loop: repeating some steps, like forward four times."),
    ('p8', 'pixel', "[clearly] Direction: which way to go, like left or right."),
    # ---- try it at home
    ('nt', 'narrator', "[warmly] Now here's a game for you."),
    ('k5', 'kabir', "[excited] Play Robot! Guide someone across the room with their eyes closed. Only say forward, back, left, right, and stop!"),
    ('c13', 'chutki', "[giggling] I guided Mausa-ji into the laddoo box!"),
    ('m5', 'mausa', "[happily] That one I did not mind."),
    # ---- heart-to-heart and sign-off
    ('nh', 'narrator', "[softly] Telling someone exactly what you mean is not easy. Chutki got cross at first, and then she realised Jeebo wasn't being naughty. He just needed clearer words. People are a bit like that too. When someone doesn't understand you, try saying it in smaller, clearer steps. Tonight, play a game: guide someone across the room with their eyes closed, using only forward, left and right."),
    ('m6', 'mausa', "[warmly] Exact steps, the right order, and repeat when you can. This was The Ways of Computers."),
]
