import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
os.environ.setdefault("BB_EXT", "s5e02")
from bbanim import ext; ext.load("s5e02")
from episodes.build.dsl import *
TWO = lambda bp=None, fp=None, be="happy", fe="smile": {"baby": c(0.29, 0.95, be, bp), "baba": c(0.73, 1.0, fe, fp)}
STORY = [[1.0, 0.5, 0.5], [1.07, 0.5, 0.53]]
S = [
 title_shot("s5e02_jars", "Baba & Baby. Season 5: The Action Manual", "Episode 2: The Fish That Grew", "Episode two: The Fish That Grew."),
 shot("s5e02_fair", [
   b("N", "The Kali Puja fair had opened in the park. Baby had one coupon. Ring toss. First ring, bounced off. Second ring, bounced off.", tts="[neutral]The Kali Puja fair had opened in the park. Baby had one coupon. [tease]Ring toss. First ring, bounced off. Second ring, bounced off.", sfx="boing"),
   b("N", "Third ring. It spun... it wobbled... and dropped right over a bottle!", tts="[mystery]Third ring. It spun... it wobbled... [excited]and dropped right over a bottle!", sfx="twinkle", set={"baby": {"expr": "surprised"}}),
   b("tublu", "No way!", "shocked", set={"tublu": {"expr": "shock"}}, hop=True),
   b("B", "Way. A fish the size of my fingernail. I'm naming him Tiny.", tts="[proud]Way. [warm]A fish the size of my fingernail. I'm naming him Tiny.", set={"baby": {"expr": "smug", "prop": "s5e02_bag"}}, sfx="pop", pause=1.0),
  ], music="fun", cast={"baby": c(0.32, 0.95, "think"), "tublu": c(0.72, 0.8, "happy", y=0.98)}),
 shot("bedroom", [
   b("B", "Baba. Is it me, or is Tiny... bigger?", tts="[curious]Baba. [thinking]Is it me, or is Tiny... [surprised]bigger?", set={"baby": {"expr": "confused"}}),
   b("F", "That fish has been working out.", "tease", set={"baba": {"enter": True}}, pause=0.6),
   b("N", "A week later, he was the length of Baby's hand. Red bucket. New name: Not-So-Tiny.", "tease", set={"baby": {"prop": "s5e02_bucket", "expr": "shock"}}, sfx="whoosh"),
   b("B", "Baba, this fish is speedrunning growing up.", "whine", pause=0.8),
  ], music="fun", cast={"baby": c(0.29, 0.95, "happy", "s5e02_glass"), "baba": c(0.73, 1.0, "smile")}),
 shot("s5e02_bath", [
   b("N", "Not-So-Tiny moved into the bathtub. That lasted one evening. Ma went in to wash her hair, and found a fish looking up at her.", "tease", set={"ma": {"enter": True, "expr": "shock"}}, sfx="sting"),
   b("N", "Ma didn't scream. She just gave Baba a very long, very silent look.", "laugh", pause=1.2),
   b("F", "Okay. New plan.", "small", set={"baba": {"enter": True, "expr": "scared"}}, pause=1.0),
  ], music="fun", cast={"ma": c(0.3, 0.95, "neutral"), "baba": c(0.75, 1.0, "smile")}, cam=[[1.0, 0.5, 0.55], [1.06, 0.5, 0.58]]),
 shot("s5e02_tank", [
   b("dutta", "A fish? Excellent. Fish eat mosquito larvae. He can pay his rent in mosquitoes.", tts="[surprised]A fish? [excited]Excellent. [sure]Fish eat mosquito larvae. [tease]He can pay his rent in mosquitoes.", set={"dutta": {"expr": "happy"}}),
   b("N", "Into Mr Dutta's old cement tank he went.", "wonder", set={"baby": {"prop": None}}, sfx="pop"),
   b("B", "Not-So-Tiny is now officially Medium. And he'll outgrow this too, won't he.", tts="[proud]Not-So-Tiny is now officially Medium. [disappointed]And he'll outgrow this too, won't he."),
   b("F", "Probably. Funny thing. There's a story exactly like this. About three thousand years old.", tts="[thinking]Probably. [mystery]Funny thing. There's a story exactly like this. About three thousand years old.", set={"baba": {"enter": True}}, pause=1.0),
  ], cast={"baby": c(0.24, 0.92, "happy", "s5e02_bucket"), "dutta": c(0.52, 0.85, "smile", y=0.92, z=-1), "baba": c(0.78, 1.0, "smile")}),
 shot("lane_flood", [
   b("N", "That night, Kolkata rain. The lane became a brown river, and a plastic chair floated past, like it had a meeting to get to.", tts="[mystery]That night, Kolkata rain. [neutral]The lane became a brown river, [laugh]and a plastic chair floated past, like it had a meeting to get to."),
   b("B", "Tublu says paper boat race in the lane! I'm going down!", "excited", set={"baby": {"expr": "grin", "prop": "phone_spin"}}),
   b("F", "Stop. Floodwater is the one water you never play in. What's under it?", "sure", set={"baba": {"expr": "neutral"}}),
   b("B", "Brown. Just brown.", "thinking", set={"baby": {"expr": "think", "prop": None}}),
   b("F", "Exactly. Maybe an open drain. A manhole with no lid. A fallen wire. And if it's moving, fifteen centimetres can knock a grown-up off their feet.", "warm"),
   b("B", "Fifteen? That's half my school ruler!", "shocked", set={"baby": {"expr": "shock"}}),
   b("N", "The chair floated back the other way. Upside down.", "laugh", sfx="boing"),
   b("B", "Texting Tublu. Race in your bathtub. Ask your Ma first. Trust me.", "tease", set={"baby": {"expr": "smug"}}),
   b("B", "Okay. Story. Now. It's raining, it's atmospheric, I'm ready.", tts="[sure]Okay. Story. Now. [excited]It's raining, it's atmospheric, I'm ready.", pause=0.8),
  ], cast=TWO(be="happy"), cap_box=True),
 shot("s5e02_manu", [
   b("F", "It's in the Shatapatha Brahmana, from the White Yajur Veda. A man called Manu was washing his hands, when a fish came into his hands.", "mystery", sfx="twinkle"),
   b("B", "Manu? Like a menu?", "tease"),
   b("F", "Like the first human. And the tiny fish spoke. Rear me, and I will save you.", tts="[warm]Like the first human. [wonder]And the tiny fish spoke. [mystery]Rear me, and I will save you."),
   b("B", "Bro was negotiating.", "laugh", pause=0.6),
  ], cam=STORY),
 shot("s5e02_jars", [
   b("F", "The fish said, while we are small, there is great danger for us. Fish eats fish.", "mystery"),
   b("F", "Keep me in a jar. When I outgrow it, dig a pit. When I outgrow that, take me to the sea.", "warm"),
   b("B", "Jar. Pit. Sea. Glass. Bucket. Tank. Baba, that's literally my fish!", tts="[thinking]Jar. Pit. Sea. [surprised]Glass. Bucket. Tank. [excited]Baba, that's literally my fish!", sfx="pop", pause=0.8),
  ], cam=[[1.0, 0.5, 0.5], [1.05, 0.5, 0.56]]),
 shot("s5e02_ship", [
   b("F", "The fish grew huge. It told Manu the very year the flood would come, and to build a ship.", "mystery"),
   b("B", "The first flood alert. With the year! Better than the weather app.", "laugh"),
   b("F", "When the waters rose, Manu tied the ship's rope to the fish's horn.", "wonder", sfx="whoosh"),
   b("B", "The fish had a horn?!", "shocked"),
   b("F", "In this story, yes. And it pulled the ship to the northern mountain.", tts="[tease]In this story, yes. [wonder]And it pulled the ship to the northern mountain.", pause=0.6),
  ], cap_box=True, cam=[[1.0, 0.5, 0.55], [1.1, 0.45, 0.6]]),
 shot("s5e02_mountain", [
   b("F", "I have saved you, said the fish. Tie the ship to a tree. Come down slowly, as the water goes down.", "warm"),
   b("F", "Notice. Manu didn't jump in and swim around. He waited, tied up safe.", "sure"),
   b("B", "Floodwater rules. Three thousand years old.", "proud", pause=0.8),
  ], cap_box=True, cam=STORY),
 shot("lane_flood", [
   b("M", "Later, in the Puranas, this fish becomes Matsya, the first avatar of Vishnu. You'll meet him again one day.", tts="[warm]Later, in the Puranas, this fish becomes Matsya, the first avatar of Vishnu. [mystery]You'll meet him again one day.", set={"ma": {"enter": True}}),
   b("M", "But in this Veda book, the oldest telling, he's just a small fish who asked for help. And someone said yes. Your Grandpa taught me that.", "warm", set={"ma": {"expr": "soft"}}),
   b("B", "So the small one you protect... might be the one who saves you.", "wonder", set={"baby": {"expr": "think"}}),
   b("F", "That's the rule.", "warm", pause=1.0),
  ], cast={"baby": c(0.27, 0.92, "happy"), "ma": c(0.52, 0.9, "smile", y=0.88, z=-1), "baba": c(0.76, 1.0, "smile")}, cap_box=True),
 shot("s5e02_tank_clean", [
   b("N", "Two weeks later, the lane was dry, and the building was worried about dengue mosquitoes.", tts="[neutral]Two weeks later, the lane was dry, [disappointed]and the building was worried about dengue mosquitoes."),
   b("dutta", "No larvae. Not one. Your fish ate them all.", tts="[surprised]No larvae. Not one. [proud]Your fish ate them all.", set={"dutta": {"expr": "happy"}}),
   b("B", "He paid his rent! He's not Medium any more. He's Sir.", "proud", set={"baby": {"expr": "laugh"}}, hop=True, pause=1.0),
  ], cast={"baby": c(0.24, 0.92, "happy"), "dutta": c(0.52, 0.85, "smile", "torch", y=0.92, z=-1), "baba": c(0.78, 1.0, "smile")}),
 shot("s5e02_pond", [
   b("N", "When Sir outgrew the tank, the kids carried him to the park pond. A very serious procession.", "tease"),
   b("N", "Baby tipped the bucket. He flicked his tail once, and was gone.", "wonder", set={"baby": {"prop": None, "expr": "soft"}}, sfx="twinkle"),
   b("B", "He's in his sea now.", "warm", pause=1.2),
  ], cast={"baby": c(0.3, 0.92, "smile", "s5e02_bucket"), "tublu": c(0.6, 0.78, "smile", y=0.98, z=-1), "mishti": c(0.8, 0.72, "smile", y=0.98, z=-1)}),
 shot("bedroom", [
   b("B", "Rule two. Protect the small. The small one you help might be the one who saves you.", "proud", set={"baby": {"expr": "smile"}}),
   b("B", "Floodwater is for looking at, not walking in. And never put a fish in Ma's bathtub.", "laugh", set={"baby": {"expr": "grin"}}, pause=0.8),
  ], cast={"baby": c(0.29, 0.92, "think", "s5e02_manual")}),
 shot("kitchen", [
   b("B", "Ma? Mr Dutta says a tortoise would also eat mosquito larvae, so...", "whine", set={"baby": {"expr": "grin"}}),
   b("N", "Ma turned round. She said nothing. Just the look. The long, silent bathtub look.", "laugh", set={"ma": {"expr": "smug"}}, sfx="sting", pause=0.8),
   b("B", "Okay. New plan.", "small", set={"baby": {"expr": "scared"}}),
   b("F", "Next week. Diwali sale.", "mystery", set={"baba": {"enter": True}}),
   b("B", "Shopping?!", "excited", set={"baby": {"expr": "surprised"}}, hop=True),
   b("F", "Greed. We'll see.", "tease", pause=1.4),
  ], cast={"baby": c(0.29, 0.92, "happy"), "ma": c(0.55, 0.95, "neutral", y=0.9, z=-1), "baba": c(0.78, 1.0, "smile")}),
]
CARDS = [
 drop(),
 verse("SB 1.8.1.1", "Shatapatha Brahmana · 1.8.1.1", "तस्यावनेनिजानस्य\nमत्स्यः पाणी आपेदे", "tasyāvanenijānasya\nmatsyaḥ pāṇī āpede", "As he was washing, a fish came into his hands."),
 verse("SB 1.8.1.2", "Shatapatha Brahmana · 1.8.1.2", "स हास्मै वाचमुवाद\nबिभृहि मा पारयिष्यामि त्वा", "sa hāsmai vācam uvāda\nbibhṛhi mā pārayiṣyāmi tvā", "It spoke to him: Rear me, and I will save you!"),
 verse("SB 1.8.1.3", "Shatapatha Brahmana · 1.8.1.3 (part)", "यावद्वै क्षुल्लका भवामः\nउत मत्स्य एव मत्स्यं गिलति", "yāvad vai kṣullakā bhavāmaḥ\nuta matsya eva matsyaṃ gilati", "While we are small, danger is great for us: fish swallows fish."),
 verse("SB 1.8.1.5", "Shatapatha Brahmana · 1.8.1.5 · first half", "तस्य शृङ्गे\nनावः पाशं प्रतिमुमोच", "tasya śṛṅge\nnāvaḥ pāśam pratimumoca", "To its horn he tied the rope of the ship..."),
 verse("SB 1.8.1.5", "Shatapatha Brahmana · 1.8.1.5 · second half", "तेनैतमुत्तरं\nगिरिमतिदुद्राव", "tenaitam uttaraṃ\ngirim atidudrāva", "...and so he sped to the northern mountain."),
 text("Nugget", ["Protect the small.", "The small one you help might be the one who saves you."]),
 text("Explore with Baby", ["Jar, pit, sea: what does something small you look after need as it grows?", "Half a ruler: 15 cm of moving water can knock a person over. Never walk or play in floodwater; keep away from drains, wires and electric poles.", "After rain, empty standing water in pots and saucers with a grown-up."]),
 text("Sources", ["Shatapatha Brahmana 1.8.1.1-6 (White Yajur Veda; Eggeling). The Puranas later tell this fish as Matsya (Season 8).", "Flood safety: US National Weather Service; J&K Disaster Management flood do's and don'ts.", "Callback: The Partridge Problem (S5 Ep 1)."]),
 nxt("Next: Don't Be Greedy, Bro", "Season 5 · Ep 3"),
]
save("s5e02", "The Fish That Grew", S, CARDS)
