import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
BOAT = {"baby": c(0.27, 0.92, "happy", "s6e01_bottle"), "baba": c(0.74, 1.0, "smile"), "rohan": c(0.52, 0.8, "happy", y=0.9, z=-1)}
BOAT2 = {"baby": c(0.27, 0.92, "think"), "baba": c(0.74, 1.0, "soft"), "ma": c(0.52, 0.84, "smile", "s6e01_hat", y=0.9, z=-1)}
S = [
 title_shot("s6e01_boat", "Baba & Baby. Season 6: Everyday Magic", "Episode 1: Mother Earth's Biggest Fan", "Episode one: Mother Earth's Biggest Fan."),
 shot("s6e01_boat", [
   b("N", "The sticker said MOTHER EARTH'S BIGGEST FAN. Baby had stuck it on her bottle, and briefly, on Baba's forehead.", "tease", sfx="twinkle"),
   b("B", "I won the eco-quiz. Forty out of forty. I am basically Earth's number one fan.", tts="[proud]I won the eco-quiz. Forty out of forty. [excited]I am basically Earth's number one fan!", set={"baby": {"hop": True}}),
   b("F", "Earth must be very relieved.", "tease", set={"baba": {"expr": "grin"}}, pause=0.6),
   b("rohan", "Uncle, is this the Hooghly?", "curious"),
   b("F", "Different river, same family. Remember the river roll call, Baby? The Ganga splits into a hundred rivers, and right here, in the Sundarbans, she meets the sea.", tts="[warm]Different river, same family. [tease]Remember the river roll call, Baby? [wonder]The Ganga splits into a hundred rivers, and right here, in the Sundarbans, she meets the sea."),
   b("B", "Ganga first on the list. Book 10, Hymn 75. I'm a fan of rivers too. I'm a fan of everything.", tts="[sure]Ganga first on the list. Book ten, Hymn seventy-five. [proud]I'm a fan of rivers too. [laugh]I'm a fan of everything.", pause=1.0),
  ], cast=BOAT, music="fun", lead=0.6),
 shot("s6e01_boat", [
   b("N", "The boat slid between walls of green. All along the mud, thousands of little brown spikes poked up.", "wonder"),
   b("rohan", "Why is the mud growing pencils?", "curious", set={"rohan": {"expr": "confused"}}),
   b("M", "Those are roots. This mud has almost no air in it, so the mangroves send roots up, to breathe. Like snorkels.", "warm", set={"ma": {"enter": True}}),
   b("B", "The trees are breathing through straws. That's lowkey genius.", tts="[surprised]The trees are breathing through straws. [excited]That's lowkey genius.", set={"baby": {"expr": "surprised"}}, pause=0.8),
   b("N", "Then the old boatman cut the engine, and pointed at the bank.", "mystery", set={"s6e01_boatman": {"enter": True}}, sfx="powerdown", pause=0.8),
  ], cast=dict(BOAT, ma=c(0.5, 0.8, "smile", "s6e01_hat", y=0.86, z=-2), s6e01_boatman=c(0.88, 0.85, "neutral", y=0.92, z=-2)), music="mystic",
  cam=[[1.0, 0.5, 0.5], [1.06, 0.5, 0.48]]),
 shot("s6e01_mud", [
   b("N", "Pressed deep into the grey mud was a line of round prints. Each one bigger than Baby's hand.", "mystery", sfx="sting", pause=1.0),
   b("rohan", "Tiger.", "whisper", pause=0.6),
   b("F", "From this morning. She's probably asleep in there right now, watching us with one eye.", "whisper"),
   b("B", "Bruh. Real pugmarks. Not a zoo. We're in her house.", tts="[whisper]Bruh. Real pugmarks. Not a zoo. [wonder]We're in her house.", pause=0.6),
   b("M", "Exactly. We're guests.", "warm", pause=1.4),
  ], music="mystic", cam=[[1.0, 0.4, 0.55], [1.18, 0.35, 0.6]], lead=0.8),
 shot("s6e01_mud", [
   b("N", "Then Baby saw it. Caught in the roots: bottles, a slipper... and a chips packet. Tangy Tomato. Baby's flavour.", "disappointed", sfx="sting", pause=1.2),
  ], music="none", cam=[[1.0, 0.7, 0.62], [1.35, 0.82, 0.66]]),
 shot("s6e01_boat", [
   b("B", "That's not mine. I mean, not mine mine. But somebody like me threw it. In the tiger's house.", tts="[small]That's not mine. [upset]I mean, not mine mine. [sad]But somebody like me threw it... In the tiger's house.", set={"baby": {"expr": "sad"}}),
   b("B", "Some fan. Fans don't throw trash in their idol's living room.", "disappointed", pause=1.2),
   b("F", "Do you want to hear a fan letter? The oldest fan letter to the Earth I know. About three thousand years old.", "warm", set={"baba": {"expr": "soft"}}),
   b("B", "From whom?", "curious", set={"baby": {"expr": "think"}}),
   b("F", "From the Atharva Veda. The fourth Veda. Our new season. Twenty books, about seven hundred and thirty hymns, about six thousand verses.", "mystery"),
   b("F", "There's even a second version that nearly got lost. People in Odisha kept it alive, copying it by hand.", "wonder"),
   b("F", "It's the Veda of everyday life. Home. Health. Family. And the earth under your feet.", "warm", pause=1.0),
  ], cast=BOAT2, music="mystic"),
 shot("s6e01_bhumi", [
   b("F", "In Book 12 there's a hymn of sixty-three verses, just for the Earth. The hymn to Bhumi. Bhumi means Earth.", "mystery", sfx="gong", pause=0.6),
   b("B", "Sixty-three verses? That's a lot of fan mail.", "tease"),
   b("F", "And in verse 12, the poet says something very simple.", "warm", pause=0.6),
   b("F", "Earth is my mother. I am her child. And the rain cloud is my father. May he look after us.", "mystery", sfx="twinkle", pause=1.6),
  ], music="mystic", cam=[[1.0, 0.5, 0.5], [1.1, 0.5, 0.58]], lead=0.8),
 shot("s6e01_boat", [
   b("B", "So it's not, I'm her fan. It's, I'm her kid.", tts="[thinking]So it's not, I'm her fan... [wonder]It's, I'm her kid.", set={"baby": {"expr": "surprised"}}),
   b("F", "Fans watch from the stands. Children live in the house. And help clean it.", "warm", set={"baba": {"expr": "smile"}}, pause=1.0),
   b("M", "There's another verse in that hymn I love. Your Grandpa whispered it whenever he planted something. Even a tiny tulsi pot.", "warm", set={"ma": {"expr": "soft"}}),
   b("B", "What did he say?", "curious"),
   b("M", "Verse 35. Whatever I dig out of you, Earth, may it quickly grow back. May I not hurt your vital parts, or your heart.", "mystery", sfx="twinkle", pause=1.2),
   b("B", "Wait. They made a promise to the Earth before digging? Three thousand years ago?", tts="[surprised]Wait. [excited]They made a promise to the Earth before digging? [wonder]Three thousand years ago?", set={"baby": {"expr": "shock"}}),
   b("M", "A promise. Take only what will grow back. Don't hurt the heart of the place.", "warm", pause=0.8),
   b("B", "That's the original terms and conditions. And we all clicked I agree without reading.", tts="[tease]That's the original terms and conditions. [laugh]And we all clicked I agree without reading.", set={"baby": {"expr": "grin"}}, sfx="pop", pause=1.0),
  ], cast=BOAT2, music="mystic"),
 shot("s6e01_plant", [
   b("N", "Next morning, at the forest camp, the ranger handed out gloves, big sacks, and baby mangrove saplings.", "warm", sfx="twinkle"),
   b("N", "First the sacks: bottles, slippers, packets, and one mysterious rubber duck.", "tease", set={"rohan": {"enter": True}}),
   b("N", "Then the saplings. Before she pushed hers into the cold mud, Baby stopped.", "wonder", set={"baby": {"expr": "sleepy"}}, pause=0.6),
   b("B", "Whatever I dig out of you, may it quickly grow back.", "whisper", pause=0.8),
   b("rohan", "Did you just say a mantra to the mud?", "tease", set={"rohan": {"expr": "grin"}}),
   b("B", "I made a promise to my mum. My other mum. The big one.", tts="[warm]I made a promise to my mum. [proud]My other mum. The big one.", set={"baby": {"expr": "happy"}}),
   b("N", "Ma laughed, and her eyes went a little shiny. By noon they had planted twenty saplings: the tiger's new neighbours.", "warm", set={"ma": {"enter": True}}, pause=1.2),
  ], cast={"baby": c(0.3, 0.9, "smile", "s6e01_sapling"), "rohan": c(0.72, 0.85, "happy", "s6e01_sack"), "ma": c(0.52, 0.8, "soft", "s6e01_hat", y=0.88, z=-1)},
  music="fun", cam=[[1.0, 0.5, 0.52], [1.05, 0.5, 0.5]]),
 shot("s6e01_boat", [
   b("N", "On the boat back, Baby took a pen and added two words to her sticker.", "warm"),
   b("B", "Mother Earth's biggest fan. And kid.", "proud", set={"baby": {"expr": "smug", "prop": "s6e01_bottle2", "hop": True}}),
   b("F", "Upgrade.", "laugh", set={"baba": {"expr": "laugh"}}, sfx="pop", pause=0.8),
   b("N", "Then, near the jetty, Baby's phone found one bar of signal.", "tease", set={"baby": {"expr": "surprised", "prop": "s6e01_chat"}}, sfx="boing"),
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
 text("Explore with Baby", ["Plant a seed in a cup. Before you dig, say: may it quickly grow back.", "Count every packet your family throws away in one day.", "Write a five-line fan letter to the Earth: Earth is my mother, I am her child..."]),
 text("Sources", ["Atharva Veda (Shaunaka) 12.1.12, 12.1.35: the Bhumi Sukta, 63 verses. 20 books, about 730 hymns, about 6,000 verses; the Paippalada version survived in Odisha.", "Callbacks: The River Roll Call (S1 Ep 7), Who's Out There? (S1 Ep 8)."]),
 nxt("Next: Family Group Chat Peace Treaty", "Season 6 · Ep 2"),
]
save("s6e01", "Mother Earth's Biggest Fan", S, CARDS)
