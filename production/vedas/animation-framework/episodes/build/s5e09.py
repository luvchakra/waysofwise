import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from bbanim import ext; ext.load("s5e09")
from episodes.build.dsl import *

GATE2 = {"baby": c(0.27, 0.92, "sad", "notebook"), "baba": c(0.75, 1.0, "soft")}
GATE3 = {"baby": c(0.25, 0.9, "sad", "notebook"), "baba": c(0.77, 0.95, "soft"), "ma": c(0.52, 0.9, "smile", "tea", y=0.88, z=-1)}
STORY_CAM = [[1.0, 0.5, 0.45], [1.08, 0.5, 0.52]]

S = [
 title_shot("s5e09_gate", "Baba & Baby. Season 5: The Action Manual", "Episode 9: The Boy Who Argued With Death", "Episode nine: The Boy Who Argued With Death."),
 shot("s5e09_gate_day", cap_box=True, beats=[
   b("N", "After the April storm, Bhulu the building dog did not come home.", "sad", pause=0.6),
   b("N", "On the first morning, his bowl by the gate was full.", "sad"),
   b("N", "On the second morning, a crow was eating out of it.", "disappointed", pause=0.6),
   b("N", "On the third morning, Baby never left the gate.", "sad", set={"baby": {"enter": True}}, pause=1.0),
   b("B", "Eleven posters. Every lane to the park. Nothing.", tts="[sad]Eleven posters. Every lane to the park. [disappointed]Nothing."),
   b("N", "Even Mr Dutta, who fed Bhulu every evening, was gone. His door had been locked for three days.", "mystery", pause=1.0),
  ], cast={"baby": c(0.5, 1.15, "sad", "notebook")}),
shot("s5e09_gate", [
   b("N", "That evening, Baba came down and sat next to her on the gate step.", "warm", set={"baba": {"enter": True}}, pause=1.0),
   b("B", "Baba... what if he's not coming back? What if he's... you know. Where do you even go?", tts="[small]Baba... [sad]what if he's not coming back? What if he's... you know. [small]Where do you even go?", pause=1.0),
   b("F", "There's a boy in the Veda who asked exactly that question. And he asked it to Death himself.", "mystery", set={"baba": {"expr": "think"}}),
   b("B", "Bro asked Death? To his face?", "shocked", set={"baby": {"expr": "shock"}}),
   b("F", "To his face. It's in the Katha Upanishad. He waited three nights at Death's door to do it.", tts="[sure]To his face. [mystery]It's in the Katha Upanishad. He waited three nights at Death's door to do it.", pause=1.0),
  ], cast=GATE2),
 shot("s5e09_cows", [
   b("F", "His name was Nachiketa. His father was giving away everything he owned. But only the old cows, that would never give milk again.", tts="[mystery]His name was Nachiketa. His father was giving away everything he owned. [tease]But only the old cows, that would never give milk again.", sfx="gong"),
   b("B", "That's lowkey shady.", "tease"),
   b("F", "So Nachiketa asked: Father, to whom will you give me? He asked again. And again.", tts="[curious]So Nachiketa asked: Father, to whom will you give me? [mystery]He asked again. And again."),
   b("F", "And the third time, his father shouted: To Death I give you!", tts="[mystery]And the third time, his father shouted: [shocked]To Death I give you!", sfx="sting", pause=1.0),
  ], cam=STORY_CAM),
 shot("s5e09_gate", [
   b("B", "That's a crazy thing to say to your kid!", "shocked", hop=True),
   b("F", "He didn't mean it. But Nachiketa went to the house of Yama, the lord of death. And Yama wasn't home.", tts="[warm]He didn't mean it. [mystery]But Nachiketa went to the house of Yama, the lord of death. [tease]And Yama wasn't home."),
   b("B", "Death was... out?", "surprised", set={"baby": {"expr": "confused"}}, pause=0.8),
  ], cast=dict(GATE2, baby=c(0.27, 0.92, "shock", "notebook"))),
 shot("s5e09_yama", [
   b("F", "So Nachiketa sat at the door, and waited. No food. No water.", "mystery", sfx="twinkle"),
   b("F", "One night. Two nights. Three nights.", "mystery", pause=1.2),
   hold(2.5),
   b("F", "When Yama came home, he was horrified. He bowed, and said:", tts="[surprised]When Yama came home, he was horrified. [warm]He bowed, and said:"),
   b("F", "You stayed three nights in my house without eating. So choose three boons.", "wonder", sfx="gong", pause=1.0),
   b("F", "His first two wishes were simple. A father who wasn't angry. A sacred fire. But the third...", tts="[warm]His first two wishes were simple. A father who wasn't angry. A sacred fire. [mystery]But the third..."),
   b("F", "When a person dies, some say they still exist. Some say they don't. Teach me the truth.", "wonder", pause=1.2),
  ], cam=STORY_CAM),
 shot("s5e09_gate", [
   b("B", "That's my question.", "small", set={"baby": {"expr": "surprised"}}),
   b("F", "That's everyone's question.", "warm", pause=0.8),
  ], cast=GATE2),
 shot("s5e09_boons", [
   b("F", "And Yama got nervous. Choose something else! Take elephants. Horses. Gold. A huge kingdom. Live as long as you like!", tts="[surprised]And Yama got nervous. [excited]Choose something else! Take elephants. Horses. Gold. A huge kingdom. Live as long as you like!", sfx="twinkle"),
   b("B", "The ultimate loot box.", "tease"),
   b("F", "And Nachiketa said: keep your horses. No one is ever made happy by wealth. I want my answer.", tts="[sure]And Nachiketa said: keep your horses. [mystery]No one is ever made happy by wealth. [proud]I want my answer.", pause=0.6),
   b("B", "He said no to elephants. Aura.", tts="[wonder]He said no to elephants. [proud]Aura.", pause=1.0),
  ], cam=STORY_CAM),
 shot("s5e09_ratha", [
   b("F", "So Yama taught him. And the most famous part is a picture.", "warm", sfx="pop"),
   b("F", "Your body is the chariot. The real you, the self, is the rider.", "mystery"),
   b("F", "Your intellect is the driver. Your mind is the reins. And your senses are the horses.", "mystery", pause=0.8),
   b("B", "So the horses go wherever they like... unless the driver holds the reins.", tts="[thinking]So the horses go wherever they like... [sure]unless the driver holds the reins."),
   b("F", "Loose reins, and the chariot ends up in a ditch.", "sure", pause=1.0),
  ], cam=[[1.0, 0.5, 0.5], [1.06, 0.5, 0.54]], cap_box=True),
 shot("s5e09_gate", [
   b("B", "My horses are going wild right now. My mind keeps imagining the worst thing.", "sad", pause=0.8),
   b("F", "Mine too. So the driver takes the reins. And then Yama says:", tts="[warm]Mine too. [sure]So the driver takes the reins. [mystery]And then Yama says:"),
   b("F", "Uttishthata. Jagrata. Arise. Awake. Go to the wise, and learn.", "wonder", set={"baba": {"expr": "smile"}}, sfx="twinkle", pause=1.0),
   b("M", "Your Grandpa had those words above his desk. Swami Vivekananda gave that line to the whole country.", "warm", set={"ma": {"enter": True}}),
   b("M", "And then: the path is sharp as a razor's edge, hard to cross. So say the wise.", tts="[mystery]And then: the path is sharp as a razor's edge, hard to cross. [warm]So say the wise."),
   b("M", "And the Katha comes from the Black Yajur Veda, Baby. The partridges' Veda!", tts="[tease]And the Katha comes from the Black Yajur Veda, Baby. [laugh]The partridges' Veda!", set={"ma": {"expr": "happy"}}),
   b("B", "Partridge gang.", "laugh", set={"baby": {"expr": "smile"}}),
   b("M", "Nachiketa didn't just wait at the door. He asked, until he got his answer.", "warm", pause=1.0),
  ], cast=GATE3),
 shot("s5e09_gate", [
   b("B", "Arise. Awake.", "sure", set={"baby": {"expr": "smug"}}, hop=True),
   b("B", "I've checked every lane. I haven't checked where you take a hurt dog.", tts="[thinking]I've checked every lane. [excited]I haven't checked where you take a hurt dog.", pause=1.0),
  ], cast={"baby": c(0.5, 1.15, "think", "notebook")}, music="fun"),
 shot("s5e09_gate_day", cap_box=True, beats=[
   b("N", "Three phone calls later, the animal hospital in Belgachia said: brown dog, red collar? An old gentleman brought him in on the night of the storm. A tin sheet hurt his paw.", tts="[mystery]Three phone calls later, the animal hospital in Belgachia said: [curious]brown dog, red collar? [warm]An old gentleman brought him in on the night of the storm. [sad]A tin sheet hurt his paw.", pause=0.6),
   b("B", "Mr Dutta!", "shocked", set={"baby": {"expr": "shock"}}, hop=True, pause=0.8),
  ], cast={"baby": c(0.5, 1.15, "surprised", "notebook")}, music="fun"),
 shot("s5e09_vet", cap_box=True, beats=[
   b("N", "They found them in the hospital garden. Bhulu had a fat white bandage on his paw.", "warm", pause=0.6),
   b("N", "Then he saw Baby. And both his ears went up. For the first time in history.", tts="[mystery]Then he saw Baby. [excited]And both his ears went up. [laugh]For the first time in history.", set={"baby": {"enter": True}, "s5e09_bhulu": {"expr": "happy"}}, sfx="boing", pause=0.6),
   b("dutta", "My phone drowned in the storm. I'm so sorry, Baby.", "warm"),
   b("B", "He's okay. He's okay. He's okay.", tts="[small]He's okay. [warm]He's okay. [laugh]He's okay.", set={"baby": {"expr": "laugh"}}, pause=1.2),
  ], cast={"baby": c(0.24, 0.9, "happy"), "s5e09_bhulu": c(0.5, 0.7, "sad", y=1.0), "dutta": c(0.78, 0.95, "smile")}, music="fun"),
 shot("bedroom", [
   b("N", "That night, Baby opened The Action Manual, to the last page of the season.", "warm"),
   b("B", "Rule 9. When your horses go wild, take the reins. Then arise, awake, and go find out.", tts="[proud]Rule nine. [sure]When your horses go wild, take the reins. [excited]Then arise, awake, and go find out.", set={"baby": {"expr": "smug"}}, pause=1.0),
   b("B", "Baba! What's Season 6?", tts="[excited]Baba! [curious]What's Season six?", set={"baby": {"expr": "grin"}}),
   b("F", "Summer holidays. The Sundarbans. The Atharva Veda. Somebody very big wants to meet you.", tts="[tease]Summer holidays. [excited]The Sundarbans. [mystery]The Atharva Veda. [tease]Somebody very big wants to meet you.", set={"baba": {"enter": True}}),
   b("B", "Who?", "curious", set={"baby": {"expr": "surprised"}}),
   b("F", "Mother Earth.", "wonder", set={"baba": {"expr": "smile"}}, sfx="twinkle", pause=1.4),
  ], cast={"baby": c(0.29, 0.95, "smile", "notebook"), "baba": c(0.73, 1.0, "smile")}),
]
CARDS = [
 drop(),
 verse("KU 1.1.4", "Katha Upanishad 1.1.4 · Nachiketa", "स होवाच पितरं तत\nकस्मै मां दास्यसीति", "sa hovāca pitaraṃ tata\nkasmai māṃ dāsyasīti", "He said to his father: Father, to whom will you give me?", dur=12),
 verse("KU 1.1.9", "Katha Upanishad 1.1.9 · Yama", "तस्मात्प्रति त्रीन्वरान्वृणीष्व", "tasmāt prati trīn varān vṛṇīṣva", "(For the three nights you waited) choose three boons in return.", dur=12),
 verse("KU 1.1.20", "Katha Upanishad 1.1.20 · the third boon", "येयं प्रेते विचिकित्सा मनुष्ये\nऽस्तीत्येके नायमस्तीति चैके", "yeyaṃ prete vicikitsā manuṣye\n'stīty eke nāyam astīti caike", "When a person dies, there is this doubt: some say he exists, some say he does not.", dur=13),
 verse("KU 1.1.27", "Katha Upanishad 1.1.27 · Nachiketa", "न वित्तेन तर्पणीयो मनुष्यः", "na vittena tarpaṇīyo manuṣyaḥ", "No one is ever made happy by wealth.", dur=12),
 verse("KU 1.3.3", "Katha Upanishad 1.3.3 · the chariot", "आत्मानं रथिनं विद्धि\nशरीरं रथमेव तु", "ātmānaṃ rathinaṃ viddhi\nśarīraṃ ratham eva tu", "Know the self as the rider, and the body as the chariot.", dur=12),
 verse("KU 1.3.3", "Katha Upanishad 1.3.3 · the chariot", "बुद्धिं तु सारथिं विद्धि\nमनः प्रग्रहमेव च", "buddhiṃ tu sārathiṃ viddhi\nmanaḥ pragraham eva ca", "Know the intellect as the driver, and the mind as the reins.", dur=12),
 verse("KU 1.3.4", "Katha Upanishad 1.3.4 · the horses", "इन्द्रियाणि हयानाहुः\nविषयांस्तेषु गोचरान्", "indriyāṇi hayān āhur\nviṣayāṃs teṣu gocarān", "The senses, they say, are the horses; the things they chase are the roads.", dur=12),
 verse("KU 1.3.14", "Katha Upanishad 1.3.14 · Yama", "उत्तिष्ठत जाग्रत\nप्राप्य वरान्निबोधत", "uttiṣṭhata jāgrata\nprāpya varān nibodhata", "Arise! Awake! Go to the wise, and learn.", dur=13),
 verse("KU 1.3.14", "Katha Upanishad 1.3.14 · Ma's line", "क्षुरस्य धारा निशिता दुरत्यया\nदुर्गं पथस्तत्कवयो वदन्ति", "kṣurasya dhārā niśitā duratyayā\ndurgaṃ pathas tat kavayo vadanti", "Sharp as a razor's edge, hard to cross, is that path, say the wise.", dur=13),
 text("Nugget", ["Nachiketa turned down elephants and gold to ask one true question.", "When your mind's horses run wild, take the reins. Then arise, awake, and go find out."]),
 text("Explore with Baby", ["Draw a chariot with five horses: eyes, ears, nose, tongue, skin. Who holds the reins today?", "Three boons: would any of yours be a question instead of a thing?", "Worried and waiting? Write one thing you can actually do, and do it."]),
 text("Sources", ["Katha Upanishad 1.1.1-29 (1.1.23 paraphrase), 1.3.3-4, 1.3.14; Kathaka school, Black Yajur Veda. Sanskrit checked at sanskritdocuments.org.", "Callbacks: The Partridge Problem (S5 Ep 1), The Loot Box Trap (S1 Ep 2), Da Da Da (S5 Ep 8)."]),
 nxt("Next: Mother Earth's Biggest Fan", "Season 6 · Ep 1 · The Atharva Veda"),
]
save("s5e09", "The Boy Who Argued With Death", S, CARDS)
