import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
BOAT = {"baby": c(0.27, 0.92, "happy", "s6e01_bottle"), "baba": c(0.74, 1.0, "smile"), "rohan": c(0.52, 0.8, "happy", y=0.9, z=-1)}
BOAT2 = {"baby": c(0.27, 0.92, "think"), "baba": c(0.74, 1.0, "soft"), "ma": c(0.52, 0.84, "smile", "s6e01_hat", y=0.9, z=-1)}
S = [
 title_shot("s6e01_boat", "Baba & Baby. Season 6: Everyday Magic", "Episode 1: Mother Earth's Biggest Fan", "Episode one: Mother Earth's Biggest Fan."),
 shot("s6e01_boat", [
   b("N", "Baby's new sticker said MOTHER EARTH'S BIGGEST FAN. She'd stuck one on Baba's forehead while he napped. Nobody told him.", tts="[tease]Baby's new sticker said MOTHER EARTH'S BIGGEST FAN. [laugh]She'd stuck one on Baba's forehead while he napped. [tease]Nobody told him.", sfx="twinkle"),
   b("B", "I won the eco-quiz. Forty out of forty.", tts="[proud]I won the eco-quiz. [excited]Forty out of forty!", set={"baby": {"hop": True}}),
   b("rohan", "That's eleven times.", "tease", set={"rohan": {"expr": "grin"}}),
   b("F", "Earth must be very relieved.", "tease", set={"baba": {"expr": "grin"}}, pause=0.4),
   b("N", "The old boatman looked at Baba's forehead, and nodded respectfully.", "laugh", set={"s6e01_boatman": {"enter": True}}, pause=0.6),
   b("F", "Remember the river roll call? Right here, in the Sundarbans, the Ganga meets the sea.", tts="[warm]Remember the river roll call? [wonder]Right here, in the Sundarbans, the Ganga meets the sea."),
   b("B", "Book 10, Hymn 75. I'm a fan of rivers too. Forty out of forty.", tts="[sure]Book ten, Hymn seventy-five. [proud]I'm a fan of rivers too. [excited]Forty out of forty."),
   b("rohan", "Twelve.", "tease", pause=0.8),
  ], cast=dict(BOAT, s6e01_boatman=c(0.88, 0.85, "neutral", y=0.92, z=-2)), music="fun", lead=0.6),
 shot("s6e01_boat", [
   b("N", "All along the mud, thousands of little brown spikes poked up.", "wonder"),
   b("rohan", "Why is the mud growing pencils?", "curious", set={"rohan": {"expr": "confused"}}),
   b("M", "Those are roots. This mud has almost no air in it, so the mangroves send roots up, to breathe. Like snorkels.", "warm", set={"ma": {"enter": True}}),
   b("B", "The trees are breathing through straws. Lowkey genius. That was not on the quiz.", tts="[surprised]The trees are breathing through straws. [excited]Lowkey genius. [small]That was not on the quiz.", set={"baby": {"expr": "surprised"}}),
   b("M", "And they're bodyguards. When a cyclone comes in from the sea, this forest takes the first hit. The roots slow the waves and hold the mud.", tts="[warm]And they're bodyguards. [mystery]When a cyclone comes in from the sea, this forest takes the first hit. [warm]The roots slow the waves and hold the mud."),
   b("M", "And vaults. Mangroves can lock away up to five times more carbon than forests on land.", "wonder"),
   b("B", "Bodyguards. Vaults. Snorkels. These trees have more jobs than Baba.", tts="[wonder]Bodyguards. Vaults. Snorkels. [laugh]These trees have more jobs than Baba.", set={"baby": {"expr": "grin"}}, pause=0.6),
   b("N", "The boatman cut the engine, and pointed.", "mystery", sfx="powerdown", pause=0.8),
  ], cast=dict(BOAT, ma=c(0.5, 0.8, "smile", "s6e01_hat", y=0.86, z=-2), s6e01_boatman=c(0.88, 0.85, "neutral", y=0.92, z=-2)), music="mystic",
  cam=[[1.0, 0.5, 0.5], [1.06, 0.5, 0.48]]),
 shot("s6e01_mud", [
   b("N", "Pressed deep into the grey mud was a line of round prints. Each one bigger than Baby's hand.", "mystery", sfx="sting", pause=1.0),
   b("rohan", "Tiger.", "whisper", pause=0.6),
   b("F", "From this morning. She's probably watching us with one eye.", "whisper"),
   b("B", "Bruh. Real pugmarks. Not a zoo. We're in her house.", tts="[whisper]Bruh. Real pugmarks. Not a zoo. [wonder]We're in her house.", pause=0.6),
   b("M", "Exactly. We're guests.", "warm", pause=1.2),
  ], music="mystic", cam=[[1.0, 0.4, 0.55], [1.18, 0.35, 0.6]], lead=0.8),
 shot("s6e01_mud", [
   b("N", "Then Baby saw it. Caught in the roots: bottles, a slipper... and a chips packet. Tangy Tomato. Baby's flavour.", "disappointed", sfx="sting", pause=1.0),
  ], music="none", cam=[[1.0, 0.7, 0.62], [1.35, 0.82, 0.66]]),
 shot("s6e01_boat", [
   b("B", "Not mine. But somebody like me threw it. In the tiger's house.", tts="[small]Not mine. [sad]But somebody like me threw it... In the tiger's house.", set={"baby": {"expr": "sad"}}),
   b("N", "Just then, the wind snatched a biscuit wrapper out of Rohan's hand. Baby dived, caught it, and landed face first in Ma's straw hat.", tts="[surprised]Just then, the wind snatched a biscuit wrapper out of Rohan's hand. [excited]Baby dived, caught it, [laugh]and landed face first in Ma's straw hat.", sfx="boing", set={"baby": {"expr": "shock", "hop": True}}),
   b("B", "Not. On. My. Watch.", "proud", set={"baby": {"expr": "smug"}}, pause=0.8),
   b("F", "Want to hear the oldest fan letter to the Earth? About three thousand years old.", "warm", set={"baba": {"expr": "soft"}}),
   b("F", "From the Atharva Veda, the fourth Veda. Our new season. Twenty books, about seven hundred and thirty hymns, about six thousand verses.", "mystery"),
   b("F", "A second version nearly got lost, but families in Odisha kept copying it by hand.", "wonder"),
   b("B", "So Odisha was the backup drive.", "tease", set={"baby": {"expr": "grin"}}, pause=0.8),
  ], cast=BOAT2, music="mystic"),
 shot("s6e01_bhumi", [
   b("F", "In Book 12 there's a hymn of sixty-three verses, just for the Earth. The hymn to Bhumi. Bhumi means Earth.", "mystery", sfx="gong", pause=0.6),
   b("B", "Sixty-three verses? That's a lot of fan mail.", "tease"),
   b("F", "And in verse 12, the poet says: Earth is my mother. I am her child. And the rain cloud is my father. May he look after us.", tts="[warm]And in verse twelve, the poet says: [mystery]Earth is my mother. I am her child. And the rain cloud is my father. May he look after us.", sfx="twinkle", pause=1.4),
  ], music="mystic", cam=[[1.0, 0.5, 0.5], [1.1, 0.5, 0.58]], lead=0.8),
 shot("s6e01_boat", [
   b("B", "So it's not, I'm her fan. It's, I'm her kid.", tts="[thinking]So it's not, I'm her fan... [wonder]It's, I'm her kid.", set={"baby": {"expr": "surprised"}}),
   b("F", "Fans watch from the stands. Children live in the house. And help clean it.", "warm", set={"baba": {"expr": "smile"}}, pause=0.8),
   b("M", "Your Grandpa whispered another verse whenever he planted something. Even a tulsi pot.", "warm", set={"ma": {"expr": "soft"}}),
   b("M", "Verse 35. Whatever I dig out of you, Earth, may it quickly grow back. May I not hurt your vital parts, or your heart.", "mystery", sfx="twinkle", pause=1.0),
   b("B", "Wait. A promise before digging? Three thousand years ago?", tts="[surprised]Wait. [excited]A promise before digging? [wonder]Three thousand years ago?", set={"baby": {"expr": "shock"}}),
   b("M", "Take only what will grow back. Don't hurt the heart of the place.", "warm", pause=0.6),
   b("B", "That's the original terms and conditions. And we all clicked I agree without reading.", tts="[tease]That's the original terms and conditions. [laugh]And we all clicked I agree without reading.", set={"baby": {"expr": "grin"}}, sfx="pop", pause=0.8),
  ], cast=BOAT2, music="mystic"),
 shot("s6e01_plant", [
   b("N", "Next morning: sacks for rubbish, and baby mangrove saplings. The sacks filled with bottles, packets, and one mysterious rubber duck.", "tease", sfx="twinkle", set={"rohan": {"enter": True}}),
   b("N", "Then Baby took one step, and the mud swallowed her leg up to the knee.", "surprised", set={"baby": {"expr": "shock"}}, sfx="boing"),
   b("N", "Rohan pulled. The mud pulled back. Pop! Both of them sat down in the mud. Her slipper stayed behind.", tts="[tease]Rohan pulled. The mud pulled back. [laugh]Pop! Both of them sat down in the mud. Her slipper stayed behind.", set={"rohan": {"expr": "laugh"}}, sfx="pop", pause=0.6),
   b("B", "Whatever I dig out of you, may it quickly grow back.", "whisper", set={"baby": {"expr": "soft"}}, pause=0.6),
   b("rohan", "Did you just say a mantra to the mud?", "tease", set={"rohan": {"expr": "grin"}}),
   b("B", "I made a promise to my mum. My other mum. The big one.", tts="[warm]I made a promise to my mum. [proud]My other mum. The big one.", set={"baby": {"expr": "happy"}}),
   b("N", "Ma laughed, eyes a little shiny. By noon: twenty saplings. Future bodyguards.", "warm", set={"ma": {"enter": True}}, pause=1.0),
  ], cast={"baby": c(0.3, 0.9, "smile", "s6e01_sapling"), "rohan": c(0.72, 0.85, "happy", "s6e01_sack"), "ma": c(0.52, 0.8, "soft", "s6e01_hat", y=0.88, z=-1)},
  music="fun", cam=[[1.0, 0.5, 0.52], [1.05, 0.5, 0.5]]),
 shot("s6e01_boat", [
   b("B", "My no-plastic trip kit. Own bottle. Steel tiffin. Cloth bag. And a trash pouch: my rubbish comes home with me.", tts="[sure]My no-plastic trip kit. [proud]Own bottle. Steel tiffin. Cloth bag. [warm]And a trash pouch: my rubbish comes home with me."),
   b("B", "Mother Earth's biggest fan. And kid.", "proud", set={"baby": {"expr": "smug", "prop": "s6e01_bottle2", "hop": True}}),
   b("F", "Upgrade.", "laugh", set={"baba": {"expr": "laugh"}}, sfx="pop", pause=0.4),
   b("B", "Forty out of forty. But the Earth sets the real test. And I'm still revising.", tts="[proud]Forty out of forty. [warm]But the Earth sets the real test. [tease]And I'm still revising."),
   b("N", "When Baba dozed off, Baby added two words to the sticker on his forehead. And dad.", "tease", set={"baba": {"expr": "sleepy"}}, sfx="twinkle", pause=0.6),
   b("N", "Near the jetty, Baby's phone found signal.", "tease", set={"baby": {"expr": "surprised", "prop": "s6e01_chat"}}, sfx="boing"),
   b("B", "Uh oh. The family group chat has a hundred and forty-seven new messages. Everyone's fighting about Jamai Shashthi lunch?", tts="[surprised]Uh oh. [shocked]The family group chat has a hundred and forty-seven new messages! [curious]Everyone's fighting about Jamai Shashthi lunch?"),
   b("M", "Oh no.", "disappointed", set={"ma": {"expr": "shock"}}, pause=1.2),
  ], cast={"baby": c(0.27, 0.92, "happy", "s6e01_bottle"), "baba": c(0.74, 1.0, "smile"), "ma": c(0.52, 0.84, "smile", "s6e01_hat", y=0.9, z=-1)}, music="fun"),
]
CARDS = [
 drop(),
 verse("Atharva Veda 12.1.12", "Atharva Veda 12.1.12 · Bhumi Sukta", "माता भूमिः पुत्रो अहं पृथिव्याः", "mātā bhūmiḥ putro ahaṃ pṛthivyāḥ", "The Earth is my mother; I am her child."),
 verse("Atharva Veda 12.1.12", "Atharva Veda 12.1.12 · end", "पर्जन्यः पिता स उ नः पिपर्तु", "parjanyaḥ pitā sa u naḥ pipartu", "The rain cloud (Parjanya) is my father; may he look after us."),
 verse("Atharva Veda 12.1.35", "Atharva Veda 12.1.35 · first half (Ma's)", "यत्ते भूमे विखनामि\nक्षिप्रं तदपि रोहतु", "yat te bhūme vikhanāmi\nkṣipraṃ tad api rohatu", "Whatever I dig out of you, O Earth, may it quickly grow back."),
 verse("Atharva Veda 12.1.35", "Atharva Veda 12.1.35 · second half", "मा ते मर्म विमृग्वरि\nमा ते हृदयमर्पिपम्", "mā te marma vimṛgvari\nmā te hṛdayam arpipam", "O purifier, may I not hurt your vital parts, nor your heart."),
 text("Nugget", ["Fans watch from the stands. Children help clean the house.", "The Earth is our mother, so take only what can grow back."]),
 text("Explore with Baby", ["Plant a seed in a cup. Before you dig, say: may it quickly grow back.", "Pack a no-plastic trip kit: own bottle, steel tiffin, cloth bag, trash pouch.", "Mangroves guard coasts from cyclones. Find the Sundarbans on a map."]),
 text("Sources", ["Atharva Veda (Shaunaka) 12.1.12, 12.1.35: the Bhumi Sukta, 63 verses. 20 books, about 730 hymns, about 6,000 verses; the Paippalada version survived in Odisha.", "Mangroves: UNEP; Sundarbans: world's largest mangrove forest. Callbacks: S1 Ep 7, S1 Ep 8."]),
 nxt("Next: Family Group Chat Peace Treaty", "Season 6 · Ep 2"),
]
save("s6e01", "Mother Earth's Biggest Fan", S, CARDS)
