"""Every spoken line of The Ways of Computers S1 E7 "The Map That Left Things Out" (Blockpur), in order.

(line id, who, text). Text in [brackets] is an Eleven v3 audio tag: it shapes the voice and never shows on screen.
Teaches: abstraction, keeping only what matters.
Scenes: real shop cold open (Kabir proudly draws a map of Blockpur with every block, flower and cloud) -> in Blockpur,
Chutki follows it and walks into a lake -> the map blows away; cliffhanger: lost in Ret Ghati at sunset -> intro ->
Pixel floats up high: only paths and big places -> the friends draw a new map with only what matters -> home before
dark -> shop -> Tech Words -> try it -> heart-to-heart.
Staging: in the shop nobody stands in front of the PC screen (Mausa-ji on the desk left, Chutki under, Kabir right).
"""
LINES = [
    # ---- cold open: the shop, the perfect map
    ('n1', 'narrator', "[gently] Kabir loved drawing maps. And today, he had drawn the most perfect map of Blockpur ever made."),
    ('k1', 'kabir', "[proudly] Every block. Every flower. Every cloud. I even drew the bugs on the leaves!"),
    ('c1', 'chutki', "[squinting] Bhaiya, it's so... full. Where's the road?"),
    ('k2', 'kabir', "[confidently] It's in there somewhere. Bug number seven: can a map have too MUCH on it? No way!"),
    ('m1', 'mausa', "[doubtfully] Hmm. Let us test it. Chalo."),
    ('n2', 'narrator', "[playfully] So Chutki held the map, and followed it into Blockpur. Left at the third flower. Right at the cloud shaped like a mango..."),
    ('c2', 'chutki', "[confidently] Straight ahead, past the blue bit!"),
    ('n3', 'narrator', "[playfully] The blue bit was a lake. Splash."),
    ('c3', 'chutki', "[spluttering] Bhaiya! The blue bit was WATER!"),
    ('n4', 'narrator', "[mysteriously] Then a hot wind came across the sand, and whoosh, the map flew up, up and away. The sun was going down."),
    ('cz', 'chutki', "[scared] Bhaiya... the map's gone. Where ARE we? Which way is home?"),
    # ---- lost in Ret Ghati
    ('n5', 'narrator', "[gently] They were lost in Ret Ghati, and everything looked the same. Sand. More sand. One cactus."),
    ('k3', 'kabir', "[upset] My map had everything in it. Why didn't it work?"),
    ('m2', 'mausa', "[kindly] Because with everything in it, beta, you could not find anything."),
    ('p1', 'pixel', "[brightly] I have an idea! I'll float up high and look down."),
    # ---- the view from above
    ('n6', 'narrator', "[curious] Pixel floated up, and up. From up there, you couldn't see the flowers or the little stones. Just the paths, and the big places."),
    ('p2', 'pixel', "[calling down] I can see the Input Gate! And the Forge! And the road home! But I can't see a single flower from here."),
    ('c4', 'chutki', "[thinking] So the flowers don't matter for finding the way?"),
    ('m3', 'mausa', "[wisely] Not for finding the way. A good map keeps only what you need, and leaves the rest out, on purpose."),
    # ---- the new map
    ('n7', 'narrator', "[warmly] So they drew a new map together, right there in the sand. Only the roads. Only the gate, the forge, the vault, and home."),
    ('j1', 'jeebo', "[cheerfully] Jee! Jeebo will draw it big. Road. Gate. Forge. Vault. Home. Done!"),
    ('k4', 'kabir', "[surprised] That's it? Five things?"),
    ('c5', 'chutki', "[happily] And I can read it in one second!"),
    ('g1', 'gadbad', "[giggling] Gad-bad! Add more clouds! Add more flowers!"),
    ('k5', 'kabir', "[laughing] No thanks, Gadbads. We're leaving those out on purpose."),
    ('g2', 'gadbad', "[sadly] Gad... bad..."),
    ('n8', 'narrator', "[playfully] And this time, Chutki didn't walk into a single lake."),
    # ---- back at the shop
    ('n9', 'narrator', "[warmly] Pop! Back in the shop, Rafiq Chacha was looking at his phone."),
    ('r1', 'rafiq', "[puzzled] My nephew sent me a map to his wedding. It shows every shop in the city!"),
    ('k6', 'kabir', "[eagerly] Chacha, can I draw you a better one? Only the roads you need!"),
    ('r2', 'rafiq', "[impressed] Three lines and a star? Now THAT I can follow."),
    ('c6', 'chutki', "[proudly] Bhaiya leaves things out now. On purpose."),
    ('m4', 'mausa', "[dryly] He still draws every whisker when he draws me."),
    ('k7', 'kabir', "[laughing] Some things matter, Mausa-ji!"),
    # ---- Tech Words
    ('p3', 'pixel', "[excited] Tech Words!"),
    ('p4', 'pixel', "[clearly] Abstraction: keeping only what matters, and leaving the rest out."),
    ('p5', 'pixel', "[clearly] Detail: a small part that you may or may not need."),
    ('p6', 'pixel', "[clearly] Model: a simple picture of something big, like a map."),
    ('p7', 'pixel', "[clearly] Symbol: a little drawing that stands for something, like a star for home."),
    # ---- try it at home
    ('nt', 'narrator', "[warmly] Now here's a game for you."),
    ('k8', 'kabir', "[excited] Draw a map from your bed to the kitchen. Only the things you need to find your way. Door. Hallway. Kitchen. That's it!"),
    ('c7', 'chutki', "[giggling] I drew the fridge extra big."),
    ('m5', 'mausa', "[dryly] That is not abstraction. That is hunger."),
    # ---- heart-to-heart and sign-off
    ('nh', 'narrator', "[softly] Sometimes, being clever means knowing what to leave out. Kabir wanted his map to be perfect, but a good map is not the one with the most things. It's the one with the right things. Computer people call this abstraction. You can try it: draw a map from your bed to the kitchen, with only the things you need to find your way."),
    ('m6', 'mausa', "[warmly] Keep what matters. Leave out the rest. This was The Ways of Computers."),
]
