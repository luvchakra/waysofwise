import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
DIN = {"baby": c(0.29, 0.95, "sad"), "baba": c(0.73, 1.0, "soft")}
S = [
 title_shot("post_dawn", "Baba & Baby. Season 3: Legends and Rebels", "Episode 4: The Boy Tied to the Post", "Episode four: The Boy Tied to the Post."),
 shot("lift_dark", [
   b("N", "The Shanti Apartments lift was older than Baba, with a metal grille door and a fan like a helicopter.", "tease"),
   b("N", "On Thursday evening, between the second and third floors... it stopped.", "mystery", sfx="powerdown", pause=0.8),
   b("N", "Then the light went out.", "whisper", fx={"dark": 0.78}, sfx="sting", pause=1.0),
   b("tublu", "Okay. Okay. Okay okay okay.", "small", set={"tublu": {"expr": "scared"}}),
   b("B", "Tublu. Breathe.", "warm"),
   b("tublu", "I AM breathing! I'm breathing too much! They'll find our skeletons in 2090!", tts="[upset]I am breathing! [shocked]I'm breathing too much! [wail]They'll find our skeletons in twenty ninety!", set={"tublu": {"expr": "wail"}}),
   b("N", "Baby's heart was thumping too. It was very dark and very hot. But she remembered something Baba always said in a power cut. First, use your voice.", "warm", pause=0.8),
   b("B", "HELLO! WE'RE STUCK IN THE LIFT! SECOND FLOOR! BABY AND TUBLU!", tts="[excited]Hello! We're stuck in the lift! [sure]Second floor! Baby and Tublu!", set={"baby": {"expr": "shock"}}, hop=True, sfx="boing", pause=1.2),
   b("N", "Silence. Then, from far below, a voice.", "mystery", pause=0.6),
   b("dutta", "Who's there? Baby? Don't worry! I'm calling Haru-da! Stay calm!", tts="[surprised]Who's there? Baby? [sure]Don't worry! I'm calling Haru-da! [warm]Stay calm!"),
   b("N", "It took forty minutes for Haru-da the liftman to wind the lift down by hand. Baby talked the whole time. To Tublu. To Ma, on the stairs outside. And once, quietly... to nobody in particular.", "warm", pause=1.0),
  ], cast={"baby": c(0.32, 0.92, "scared", lit=True), "tublu": c(0.72, 0.88, "scared", lit=True)}, music="none"),
 shot("kitchen", [
   b("B", "I kept shouting. Even when nobody answered. Is that weird?", "small"),
   b("F", "It's the opposite of weird. There's a boy in the Rig Veda who did exactly that. His words are still chanted, three thousand years later.", "warm", set={"baba": {"expr": "smile"}}),
   b("B", "Tell me.", "curious", set={"baby": {"expr": "think"}}),
   b("F", "It's a serious story, Baby. Not all of it is happy. But it ends well. Okay?", "warm", pause=0.6),
   b("B", "Okay.", "small", pause=0.8),
  ], cast=DIN),
 shot("ancient", [
   b("F", "A king called Harishchandra badly wanted a son. He made a terrible promise to the god Varuna: if I get a son, I will give him to you.", "mystery"),
   b("F", "His son Rohita was born. And the king kept saying: not yet. Not yet.", "disappointed"),
   b("B", "That's a horrible promise.", "upset"),
   b("F", "Rohita ran away to the forest. There he paid a poor man, Ajigarta, a hundred cows for his middle son, Shunahshepa, to take his place.", "sad", pause=0.8),
   b("B", "His own dad... sold him?", "shocked", pause=0.6),
   b("F", "Yes. That's the darkest part. The boy was tied to a wooden post, and nobody would help him. So he thought: I will call on the gods.", "sad"),
   b("B", "So he used his voice.", "small", pause=0.8),
  ], cam=[[1.0, 0.5, 0.5], [1.08, 0.5, 0.55]]),
 shot("kitchen", [
   b("F", "He made up hymns, right there, and called on god after god. The first one starts with my favourite question in the whole Rig Veda.", "warm", set={"baba": {"expr": "soft"}}),
   b("F", "Whose dear name, of all the gods, shall we call on now? Who will give us back, so that I may see my father and my mother?", "wonder", sfx="twinkle", pause=1.4),
   b("B", "He still wanted to see his dad. Even after what his dad did.", "sad", set={"baby": {"expr": "sad"}}),
   b("F", "Even then.", "warm", pause=1.0),
  ], cast=DIN),
 shot("kitchen", [
   b("M", "Do you know what happened with each verse, Baby?", "warm", set={"ma": {"enter": True}}),
   b("M", "Your Grandpa told me this on a long power-cut night. With every verse the boy chanted, one of his ropes loosened.", "mystery"),
   b("M", "Every verse, one knot. And when he sang the last verses to Ushas, the Dawn, the last rope fell away.", "wonder", sfx="twinkle"),
   b("B", "Ushas. Operation Sunrise. The dawn came for him.", tts="[whisper]Ushas. [surprised]Operation Sunrise. [wonder]The dawn came for him.", set={"baby": {"expr": "surprised"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.95, "sad"), "baba": c(0.75, 0.95, "soft"), "ma": c(0.52, 0.92, "soft", y=0.88, z=-1)}),
 shot("post_dawn", [
   b("F", "And the hymn remembers him. Verse 13: Shunahshepa, bound to three wooden posts, called out. May King Varuna set him free. May he loosen the ropes.", "mystery", pause=1.2),
   b("B", "So what happened to him after?", "curious"),
   b("M", "Remember Vishvamitra, who talked to the rivers? He was there. He took the boy as his own son, and gave him a new name. Devarata. Given by the gods.", "warm"),
   b("M", "The boy who was sold by one father was chosen by another.", "wonder", sfx="gong", pause=1.4),
  ], cam=[[1.0, 0.5, 0.55], [1.12, 0.55, 0.6]]),
 shot("kitchen", [
   b("B", "Baba. The knots coming loose. Is that real? Or is it a story way of saying something?", "thinking", set={"baby": {"expr": "think"}}),
   b("F", "What do you think?", "warm", pause=1.0),
   b("N", "She thought about the lift. About the dark. About how, every time she shouted and someone answered, the fear in her chest got a little looser.", "warm", pause=0.8),
   b("B", "I think when you call for help, and you keep calling, things start to loosen. Inside first. Then outside.", "wonder", set={"baby": {"expr": "soft"}}, pause=0.8),
   b("F", "That is a very good reading.", "proud", set={"baba": {"expr": "smile"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.95, "think"), "baba": c(0.75, 0.95, "soft"), "ma": c(0.52, 0.92, "smile", y=0.88, z=-1)}),
 shot("stairs", [
   b("N", "The next day, Baby and Tublu made a sign for the lift.", "neutral"),
   b("B", "If you are stuck: don't panic. Shout your name and floor. Keep shouting. Someone will come.", "sure", set={"baby": {"expr": "smug"}}),
   b("B", "And at the bottom: every call loosens one knot. Shunahshepa, Rig Veda, Book 1.", tts="[warm]And at the bottom: every call loosens one knot. [sure]Shunahshepa, Rig Veda, Book one.", pause=0.8),
   b("N", "The alarm was fixed that same week. The secretary said it was because of the sign. Baby said it was because of the shouting.", "laugh", sfx="pop", pause=1.2),
  ], cast={"baby": c(0.32, 0.95, "happy", "poster"), "tublu": c(0.75, 0.85, "happy")}, music="fun"),
]
CARDS = [
 drop(),
 verse("RV 1.24.1", "Rig Veda · Mandala 1 · Sukta 24 · Rik 1 · rishi Shunahshepa", "कस्य नूनं कतमस्यामृतानां\nमनामहे चारु देवस्य नाम", "kasya nūnaṃ katamasyāmṛtānāṃ\nmanāmahe cāru devasya nāma", "Whose dear name, of which of the immortal gods, shall we call on now?"),
 verse("RV 1.24.1", "Rig Veda 1.24.1 · second half", "को नो मह्या अदितये पुनर्दात्\nपितरं च दृशेयं मातरं च", "ko no mahyā aditaye punar dāt\npitaraṃ ca dṛśeyaṃ mātaraṃ ca", "Who will give us back to the great Aditi, so that I may see my father and my mother?"),
 verse("RV 1.24.13", "Rig Veda 1.24.13", "शुनःशेपो ह्यह्वद्गृभीतस्\nत्रिष्वादित्यं द्रुपदेषु बद्धः", "śunaḥśepo hy ahvad gṛbhītas\ntriṣv ādityaṃ drupadeṣu baddhaḥ", "Shunahshepa, seized and bound to three wooden posts, called on the son of Aditi."),
 verse("RV 1.24.13", "Rig Veda 1.24.13 · second half", "अवैनं राजा वरुणः ससृज्याद्\nविद्वाँ अदब्धो वि मुमोक्तु पाशान्", "avainaṃ rājā varuṇaḥ sasṛjyād\nvidvāṁ adabdho vi mumoktu pāśān", "May King Varuna set him free; wise and never deceived, may he loosen the ropes."),
 text("Nugget", ["When you're stuck, use your voice and keep calling.", "Every call loosens one knot."]),
 text("Explore with Baby", ["Make a family plan: what do you do if you're stuck in a lift or lost in a crowd?", "Learn two phone numbers by heart and say them without looking.", "Shunahshepa got a new name, Devarata. What does your name mean?"]),
 text("Sources", ["Rig Veda 1.24.1, 1.24.13 (hymns of Shunahshepa, RV 1.24-30).", "The story: Aitareya Brahmana 7.13-18 (paraphrase). Callbacks: Operation Sunrise (S1 Ep 6), the Brahmana floor (S2 Ep 5)."]),
 nxt("Next: The Three Brothers", "Season 3 · Ep 5"),
]
save("s3e04", "The Boy Tied to the Post", S, CARDS)
