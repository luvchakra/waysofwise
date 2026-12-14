import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from bbanim import ext; ext.load("s5e09")
from episodes.build.dsl import *
# Rewrite 2026-12-14 (more humour + one real-life useful bit): "name it to tame it" (labelling a feeling calms the
# brain's alarm; UCLA, Lieberman et al. 2007) as the chariot driver's first trick; the poster that "answers to
# biscuits" (and one goat); Death was out; horses that look like Bhulu; payoff at the hospital: he answers to biscuits.

GATE2 = {"baby": c(0.27, 0.92, "sad", "notebook"), "baba": c(0.75, 1.0, "soft")}
GATE3 = {"baby": c(0.25, 0.9, "sad", "notebook"), "baba": c(0.77, 0.95, "soft"), "ma": c(0.52, 0.9, "smile", "tea", y=0.88, z=-1)}
STORY_CAM = [[1.0, 0.5, 0.45], [1.08, 0.5, 0.52]]

S = [
 title_shot("s5e09_gate", "Baba & Baby. Season 5: The Action Manual", "Episode 9: The Boy Who Argued With Death", "Episode nine: The Boy Who Argued With Death."),
 shot("s5e09_gate_day", cap_box=True, beats=[
   b("N", "After the April storm, Bhulu did not come home.", "sad", pause=0.6),
   b("N", "On the first morning, his bowl by the gate was full. On the second, a crow was eating out of it.", tts="[sad]On the first morning, his bowl by the gate was full. [disappointed]On the second, a crow was eating out of it.", pause=0.6),
   b("N", "On the third morning, Baby never left the gate.", "sad", set={"baby": {"enter": True}}, pause=0.8),
   b("N", "Her posters said: one ear up, one ear down. Answers to Bhulu, and also to biscuits.", "warm"),
   b("B", "People called. Every dog in Kolkata answers to biscuits. Also, apparently, one goat.", tts="[disappointed]People called. Every dog in Kolkata answers to biscuits. [tease]Also, apparently, one goat.", sfx="boing"),
   b("N", "And Mr Dutta, who fed Bhulu every evening? His door had been locked for three days.", "mystery", pause=1.0),
  ], cast={"baby": c(0.5, 1.15, "sad", "notebook")}),
 shot("s5e09_gate", [
   b("N", "That evening, Baba sat down next to her on the gate step.", "warm", set={"baba": {"enter": True}}, pause=0.8),
   b("B", "Baba... what if he's not coming back? What if he's... you know. Where do you even go?", tts="[small]Baba... [sad]what if he's not coming back? What if he's... you know. [small]Where do you even go?", pause=1.0),
   b("F", "There's a boy in the Veda who asked exactly that question. And he asked it to Death himself.", "mystery", set={"baba": {"expr": "think"}}),
   b("B", "Bro asked Death? To his face?", "shocked", set={"baby": {"expr": "shock"}}),
   b("F", "To his face. It's in the Katha Upanishad.", tts="[sure]To his face. [mystery]It's in the Katha Upanishad.", pause=0.8),
  ], cast=GATE2),
 shot("s5e09_cows", [
   b("F", "His name was Nachiketa. His father was giving away everything he owned. But only the old cows, that would never give milk again.", tts="[mystery]His name was Nachiketa. His father was giving away everything he owned. [tease]But only the old cows, that would never give milk again.", sfx="gong"),
   b("B", "That's lowkey shady.", "tease"),
   b("F", "So Nachiketa asked: Father, to whom will you give me? Again. And again. The third time, his father shouted: To Death I give you!", tts="[curious]So Nachiketa asked: Father, to whom will you give me? [mystery]Again. And again. The third time, his father shouted: [shocked]To Death I give you!", sfx="sting", pause=1.0),
  ], cam=STORY_CAM),
 shot("s5e09_gate", [
   b("F", "He didn't mean it. But Nachiketa went to the house of Yama, the lord of death. And Yama wasn't home.", tts="[warm]He didn't mean it. [mystery]But Nachiketa went to the house of Yama, the lord of death. [tease]And Yama wasn't home."),
   b("B", "Death was... out? Like, sorry we missed you?", tts="[surprised]Death was... out? [tease]Like, sorry we missed you?", set={"baby": {"expr": "confused"}}, pause=0.8),
  ], cast=dict(GATE2, baby=c(0.27, 0.92, "shock", "notebook"))),
 shot("s5e09_yama", [
   b("F", "So Nachiketa sat at the door, and waited. No food. No water. One night. Two nights. Three nights.", tts="[mystery]So Nachiketa sat at the door, and waited. No food. No water. [sad]One night. Two nights. Three nights.", sfx="twinkle", pause=1.0),
   hold(2.0),
   b("F", "Yama came home, horrified, and bowed. You stayed three nights in my house without eating. So choose three boons.", tts="[surprised]Yama came home, horrified, and bowed. [wonder]You stayed three nights in my house without eating. So choose three boons.", sfx="gong", pause=0.8),
   b("F", "His first two wishes: a father who wasn't angry, and a sacred fire. But the third...", tts="[warm]His first two wishes were simple. A father who wasn't angry. A sacred fire. [mystery]But the third..."),
   b("F", "When a person dies, some say they still exist. Some say they don't. Teach me the truth.", "wonder", pause=1.0),
  ], cam=STORY_CAM),
 shot("s5e09_gate", [
   b("B", "That's my question.", "small", set={"baby": {"expr": "surprised"}}),
   b("F", "That's everyone's question.", "warm", pause=0.6),
  ], cast=GATE2),
 shot("s5e09_boons", [
   b("F", "Yama got nervous. Choose something else! Elephants. Horses. Gold. A huge kingdom. Live as long as you like!", tts="[surprised]Yama got nervous. [excited]Choose something else! Elephants. Horses. Gold. A huge kingdom. Live as long as you like!", sfx="twinkle"),
   b("B", "The ultimate loot box.", "tease"),
   b("F", "And Nachiketa said: keep your horses. No one is ever made happy by wealth. I want my answer.", tts="[sure]And Nachiketa said: keep your horses. [mystery]No one is ever made happy by wealth. [proud]I want my answer.", pause=0.6),
   b("B", "He said no to elephants. Aura.", tts="[wonder]He said no to elephants. [proud]Aura.", pause=0.8),
  ], cam=STORY_CAM),
 shot("s5e09_ratha", [
   b("F", "Yama taught him. The most famous part is a picture.", "warm", sfx="pop"),
   b("F", "Your body is the chariot. The real you is the rider. Your intellect is the driver. Your mind is the reins. And your senses are the horses.", tts="[mystery]Your body is the chariot. The real you is the rider. [sure]Your intellect is the driver. Your mind is the reins. [mystery]And your senses are the horses.", pause=0.6),
   b("B", "Baba. Your horses look like Bhulu.", tts="[tease]Baba. [laugh]Your horses look like Bhulu."),
   b("F", "That's the point. Five Bhulus, all pulling different ways. Loose reins, and the chariot ends up in a ditch.", tts="[laugh]That's the point. Five Bhulus, all pulling different ways. [sure]Loose reins, and the chariot ends up in a ditch.", pause=0.8),
  ], cam=[[1.0, 0.5, 0.5], [1.06, 0.5, 0.54]], cap_box=True),
 shot("s5e09_gate", [
   b("B", "My horses are going wild right now. My mind keeps playing the worst thing, on loop.", "sad", pause=0.6),
   b("F", "Then here's the driver's first trick. Name the horse that's pulling hardest. Out loud.", tts="[warm]Then here's the driver's first trick. [sure]Name the horse that's pulling hardest. Out loud."),
   b("B", "Scared. I'm scared he's hurt, and nobody's helping him.", "small", pause=0.6),
   b("F", "Good. Scientists at U C L A found that when people put a feeling into words, the brain's alarm bell goes quieter. Name it to tame it.", tts="[warm]Good. [sure]Scientists at U C L A found that when people put a feeling into words, the brain's alarm bell goes quieter. [tease]Name it to tame it."),
   b("F", "And then Yama says: Uttishthata. Jagrata. Arise. Awake. Go to the wise, and learn.", "wonder", set={"baba": {"expr": "smile"}}, sfx="twinkle", pause=0.8),
  ], cast=GATE2),
 shot("s5e09_gate", [
   b("M", "Your Grandpa had those words above his desk. And the Katha comes from the Black Yajur Veda, Baby. The partridges' Veda!", tts="[warm]Your Grandpa had those words above his desk. [tease]And the Katha comes from the Black Yajur Veda, Baby. [laugh]The partridges' Veda!", set={"ma": {"enter": True}}),
   b("B", "Partridge gang.", "laugh", set={"baby": {"expr": "smile"}}),
   b("M", "Nachiketa didn't just wait at the door. He asked, until he got his answer.", "warm", pause=0.8),
   b("B", "Arise. Awake. Okay, driver, think. I've checked every lane. I haven't checked where you take a hurt dog.", tts="[sure]Arise. Awake. [thinking]Okay, driver, think. I've checked every lane. [excited]I haven't checked where you take a hurt dog.", set={"baby": {"expr": "smug"}}, hop=True, pause=0.8),
  ], cast=GATE3, music="fun"),
 shot("s5e09_gate_day", cap_box=True, beats=[
   b("N", "Three calls later, the Belgachia animal hospital said: brown dog, red collar? Does he answer to biscuits? He's been begging every nurse on the floor.", tts="[mystery]Three calls later, the Belgachia animal hospital said: [curious]brown dog, red collar? [laugh]Does he answer to biscuits? He's been begging every nurse on the floor."),
   b("N", "An old gentleman brought him in on the night of the storm. A tin sheet hurt his paw.", "warm", pause=0.4),
   b("B", "Mr Dutta!", "shocked", set={"baby": {"expr": "shock"}}, hop=True, pause=0.8),
  ], cast={"baby": c(0.5, 1.15, "surprised", "notebook")}, music="fun"),
 shot("s5e09_vet", cap_box=True, beats=[
   b("N", "Bhulu had a fat white bandage on his paw. Then he saw Baby. He tried to jump up, and fell over sideways onto Mr Dutta's newspaper.", tts="[warm]Bhulu had a fat white bandage on his paw. [mystery]Then he saw Baby. [laugh]He tried to jump up, and fell over sideways onto Mr Dutta's newspaper.", sfx="boing"),
   b("N", "And both his ears went up. For the first time in history.", tts="[excited]And both his ears went up. [laugh]For the first time in history.", set={"baby": {"enter": True}, "s5e09_bhulu": {"expr": "happy"}}, sfx="twinkle", pause=0.6),
   b("dutta", "My phone drowned in the storm. I'm so sorry, Baby.", "warm"),
   b("B", "He's okay. He's okay. Here. The whole packet.", tts="[small]He's okay. [warm]He's okay. [laugh]Here. The whole packet.", set={"baby": {"expr": "laugh"}}, pause=1.0),
  ], cast={"baby": c(0.24, 0.9, "happy"), "s5e09_bhulu": c(0.5, 0.7, "sad", y=1.0), "dutta": c(0.78, 0.95, "smile", "newspaper")}, music="fun"),
 shot("bedroom", [
   b("B", "Rule 9. When your horses go wild, name them. Take the reins. Then arise, awake, and go find out.", tts="[proud]Rule nine. [sure]When your horses go wild, name them. Take the reins. [excited]Then arise, awake, and go find out.", set={"baby": {"expr": "smug"}}, pause=0.8),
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
 verse("KU 1.3.14", "Katha Upanishad 1.3.14 · the razor's edge", "क्षुरस्य धारा निशिता दुरत्यया\nदुर्गं पथस्तत्कवयो वदन्ति", "kṣurasya dhārā niśitā duratyayā\ndurgaṃ pathas tat kavayo vadanti", "Sharp as a razor's edge, hard to cross, is that path, say the wise.", dur=13),
 text("Nugget", ["Nachiketa turned down elephants and gold to ask one true question.", "When your mind's horses run wild, name them, take the reins, then arise, awake, and go find out."]),
 text("Explore with Baby", ["Name it to tame it: when a big worry hits, say out loud \"I feel ___ because ___\". Does it shrink?", "Draw a chariot with five horses: eyes, ears, nose, tongue, skin. Who holds the reins today?", "Worried and waiting? Write one thing you can actually do, and do it."]),
 text("Sources", ["Katha Upanishad 1.1.1-29 (1.1.23 paraphrase), 1.3.3-4, 1.3.14; Black Yajur Veda. Sanskrit: sanskritdocuments.org.", "Name it to tame it: Lieberman et al., Psychological Science (2007). Callbacks: S5 Ep 1, S1 Ep 2, S5 Ep 8."]),
 nxt("Next: Mother Earth's Biggest Fan", "Season 6 · Ep 1 · The Atharva Veda"),
]
save("s5e09", "The Boy Who Argued With Death", S, CARDS)
