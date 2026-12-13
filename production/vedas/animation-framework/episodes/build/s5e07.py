import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from bbanim import ext; ext.load("s5e07")
from episodes.build.dsl import *

KIDS = {"rohan": c(0.2, 0.82, "surprised"), "baby": c(0.5, 0.86, "surprised", y=0.97), "rhea": c(0.8, 0.82, "surprised")}
ROOF = {"baby": c(0.29, 0.95, "scared", "s5e07_cards"), "baba": c(0.73, 1.0, "smile")}
ROOF3 = {"baby": c(0.27, 0.9, "happy"), "baba": c(0.75, 0.95, "smile"), "ma": c(0.52, 0.9, "smile", "tea", y=0.88, z=-1)}
STORY_CAM = [[1.0, 0.5, 0.45], [1.08, 0.5, 0.52]]

S = [
 title_shot("s5e07_quizhall", "Baba & Baby. Season 5: The Action Manual", "Episode 7: The Cow Prize Debate", "Episode seven: The Cow Prize Debate."),
 shot("s5e07_quizhall", [
   b("N", "The trophy stood on a table at the front of the school hall. And it was ridiculous.", tts="[tease]The trophy stood on a table at the front of the school hall. [laugh]And it was ridiculous.", sfx="twinkle", pause=0.8),
   b("rohan", "We need that.", "sure", set={"rohan": {"expr": "grin"}}),
   b("rhea", "We need that.", "sure", set={"rhea": {"expr": "grin"}}),
   b("B", "Bro, it's taller than me. That trophy has main character energy.", tts="[surprised]Bro, it's taller than me. [tease]That trophy has main character energy.", set={"baby": {"expr": "grin"}}, pause=1.0),
  ], cast=KIDS, music="fun", cam=[[1.0, 0.5, 0.48], [1.04, 0.5, 0.5]]),
 shot("s5e07_quizhall", [
   b("N", "Then they saw the next table. The biggest Maitra Mansion boy, from the tug of war. Class 8.", "mystery", sfx="sting"),
   b("maitra", "Class 5? Cute. Good luck, kids.", tts="[tease]Class five? Cute. [smug]Good luck, kids.", set={"maitra": {"expr": "smug"}}),
   b("rohan", "Oh no. He knows everything.", tts="[small]Oh no. [disappointed]He knows everything.", set={"rohan": {"expr": "scared"}}),
   b("N", "On Friday, the final would be just two teams. Baby's three... and the Maitra boy's three.", "mystery", pause=1.0),
  ], cast={"rohan": c(0.22, 0.82, "neutral"), "baby": c(0.42, 0.82, "think", y=0.98), "maitra": c(0.76, 0.95, "smug", "book")}, music="fun"),
 shot("rooftop_eve", [
   b("N", "On Thursday evening, Baby sat on the roof with her flash cards, muttering capital cities.", "warm"),
   b("B", "Baba, what if he buzzes first every single time?", tts="[whine]Baba, what if he buzzes first every single time?"),
   b("F", "Do you remember Yajnavalkya?", "warm", set={"baba": {"expr": "smile"}}),
   b("B", "Partridge guy. The Sun taught him a fresh Veda, as a horse.", tts="[sure]Partridge guy. [proud]The Sun taught him a fresh Veda, as a horse.", set={"baby": {"expr": "smug"}}),
   b("F", "Years later, the Brihadaranyaka Upanishad tells of the biggest quiz in the whole Veda. And the prize was better than a trophy.", tts="[mystery]Years later, the Brihadaranyaka Upanishad tells of the biggest quiz in the whole Veda. [tease]And the prize was better than a trophy."),
   b("B", "Better than that trophy?", "surprised", set={"baby": {"expr": "surprised"}}, pause=0.8),
  ], cast=ROOF),
 shot("s5e07_cows", [
   b("F", "King Janaka of Videha held a great sacrifice. He brought in a thousand cows, and tied gold to the horns of every single one.", "wonder", sfx="gong", pause=0.8),
   b("B", "A thousand cows with gold horns? That's not a prize. That's a flex.", tts="[surprised]A thousand cows with gold horns? [tease]That's not a prize. That's a flex."),
   b("F", "Then Janaka said: whoever among you is the wisest, let him drive these cows home.", "mystery", pause=0.8),
   b("F", "Nobody moved. Then Yajnavalkya turned to his student, very calmly, and said: My dear Samashravas, drive them home.", tts="[mystery]Nobody moved. [tease]Then Yajnavalkya turned to his student, very calmly, and said: [sure]My dear Samashravas, drive them home.", sfx="pop", pause=1.0),
  ], cam=STORY_CAM),
 shot("rooftop_eve", [
   b("B", "He just took them?!", "shocked", set={"baby": {"expr": "shock"}}, hop=True),
   b("F", "The other sages were furious. And Yajnavalkya said: I bow to the wisest. I just want the cows.", tts="[sure]The other sages were furious. [warm]And Yajnavalkya said: [tease]I bow to the wisest. I just want the cows.", set={"baba": {"expr": "grin"}}),
   b("B", "He said I just want the cows?! Bro is so honest. No cap.", tts="[laugh]He said I just want the cows?! [tease]Bro is so honest. No cap.", set={"baby": {"expr": "laugh"}}, sfx="boing"),
   b("F", "Then the questions began. And he answered them all.", "mystery", pause=0.8),
   b("M", "Did he get to Gargi yet?", "tease", set={"ma": {"enter": True}}, sfx="pop"),
   b("B", "Who's Gargi?", "curious", set={"baby": {"expr": "think"}}),
   b("M", "Gargi Vachaknavi. My favourite person in the whole Upanishad. She asked the hardest questions of all.", tts="[excited]Gargi Vachaknavi. [warm]My favourite person in the whole Upanishad. [proud]She asked the hardest questions of all.", set={"ma": {"expr": "happy"}}, pause=0.8),
  ], cast=dict(ROOF3, baby=c(0.27, 0.9, "surprised", "s5e07_cards"))),
 shot("s5e07_woven", [
   b("M", "She said: Yajnavalkya, everything in this world is woven on water, like threads in a cloth. So what is water woven on?", "mystery", sfx="twinkle"),
   b("M", "He said: on air. And air? On the sky. And the sky? On and on, higher and higher. Every answer, she asked what that was woven on.", tts="[mystery]He said: on air. [curious]And air? [mystery]On the sky. [curious]And the sky? [wonder]On and on, higher and higher. Every answer, she asked what that was woven on.", pause=0.6),
   b("M", "Until Yajnavalkya said: Gargi, don't ask too much, or your head will fall off!", tts="[mystery]Until Yajnavalkya said: [surprised]Gargi, don't ask too much, or your head will fall off!", sfx="sting"),
   b("B", "Her HEAD?!", tts="[shocked]Her head?!", sfx="boing"),
   b("M", "It means she'd gone past where words can go. So Gargi sat down. But that's not the end.", tts="[laugh]It means she'd gone past where words can go. [warm]So Gargi sat down. [tease]But that's not the end.", pause=0.8),
  ], cam=STORY_CAM),
 shot("s5e07_arrows", [
   b("M", "She came back, with two questions.", tts="[proud]She came back, [sure]with two questions."),
   b("M", "And she said: like a warrior who strings his bow and takes two sharp arrows, I come at you with two questions.", "mystery", sfx="whoosh", pause=0.6),
   b("B", "Two arrows. She's so cool.", tts="[wonder]Two arrows. [excited]She's so cool."),
   b("F", "And this time, Yajnavalkya gave his biggest answer. The Imperishable. Something that never breaks and never ends.", "mystery", sfx="twinkle"),
   b("F", "Under the command of this Imperishable, Gargi, the sun and the moon stand in their places.", "wonder", pause=1.0),
   b("M", "Then Gargi told the sages: bow to him. None of you will ever beat him.", "warm", pause=1.0),
  ], cam=STORY_CAM),
 shot("rooftop_eve", [
   b("M", "She didn't win the cows. But three thousand years later, everyone remembers her questions.", "warm", set={"ma": {"expr": "soft"}}),
   b("M", "Your Grandpa taught me this verse when I was your age. I made a poster of Gargi.", tts="[warm]Your Grandpa taught me this verse when I was your age. [laugh]I made a poster of Gargi."),
   b("B", "Like my Women Seers poster!", "excited", set={"baby": {"expr": "happy"}}, hop=True, pause=1.0),
  ], cast=ROOF3),
 shot("s5e07_quizfinal", [
   b("N", "The final was close. Rhea got the rivers. Rohan got the cricket. Baby got the planets.", "excited", sfx="pop"),
   b("N", "After the last round, the score was 48 to 46.", "mystery", tts="[mystery]After the last round, the score was forty-eight to forty-six.", pause=0.6),
   b("N", "To the Maitra boy's team.", "disappointed", set={"baby": {"expr": "sad"}}, sfx="powerdown", pause=0.8),
   b("maitra", "Yes!", "excited", set={"maitra": {"enter": True}}),
   b("N", "Baby smiled. But it was a small smile.", "sad", pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "think"), "maitra": c(0.72, 0.95, "laugh", "s5e07_trophy")}, music="fun"),
 shot("s5e07_quizfinal", [
   b("mrssen", "Before we finish. Any questions from the teams? For me?", tts="[warm]Before we finish. [tease]Any questions from the teams? For me?", sfx="pop"),
   b("N", "Silence. Then Baby put her hand up.", "mystery", set={"baby": {"enter": True}}, pause=0.6),
   b("B", "Ma'am. The trophy is brass. Brass is copper. Copper is atoms. Atoms are tiny particles. What are those made of? Where does it stop?", tts="[curious]Ma'am. The trophy is brass. Brass is copper. Copper is atoms. Atoms are tiny particles. [wonder]What are those made of? [curious]Where does it stop?"),
   b("N", "The hall went quiet. Then Mrs Sen laughed.", tts="[mystery]The hall went quiet. [laugh]Then Mrs Sen laughed.", set={"mrssen": {"expr": "laugh"}}, pause=0.6),
   b("mrssen", "I don't know. Nobody knows yet. That is the best question of the day. Special prize!", tts="[laugh]I don't know. [wonder]Nobody knows yet. [proud]That is the best question of the day. [warm]Special prize!", set={"mrssen": {"expr": "happy"}, "baby": {"expr": "surprised"}}, sfx="twinkle", pause=1.0),
  ], cast={"mrssen": c(0.72, 0.95, "smile", "book"), "baby": c(0.29, 0.92, "think")}),
 shot("s5e07_quizfinal", [
   b("maitra", "Okay. That was a good question. What's the answer?", tts="[small]Okay. That was a good question. [curious]What's the answer?", set={"maitra": {"enter": True}}),
   b("B", "Nobody knows. That's the cool part.", tts="[sure]Nobody knows. [proud]That's the cool part.", set={"baby": {"expr": "smug"}}),
   b("maitra", "Can you send it to me? The question?", "curious", set={"maitra": {"expr": "smile"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "happy", "book"), "maitra": c(0.72, 0.95, "think", "s5e07_trophy")}),
 shot("bedroom", [
   b("N", "That night, Baby opened the fat notebook called The Action Manual, and wrote.", "warm"),
   b("B", "Rule 7. Ask the brave question. Even if your head nearly falls off. Gargi.", tts="[proud]Rule seven. [sure]Ask the brave question. [tease]Even if your head nearly falls off. [warm]Gargi.", set={"baby": {"expr": "smug"}}, pause=1.0),
   b("N", "Far away over the Hooghly, the sky rumbled.", "mystery", sfx="gong", fx={"dark": 0.35}, pause=0.6),
   b("B", "Baba? Was that thunder? In March?", "surprised", set={"baby": {"expr": "surprised"}}),
   b("F", "That is someone trying to say something.", "mystery", set={"baba": {"enter": True}}, pause=1.4),
  ], cast={"baby": c(0.29, 0.95, "smile", "notebook"), "baba": c(0.73, 1.0, "smile")}),
]
CARDS = [
 drop(),
 verse("BU 3.1.1", "Brihadaranyaka Upanishad 3.1.1 · Janaka's prize", "दश दश पादा एकैकस्याः\nशृङ्गयोराबद्धा बभूवुः", "daśa daśa pādā ekaikasyāḥ\nśṛṅgayor ābaddhā babhūvuḥ", "Ten pieces of gold were tied to the horns of each of the thousand cows.", dur=12),
 verse("BU 3.1.2", "Brihadaranyaka Upanishad 3.1.2 · Janaka", "यो वो ब्रह्मिष्ठः\nस एता गा उदजताम्", "yo vo brahmiṣṭhaḥ\nsa etā gā udajatām", "Whoever among you is the wisest, let him drive these cows away.", dur=12),
 verse("BU 3.1.2", "Brihadaranyaka Upanishad 3.1.2 · Yajnavalkya", "नमो वयं ब्रह्मिष्ठाय कुर्मः\nगोकामा एव वयं स्मः", "namo vayaṃ brahmiṣṭhāya kurmaḥ\ngokāmā eva vayaṃ smaḥ", "We bow to the wisest. We just want the cows!", dur=12),
 verse("BU 3.6.1", "Brihadaranyaka Upanishad 3.6.1 · Gargi asks", "यदिदं सर्वमप्स्वोतं\nच प्रोतं च", "yad idaṃ sarvam apsv otaṃ\nca protaṃ ca", "All this is woven on water, like warp and weft...", dur=12),
 verse("BU 3.6.1", "Brihadaranyaka Upanishad 3.6.1 · Gargi asks", "कस्मिन्नु खल्वाप\nओताश्च प्रोताश्चेति", "kasmin nu khalv āpa\notāś ca protāś ceti", "...so what, then, is water woven on?", dur=12),
 verse("BU 3.6.1", "Brihadaranyaka Upanishad 3.6.1 · Yajnavalkya", "गार्गि माऽतिप्राक्षीः\nमा ते मूर्धा व्यपप्तत्", "gārgi mātiprākṣīḥ\nmā te mūrdhā vyapaptat", "Gargi, don't ask too much, or your head will fall off!", dur=12),
 verse("BU 3.8.9", "Brihadaranyaka Upanishad 3.8.9 · the Imperishable", "एतस्य वा अक्षरस्य प्रशासने गार्गि\nसूर्याचन्द्रमसौ विधृतौ तिष्ठतः", "etasya vā akṣarasya praśāsane gārgi\nsūryācandramasau vidhṛtau tiṣṭhataḥ", "Under the command of this Imperishable, Gargi, the sun and the moon stand in their places.", dur=13),
 text("Nugget", ["Gargi didn't win the cows, but her questions are remembered three thousand years later.", "A brave question can be worth more than a trophy."]),
 text("Explore with Baby", ["Pick a spoon or a mango. Ask \"what is it made of?\" again and again, like Gargi.", "At dinner, everyone asks one question nobody can answer. Vote for the best.", "Draw Gargi with two arrows shaped like question marks."]),
 text("Sources", ["Brihadaranyaka Upanishad 3.1.1-2, 3.6.1, 3.8.2, 3.8.9 (3.8.12 paraphrase); White Yajur Veda. Translations: Madhavananda; Krishnananda.", "Callbacks: The Partridge Problem (S5 Ep 1), Girls Who Wrote the Veda (S3 Ep 6), the tug of war (S3 Ep 3)."]),
 nxt("Next: Da Da Da", "Season 5 · Ep 8"),
]
save("s5e07", "The Cow Prize Debate", S, CARDS)
