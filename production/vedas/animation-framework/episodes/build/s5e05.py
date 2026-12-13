import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
BED = dict(baby=c(0.3, 1.0, "sad", "s5e05_blanket"))
WIN = dict(bhulu=c(0.74, 0.3, "neutral", y=0.47, z=-2))
TIF = [[1.0, 0.5, 0.5], [1.06, 0.5, 0.5]]
S = [
 title_shot("s5e05_sickroom", "Baba & Baby. Season 5: The Action Manual", "Episode 5: Five Layers of Baby", "Episode five: Five Layers of Baby."),
 shot("s5e05_sickroom", [
   b("N", "Three days after Prize Day, Baby got a fever. Not a dramatic fever. The boring kind.", "tease", sfx="sting"),
   b("B", "This is so mid. Everyone's at the winter fair. Tublu won a coconut. And I'm in bed. Like a potato. A sad, hot potato.",
     tts="[whine]This is so mid. [upset]Everyone's at the winter fair. Tublu won a coconut. [sad]And I'm in bed. Like a potato... A sad, hot potato."),
   b("N", "Outside the window, Bhulu sat on the wall, with one ear up and one ear down.", "warm", set={"bhulu": {"expr": "neutral"}}),
   b("B", "Even Bhulu thinks I'm cooked.", "disappointed", pause=0.8),
  ], cast=dict(BED, **WIN), cap_box=True),
 shot("s5e05_sickroom", [
   b("M", "Better than this morning. But you need to rest, and you need to eat.", "warm", set={"ma": {"enter": True}}),
   b("B", "Not hungry. Not sleepy. Not anything. I'm just... nothing.", "sad", set={"baby": {"expr": "sad"}}),
   b("M", "Wait here.", "tease", set={"ma": {"expr": "smug"}}),
   b("B", "Where would I go?", "disappointed", sfx="boing", pause=1.0),
  ], cast=dict(BED, ma=c(0.73, 0.95, "soft")), cap_box=True),
 shot("s5e05_sickroom", [
   b("N", "Ma came back with Grandpa's old steel tiffin carrier. Five round boxes, stacked one on top of the other.", "wonder", sfx="pop"),
   b("B", "The Tiffin Box Rule! Season one. Share your food. The guest is God.", "excited", set={"baby": {"expr": "surprised"}}),
   b("M", "Different rule today. Today, this tiffin is you.", "tease"),
   b("B", "I'm a tiffin?", "surprised", set={"baby": {"expr": "confused"}}),
   b("M", "Five layers, one inside the other. Your Grandpa taught me this when I was sick in this very room. It's from the Taittiriya Upanishad, in the Yajur Veda.", "warm"),
   b("B", "Taittiriya... Wait. The partridges! From the Partridge Problem!", "excited", hop=True, set={"baby": {"expr": "happy"}}),
   b("M", "The very same. When you're unwell, it's not always just one layer that's tired. So let's check them all.", "warm", pause=1.0),
  ], cast=dict(BED, ma=c(0.73, 0.95, "smile", "s5e05_carrier")), cap_box=True),
 shot("s5e05_tiffin1", [
   b("N", "Layer one. Hot clear soup, with ginger and black pepper.", "warm", sfx="pop", pause=0.6),
   b("M", "The first layer is the body. The layer made of food. Annamaya. From food, beings are born. By food they live.", "mystery"),
   b("M", "It even says: never speak badly of food.", "tease"),
   b("B", "Even bitter gourd?", "whine", tts="[whine]Even bitter gourd?"),
   b("M", "Even bitter gourd.", "laugh", pause=0.8),
  ], cam=TIF),
 shot("s5e05_sickroom", [
   b("N", "Baby drank every drop. It went all the way down to her toes.", "warm", set={"baby": {"expr": "happy"}}),
   b("B", "Layer one: checked.", "proud", pause=0.8),
  ], cast=dict(baby=c(0.3, 1.0, "smile", "s5e05_blanket+s5e05_soup"), ma=c(0.73, 0.95, "smile")), cap_box=True),
 shot("s5e05_tiffin2", [
   b("N", "Layer two. The box was... empty.", "tease", sfx="boing"),
   b("B", "Scam.", "disappointed", tts="[disappointed]Scam."),
   b("M", "Inside the food layer, there's another self, made of breath. Pranamaya. Breath is the life of every being.", "mystery"),
   b("M", "So for this layer, we breathe. In for four. Hold for four. Out for six.", "warm"),
   hold(4.0),
   b("N", "The first try came out like a broken whistle. But by the fifth breath, her head felt lighter.", "laugh", pause=0.8),
  ], cam=TIF),
 shot("s5e05_tiffin3", [
   b("N", "Layer three. A little paper scroll, tied with red thread.", "wonder", sfx="twinkle"),
   b("M", "Inside the breath, there's the mind. Manomaya. And a bored mind is a grumpy mind. So: a story.", "warm", pause=0.8),
  ], cam=TIF),
 shot("s5e05_bhrigu0", [
   b("M", "Long ago there was a boy called Bhrigu. His father was Varuna, the god of the waters and the night sky.", "mystery"),
   b("M", "One day Bhrigu went to his father and said: Sir, teach me Brahman. Teach me the deepest thing there is.", "wonder"),
   b("B", "Big ask.", "tease"),
   b("M", "Varuna gave him a clue instead. That from which all beings are born, by which they live, into which they go. Seek to know that. Think hard.", "mystery"),
   b("B", "Homework. Even gods give homework.", "whine", pause=0.8),
  ], music="mystic", cam=[[1.0, 0.5, 0.5], [1.08, 0.45, 0.55]]),
 shot("s5e05_bhrigu2", [
   b("M", "Bhrigu came back: It's food! Varuna said: think harder. He came back again: It's breath!", "excited", sfx="twinkle"),
   b("B", "Food. Breath. Wait... He's going through the tiffin!", "surprised"),
   b("M", "Then mind. Then knowing. Every time, Varuna sent him back.", "mystery", pause=0.6),
  ], cam=[[1.0, 0.5, 0.55], [1.08, 0.6, 0.5]]),
 shot("s5e05_bhrigu5", [
   b("M", "The fifth time, he didn't come back. He just understood. Joy is Brahman. From joy all beings are born. By joy they live.", "wonder", sfx="gong"),
   b("B", "So the answer was in the last box.", "wonder"),
   b("M", "Don't open it yet.", "tease", pause=1.0),
  ], cam=[[1.0, 0.6, 0.45], [1.1, 0.7, 0.4]]),
 shot("s5e05_sickroom", [
   b("F", "I believe the fourth layer is mine.", "tease", set={"baba": {"enter": True}}, sfx="pop"),
   b("N", "Box four: a pencil, and the Sunday number puzzle.", "warm"),
   b("F", "Inside the mind is the layer of knowing. Understanding. Working it out. The layer that does the work.", "sure"),
   b("B", "The Action Manual layer!", "excited", set={"baby": {"expr": "grin"}}),
   b("N", "Baby got the last two numbers first, and did a victory dance under the blankets.", "laugh", hop=True, set={"baby": {"expr": "laugh"}}),
   b("B", "Layer four: absolutely destroyed.", "proud", pause=1.0),
  ], cast=dict(baby=c(0.3, 1.0, "think", "s5e05_blanket"), baba=c(0.73, 1.0, "smile", "s5e05_puzzle")), cap_box=True),
 shot("s5e05_tiffin5", [
   b("N", "Layer five. The last box. Baby opened it.", "mystery", sfx="twinkle"),
   b("B", "Ma... it's empty again.", "confused"),
   b("M", "Is it?", "warm", pause=0.8),
  ], cam=TIF),
 shot("s5e05_sickroom", [
   b("N", "And Ma leaned over and hugged her. A long one. Baba joined in from the other side, newspaper and all.", "warm", sfx="twinkle"),
   b("M", "The fifth layer is the one made of joy. Anandamaya. The deepest one. It doesn't fit in a box.", "warm"),
   hold(3.0),
   b("B", "Ma... I don't feel like nothing any more.", "small", set={"baby": {"expr": "soft"}}, pause=1.2),
  ], cast=dict(baby=c(0.5, 1.05, "sleepy", "s5e05_blanket"), ma=c(0.26, 0.95, "soft", z=-1), baba=c(0.76, 1.0, "soft", z=-1)), cap_box=True),
 shot("s5e05_sickroom_eve", [
   b("N", "That evening, the thermometer said ninety-nine. Baby sat up with the Action Manual.", "warm"),
  ], cast=dict(baby=c(0.3, 1.0, "smile", "s5e05_blanket+notebook"), **WIN), cap_box=True),
 shot("s5e05_rule", [
   b("B", "Rule five. When you feel like nothing, check all five layers. Food. Breath. Mind. Knowing. Joy.", "proud", sfx="twinkle"),
   b("B", "Joy doesn't fit in a box.", "warm", pause=1.0),
  ], cam=[[1.0, 0.5, 0.48], [1.06, 0.5, 0.5]]),
 shot("s5e05_sickroom_eve", [
   b("N", "Then her phone buzzed. A video in the building group. Stray dog bites man. Is this our Bhulu?", "mystery", sfx="sting"),
   b("B", "Oh. It's on.", "sure", set={"baby": {"expr": "smug"}}, pause=1.2),
  ], cast=dict(baby=c(0.3, 1.0, "shock", "s5e05_blanket+phone_spin"), **WIN), music="fun", cap_box=True),
]
CARDS = [
 drop(),
 verse("Taittiriya Upanishad 3.1", "Taittiriya Upanishad 3.1 · Bhrigu asks", "भृगुर्वै वारुणिः । वरुणं पितरमुपससार ।\nअधीहि भगवो ब्रह्मेति ।", "bhṛgur vai vāruṇiḥ, varuṇaṃ pitaram\nupasasāra, adhīhi bhagavo brahmeti", "Bhrigu, son of Varuna, went to his father Varuna: \"Sir, teach me Brahman.\""),
 verse("Taittiriya Upanishad 3.1", "Taittiriya Upanishad 3.1 · Varuna's clue", "यतो वा इमानि भूतानि जायन्ते ।\nयेन जातानि जीवन्ति ।", "yato vā imāni bhūtāni jāyante,\nyena jātāni jīvanti", "That from which these beings are born, by which, once born, they live..."),
 verse("Taittiriya Upanishad 3.1", "Taittiriya Upanishad 3.1 · the clue, second half", "यत्प्रयन्त्यभिसंविशन्ति ।\nतद्विजिज्ञासस्व । तद् ब्रह्मेति ।", "yat prayanty abhisaṃviśanti,\ntad vijijñāsasva, tad brahmeti", "...into which they go when they depart: seek to know that. That is Brahman."),
 verse("Taittiriya Upanishad 2.2", "Taittiriya Upanishad 2.2 · the breath layer", "तस्माद्वा एतस्मादन्नरसमयात् ।\nअन्योऽन्तर आत्मा प्राणमयः ।", "tasmād vā etasmād annarasamayāt,\nanyo 'ntara ātmā prāṇamayaḥ", "Different from this self made of food, there is an inner self, made of breath."),
 verse("Taittiriya Upanishad 3.6", "Taittiriya Upanishad 3.6 · the fifth answer", "आनन्दो ब्रह्मेति व्यजानात् ।\nआनन्दाद्ध्येव खल्विमानि भूतानि जायन्ते ।", "ānando brahmeti vyajānāt, ānandād\ndhy eva khalv imāni bhūtāni jāyante", "He understood: joy is Brahman. Truly, from joy all these beings are born."),
 text("Nugget", ["When you feel like nothing, check all five layers: food, breath, mind, knowing, joy.", "The deepest one doesn't fit in a box."]),
 text("Explore with Baby", ["Make a five-layer kit for someone who feels low: a snack, a breathing game, a story, a puzzle, a hug.", "Breathe in for 4, hold for 4, out for 6. Five times. What changes?", "Ask a big question like Bhrigu. Answer it, then think harder, three times."]),
 text("Sources", ["Taittiriya Upanishad 2.1-2.5 (the five layers), 3.1-3.6 (Bhrigu and Varuna), 3.7 (never speak badly of food, paraphrase). Black Yajur Veda, Taittiriya school.", "Callbacks: The Tiffin Box Rule (S1 Ep 3), The Partridge Problem (S5 Ep 1), Graduation Day (S5 Ep 4)."]),
 nxt("Next: Lead Me From Fake to Real", "Season 5 · Ep 6"),
]
save("s5e05", "Five Layers of Baby", S, CARDS)
