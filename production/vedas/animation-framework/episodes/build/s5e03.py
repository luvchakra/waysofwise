import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
os.environ.setdefault("BB_EXT", "s5e03")
from episodes.build.dsl import *
ROOF = {"baby": c(0.29, 0.92, "sad"), "baba": c(0.73, 1.0, "smile")}
S = [
 title_shot("s5e03_roof", "Baba & Baby. Season 5: The Action Manual", "Episode 3: Don't Be Greedy, Bro", "Episode three: Don't Be Greedy, Bro."),
 shot("s5e03_lobby", [
   b("N", "The evening before Diwali, Mr Dutta set up a table in the lobby. Three trays of sweets.", "warm"),
   b("dutta", "Free sweets for everyone. Happy Diwali! Take some.", "[warm]Free sweets for everyone. [excited]Happy Diwali! [warm]Take some.", pause=0.6),
   b("N", "By a quarter past five, Tublu had taken some.", "tease", set={"tublu": {"enter": True}}, sfx="boing"),
   b("B", "Tublu. That's eleven sweets. That's a whole building's worth!", "[surprised]Tublu. [shocked]That's eleven sweets. [tease]That's a whole building's worth!", set={"baby": {"enter": True}}),
   b("tublu", "The sign says take some. This is some.", "sure", set={"tublu": {"expr": "smug"}}, pause=1.0),
  ], cast={"dutta": c(0.73, 1.0, "smile"), "tublu": c(0.5, 0.9, "grin", "s5e03_plate", z=1), "baby": c(0.22, 0.9, "surprised")}, music="fun"),
 shot("bedroom", [
   b("N", "Baby rolled her eyes and went upstairs. She did not mention the four boxes of sparklers under her bed.", "tease"),
   b("N", "She hadn't lit a single one. They were for later. The best possible moment. Whenever that was.", "laugh", pause=0.8),
   b("rohan", "Bro! Mall! Diwali mega sale! Seventy percent off! Your Baba said he'd take us!", "[excited]Bro! Mall! Diwali mega sale! [excited]Seventy percent off! [excited]Your Baba said he'd take us!", set={"rohan": {"enter": True}}, hop=True, sfx="pop"),
   b("B", "We ride.", "proud", set={"baby": {"expr": "grin"}}, pause=0.8),
  ], cast={"baby": c(0.29, 0.92, "smug", "s5e03_boxes"), "rohan": c(0.73, 0.95, "grin", "phone_spin")}, music="fun"),
 shot("s5e03_mall", [
   b("N", "Rohan went in like a man on a mission. Three hoodies. A headset. A lava lamp. And a sealed black box.", "tease"),
   b("rohan", "Mystery box! Could be anything. Could be a console!", "[excited]Mystery box! [excited]Could be anything. [wonder]Could be a console!", hop=True),
   b("F", "Rohan. What's in a mystery box?", "tease", set={"baba": {"enter": True}}),
   b("rohan", "Mystery.", "sure"),
   b("F", "Remember the Loot Box Trap?", "tease", set={"baba": {"expr": "smug"}}),
   b("rohan", "That was games, uncle. This is real life.", "sure", pause=0.6),
   b("N", "At the counter, the total came up. Rohan's face went pale. Then pink. Then pale again.", "laugh", sfx="sting", set={"rohan": {"expr": "shock"}}),
   b("B", "Bro is cooked.", "[whisper]Bro is cooked.", set={"baby": {"enter": True}}, pause=1.0),
  ], cast={"rohan": c(0.29, 0.95, "grin", "s5e03_bags"), "baba": c(0.73, 1.0, "smile", "s5e03_corn"), "baby": c(0.52, 0.86, "smug", y=0.88, z=-1)}, music="fun"),
 shot("s5e03_lobby_empty", [
   b("N", "Rohan went home with one hoodie. Baba went home with an empty corn cup, completely happy.", "laugh"),
   b("N", "Back at the building, the table was empty. Just crumbs.", "disappointed"),
   b("twins", "There's none left. We were having our bath.", "[disappointed]There's none left. [sad]We were having our bath.", set={"twins": {"enter": True}}),
   b("N", "Haru-da the liftman looked at the empty trays, smiled politely, and went back to his stool.", "sad"),
   b("N", "Upstairs, Tublu lay on his sofa, groaning. Eleven sweets had been about eight too many.", "laugh", sfx="boing", pause=1.2),
  ], cast={"twins": c(0.5, 0.85, "sad", y=0.95)}, music="mystic"),
 shot("s5e03_roof", [
   b("N", "Diwali night. The whole building went up to the roof. Diyas on the wall, fireworks over the city.", "wonder", sfx="twinkle"),
   b("N", "Down in the courtyard, the twins were watching the other kids' sparklers, with nothing in their hands.", "sad", pause=0.6),
   b("B", "Baba. Diwali is about wealth, right? Lakshmi. Getting stuff.", "curious"),
   b("F", "Remember the horse? The White Yajur Veda. Forty chapters.", "warm"),
   b("B", "Ma said the most famous lines were in the last chapter.", "thinking", set={"baby": {"expr": "think"}}),
   b("F", "Chapter forty is a tiny Upanishad. The Isha Upanishad. Eighteen verses. Here's the first.", "mystery", pause=0.8),
  ], cast=ROOF),
 shot("s5e03_isha", [
   b("F", "All this, whatever moves in this moving world, is filled with the Lord.", "mystery", sfx="gong"),
   b("F", "So enjoy it by letting go. Don't grab. Whose is wealth, anyway?", "wonder", pause=1.4),
   hold(2.5),
  ], cam=[[1.0, 0.5, 0.45], [1.08, 0.5, 0.48]]),
 shot("s5e03_roof", [
   b("B", "Enjoy it by letting go? That's literally a contradiction.", "[surprised]Enjoy it by letting go? [tease]That's literally a contradiction.", set={"baby": {"expr": "confused"}}),
   b("N", "Baba lit a sparkler from a diya and handed it to her.", "warm", sfx="twinkle", set={"baby": {"prop": "s5e03_sparkler", "expr": "happy"}}),
   b("F", "Enjoy it.", "warm"),
   b("N", "She drew a circle in the air. Then her name. Then it was gone.", "wonder", pause=1.0),
   b("F", "Could you have kept that light in a box?", "curious"),
   b("B", "No. If you keep it in a box, it's just a stick.", "[thinking]No. [small]If you keep it in a box... it's just a stick.", set={"baby": {"expr": "think", "prop": None}}),
   b("F", "Four boxes of sticks.", "tease", set={"baba": {"expr": "smug"}}),
   b("B", "How did you...", "shocked", set={"baby": {"expr": "shock"}}),
   b("F", "Your bed is not a good hiding place.", "laugh", set={"baba": {"expr": "laugh"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "think"), "baba": c(0.73, 1.0, "smile")}),
 shot("s5e03_cutting", [
   b("M", "Your Grandpa loved this verse. He kept a newspaper cutting in his trunk.", "warm"),
   b("M", "In 1937, Gandhi gave a speech in Quilon, in Kerala, about this one verse.", None, tts="[warm]In nineteen thirty-seven, Gandhi gave a speech in Quilon, in Kerala, about this one verse."),
   b("M", "He said: if all the scriptures were burnt to ashes, and only this first verse was left, Hinduism would still live forever.", "mystery", pause=1.0),
  ], cam=[[1.0, 0.5, 0.45], [1.06, 0.5, 0.48]]),
 shot("s5e03_roof", [
   b("B", "One verse. Out of everything?", "surprised"),
   b("M", "Because everything is filled with the Lord. So nothing really belongs to you. You just look after it for a while.", "warm"),
   b("M", "Kasya svid dhanam. Whose is the wealth?", "mystery"),
   b("N", "Ma lit a second diya from the first one.", "warm", sfx="twinkle", set={"ma": {"prop": "s5e03_diya"}}),
   b("M", "Look. Did the first one get any dimmer?", "curious"),
   b("B", "No.", "small", set={"baby": {"expr": "soft"}}),
   b("M", "That's Lakshmi. Wealth that moves. Not wealth stuck under a bed.", "tease", set={"ma": {"expr": "smile"}}, pause=1.2),
  ], cast={"baby": c(0.29, 0.92, "surprised"), "ma": c(0.73, 0.98, "smile", "tea")}),
 shot("s5e03_lobby_empty", [
   b("N", "Baby ran downstairs. Two boxes of sparklers, one for each twin.", "excited", sfx="whoosh", set={"baby": {"enter": True}}),
   b("N", "Their faces lit up before the sparklers did.", "warm", set={"twins": {"expr": "laugh"}}, pause=0.6),
   b("tublu", "Six sweets. I didn't touch these. For whoever didn't get any.", "[small]Six sweets. [sure]I didn't touch these. [warm]For whoever didn't get any.", set={"tublu": {"enter": True}}),
   b("N", "He gave the first one to Haru-da.", "warm", pause=1.0),
  ], cast={"baby": c(0.25, 0.9, "happy", "s5e03_boxes"), "twins": c(0.52, 0.85, "surprised", y=0.95, z=1), "tublu": c(0.77, 0.9, "soft", "s5e03_ladbox")}),
 shot("s5e03_lobby_shelf", [
   b("N", "Two days later, there was a new shelf in the lobby. Mishti did the lettering.", "proud", sfx="pop"),
   b("mishti", "Take one. Leave one.", "proud", set={"mishti": {"enter": True}}),
   b("rohan", "I didn't buy the mystery box. I drew it instead. Way cheaper.", "[proud]I didn't buy the mystery box. [laugh]I drew it instead. Way cheaper.", set={"rohan": {"enter": True}}),
   b("dutta", "Best Diwali this building has had.", "warm", set={"dutta": {"enter": True}}, pause=1.0),
  ], cast={"mishti": c(0.3, 0.9, "happy"), "rohan": c(0.73, 0.95, "grin", "s5e03_hoodie"), "dutta": c(0.52, 0.9, "smile", y=0.86, z=-1)}, music="fun"),
 shot("bedroom", [
   b("N", "That night, Baby opened THE ACTION MANUAL.", "warm", set={"baby": {"enter": True}}),
   b("B", "Rule three. Enjoy it. Don't grab it. Whose is it anyway?", "proud"),
   b("B", "And, smaller: eleven sweets is too many sweets.", "laugh", set={"baby": {"expr": "grin"}}, pause=0.8),
   b("N", "Then her phone buzzed. Mrs Banerjee. Prize Day. Baby has been chosen to give the farewell speech.", "tease", sfx="sting"),
   b("B", "A speech?!", "shocked", set={"baby": {"expr": "shock"}}, hop=True),
   b("F", "I know a teacher who can help. He's three thousand years old.", "laugh", set={"baba": {"enter": True}}, pause=1.2),
  ], cast={"baby": c(0.29, 0.92, "happy", "notebook"), "baba": c(0.73, 1.0, "smile")}, music="fun"),
]
CARDS = [
 drop(),
 verse("Isha Upanishad 1", "Isha Upanishad · verse 1 · first half", "ईशा वास्यमिदं सर्वं\nयत्किञ्च जगत्यां जगत्", "īśā vāsyam idaṃ sarvaṃ\nyat kiñca jagatyāṃ jagat", "All this, whatever moves in this moving world, is filled with the Lord."),
 verse("Isha Upanishad 1", "Isha Upanishad · verse 1 · second half", "तेन त्यक्तेन भुञ्जीथा\nमा गृधः कस्य स्विद्धनम्", "tena tyaktena bhuñjīthā\nmā gṛdhaḥ kasya svid dhanam", "Enjoy it by letting go. Don't covet. Whose, indeed, is wealth?"),
 text("Nugget", ["A sparkler kept in a box is just a stick.", "Enjoy things by letting them go. Don't grab: whose is it anyway?"]),
 text("Explore with Baby", ["Start a take-one-leave-one box at home, school or in your building.", "Light one candle from another (with a grown-up). Did the first get dimmer?", "Sale detective: would you want it if it wasn't on sale? Decide before you buy."]),
 text("Sources", ["Isha Upanishad 1, the first verse of chapter 40 of the Vajasaneyi Samhita (White Yajur Veda).", "Gandhi's Quilon speech, Harijan, 30 January 1937. Callbacks: The Partridge Problem (S5 Ep 1), The Loot Box Trap (S1 Ep 2)."]),
 nxt("Next: Graduation Day", "Season 5 · Ep 4"),
]
save("s5e03", "Don't Be Greedy, Bro", S, CARDS)
