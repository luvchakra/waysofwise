import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from bbanim import ext; ext.load("s5e07")
from episodes.build.dsl import *
# Rewrite 2026-12-14 (more humour + one real-life useful bit): the disagreement ladder (argue with the idea, not the
# person), the Everest / Mauna Kea challenge, Gargi's eleven-step "but why" chain, Canberra on Baba's forehead, and the
# payoff: the ridiculous trophy rides home in the front seat of an auto.

KIDS = {"rohan": c(0.2, 0.82, "surprised"), "baby": c(0.5, 0.86, "surprised", y=0.97), "rhea": c(0.8, 0.82, "surprised")}
ROOF = {"baby": c(0.29, 0.95, "scared", "s5e07_cards"), "baba": c(0.73, 1.0, "smile")}
ROOF3 = {"baby": c(0.27, 0.9, "happy"), "baba": c(0.75, 0.95, "smile"), "ma": c(0.52, 0.9, "smile", "tea", y=0.88, z=-1)}
STORY_CAM = [[1.0, 0.5, 0.45], [1.08, 0.5, 0.52]]

S = [
 title_shot("s5e07_quizhall", "Baba & Baby. Season 5: The Action Manual", "Episode 7: The Cow Prize Debate", "Episode seven: The Cow Prize Debate."),
 shot("s5e07_quizhall", [
   b("N", "The trophy stood at the front of the school hall. And it was ridiculous.", tts="[tease]The trophy stood at the front of the school hall. [laugh]And it was ridiculous.", sfx="twinkle", pause=0.8),
   b("rohan", "We need that.", "sure", set={"rohan": {"expr": "grin"}}),
   b("rhea", "We need that.", "sure", set={"rhea": {"expr": "grin"}}),
   b("B", "Bro, it's taller than me. That trophy has main character energy.", tts="[surprised]Bro, it's taller than me. [tease]That trophy has main character energy.", set={"baby": {"expr": "grin"}}, pause=1.0),
  ], cast=KIDS, music="fun", cam=[[1.0, 0.5, 0.48], [1.04, 0.5, 0.5]]),
 shot("s5e07_quizhall", [
   b("N", "At the next table: the Maitra Mansion boy. Class 8.", "mystery", sfx="sting"),
   b("maitra", "Class 5? Cute. Good luck, kids.", tts="[tease]Class five? Cute. [proud]Good luck, kids.", set={"maitra": {"expr": "smug"}}),
   b("rohan", "Oh no. He knows everything.", tts="[small]Oh no. [disappointed]He knows everything.", set={"rohan": {"expr": "scared"}}),
   b("N", "Friday's final: Baby's three against his three.", "mystery", pause=1.0),
  ], cast={"rohan": c(0.22, 0.82, "neutral"), "baby": c(0.42, 0.82, "think", y=0.98), "maitra": c(0.76, 0.95, "smug", "book")}, music="fun"),
 shot("rooftop_eve", [
   b("B", "Baba, what if he buzzes first every time? What if I call him an NPC in front of the whole school?", tts="[whine]Baba, what if he buzzes first every time? [upset]What if I call him an NPC in front of the whole school?"),
   b("F", "Please don't do the last one. Do you remember Yajnavalkya?", tts="[laugh]Please don't do the last one. [warm]Do you remember Yajnavalkya?", set={"baba": {"expr": "smile"}}),
   b("B", "Partridge guy. The Sun taught him a fresh Veda, as a horse.", tts="[sure]Partridge guy. [proud]The Sun taught him a fresh Veda, as a horse.", set={"baby": {"expr": "smug"}}),
   b("F", "The Brihadaranyaka Upanishad has the biggest quiz in the Veda. And the prize beat any trophy.", tts="[mystery]The Brihadaranyaka Upanishad has the biggest quiz in the Veda. [tease]And the prize beat any trophy.", pause=0.8),
  ], cast=ROOF),
 shot("s5e07_cows", [
   b("F", "King Janaka of Videha brought in a thousand cows, and tied gold to the horns of every single one.", "wonder", sfx="gong", pause=0.6),
   b("B", "That's not a prize. That's a flex.", "tease"),
   b("F", "He said: whoever is the wisest, drive these cows home. Nobody moved. Then Yajnavalkya calmly told his student: drive them home.", tts="[mystery]He said: whoever is the wisest, drive these cows home. Nobody moved. [tease]Then Yajnavalkya calmly told his student: [sure]drive them home.", sfx="pop", pause=0.8),
  ], cam=STORY_CAM),
 shot("rooftop_eve", [
   b("B", "He just took them?!", "shocked", set={"baby": {"expr": "shock"}}, hop=True),
   b("F", "The other sages were furious. And Yajnavalkya said: I bow to the wisest. I just want the cows.", tts="[sure]The other sages were furious. [warm]And Yajnavalkya said: [tease]I bow to the wisest. I just want the cows.", set={"baba": {"expr": "grin"}}),
   b("N", "Baby fell over laughing. A flash card landed on Baba's forehead. Canberra.", tts="[laugh]Baby fell over laughing. [tease]A flash card landed on Baba's forehead. Canberra.", set={"baby": {"expr": "laugh"}}, sfx="boing", pause=0.6),
   b("M", "Did he get to Gargi yet?", "tease", set={"ma": {"enter": True}}, sfx="pop"),
   b("M", "Gargi Vachaknavi. My favourite. She asked the hardest questions of all.", tts="[excited]Gargi Vachaknavi. [warm]My favourite. [proud]She asked the hardest questions of all.", set={"ma": {"expr": "happy"}}, pause=0.6),
  ], cast=dict(ROOF3, baby=c(0.27, 0.9, "surprised", "s5e07_cards"))),
 shot("s5e07_woven", [
   b("M", "She said: everything is woven on water, like threads in a cloth. So what is water woven on?", "mystery", sfx="twinkle"),
   b("M", "On air. And air? The sky. And the sky? The sun, the moon, the stars, the gods. Eleven times she asked: and that?", tts="[mystery]On air. [curious]And air? [mystery]The sky. [curious]And the sky? [wonder]The sun, the moon, the stars, the gods. [tease]Eleven times she asked: and that?"),
   b("B", "She's doing the toddler but-why speedrun.", "laugh", sfx="pop"),
   b("M", "Until Yajnavalkya said: Gargi, don't ask too much, or your head will fall off!", tts="[mystery]Until Yajnavalkya said: [surprised]Gargi, don't ask too much, or your head will fall off!", sfx="sting"),
   b("B", "Her HEAD?!", tts="[shocked]Her head?!", sfx="boing"),
   b("M", "It means: past where words can go. She sat down. But she came back.", tts="[laugh]It means she'd gone past where words can go. [warm]So she sat down. [tease]But she came back.", pause=0.6),
  ], cam=STORY_CAM),
 shot("s5e07_arrows", [
   b("M", "Like a warrior who strings his bow and takes two sharp arrows, I come at you with two questions.", "mystery", sfx="whoosh", pause=0.6),
   b("B", "Two arrows. She's so cool.", tts="[wonder]Two arrows. [excited]She's so cool."),
   b("F", "His answer: the Imperishable. Under its command, Gargi, the sun and the moon stand in their places.", tts="[mystery]His answer: the Imperishable. [wonder]Under its command, Gargi, the sun and the moon stand in their places.", sfx="twinkle", pause=0.8),
   b("M", "And Gargi told the sages: bow to him. None of you will ever beat him.", "warm", pause=1.0),
  ], cam=STORY_CAM),
 shot("rooftop_eve", [
   b("M", "She argued hard, never insulted him, and when his answer was good, she said so, out loud.", "warm", set={"ma": {"expr": "soft"}}),
   b("F", "She went for the idea, not the person. A writer called Paul Graham drew a ladder for this. Bottom rung: name-calling. Top rung: show exactly where the idea is wrong, and how to check.", tts="[sure]She went for the idea, not the person. [warm]A writer called Paul Graham drew a ladder for this. [tease]Bottom rung: name-calling. [sure]Top rung: show exactly where the idea is wrong, and how to check."),
   b("B", "So NPC is the bottom rung.", "thinking", set={"baby": {"expr": "think"}}),
   b("F", "NPC is the basement.", "laugh", set={"baba": {"expr": "laugh"}}),
   b("M", "Your Grandpa taught me this verse. I made a poster of Gargi.", tts="[warm]Your Grandpa taught me this verse. [laugh]I made a poster of Gargi."),
   b("B", "Like my Women Seers poster!", "excited", set={"baby": {"expr": "happy"}}, hop=True, pause=0.8),
  ], cast=ROOF3),
 shot("s5e07_quizfinal", [
   b("mrssen", "Which is the tallest mountain in the world?", "curious", sfx="pop"),
   b("maitra", "Mount Everest. Obviously.", "proud", set={"maitra": {"expr": "smug"}}),
   b("N", "Baby felt the bottom rung. She took a breath, and climbed.", tts="[tease]Baby felt the bottom rung. [sure]She took a breath, and climbed.", pause=0.4),
   b("B", "Ma'am, he's right, Everest is the highest above the sea. But the tallest, bottom to top, might be Mauna Kea in Hawaii. It starts on the sea floor. Could we check?", tts="[sure]Ma'am, he's right, Everest is the highest above the sea. [curious]But the tallest, bottom to top, might be Mauna Kea in Hawaii. It starts on the sea floor. [small]Could we check?"),
   b("mrssen", "Mauna Kea: over ten thousand metres from the sea floor. Everest: under nine thousand above the sea. Both right. Two points each!", tts="[curious]Mauna Kea: over ten thousand metres from the sea floor. [sure]Everest: under nine thousand above the sea. [proud]Both right. Two points each!", sfx="twinkle"),
   b("maitra", "Half a mountain underwater counts?", "surprised", set={"maitra": {"expr": "surprised"}}),
   b("B", "It counts. You were still right about Everest.", "warm", pause=0.8),
  ], cast={"mrssen": c(0.5, 0.86, "smile", "book", y=0.95, z=-1), "baby": c(0.22, 0.92, "think"), "maitra": c(0.78, 0.95, "neutral")}),
 shot("s5e07_quizfinal", [
   b("N", "The final score was 48 to 46.", tts="[mystery]The final score was forty-eight to forty-six.", pause=0.6),
   b("N", "To the Maitra boy's team.", "disappointed", set={"baby": {"expr": "sad"}}, sfx="powerdown", pause=0.8),
   b("N", "Baby smiled. But it was a small smile.", "sad", pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "think"), "maitra": c(0.72, 0.95, "laugh", "s5e07_trophy")}, music="fun"),
 shot("s5e07_quizfinal", [
   b("mrssen", "Any questions, for me?", tts="[tease]Any questions, for me?", sfx="pop"),
   b("B", "The trophy is brass. Brass is copper and zinc. Copper is atoms. Atoms are tiny particles. What are those made of? Where does it stop?", tts="[curious]The trophy is brass. Brass is copper and zinc. Copper is atoms. Atoms are tiny particles. [wonder]What are those made of? [curious]Where does it stop?", set={"baby": {"enter": True}}),
   b("mrssen", "I don't know. Nobody knows yet. That is the best question of the day. Special prize!", tts="[laugh]I don't know. [wonder]Nobody knows yet. [proud]That is the best question of the day. [warm]Special prize!", set={"mrssen": {"expr": "happy"}, "baby": {"expr": "surprised"}}, sfx="twinkle", pause=1.0),
  ], cast={"mrssen": c(0.72, 0.95, "smile", "book"), "baby": c(0.29, 0.92, "think")}),
 shot("s5e07_quizfinal", [
   b("maitra", "Okay. Good question. What's the answer?", tts="[small]Okay. Good question. [curious]What's the answer?", set={"maitra": {"enter": True}}),
   b("B", "Nobody knows. That's the cool part. Also, you buzz scary fast.", tts="[sure]Nobody knows. [proud]That's the cool part. [laugh]Also, you buzz scary fast.", set={"baby": {"expr": "smug"}}),
   b("maitra", "Can you send me the question?", "curious", set={"maitra": {"expr": "smile"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "happy", "book"), "maitra": c(0.72, 0.95, "think", "s5e07_trophy")}),
 shot("school", [
   b("N", "The trophy would not fit in the Maitra family's car. Not lying down. Not sideways.", tts="[tease]The trophy would not fit in the Maitra family's car. [laugh]Not lying down. Not sideways.", sfx="boing"),
   b("N", "It went home in the front seat of an auto, like a very shiny uncle. The Maitra boy walked.", "laugh", pause=0.6),
   b("B", "Main character energy. Told you.", tts="[tease]Main character energy. [proud]Told you.", set={"baby": {"expr": "smug"}}, hop=True, pause=1.0),
  ], cast={"rohan": c(0.2, 0.82, "laugh"), "baby": c(0.5, 0.86, "laugh", "book", y=0.97), "rhea": c(0.8, 0.82, "laugh")}, music="fun"),
 shot("bedroom", [
   b("B", "Rule 7. Ask the brave question. Argue with the idea, not the person. Even if your head nearly falls off.", tts="[proud]Rule seven. [sure]Ask the brave question. Argue with the idea, not the person. [tease]Even if your head nearly falls off.", set={"baby": {"expr": "smug"}}, pause=1.0),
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
 text("Nugget", ["Gargi didn't win the cows, but her questions are remembered three thousand years later.", "Ask the brave question. Argue with the idea, not the person, and say so when they're right."]),
 text("Explore with Baby", ["Climb the ladder: in a friendly argument, say what the other side got right, then \"I see it differently, because...\", then how to check.", "Pick a mango. Ask \"what is it made of?\" again and again, like Gargi.", "Tallest or highest? Compare Everest and Mauna Kea."]),
 text("Sources", ["Brihadaranyaka Upanishad 3.1.1-2, 3.6.1, 3.8.2, 3.8.9 (3.8.12 paraphrase); White Yajur Veda. Madhavananda; Krishnananda.", "Paul Graham, How to Disagree (2008). Mountains: Guinness World Records. Callbacks: S5 Ep 1, S3 Ep 6, S3 Ep 3."]),
 nxt("Next: Da Da Da", "Season 5 · Ep 8"),
]
save("s5e07", "The Cow Prize Debate", S, CARDS)
