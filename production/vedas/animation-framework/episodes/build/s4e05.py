import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
BOSE, BISHU = "s4e05_bose", "s4e05_bishu"
ROOF = {"rohan": c(0.27, 0.9, "sad", "notebook"), "baby": c(0.5, 0.86, "neutral", y=0.9, z=-1), BOSE: c(0.75, 0.95, "smile", "s4e05_can")}
EVE = {"baby": c(0.27, 0.9, "think", "notebook"), "rohan": c(0.5, 0.84, "confused", y=0.9, z=-1), "baba": c(0.74, 1.0, "smile", "tea")}
S = [
 title_shot("rooftop_day", "Baba & Baby. Season 4: The Song Book", "Episode 5: The Man Under the Cart", "Episode five: The Man Under the Cart."),
 shot("rooftop_day", [
   b("N", "Rohan had been stuck on one maths problem for three days. And scratching for three days.", "tease", sfx="sting"),
   b("rohan", "Each number is the sum of the two before, times its position... I don't GET it!", tts="[curious]Each number is the sum of the two before, times its position... [whine]I don't get it!"),
   b("rohan", "My tutor says it's above Olympiad level. And the mosquitoes think I'm a buffet. Forty-two bites. I counted.", tts="[disappointed]My tutor says it's above Olympiad level. [whine]And the mosquitoes think I'm a buffet. Forty-two bites. I counted.", set={"rohan": {"expr": "wail"}}),
   b("N", "Old Mr Bose, a retired maths teacher, peered at the notebook. And laughed.", "warm", set={BOSE: {"expr": "laugh"}}, sfx="pop"),
   b(BOSE, "My brain is retired. But I know the best maths brain in this neighbourhood.", "tease"),
   b("rohan", "Who?", "surprised", set={"rohan": {"expr": "surprised"}}),
   b(BOSE, "The man under the car.", "mystery", set={BOSE: {"expr": "smug"}}, sfx="gong", pause=1.2),
  ], cast=ROOF),
 shot("street_dawn", [
   b("N", "Rohan took it literally. Next morning, he lay flat in the lane and looked under every parked car.", "tease", set={"rohan": {"expr": "think"}}),
   b("N", "Car one: Bhulu, fast asleep. Car two: a cricket ball. Car three: a very angry cat.", "laugh", sfx="boing"),
   b("N", "Rohan shot backwards and sat in a puddle.", "laugh", set={"rohan": {"expr": "shock"}}, sfx="whoosh", pause=0.6),
   b("B", "Feluda never sits in puddles. Feluda asks around.", "tease", set={"baby": {"expr": "smug"}}, pause=0.8),
  ], cast={"baby": c(0.3, 0.92, "happy"), "rohan": c(0.7, 0.9, "surprised"), "bhulu": c(0.5, 0.6, "neutral", y=1.0, z=1)}, music="fun"),
 shot("rooftop_eve", [
   b("F", "The Upanishads have a search like this. A king's only clue was... the man with the cart.", "mystery", set={"baba": {"enter": True}}),
   b("F", "It's in the Chandogya Upanishad, just before Satyakama's story. King Janashruti was rich and generous. And a bit proud of it.", "warm"),
   b("rohan", "A humble-brag king.", "tease", set={"rohan": {"expr": "grin"}}, pause=0.8),
  ], cast=EVE, music="fun"),
 shot("s4e05_swans", [
   b("F", "One night the king slept on his roof. Two swans flew over. The first said: careful! The king's glory might burn you!", "surprised", sfx="twinkle"),
   b("F", "And the other swan said: oh please. You talk about him as if he were Raikva, the man with the cart!", "tease", sfx="boing"),
   b("B", "Burn! The swan gave the king a one-star review.", "laugh", pause=1.0),
  ], cam=[[1.0, 0.5, 0.5], [1.08, 0.5, 0.42]]),
 shot("s4e05_cart", [
   b("F", "The king's servant searched every city. No Raikva. No map pin.", "mystery"),
   b("F", "And there he was. The greatest sage in the land, under a cart... scratching his itchy skin.", "laugh", sfx="boing", pause=0.6),
  ], cam=[[1.0, 0.5, 0.55], [1.1, 0.42, 0.62]]),
 shot("rooftop_eve", [
   b("N", "Everyone laughed. Then they looked at Rohan's hand. Scratching.", "tease", set={"rohan": {"expr": "shock"}}, pause=0.6),
   b("rohan", "Oh no. I'm Raikva.", "disappointed", set={"rohan": {"expr": "wail"}}, sfx="sting", pause=0.8),
   b("M", "Not yet, you're not. Give me that arm, and stop scratching.", "tease", set={"ma": {"enter": True}}),
   b("rohan", "But scratching feels so good!", "whine"),
   b("M", "For three seconds. Scratching makes a tiny pain. Your brain calms it with a chemical called serotonin, which turns the itch up.", "warm"),
   b("M", "Scientists found it in mice in 2014. So the itch comes back louder.", "tease"),
   b("B", "An itch loop. Like a video that autoplays.", "laugh", set={"baby": {"expr": "grin"}}),
   b("M", "Skin doctors say: a cool, damp cloth for five to ten minutes. And loose cotton in sticky weather.", "sure", set={"rohan": {"expr": "surprised"}}),
   b("rohan", "It's... actually working.", "wonder", set={"rohan": {"expr": "happy"}}, pause=0.8),
  ], cast={"baby": c(0.27, 0.9, "laugh"), "rohan": c(0.5, 0.84, "confused", y=0.9, z=-1), "ma": c(0.74, 0.95, "smile", "steelbowl")}, music="fun"),
 shot("s4e05_gifts", [
   b("M", "Now, the king came to Raikva with six hundred cows, a gold necklace and a chariot pulled by mules.", "warm"),
   b("rohan", "A mule-powered limo.", "tease"),
   b("M", "Raikva said: take your cows, your necklace and your chariot, and go away.", "tease", sfx="sting"),
   b("rohan", "WHAT?", "shocked"),
   b("M", "You can't buy it. The king came back humbler, ready to listen. Only then did Raikva teach him.", "warm", pause=1.0),
  ], cam=[[1.0, 0.5, 0.55], [1.06, 0.55, 0.6]]),
 shot("rooftop_eve", [
   b("N", "Ma lit a little diya, then blew it out. A thin line of smoke rose... and disappeared.", "wonder", set={"ma": {"prop": "s4e05_smoke", "expr": "soft"}}, sfx="twinkle", pause=0.8),
   b("M", "Raikva said: the wind is the great gatherer. When a fire goes out, where does it go? Into the air.", "mystery"),
  ], cast={"baby": c(0.27, 0.9, "think"), "rohan": c(0.5, 0.84, "neutral", y=0.9, z=-1), "ma": c(0.74, 0.95, "smile", "s4e05_diya")}, dark=0.3),
 shot("s4e05_gather", [
   b("M", "And inside us, the breath is the great gatherer. When you sleep, your speech, sight, hearing and thoughts all go into your breath.", "warm"),
   b("M", "Your Grandpa's favourite verse. The scruffy man knew it. The king, with all his gold, didn't.", "warm", pause=1.0),
   b("N", "Baby took a deep breath, without even meaning to.", "wonder", sfx="twinkle", pause=1.2),
  ], cam=[[1.0, 0.5, 0.42], [1.06, 0.5, 0.62]], cap_box=True),
 shot("s4e05_garage", [
   b("N", "The paan shop uncle pointed them to Bishu's garage. Two greasy legs stuck out from under a white Ambassador.", "mystery", sfx="sting"),
   b("rohan", "Excuse me! Mr Bose sent us. I'll pay you! Two hundred rupees, and chocolates...", "sure", set={"rohan": {"expr": "grin"}}),
   b(BISHU, "Keep your money. I'm busy.", "neutral"),
   b("N", "Baby remembered Raikva. And the king, coming back humbler.", "warm", set={"baby": {"expr": "think"}, "rohan": {"expr": "sad"}}, pause=0.6),
   b("B", "Bishu-da, sorry. We shouldn't have offered money. My friend really wants to understand, not just get the answer. Could you please teach us? We can wait.", tts="[sad]Bishu-da, sorry. We shouldn't have offered money. [warm]My friend really wants to understand, not just get the answer. [soft]Could you please teach us? We can wait.", set={"baby": {"expr": "soft"}}, pause=1.2),
  ], cast={"baby": c(0.22, 0.86, "neutral", y=0.97), "rohan": c(0.78, 0.86, "smile", "notebook", y=0.97)}, cap_box=True),
 shot("s4e05_garage_out", [
   b("N", "Out slid Bishu-da. Grey stubble, greasy face, very sharp eyes.", "wonder", set={BISHU: {"enter": True}}, sfx="pop"),
   b(BISHU, "You're looking at it backwards. Start from the end. Look.", "sure", set={BISHU: {"expr": "smug", "prop": "s4e05_spanner"}}),
   b("N", "He drew numbers in the dust. Twenty minutes later, Rohan really understood it.", "warm", set={"rohan": {"expr": "happy"}}, sfx="twinkle"),
   b("rohan", "My tutor said it was above Olympiad level.", "curious"),
   b(BISHU, "Above Olympiad level? It's below-car level.", "tease", set={BISHU: {"expr": "grin"}}, sfx="pop", pause=0.6),
   b("N", "Then Bishu-da scratched his own back. Hard. With the spanner.", "laugh", set={BISHU: {"expr": "neutral"}}, sfx="boing"),
   b("B", "Bishu-da! Cool, damp cloth. Five to ten minutes. Scratching makes it worse.", "sure", set={"baby": {"expr": "smug"}}),
   b(BISHU, "Who taught you that?", "surprised", set={BISHU: {"expr": "surprised"}}),
   b("B", "A sage under a cart. Sort of.", "tease", set={"baby": {"expr": "grin"}}),
   b(BISHU, "Now go. Come back if you get stuck. No chocolates.", "laugh", set={BISHU: {"expr": "laugh"}}, pause=1.0),
  ], cast={"baby": c(0.2, 0.84, "surprised", y=0.97), "rohan": c(0.5, 0.82, "surprised", "notebook", y=0.95, z=-1), BISHU: c(0.78, 0.95, "neutral")}, cap_box=True),
 shot("street_dawn", [
   b("N", "Every Sunday, Rohan went back to Bishu's garage. Not to pay. To ask. And he stopped scratching. Mostly.", "warm", set={"rohan": {"expr": "happy"}}, pause=0.8),
   b("B", "Junior Science Camp starts Monday! Two weeks. I'll come back knowing literally everything.", "excited", set={"baby": {"expr": "happy"}}, hop=True),
   b("F", "That is what worries me.", "tease", set={"baba": {"enter": True, "expr": "smug"}}, sfx="pop", pause=1.4),
  ], cast={"baby": c(0.3, 0.92, "happy"), "rohan": c(0.5, 0.82, "grin", y=0.9, z=-1), "baba": c(0.74, 1.0, "smile")}, music="fun"),
]
CARDS = [
 drop(),
 verse("CU 4.1.3", "Chandogya Upanishad 4.1.3 · the swan in front", "कम्वर एनमेतत्सन्तं\nसयुग्वानमिव रैक्वमात्थेति", "kam vara enam etat santaṃ\nsayugvānam iva raikvam āttheti", "\"Who is this fellow you speak of as if he were Raikva with the cart?\""),
 verse("CU 4.1.8", "Chandogya Upanishad 4.1.8 · the servant finds him", "सोऽधस्ताच्छकटस्य\nपामानं कषमाणमुपोपविवेश", "so 'dhastāc chakaṭasya\npāmānaṃ kaṣamāṇam upopaviveśa", "He came upon a man under a cart, scratching his itches, and sat down near him."),
 verse("CU 4.3.1", "Chandogya Upanishad 4.3.1", "वायुर्वाव संवर्गो\nयदा वा अग्निरुद्वायति वायुमेवाप्येति", "vāyur vāva saṃvargo\nyadā vā agnir udvāyati vāyum evāpyeti", "The wind, truly, is the great gatherer. When a fire goes out, it goes into the wind."),
 verse("CU 4.3.3", "Chandogya Upanishad 4.3.3 · first half", "अथाध्यात्मं\nप्राणो वाव संवर्गः", "athādhyātmaṃ\nprāṇo vāva saṃvargaḥ", "Now, within us: the breath, truly, is the great gatherer."),
 verse("CU 4.3.3", "Chandogya Upanishad 4.3.3 · second half", "स यदा स्वपिति\nप्राणमेव वागप्येति", "sa yadā svapiti\nprāṇam eva vāg apyeti", "When a person sleeps, speech goes into the breath (and sight, hearing and mind too)."),
 text("Nugget", ["The wisest man in the land was under a cart, and he couldn't be bought.", "Wisdom hides in unexpected places. Ask humbly, and listen."]),
 text("Explore with Baby", ["Itch test: next bite, don't scratch. Hold a cool, damp cloth on it for 5 to 10 minutes.", "With a grown-up, blow out a candle. Where did the flame go?", "Find a hidden expert in your lane, and ask what they're good at."]),
 text("Sources", ["Chandogya Upanishad 4.1.3, 4.1.8, 4.3.1, 4.3.3; the swans, the search and the gifts: CU 4.1-4.2 (paraphrase).", "Itch: Washington University in St. Louis, Neuron, 2014 (in mice); American Academy of Dermatology, 2024.", "Callbacks: The Loot Box Trap (S1 Ep 2), The Dog Detective (S3 Ep 1), The Boy Who Told the Truth (S4 Ep 4)."]),
 nxt("Next: The Salt in the Water", "Season 4 · Ep 6"),
]
save("s4e05", "The Man Under the Cart", S, CARDS)
