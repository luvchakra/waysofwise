"""Every spoken line of The Ways of Computers S1 E2 "The Nimbu Pani Algorithm" (Blockpur), in order.

(line id, who, text). Text in [brackets] is an Eleven v3 audio tag: it shapes the voice and never shows on screen.
ALL-CAPS words are stressed by the voice and stay in caps in the captions.
Voices: voices.json (oont = Mausa-ji's voice, pitched down). Audio: voices/cmp02/<line id>.mp3.
"""
LINES = [
    # ---- cold open: Fix-It Point, a hot May afternoon
    ('n1', 'narrator', "[warmly] It was the hottest afternoon of May. The fan at Fix-It Point had given up, and so had Chutki."),
    ('c1', 'chutki', "[whining] Bhaiya, I'm melting. I'm turning into a puddle."),
    ('p1', 'pixel', "[panicked] Emergency! Emergency! Blockpur's sun is stuck on HOT! The whole of Ret Ghati is thirsty!"),
    ('k1', 'kabir', "[surprised] Can't Jeebo help?"),
    ('p2', 'pixel', "[sadly] Jeebo wants to make nimbu pani. But he doesn't know HOW!"),
    ('c2', 'chutki', "[excited] I know how! I make it with Nani every summer!"),
    ('m1', 'mausa', "[grandly] Then you, my dear, are needed. [excited] Chalo, andar chalte hain!"),
    ('k2', 'kabir', "[curious] Bug number two. How do you tell a computer to do something it has never done before?"),
    # ---- cold open, inside: the lemon tower (cliffhanger)
    ('n2', 'narrator', "[playfully] In Blockpur it was so hot that even the blocks were sweating."),
    ('c3', 'chutki', "[excited] Jeebo! Make nimbu pani!"),
    ('j1', 'jeebo', "[cheerfully] Jee! Squeezing lemons!"),
    ('n3', 'narrator', "[mysteriously] And Jeebo squeezed. And squeezed. And squeezed..."),
    ('p3', 'pixel', "[panicked] Uh-oh. That's a LOT of lemons!"),
    ('cz', 'chutki', "[screaming] Bhaiyaaa! It's falling on US!"),
    # ---- Ret Ghati
    ('n4', 'narrator', "[warmly] Phew. The lemons rolled away into the sand. Nobody was squashed. Not even a little bit."),
    ('o1', 'oont', "[sighs] Hmmmmph."),
    ('j2', 'jeebo', "[cheerfully] Jee! Friends! Jeebo is ready to make nimbu pani. Jeebo only needs the steps."),
    ('n5', 'narrator', "[playfully] Now, Jeebo is a very good robot. He does exactly what you say. Not what you mean. What you say."),
    ('m2', 'mausa', "[kindly] Steps go on the Recipe Scroll, Chutki. Tell him."),
    ('c4', 'chutki', "[excited] Easy! Put sugar. Squeeze lemon. Pour water. Stir. Drink!"),
    ('j3', 'jeebo', "[proudly] Jee! Step one: put sugar."),
    ('o2', 'oont', "[confused] Hmmph?"),
    ('j4', 'jeebo', "[proudly] Jee! Step two: squeeze lemon."),
    ('k3', 'kabir', "[shocked] AAH! My eye!"),
    ('j5', 'jeebo', "[proudly] Jee! Step three: pour water."),
    ('m3', 'mausa', "[spluttering] WHERE, Chutki? Pour it WHERE?"),
    ('c5', 'chutki', "[sheepishly] ...In the glass?"),
    ('m4', 'mausa', "[firmly] Then say so! Jeebo does exactly what you say. Not what you MEAN. Every step must be clear: what to do, and where."),
    # ---- Kabir rewrites the scroll
    ('n6', 'narrator', "[curious] So Kabir wiped his eye, picked up the scroll, and wrote very, very slowly."),
    ('k4', 'kabir', "[carefully] One: put the glass on the table."),
    ('k5', 'kabir', "[carefully] Two: pour water into the glass."),
    ('k6', 'kabir', "[carefully] Three: cut the lemon in half."),
    ('k7', 'kabir', "[carefully] Four: squeeze one half into the glass."),
    ('k8', 'kabir', "[carefully] Five: add sugar to the glass."),
    ('k9', 'kabir', "[carefully] Six: stir."),
    ('k10', 'kabir', "[carefully] Seven: give the glass to the Oont."),
    ('p4', 'pixel', "[happily] Seven shiny steps! Blip!"),
    # ---- the Gadbads strike
    ('g1', 'gadbad', "[giggling] Gad-bad-gad-bad!"),
    ('j6', 'jeebo', "[proudly] Jee! Step one: give the glass to the Oont."),
    ('o3', 'oont', "[sighs] Hmmmmph."),
    ('c6', 'chutki', "[shocked] He gave it BEFORE making it!"),
    ('m5', 'mausa', "[firmly] Same steps, wrong order, and it's useless. The order of the steps is called the sequence. And when a step goes wrong like that..."),
    ('p5', 'pixel', "[excited] It's a BUG! And finding it and fixing it is called DEBUGGING!"),
    # ---- the sugar mountain
    ('n7', 'narrator', "[gently] It went wrong. But nobody got angry. They just looked for the little mistake, and fixed it."),
    ('j7', 'jeebo', "[proudly] Jee! Glass. Water. Lemon, cut. Squeeze. Step five: add sugar."),
    ('k11', 'kabir', "[shocked] Jeebo, how much sugar is THAT?"),
    ('j8', 'jeebo', "[proudly] Jee! The scroll did not say how much. So Jeebo added all of it."),
    ('c7', 'chutki', "[delighted] Best nimbu pani EVER!"),
    ('m6', 'mausa', "[sarcastic] Best visit to the dentist ever."),
    ('k12', 'kabir', "[carefully] Five: add TWO spoons of sugar to the glass."),
    # ---- the stir that never stops
    ('j9', 'jeebo', "[proudly] Jee! Step six: stir."),
    ('n8', 'narrator', "[playfully] He stirred. And stirred. The square sun went down. The square moon came up. He was still stirring."),
    ('c8', 'chutki', "[curious] Jeebo? You can stop now."),
    ('j10', 'jeebo', "[cheerfully] Jee! Stop is not on the scroll. Jeebo will stir forever."),
    ('p6', 'pixel', "[panicked] FOREVER?! Glitch!"),
    ('m7', 'mausa', "[firmly] A good list of steps must know when it is finished. Otherwise a computer never stops."),
    ('k13', 'kabir', "[thinking] Then... six: stir until the sugar disappears. Then stop."),
    # ---- it works
    ('n9', 'narrator', "[warmly] The new scroll glowed. Every step clear, in the right order, with a place to stop."),
    ('o4', 'oont', "[happily] HMMMMM!"),
    ('c9', 'chutki', "[amazed] He made a hundred glasses in one second!"),
    ('k14', 'kabir', "[proudly] Super fast..."),
    ('c10', 'chutki', "[excited] ...not super smart! The smart part was OUR steps!"),
    ('m8', 'mausa', "[proudly] And that list has a name. An algorithm. Clear steps, in the right order, with nothing missing, that know when to stop."),
    ('g2', 'gadbad', "[sadly] Gad... bad..."),
    # ---- back at the shop
    ('n10', 'narrator', "[warmly] Pop! Back in the shop, Rafiq Chacha was making his evening chai."),
    ('r1', 'rafiq', "[warmly] Algorithm? Big word. You mean like my chai? Water, then chai patti, then boil, then milk, then sugar, boil again, then strain. Thirty years, same order."),
    ('c11', 'chutki', "[curious] And if you put the milk in last?"),
    ('r2', 'rafiq', "[dryly] Then it's not chai. It's a crime."),
    ('k15', 'kabir', "[amazed] Chacha's been running an algorithm every morning for thirty years!"),
    ('p7', 'pixel', "[excited] Algorithms everywhere! The map on Chacha's phone finding the shortest road. The washing machine: wash, rinse, spin. Even brushing your teeth!"),
    ('c12', 'chutki', "[excited] I'll write MY bedtime algorithm! One: brush teeth. Two: go to bed. Three: eat a gulab jamun."),
    ('k16', 'kabir', "[sarcastic] That's a bug."),
    ('m9', 'mausa', "[firmly] Debug it, please. Before the dentist does."),
    # ---- Tech Words
    ('p8', 'pixel', "[excited] Tech Words!"),
    ('p9', 'pixel', "[clearly] Algorithm: a list of steps to get a job done."),
    ('p10', 'pixel', "[clearly] Sequence: the order of the steps."),
    ('p11', 'pixel', "[clearly] Bug: a mistake in the steps."),
    ('p12', 'pixel', "[clearly] Debug: finding the mistake and fixing it."),
    # ---- try it at home
    ('nt', 'narrator', "[warmly] Now here's a game for you."),
    ('k17', 'kabir', "[excited] Play Robot Chef! Write the steps for making a jam sandwich. Give them to a grown-up, who becomes your robot and does EXACTLY what you wrote. Every time the robot goes wrong, debug your steps and try again!"),
    ('c13', 'chutki', "[giggling] Tip: say WHERE the jam goes."),
    ('m10', 'mausa', "[dryly] Learn from my wet fur."),
    # ---- heart-to-heart and sign-off
    ('nh', 'narrator', "[softly] Do you know what Chutki made today? Not just nimbu pani. She made an algorithm. That's a big word for a small thing: clear steps, in the right order, with a place to stop. Tonight, try telling someone at home how to make your favourite snack, one step at a time. And see if they can follow you exactly."),
    ('m11', 'mausa', "[warmly] Clear steps, the right order, and know when to stop. Think step by step. This was The Ways of Computers."),
]
