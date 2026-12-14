import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
os.environ.setdefault("BB_EXT", "s5e04")
from bbanim import ext; ext.load("s5e04")
from episodes.build.dsl import *
ROOF = {"baby": c(0.29, 0.92, "sad"), "baba": c(0.73, 1.0, "smile", "glass")}
S = [
 title_shot("s5e04_hall", "Baba & Baby. Season 5: The Action Manual", "Episode 4: Graduation Day", "Episode four: Graduation Day."),
 shot("bedroom", [
   b("N", "The blank page had been blank for three days. At the top: Class 5 Farewell Speech. Under it, nothing.", tts="[tease]The blank page had been blank for three days. [laugh]At the top: Class Five Farewell Speech. Under it... nothing.", pause=0.6),
   b("rohan", "Just say: Class 5, we ate and left no crumbs. Then walk off. Legendary.", tts="[excited]Just say: Class Five, we ate and left no crumbs. [laugh]Then walk off. Legendary.", set={"rohan": {"enter": True}}, sfx="pop"),
   b("tublu", "Say skibidi. They will clap.", "sure", set={"tublu": {"enter": True}}, sfx="boing"),
   b("B", "I'm going to the roof.", "disappointed", set={"baby": {"expr": "sad"}}, pause=0.8),
  ], cast={"baby": c(0.5, 1.1, "think", "s5e04_page"), "rohan": c(0.2, 0.8, "grin", "phone_spin", y=0.9, z=-1), "tublu": c(0.8, 0.78, "smug", y=0.92, z=-1)}, music="fun"),
 shot("rooftop_eve", [
   b("B", "Baba. I've been cooked by a piece of paper. What do you even say when something ends?", tts="[disappointed]Baba. I've been cooked by a piece of paper. [small]What do you even say when something ends?"),
   b("F", "Want to hear the oldest graduation speech in the world? It's in the Taittiriya Upanishad.", "tease", set={"baba": {"expr": "smug"}}),
   b("B", "Taittiriya? Wait. The partridge Veda!", tts="[thinking]Taittiriya? [surprised]Wait. [excited]The partridge Veda!", set={"baby": {"expr": "surprised"}}, hop=True, pause=0.6),
  ], cast=ROOF),
 shot("s5e04_ashram", [
   b("F", "Long ago, a student lived with the teacher for years. On the very last day, the teacher gave a farewell speech. No slideshow. No background music.", "warm", sfx="twinkle", pause=0.8),
  ], cam=[[1.0, 0.5, 0.55], [1.1, 0.55, 0.62]]),
 shot("s5e04_list", [
   b("F", "Having taught the Veda, the teacher says: Satyam vada. Dharmam chara. Speak the truth. Do what is right.", "mystery", sfx="gong"),
   b("F", "Svadhyayan ma pramadah. Never stop learning.", "wonder", pause=0.6),
   b("B", "Bro. Even on graduation day there's homework.", tts="[surprised]Bro. [tease]Even on graduation day there's homework."),
   b("F", "Especially on graduation day. School ends. Learning doesn't.", "warm", pause=1.0),
  ], cam=[[1.0, 0.5, 0.45], [1.06, 0.5, 0.48]]),
 shot("s5e04_devo", [
   b("M", "And the best bit. Grandpa taught me this verse. Matri devo bhava. Let your mother be like a god to you.", tts="[warm]And the best bit. Grandpa taught me this verse. [mystery]Matri devo bhava. Let your mother be like a god to you.", sfx="twinkle"),
   b("M", "Pitri devo bhava. Your father too. Acharya devo bhava. Your teacher. And Atithi devo bhava. Treat your guest like God.", "wonder", pause=1.0),
  ], cam=[[1.0, 0.5, 0.48], [1.08, 0.5, 0.5]]),
 shot("rooftop_eve", [
   b("B", "The guest is God. That's the Tiffin Box Rule! I gave Rohan half my fish fry.", tts="[surprised]The guest is God. That's the Tiffin Box Rule! [proud]I gave Rohan half my fish fry.", set={"baby": {"expr": "surprised"}}, hop=True),
   b("M", "And the teacher says how to give. Shraddhaya deyam. With your heart in it. Hriya deyam. With humility. No showing off.", "warm"),
   b("B", "So no posting 'I donated' with eleven filters.", "tease", set={"baby": {"expr": "grin"}}),
   b("F", "And he says: whatever good things you saw us teachers do, follow those. Not the other things.", "warm"),
   b("B", "So the teacher put a disclaimer on his own speech. Copy the good bits only!", "laugh", set={"baby": {"expr": "laugh"}}),
   b("B", "Wait. This isn't a speech. It's an Action Manual!", tts="[thinking]Wait. [surprised]This isn't a speech. [excited]It's an Action Manual!", set={"baby": {"expr": "surprised"}}, hop=True, sfx="pop", pause=1.0),
  ], cast={"baby": c(0.24, 0.9, "think"), "ma": c(0.5, 0.92, "smile", "s5e04_orange", y=0.9, z=-1), "baba": c(0.77, 1.0, "smile", "glass")}),
 shot("living", [
   b("B", "Speech done. And a card for Mrs Banerjee. Thanks for everything, Ma'am. You're goated.", tts="[proud]Speech done. And a card for Mrs Banerjee. [tease]Thanks for everything, Ma'am. You're goated."),
   b("M", "Sweet. But everything is like a hug through a window. Want the trick to a thank-you she'll keep forever?", "warm"),
   b("M", "One: say exactly what she did. Two: notice the effort. Three: say what good it did you.", "sure"),
   b("B", "Thank you for staying after the bell in July, drawing a pizza to explain fractions. You missed your bus. Now I'm not scared of maths.", tts="[thinking]Thank you for staying after the bell in July, drawing a pizza to explain fractions. [small]You missed your bus. [proud]Now I'm not scared of maths.", set={"baby": {"expr": "think"}}),
   b("M", "That one she'll keep in a drawer for thirty years.", "warm", set={"ma": {"expr": "soft"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "happy", "letter"), "ma": c(0.73, 0.98, "smile")}),
 shot("s5e04_hall", [
   b("N", "Prize Day. Marigolds. A Chief Guest with a shawl. Baby tapped the mic, and it shrieked like a kettle.", "laugh", sfx="sting", set={"baby": {"enter": True, "expr": "shock"}}),
   b("B", "Long ago, a teacher said goodbye to his students. He gave them a list. So here's ours.", tts="[small]Long ago, a teacher said goodbye to his students. [proud]He gave them a list. [warm]So here's ours.", set={"baby": {"expr": "happy"}}),
   b("B", "One. Speak the truth. Even when you broke the classroom fan.", tts="[proud]One. Speak the truth. [tease]Even when you broke the classroom fan.", sfx="boing"),
   b("B", "Two. Never stop learning. Sorry. Even in the holidays.", tts="[proud]Two. Never stop learning. [laugh]Sorry. Even in the holidays.", pause=0.6),
   b("B", "Three. Our mothers, fathers and teachers are like God to us. Mrs Banerjee, thank you.", tts="[warm]Three. Our mothers, fathers and teachers are like God to us. [small]Mrs Banerjee... thank you.", set={"banerjee": {"enter": True}}),
   b("N", "Mrs Banerjee took off her glasses and wiped them. Very carefully. For a long time.", "warm", set={"banerjee": {"expr": "soft"}}, pause=0.8),
  ], cast={"baby": c(0.32, 1.0, "happy", "mic"), "banerjee": c(0.78, 0.95, "smile", y=0.98)}, music="mystic"),
 shot("s5e04_hall", [
   b("B", "Four. The guest is God, so share your tiffin. Five. Give with your whole heart, and don't show off. It's very old. It still works.", tts="[warm]Four. The guest is God, so share your tiffin. Five. Give with your whole heart, and don't show off. [laugh]It's very old. It still works.", pause=0.6),
   b("N", "The whole hall clapped. The Chief Guest clapped so hard his shawl fell off.", "laugh", sfx="whoosh"),
   b("tublu", "Skibidi!", "excited", set={"tublu": {"enter": True}}, hop=True, sfx="boing"),
   b("N", "Tublu was gently removed.", "tease", set={"tublu": None}, pause=1.0),
  ], cast={"baby": c(0.5, 1.05, "laugh", "mic"), "rohan": c(0.2, 0.9, "grin", y=0.95), "tublu": c(0.8, 0.82, "grin", y=0.96)}, music="fun"),
 shot("s5e04_hall", [
   b("N", "At the gate, Baby gave Mrs Banerjee the card. She read it twice.", "warm", set={"baby": {"enter": True}}),
   b("banerjee", "The pizza. I did miss my bus. I walked all the way to Gariahat.", tts="[surprised]The pizza. [laugh]I did miss my bus. I walked all the way to Gariahat.", set={"banerjee": {"expr": "soft"}}),
   b("banerjee", "My own teacher read us that farewell when I finished college. Thank you for reminding me.", "warm"),
   b("banerjee", "Never stop learning. I expect your holiday homework on time.", tts="[tease]Never stop learning. [sure]I expect your holiday homework on time.", set={"banerjee": {"expr": "smile"}}),
   b("B", "Respectfully... noooo.", "whine", set={"baby": {"expr": "wail"}}, pause=1.0),
  ], cast={"banerjee": c(0.73, 1.0, "smile", "letter"), "baby": c(0.29, 0.92, "happy")}, music="fun"),
 shot("bedroom", [
   b("B", "Rule four. Speak true. Do right. Never stop learning. Mother, father, teacher, guest: treat them like God. Give with your whole heart.", "proud"),
   b("B", "Thank-you recipe: what they did, the effort, the good it did you. And Mrs Banerjee cried. Twice. Respectfully.", "laugh", set={"baby": {"expr": "grin"}}, pause=0.8),
   b("N", "A cold December wind came in through the window. Baby sneezed. Then she sneezed again.", "tease", sfx="pop", set={"baby": {"expr": "shock"}}),
   b("M", "Bless you! Close that window.", tts="[surprised]Bless you! [warm]Close that window.", set={"ma": {"enter": True}}),
   b("B", "Uh oh.", "small", set={"baby": {"expr": "sleepy"}}, pause=1.2),
  ], cast={"baby": c(0.32, 0.95, "happy", "notebook"), "ma": c(0.75, 0.98, "smile")}),
]
CARDS = [
 drop(),
 verse("Taittiriya Upanishad 1.11.1", "Taittiriya Upanishad · 1.11 · the teacher's farewell", "वेदमनूच्याचार्यो-\nऽन्तेवासिनमनुशास्ति", "vedam anūcyācāryo\n'ntevāsinam anuśāsti", "Having taught the Veda, the teacher instructs the student:"),
 verse("Taittiriya Upanishad 1.11.1", "Taittiriya Upanishad · 1.11.1", "सत्यं वद । धर्मं चर ।\nस्वाध्यायान्मा प्रमदः", "satyaṃ vada, dharmaṃ cara,\nsvādhyāyān mā pramadaḥ", "Speak the truth. Do what is right. Never neglect your own study."),
 verse("Taittiriya Upanishad 1.11.2", "Taittiriya Upanishad · 1.11.2", "मातृदेवो भव ।\nपितृदेवो भव ।", "mātṛdevo bhava,\npitṛdevo bhava", "Let your mother be a god to you. Let your father be a god to you."),
 verse("Taittiriya Upanishad 1.11.2", "Taittiriya Upanishad · 1.11.2", "आचार्यदेवो भव ।\nअतिथिदेवो भव ।", "ācāryadevo bhava,\natithidevo bhava", "Let your teacher be a god to you. Let your guest be a god to you."),
 verse("Taittiriya Upanishad 1.11.3", "Taittiriya Upanishad · 1.11.3", "श्रद्धया देयम् ।\nह्रिया देयम् ।", "śraddhayā deyam,\nhriyā deyam", "Give with faith, with your heart in it. Give with humility."),
 text("Nugget", ["School ends. Learning doesn't.", "Speak true, do right, honour the people who raised and taught you, treat every guest like God, and give without showing off."]),
 text("Explore with Baby", ["Write a six-line farewell list for your class, team or building.", "The forever thank-you: write a card to a teacher with one exact thing they did, the effort it took, and the good it did you. Give it by hand.", "Do one kind thing and tell nobody. No filters."]),
 text("Sources", ["Taittiriya Upanishad 1.11, the teacher's farewell (Black Yajur Veda). Checked on wisdomlib (A. Mahadeva Sastri).", "Thank-you recipe: Greater Good Science Center, UC Berkeley, 'A Better Way to Say Thank You'.", "Callbacks: The Tiffin Box Rule (S1 Ep 3), The Partridge Problem (S5 Ep 1)."]),
 nxt("Next: Five Layers of Baby", "Season 5 · Ep 5"),
]
save("s5e04", "Graduation Day", S, CARDS)
