import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
os.environ.setdefault("BB_EXT", "s5e02")
from bbanim import ext; ext.load("s5e02")
from episodes.build.dsl import *
TWO = lambda bp=None, fp=None, be="happy", fe="smile": {"baby": c(0.29, 0.95, be, bp), "baba": c(0.73, 1.0, fe, fp)}
STORY = [[1.0, 0.5, 0.5], [1.07, 0.5, 0.53]]
S = [
 title_shot("s5e02_jars", "Baba & Baby. Season 5: The Action Manual", "Episode 2: The Fish That Grew", "Episode two: The Fish That Grew."),
 shot("s5e02_fair", [
   b("N", "The Kali Puja fair had one last night. Baby had one last coupon.", tts="[neutral]The Kali Puja fair had one last night. [tease]Baby had one last coupon."),
   b("N", "She spent it on the ring toss. First ring. Bounced off. Second ring. Bounced off.", "tease", sfx="boing"),
   b("N", "Third ring. It spun... it wobbled... and dropped right over a bottle!", tts="[mystery]Third ring. It spun... it wobbled... [excited]and dropped right over a bottle!", sfx="twinkle", set={"baby": {"expr": "surprised"}}),
   b("tublu", "No way!", "shocked", set={"tublu": {"expr": "shock"}}, hop=True),
   b("B", "Way.", "proud", set={"baby": {"expr": "smug", "prop": "s5e02_bag"}}, sfx="pop"),
   b("N", "The prize: a bag of water, with a grey fish the size of her fingernail.", "warm"),
   b("B", "I'm naming him Tiny.", "proud", set={"baby": {"expr": "happy"}}, pause=1.0),
  ], music="fun", cast={"baby": c(0.32, 0.95, "think"), "tublu": c(0.72, 0.8, "happy", y=0.98)}),
 shot("bedroom", [
   b("N", "Tiny lived in a glass on Baby's desk.", "warm"),
   b("N", "On the fourth morning, Baby frowned at the glass.", "mystery"),
   b("B", "Baba. Is it me, or is Tiny... bigger?", tts="[curious]Baba. [thinking]Is it me, or is Tiny... [surprised]bigger?", set={"baby": {"expr": "confused"}}),
   b("F", "That fish has been working out.", "tease", set={"baba": {"enter": True}}, pause=0.8),
   b("N", "A week later, Tiny was the length of Baby's hand. He moved into a red bucket.", "tease", set={"baby": {"prop": "s5e02_bucket", "expr": "shock"}}, sfx="whoosh"),
   b("B", "New name. Not-So-Tiny. Baba, this fish is speedrunning growing up.", tts="[sure]New name. Not-So-Tiny. [whine]Baba, this fish is speedrunning growing up."),
   b("F", "Fair fish are often baby carp. Give them space and food, and they grow fast.", "warm", pause=1.0),
  ], music="fun", cast={"baby": c(0.29, 0.95, "happy", "s5e02_glass"), "baba": c(0.73, 1.0, "smile")}),
 shot("s5e02_bath", [
   b("N", "Not-So-Tiny moved into the bathtub. That lasted exactly one evening.", "tease"),
   b("N", "Ma went in to wash her hair, and found a fish looking up at her.", "mystery", set={"ma": {"enter": True, "expr": "shock"}}, sfx="sting"),
   b("N", "Ma didn't scream. She just gave Baba a very long, very silent look.", "laugh", hold=None, pause=1.2),
   b("F", "Okay. New plan.", "small", set={"baba": {"enter": True, "expr": "scared"}}, pause=1.0),
  ], music="fun", cast={"ma": c(0.3, 0.95, "neutral"), "baba": c(0.75, 1.0, "smile")}, cam=[[1.0, 0.5, 0.55], [1.06, 0.5, 0.58]]),
 shot("s5e02_tank", [
   b("N", "The new plan was Mr Dutta's old cement tank behind the building. Water lilies. And mosquitoes.", "warm"),
   b("dutta", "A fish? Excellent. Fish eat mosquito larvae. He can pay his rent in mosquitoes.", tts="[surprised]A fish? [excited]Excellent. [sure]Fish eat mosquito larvae. [tease]He can pay his rent in mosquitoes.", set={"dutta": {"expr": "happy"}}),
   b("N", "Baby tipped the bucket. Not-So-Tiny shot into the tank and vanished under a lily pad.", "wonder", set={"baby": {"prop": None}}, sfx="pop"),
   b("B", "He's going to outgrow this too, isn't he.", "disappointed", set={"baby": {"expr": "sad"}}),
   b("F", "Probably. Funny thing. There's a story exactly like this. About three thousand years old.", tts="[thinking]Probably. [mystery]Funny thing. There's a story exactly like this. About three thousand years old.", set={"baba": {"enter": True}}, pause=1.0),
  ], cast={"baby": c(0.24, 0.92, "happy", "s5e02_bucket"), "dutta": c(0.52, 0.85, "smile", y=0.92, z=-1), "baba": c(0.78, 1.0, "smile")}),
 shot("lane_flood", [
   b("N", "That night, it rained. Kolkata rain. The lane became a brown river, and a plastic chair floated past, like it had somewhere to be.", tts="[mystery]That night, it rained. Kolkata rain. [neutral]The lane became a brown river, [laugh]and a plastic chair floated past, like it had somewhere to be."),
   b("B", "Okay. Story. Now. It's raining, it's atmospheric, I'm ready.", tts="[sure]Okay. Story. Now. [excited]It's raining, it's atmospheric, I'm ready."),
   b("F", "It's in the Shatapatha Brahmana, a book of the White Yajur Veda. The horse one, from last week.", "warm"),
   b("F", "In it, there's a man called Manu.", "mystery"),
   b("B", "Like a menu?", "tease", set={"baby": {"expr": "grin"}}),
   b("F", "Like the first human.", "warm", pause=0.8),
  ], cast=TWO(be="happy"), cap_box=True),
 shot("s5e02_manu", [
   b("F", "One morning, Manu was washing his hands, when a fish came into his hands.", "mystery", sfx="twinkle"),
   b("F", "A tiny fish. And it spoke. Rear me, and I will save you.", tts="[wonder]A tiny fish. And it spoke. [mystery]Rear me, and I will save you."),
   b("B", "Bro was negotiating.", "laugh"),
   b("F", "Manu said, save me from what? The fish said, a flood will carry away all these creatures. I will save you from that.", "mystery"),
   b("F", "So Manu asked. How do I look after you?", "tease"),
   b("B", "Valid.", "sure", pause=0.8),
  ], cam=STORY),
 shot("s5e02_jars", [
   b("F", "The fish said, while we are small, there is great danger for us. Fish eats fish.", "mystery"),
   b("F", "Keep me in a jar. When I outgrow it, dig a pit. When I outgrow that, take me to the sea.", "warm"),
   b("B", "Jar. Pit. Sea. Glass. Bucket. Tank. Baba, that's literally Not-So-Tiny!", tts="[thinking]Jar. Pit. Sea. [surprised]Glass. Bucket. Tank. [excited]Baba, that's literally Not-So-Tiny!", sfx="pop", pause=0.8),
  ], cam=[[1.0, 0.5, 0.5], [1.05, 0.5, 0.56]]),
 shot("s5e02_ship", [
   b("F", "The fish grew huge, so Manu took it to the sea. It told him when the flood would come, and to build a ship.", "mystery"),
   b("F", "When the waters rose, the fish swam up to the ship. And Manu tied the ship's rope to the fish's horn.", "wonder", sfx="whoosh"),
   b("B", "The fish had a horn?!", "shocked"),
   b("F", "In this story, yes. And it pulled the ship all the way to the northern mountain.", tts="[tease]In this story, yes. [wonder]And it pulled the ship all the way to the northern mountain.", pause=0.8),
  ], cap_box=True, cam=[[1.0, 0.5, 0.55], [1.1, 0.45, 0.6]]),
 shot("s5e02_mountain", [
   b("F", "I have saved you, said the fish. Tie the ship to a tree. Come down slowly, as the water goes down.", "warm"),
   b("F", "The flood swept everything else away. But Manu was saved.", "mystery", sfx="gong"),
   hold(3),
  ], cap_box=True, cam=STORY),
 shot("lane_flood", [
   b("M", "Do you know what I love about that version? It's the oldest one, right there in a Veda book.", tts="[warm]Do you know what I love about that version? [mystery]It's the oldest one, right there in a Veda book.", set={"ma": {"enter": True}}),
   b("M", "Later, in the Puranas, the fish becomes Matsya, the first avatar of Vishnu. You'll meet him again one day, Baby.", "mystery"),
   b("M", "But in this telling, the fish doesn't even have a name.", "warm"),
   b("B", "It's just a fish?", "surprised", set={"baby": {"expr": "surprised"}}),
   b("M", "Just a small fish who asked for help. And someone said yes. Your Grandpa taught me that.", "warm", set={"ma": {"expr": "soft"}}),
   b("M", "And Manu gave us our word for human. Manava. Manushya. We're all Manu's children.", "proud"),
   b("B", "So the small one you protect... might be the one who saves you.", "wonder", set={"baby": {"expr": "think"}}),
   b("F", "That's the rule.", "warm", pause=1.0),
  ], cast={"baby": c(0.27, 0.92, "happy"), "ma": c(0.52, 0.9, "smile", y=0.88, z=-1), "baba": c(0.76, 1.0, "smile")}, cap_box=True),
 shot("s5e02_tank_clean", [
   b("N", "Two weeks later, the lane was dry. But now the whole building was worried about dengue mosquitoes.", tts="[neutral]Two weeks later, the lane was dry. [disappointed]But now the whole building was worried about dengue mosquitoes."),
   b("dutta", "No larvae. Not one. Your fish ate them all.", tts="[surprised]No larvae. Not one. [proud]Your fish ate them all.", set={"dutta": {"expr": "happy"}}),
   b("B", "He paid his rent!", "proud", set={"baby": {"expr": "laugh"}}, hop=True),
   b("F", "Cities do this too. Little fish in ponds, eating mosquito larvae. Small fish, protecting a big city.", "warm", pause=1.0),
  ], cast={"baby": c(0.24, 0.92, "happy"), "dutta": c(0.52, 0.85, "smile", "torch", y=0.92, z=-1), "baba": c(0.78, 1.0, "smile")}),
 shot("s5e02_pond", [
   b("N", "When he outgrew the tank, the kids carried him to the park pond. A very serious procession.", "tease"),
   b("N", "Baby tipped the bucket. The fish flicked his tail once, and was gone.", "wonder", set={"baby": {"prop": None, "expr": "soft"}}, sfx="twinkle"),
   b("B", "He's in his sea now.", "warm", pause=1.2),
  ], cast={"baby": c(0.3, 0.92, "smile", "s5e02_bucket"), "tublu": c(0.6, 0.78, "smile", y=0.98, z=-1), "mishti": c(0.8, 0.72, "smile", y=0.98, z=-1)}),
 shot("bedroom", [
   b("N", "That night, Baby opened The Action Manual.", "warm"),
   b("B", "Rule two. Protect the small. The small one you help might be the one who saves you.", "proud", set={"baby": {"expr": "smile"}}),
   b("B", "Also. Never put a fish in Ma's bathtub.", "laugh", set={"baby": {"expr": "grin"}}),
   b("F", "Next week. Diwali sale.", "mystery", set={"baba": {"enter": True}}),
   b("B", "Shopping?!", "excited", set={"baby": {"expr": "surprised"}}, hop=True),
   b("F", "Greed. We'll see.", "tease", pause=1.4),
  ], cast={"baby": c(0.29, 0.92, "think", "s5e02_manual"), "baba": c(0.73, 1.0, "smile")}),
]
CARDS = [
 drop(),
 verse("SB 1.8.1.1", "Shatapatha Brahmana · 1.8.1.1", "तस्यावनेनिजानस्य\nमत्स्यः पाणी आपेदे", "tasyāvanenijānasya\nmatsyaḥ pāṇī āpede", "As he was washing, a fish came into his hands."),
 verse("SB 1.8.1.2", "Shatapatha Brahmana · 1.8.1.2", "स हास्मै वाचमुवाद\nबिभृहि मा पारयिष्यामि त्वा", "sa hāsmai vācam uvāda\nbibhṛhi mā pārayiṣyāmi tvā", "It spoke to him: Rear me, and I will save you!"),
 verse("SB 1.8.1.3", "Shatapatha Brahmana · 1.8.1.3 (part)", "यावद्वै क्षुल्लका भवामः\nउत मत्स्य एव मत्स्यं गिलति", "yāvad vai kṣullakā bhavāmaḥ\nuta matsya eva matsyaṃ gilati", "While we are small, danger is great for us: fish swallows fish."),
 verse("SB 1.8.1.5", "Shatapatha Brahmana · 1.8.1.5", "तस्य शृङ्गे नावः पाशं प्रतिमुमोच\nतेनैतमुत्तरं गिरिमतिदुद्राव", "tasya śṛṅge nāvaḥ pāśam pratimumoca\ntenaitam uttaraṃ girim atidudrāva", "To its horn he tied the ship's rope, and so he sped to the northern mountain."),
 text("Nugget", ["Protect the small.", "The small one you help might be the one who saves you."]),
 text("Explore with Baby", ["Jar, pit, sea: what does something small you look after need as it grows?", "After rain, empty standing water in pots and saucers with a grown-up.", "Ask a grandparent about a big Kolkata flood. How did people help?"]),
 text("Sources", ["Shatapatha Brahmana 1.8.1.1-6 (White Yajur Veda; Eggeling's translation). The Puranas later tell this fish as Matsya (Season 8).", "Callback: The Partridge Problem (S5 Ep 1)."]),
 nxt("Next: Don't Be Greedy, Bro", "Season 5 · Ep 3"),
]
save("s5e02", "The Fish That Grew", S, CARDS)
