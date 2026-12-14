import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
KIDS = {"tublu": c(0.27, 0.9, "happy", "s4e07_trophy"), "mishti": c(0.73, 0.88, "happy"), "bonny": c(0.5, 0.7, "grin", y=0.92, z=-2)}
SIDE = {"baba": c(0.29, 1.0, "smug"), "ma": c(0.73, 0.95, "smile")}
DARK = {"baby": c(0.25, 0.95, "scared", "s4e07_lotus", lit=True), "tublu": c(0.5, 0.78, "neutral", y=0.92, z=-1), "dutta": c(0.76, 1.0, "neutral")}
NIGHT = {"baby": c(0.29, 0.95, "sad"), "ma": c(0.73, 0.95, "soft")}
CAM = [[1.0, 0.5, 0.5], [1.05, 0.5, 0.52]]
S = [
 title_shot("s4e07_pandal", "Baba & Baby. Season 4: The Song Book", "Episode 7: The Mystery Spirit", "Episode seven: The Mystery Spirit."),
 shot("s4e07_pandal_day", [
   b("N", "The judges walked around the Shanti Apartments Durga Puja pandal with clipboards, whispering for ages.", "tease"),
   b("N", "Two days later, a small silver trophy arrived. Best Small Pandal!", "excited", sfx="twinkle", pause=0.6),
   b("tublu", "We did it! We won Best Pandal!", "excited", hop=True),
   b("mishti", "Our lotuses!", "proud"),
   b("bonny", "My Himalayas!", "proud", pause=0.6),
  ], music="fun", cast=KIDS, cap_box=True, cam=CAM),
 shot("s4e07_pandal_day", [
   b("B", "Our design. So, basically... it was us. No help needed. I said so.", tts="[proud]Our design. [tease]So, basically... it was us. [sure]No help needed. I said so.", set={"baby": {"enter": True}}),
   b("N", "By the next day, the story had grown.", "tease", sfx="boing", pause=0.4),
   b("B", "We made all of this. Yes, us. Kids. No help.", tts="[proud]We made all of this. [sure]Yes, us. Kids. [tease]No help."),
   b("N", "By the evening, it had grown again. Tublu was telling a confused auntie that he had personally invented Durga Puja.", "laugh", sfx="boing", pause=0.6),
   b("F", "Personally invented. Apparently.", "tease", set={"baba": {"expr": "smug"}}),
   b("M", "Wait. Just wait.", "warm", set={"ma": {"expr": "smile"}}, pause=1.0),
  ], music="fun", cast=dict(SIDE, baby=c(0.5, 0.82, "smug", y=0.92, z=-1)), cap_box=True, cam=CAM),
 shot("s4e07_pandal", [
   b("M", "Arms out, everyone. Crowd plan.", "sure", sfx="pop"),
   b("N", "Ma wrote her phone number on every arm. Even the little Ghosh twins', who thought it was the best thing ever.", "warm", set={"twins": {"expr": "happy"}}),
   b("tublu", "It looks like a tattoo!", "excited", set={"tublu": {"expr": "grin"}}),
   b("mishti", "Why not our names?", "curious"),
   b("M", "Your name is for people who know you. My number is for people who are helping you. If we get separated?", "warm"),
   b("B", "Meet at the trophy table. Stay put. Don't go off with anyone. Ask a police officer, or a mum with little kids.", tts="[sure]Meet at the trophy table. Stay put. Don't go off with anyone. [tease]Ask a police officer, or a mum with little kids.", set={"baby": {"expr": "smug"}}),
   b("M", "And the Kolkata police run special vans at Puja, just to help families find each other.", "warm"),
   b("B", "No help needed.", "tease", set={"baby": {"expr": "smug"}}, pause=1.0),
  ], cast={"baby": c(0.2, 0.9, "neutral"), "tublu": c(0.4, 0.78, "happy", y=0.92, z=-1), "mishti": c(0.58, 0.76, "neutral", y=0.92, z=-1), "twins": c(0.38, 0.62, "smile", y=1.0, z=1), "ma": c(0.8, 0.95, "smile")}, music="fun", cap_box=True, cam=CAM),
 shot("s4e07_pandal", [
   b("N", "On the eighth night of Puja, the pandal was packed. Right in the middle of the evening prayers...", "mystery", pause=0.4),
   b("N", "every light went out.", "whisper", sfx="powerdown", fx={"dark": 0.78, "swap_bg": "s4e07_pandal_dark"}, pause=1.0),
   b("tublu", "Ma? Ma, is that you?", "small", set={"tublu": {"expr": "scared"}}),
   b("dutta", "It's Mr Dutta.", "neutral", set={"dutta": {"expr": "confused"}}, sfx="boing", pause=0.6),
   b("B", "Wait. Where are the twins?", tts="[surprised]Wait. [small]Where are the twins?", set={"baby": {"expr": "shock"}}, pause=0.6),
  ], music="mystic", cast=DARK, cap_box=True, cam=CAM),
 shot("s4e07_entrance", [
   b("N", "Baby pushed through the dark to the trophy table. And there they were. Sitting under it, holding hands, next to a lady with two toddlers.", "warm", set={"twins": {"enter": True}}, sfx="twinkle"),
   b("twins", "We stayed put! And we showed her our arm!", "proud", set={"twins": {"expr": "happy"}}),
   b("N", "Then Baby's phone buzzed. Ma, calling from two metres away.", "laugh", set={"baby": {"expr": "laugh"}}, sfx="pop", pause=0.8),
  ], cast={"baby": c(0.3, 0.95, "scared", lit=True), "twins": c(0.66, 0.7, "smile", y=1.0, lit=True)}, dark=0.5, cap_box=True, cam=CAM),
 shot("s4e07_pandal_dark", [
   b("N", "Meanwhile, Haru-da the liftman was pulling the generator cord. Mr Dutta ran out a cable.", "excited"),
   b("N", "Mishti's dad was up a ladder with a torch in his mouth, shouting: mm-hmm-mm! Which meant: pass the fuse.", "laugh", sfx="boing"),
   b("N", "With a cough and a roar, the generator started.", "excited", sfx="powerup", fx={"swap_bg": "s4e07_pandal"}),
   b("N", "The goddess shone again. Gold, and fierce, and calm. Everyone cheered.", "wonder", sfx="pop", pause=0.6),
   b("N", "Baby looked around. At Haru-da. At the lady with the toddlers. At the Kumartuli artists who made the goddess, standing quietly at the back.", "warm", set={"baby": {"expr": "think"}}),
   b("B", "Oh.", "small", pause=1.2),
  ], cast={"baby": c(0.5, 0.95, "surprised")}, cap_box=True, cam=CAM),
 shot("s4e07_pandal", [
   b("B", "Ma. We didn't do it all ourselves, did we? Even the crowd plan was yours. We were just one part.", tts="[small]Ma. We didn't do it all ourselves, did we? [thinking]Even the crowd plan was yours. [disappointed]We were just one part."),
   b("M", "Do you know who that is? In Bengal we also call her Uma, who comes home from the Himalayas.", "warm", set={"ma": {"expr": "smile"}}),
   b("M", "There's a story about Uma in the Kena Upanishad, which belongs to the Sama Veda, our song book. Your Grandpa told it to me right here.", "mystery"),
  ], cast=NIGHT, cap_box=True, cam=CAM),
 shot("s4e07_spirit", [
   b("M", "Once, the gods won a great victory. And they boasted: this victory is ours.", "tease", sfx="gong"),
   b("B", "Did one of them personally invent Durga Puja?", "laugh"),
   b("M", "But the victory really came from Brahman, the power behind everything. So Brahman appeared as a mysterious spirit. A yaksha.", "mystery", sfx="twinkle", pause=0.6),
  ], cam=[[1.0, 0.5, 0.5], [1.08, 0.55, 0.55]]),
 shot("s4e07_agni", [
   b("M", "They sent Agni, the god of fire. I am Agni, he said. I can burn up everything on this earth.", tts="[warm]They sent Agni, the god of fire. [proud]I am Agni, he said. I can burn up everything on this earth."),
   b("M", "The spirit put down a single blade of grass. Burn this. Agni rushed at it with all his speed... and could not burn it.", "mystery", sfx="sting", pause=0.4),
   b("B", "Like a phone that says a hundred percent battery, and can't light a birthday candle.", "laugh", pause=0.6),
  ], cam=[[1.0, 0.45, 0.55], [1.1, 0.5, 0.6]]),
 shot("s4e07_vayu", [
   b("M", "Then Vayu, the wind. Carry this off. And Vayu could not move it.", tts="[warm]Then Vayu, the wind. [mystery]Carry this off. And Vayu could not move it.", sfx="whoosh"),
   b("B", "Even Raikva's great gatherer?!", "surprised", pause=0.6),
  ], cam=[[1.0, 0.45, 0.55], [1.1, 0.5, 0.6]]),
 shot("s4e07_uma", [
   b("M", "Then Indra, king of the gods, went himself. The spirit vanished. And in that very same space stood Uma, daughter of the Himalaya. Uma Haimavati.", "wonder", sfx="twinkle"),
   b("M", "Uma said: that was Brahman. It was in Brahman's victory that you were feeling so great. Uma was the first teacher of the gods.", "warm"),
   hold(2.5),
  ], cam=[[1.0, 0.5, 0.5], [1.1, 0.6, 0.5]]),
 shot("s4e07_pandal", [
   b("M", "Their power was real, like your lotuses. But it came from somewhere. The Kena begins: by whom is the mind sent forth?", "warm"),
   b("M", "The same thing that was in the salt water. And in the banyan seed.", "mystery"),
   b("B", "Tat tvam asi.", "wonder", set={"baby": {"expr": "surprised"}}),
   b("M", "Exactly.", "warm", set={"ma": {"expr": "happy"}}, pause=1.2),
  ], cast=dict(NIGHT, baby=c(0.29, 0.95, "think")), cap_box=True, cam=CAM),
 shot("s4e07_entrance", [
   b("N", "Next morning, the trophy moved to the meeting-point table, with a card.", "warm"),
   b("B", "Best Small Pandal. Made by... pretty much everyone. Ma, for the crowd plan. And five kids.", tts="[proud]Best Small Pandal. [warm]Made by... pretty much everyone. Ma, for the crowd plan. [small]And five kids."),
   b("tublu", "P.S. I did not invent Durga Puja.", "small", set={"tublu": {"enter": True}}, sfx="boing", pause=0.6),
   b("F", "There's a whole Veda about doing things together, step by step, and remembering who helped. The Veda of action.", "mystery", set={"baba": {"enter": True}}),
   b("B", "The Yajur Veda. Season 5!", "excited", set={"baby": {"expr": "happy"}}, hop=True),
   b("F", "The Yajur Veda. Season 5.", "laugh", set={"baba": {"expr": "laugh"}}, sfx="pop", pause=1.4),
  ], cast={"baby": c(0.29, 0.95, "smile"), "tublu": c(0.5, 0.7, "grin", y=0.92, z=-1), "baba": c(0.73, 1.0, "smile")}, music="fun", cap_box=True, cam=CAM),
]
CARDS = [
 drop(),
 verse("Kena Upanishad 1.1", "Kena Upanishad 1.1 · the opening question", "केनेषितं पतति\nप्रेषितं मनः", "keneṣitaṃ patati\npreṣitaṃ manaḥ", "By whom is the mind sent forth? Who makes it fly?"),
 verse("Kena Upanishad 3.6", "Kena Upanishad 3.6 · Agni and the grass", "तस्मै तृणं निदधौ\nएतद्दहेति", "tasmai tṛṇaṃ nidadhāv\netad daheti", "The spirit placed a blade of grass before him: \"Burn this.\""),
 verse("Kena Upanishad 3.6", "Kena Upanishad 3.6 · second line", "तदुपप्रेयाय सर्वजवेन\nतन्न शशाक दग्धुम्", "tad upapreyāya sarvajavena\ntan na śaśāka dagdhum", "He rushed at it with all his speed, but could not burn it."),
 verse("Kena Upanishad 3.12", "Kena Upanishad 3.12 · Uma appears", "उमां हैमवतीं तां\nहोवाच किमेतद्यक्षमिति", "umāṃ haimavatīṃ tāṃ\nhovāca kim etad yakṣam iti", "To Uma, daughter of the Himalaya, Indra said: \"What was that spirit?\""),
 verse("Kena Upanishad 4.1", "Kena Upanishad 4.1 · Uma's answer", "सा ब्रह्मेति होवाच\nब्रह्मणो वा एतद्विजये", "sā brahmeti hovāca\nbrahmaṇo vā etad vijaye", "\"It was Brahman,\" she said. \"In Brahman's victory you were rejoicing.\""),
 text("Nugget", ["Agni couldn't burn one blade of grass on his own.", "Every power comes from somewhere, so say thank you to everyone who made it happen."]),
 text("Explore with Baby", ["Crowd plan: before a festival, agree a meeting point and write a grown-up's phone number on your arm (not your name). If lost: stay put, ask a police officer or a mum with kids.", "Think of something you're proud of. Make a credits list of everyone who helped.", "Find a blade of grass. How many things did it need to grow?"]),
 text("Sources", ["Kena Upanishad 1.1, 3.6, 3.12, 4.1; the story is 3.1-4.3 (paraphrase). The Kena belongs to the Sama Veda (Jaiminiya school).", "Crowd safety: Canadian Centre for Child Protection (missingkids.ca); Kolkata Police, Bondhu Kolkata.", "Callbacks: Raikva (S4 Ep 5), Tat tvam asi (S4 Ep 6)."]),
 nxt("Next: The Partridge Problem", "Season 5 · Ep 1 · the Yajur Veda"),
]
save("s4e07", "The Mystery Spirit", S, CARDS)
