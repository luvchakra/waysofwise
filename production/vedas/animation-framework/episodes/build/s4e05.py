import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
BOSE, BISHU = "s4e05_bose", "s4e05_bishu"
ROOF = {"rohan": c(0.27, 0.9, "sad", "notebook"), "baby": c(0.5, 0.86, "neutral", y=0.9, z=-1), BOSE: c(0.75, 0.95, "smile", "s4e05_can")}
EVE = {"baby": c(0.27, 0.9, "think", "notebook"), "rohan": c(0.5, 0.84, "confused", y=0.9, z=-1), "baba": c(0.74, 1.0, "smile", "tea")}
S = [
 title_shot("rooftop_day", "Baba & Baby. Season 4: The Song Book", "Episode 5: The Man Under the Cart", "Episode five: The Man Under the Cart."),
 shot("rooftop_day", [
   b("N", "Rohan had been staring at the same maths problem for three days.", "tease", sfx="sting"),
   b("rohan", "Each number is the sum of the two before, times its position... I don't GET it!", tts="[curious]Each number is the sum of the two before, times its position... [whine]I don't get it!"),
   b("B", "Ask your tutor.", "neutral"),
   b("rohan", "He said it's above Olympiad level. And the Olympiad is in two weeks.", "disappointed", set={"rohan": {"expr": "wail"}}),
   b("N", "Old Mr Bose, a retired maths teacher, peered at the notebook. And laughed.", "warm", set={BOSE: {"expr": "laugh"}}, sfx="pop"),
   b(BOSE, "My brain is retired. But I know the best maths brain in this neighbourhood.", "tease"),
   b("rohan", "Who?", "surprised", set={"rohan": {"expr": "surprised"}}),
   b(BOSE, "The man under the car.", "mystery", set={BOSE: {"expr": "smug"}}, sfx="gong", pause=1.2),
  ], cast=ROOF),
 shot("rooftop_eve", [
   b("B", "The man under the car. That's our only clue.", "mystery"),
   b("rohan", "Maybe he's a robot. Or he lives in a car.", "curious"),
   b("F", "The Upanishads have a search like this. A king's only clue was... the man with the cart.", "mystery", set={"baba": {"enter": True}}),
   b("B", "Tell me. It might help.", "curious"),
   b("F", "It's in the Chandogya Upanishad, just before Satyakama's story. King Janashruti was rich and generous. And a bit proud of it.", "warm"),
   b("rohan", "A humble-brag king.", "tease", set={"rohan": {"expr": "grin"}}, pause=0.8),
  ], cast=EVE, music="fun"),
 shot("s4e05_swans", [
   b("F", "One night the king was sleeping on his roof. Two swans flew over.", "mystery", sfx="twinkle"),
   b("F", "The first swan said: Careful! King Janashruti's glory shines up to the sky. It might burn you!", "surprised"),
   b("F", "And the other swan said: Oh please. Who is this king you talk about as if he were Raikva, the man with the cart?", "tease", sfx="boing"),
   b("B", "Burn! The swan dissed the king.", "laugh"),
   b("F", "In dice, the winning throw takes all the lower ones. Like that, all the good people do goes to Raikva.", "mystery", pause=0.8),
   b("B", "Dice again? Loot box flashbacks.", "proud", pause=1.0),
  ], cam=[[1.0, 0.5, 0.5], [1.08, 0.5, 0.42]]),
 shot("s4e05_cart", [
   b("F", "The king woke up shaken. His servant searched every city for Raikva. Nothing. So the king said: look where someone like him would actually be.", "mystery"),
   b("F", "And there he was. The greatest sage in the land, under a cart... scratching his itchy back.", "laugh", sfx="boing", pause=0.6),
   b("B", "Scratching his itches! Under a cart!", "laugh", pause=1.0),
  ], cam=[[1.0, 0.5, 0.55], [1.1, 0.42, 0.62]]),
 shot("rooftop_eve", [
   b("M", "The same chapter of the Chandogya has the best part. Want it?", "tease", set={"ma": {"enter": True}}, sfx="pop"),
   b("M", "The king came with six hundred cows, a gold necklace and a chariot. Teach me, he said.", "warm"),
   b("rohan", "And Raikva said yes.", "sure"),
  ], cast={"baby": c(0.27, 0.9, "think"), "rohan": c(0.5, 0.84, "smile", y=0.9, z=-1), "ma": c(0.74, 0.95, "smile")}, music="fun"),
 shot("s4e05_gifts", [
   b("M", "Raikva said: Take your cows, your necklace and your chariot, and go away.", "tease", sfx="sting"),
   b("rohan", "WHAT?", "shocked"),
   b("M", "You can't buy it. The king came back, humbler, ready to listen. Only then did Raikva teach him.", "warm", pause=1.0),
  ], cam=[[1.0, 0.5, 0.55], [1.06, 0.55, 0.6]]),
 shot("rooftop_eve", [
   b("B", "What did he teach?", "curious"),
   b("N", "Ma lit a little diya, then blew it out. A thin line of smoke rose... and disappeared.", "wonder", set={"ma": {"prop": "s4e05_smoke", "expr": "soft"}}, sfx="twinkle", pause=0.8),
   b("M", "Raikva said: the wind is the great gatherer. When a fire goes out, where does it go? Into the air.", "mystery"),
  ], cast={"baby": c(0.27, 0.9, "think"), "rohan": c(0.5, 0.84, "neutral", y=0.9, z=-1), "ma": c(0.74, 0.95, "smile", "s4e05_diya")}, dark=0.3),
 shot("s4e05_gather", [
   b("M", "When the sun sets, the moon sets, when water dries up, they all go into the air.", "wonder", pause=0.6),
   b("M", "And inside us, the breath is the great gatherer. When you sleep, your speech, sight, hearing and thoughts all go into your breath, until you wake.", "warm"),
   b("M", "Your Grandpa's favourite verse. The scruffy man knew it. The king, with all his gold, didn't.", "warm", pause=1.0),
   b("N", "Baby took a deep breath, without even meaning to.", "wonder", sfx="twinkle", pause=1.4),
  ], cam=[[1.0, 0.5, 0.42], [1.06, 0.5, 0.62]], cap_box=True),
 shot("street_dawn", [
   b("N", "Next day, the paan shop uncle pointed down the lane. The man under the car? That's Bishu.", "tease", sfx="pop", pause=0.8),
  ], cast={"baby": c(0.3, 0.92, "happy"), "rohan": c(0.7, 0.9, "surprised")}),
 shot("s4e05_garage", [
   b("N", "An oily shed, tyres, an old radio, and two legs in greasy trousers sticking out from under a white Ambassador.", "mystery", sfx="sting"),
   b("rohan", "Excuse me! Mr Bose sent us. I'll pay you! Two hundred rupees, and chocolates...", "sure", set={"rohan": {"expr": "grin"}}),
   b(BISHU, "Keep your money. I'm busy.", "neutral"),
   b("N", "The legs did not move.", "disappointed", set={"rohan": {"expr": "sad"}}, pause=1.0),
   b("N", "Baby remembered Raikva. And the king, coming back humbler.", "warm", set={"baby": {"expr": "think"}}, pause=0.6),
   b("B", "Bishu-da, sorry. We shouldn't have offered money. My friend really wants to understand, not just get the answer. Could you please teach us? We can wait.", "soft", tts="[sad]Bishu-da, sorry. We shouldn't have offered money. [warm]My friend really wants to understand, not just get the answer. [soft]Could you please teach us? We can wait.", set={"baby": {"expr": "soft"}}, pause=1.2),
  ], cast={"baby": c(0.22, 0.86, "neutral", y=0.97), "rohan": c(0.78, 0.86, "smile", "notebook", y=0.97)}, cap_box=True),
 shot("s4e05_garage_out", [
   b("N", "A long pause. Then out slid Bishu-da. Grey stubble, greasy face, very sharp eyes.", "wonder", set={BISHU: {"enter": True}}, sfx="pop"),
   b(BISHU, "Wait until I'm finished, eh? Show me.", "tease", set={BISHU: {"expr": "smile"}}),
   b(BISHU, "You're looking at it backwards. Start from the end. Look.", "sure", set={BISHU: {"expr": "smug", "prop": "s4e05_spanner"}}),
   b("N", "He drew numbers in the dust with a spanner. Twenty minutes later, Rohan really understood it.", "warm", set={"rohan": {"expr": "happy"}}, sfx="twinkle"),
   b("rohan", "How do you know all this?", "curious"),
   b(BISHU, "I wanted to study maths. Then my father got sick. But numbers don't leave just because your hands are oily.", "warm", set={BISHU: {"expr": "soft"}}),
   b(BISHU, "Now go. Come back if you get stuck. No chocolates.", "tease", set={BISHU: {"expr": "grin"}}, pause=1.0),
  ], cast={"baby": c(0.2, 0.84, "surprised", y=0.97), "rohan": c(0.5, 0.82, "surprised", "notebook", y=0.95, z=-1), BISHU: c(0.78, 0.95, "neutral")}, cap_box=True),
 shot("street_dawn", [
   b("rohan", "He was literally a man under a car. Mr Bose wasn't joking.", "laugh"),
   b("B", "Raikva... but with an Ambassador.", "tease", set={"baby": {"expr": "smug"}}, sfx="pop"),
   b("N", "Rohan did well at the Olympiad. And every Sunday, he went back to Bishu's garage. Not to pay. To ask.", "warm", set={"rohan": {"expr": "happy"}}, pause=1.4),
  ], cast={"baby": c(0.3, 0.92, "happy"), "rohan": c(0.7, 0.9, "grin")}, music="fun"),
]
CARDS = [
 drop(),
 verse("CU 4.1.3", "Chandogya Upanishad 4.1.3 · the second swan", "यो नु कथं सयुग्वा\nरैक्व इति", "yo nu kathaṃ sayugvā\nraikva iti", "\"Who is this Raikva, the man with the cart?\""),
 verse("CU 4.3.1", "Chandogya Upanishad 4.3.1 · first half", "वायुर्वाव संवर्गो", "vāyur vāva saṃvargo", "The wind, truly, is the great gatherer."),
 verse("CU 4.3.1", "Chandogya Upanishad 4.3.1 · second half", "यदा वा अग्निरुद्वायति\nवायुमेवाप्येति", "yadā vā agnir udvāyati\nvāyum evāpyeti", "When a fire goes out, it goes into the wind."),
 verse("CU 4.3.3", "Chandogya Upanishad 4.3.3 · first half", "अथाध्यात्मं\nप्राणो वाव संवर्गः", "athādhyātmaṃ\nprāṇo vāva saṃvargaḥ", "Now, within us: the breath, truly, is the great gatherer."),
 verse("CU 4.3.3", "Chandogya Upanishad 4.3.3 · second half", "स यदा स्वपिति\nप्राणमेव वागप्येति", "sa yadā svapiti\nprāṇam eva vāg apyeti", "When a person sleeps, speech goes into the breath (and sight, hearing and mind too)."),
 text("Nugget", ["The wisest man in the land was under a cart, and he couldn't be bought.", "Wisdom hides in unexpected places. Ask humbly, and listen."]),
 text("Explore with Baby", ["With a grown-up, blow out a candle. Where did the flame go?", "Lie down and feel your breath for one minute. What else goes quiet?", "Find a hidden expert in your lane, and ask what they're good at."]),
 text("Sources", ["Chandogya Upanishad 4.1.3, 4.3.1, 4.3.3; the king, the swans, the search and the gifts: CU 4.1-4.2 (paraphrase).", "Callbacks: The Loot Box Trap (S1 Ep 2), The Boy Who Told the Truth (S4 Ep 4)."]),
 nxt("Next: The Salt in the Water", "Season 4 · Ep 6"),
]
save("s4e05", "The Man Under the Cart", S, CARDS)
