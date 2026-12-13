import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
KIDS = {"tublu": c(0.27, 0.9, "happy", "s4e07_trophy"), "mishti": c(0.73, 0.88, "happy"), "bonny": c(0.5, 0.7, "grin", y=0.92, z=-2)}
SIDE = {"baba": c(0.29, 1.0, "smug"), "ma": c(0.73, 0.95, "smile")}
DARK = {"baby": c(0.29, 0.95, "scared", "s4e07_lotus", lit=True), "baba": c(0.73, 1.0, "neutral", lit=True)}
NIGHT = {"baby": c(0.29, 0.95, "sad"), "ma": c(0.73, 0.95, "soft")}
CAM = [[1.0, 0.5, 0.5], [1.05, 0.5, 0.52]]
S = [
 title_shot("s4e07_pandal", "Baba & Baby. Season 4: The Song Book", "Episode 7: The Mystery Spirit", "Episode seven: The Mystery Spirit."),
 shot("s4e07_pandal_day", [
   b("N", "The judges walked around the Shanti Apartments Durga Puja pandal with clipboards, whispering for ages.", "tease"),
   b("N", "Two days later, a small silver trophy arrived. Best Small Pandal!", "excited", sfx="twinkle", pause=0.6),
   b("tublu", "We did it! We won Best Pandal!", "excited", hop=True),
   b("mishti", "Our lotuses!", "proud"),
   b("bonny", "My Himalayas!", "proud"),
   b("N", "For three weeks, the kids had made paper lotuses, a giant painted Himalaya, and little clay lamps.", "warm"),
  ], music="fun", cast=KIDS, cap_box=True, cam=CAM),
 shot("s4e07_pandal_day", [
   b("B", "Our design. The judges said the decorations were the best part. So, basically... it was us.", tts="[proud]Our design. [sure]The judges said the decorations were the best part. [tease]So, basically... it was us.", set={"baby": {"enter": True}}),
   b("N", "By the next day, the story had grown.", "tease", sfx="boing", pause=0.4),
   b("B", "We made all of this. Yes, us. Kids. No help.", tts="[proud]We made all of this. [sure]Yes, us. Kids. [tease]No help."),
   b("F", "No help. Apparently.", "tease", set={"baba": {"expr": "smug"}}),
   b("M", "Wait. Just wait.", "warm", set={"ma": {"expr": "smile"}}, pause=1.0),
  ], music="fun", cast=dict(SIDE, baby=c(0.5, 0.82, "smug", y=0.92, z=-1)), cap_box=True, cam=CAM),
 shot("s4e07_pandal", [
   b("N", "On the eighth night of Puja, the pandal was packed, and the drums were booming.", "wonder"),
   b("N", "And then, right in the middle of the evening prayers...", "mystery", pause=0.4),
   b("N", "every light went out.", "whisper", sfx="powerdown", fx={"dark": 0.78, "swap_bg": "s4e07_pandal_dark"}, pause=1.0),
   b("tublu", "Power cut!", "shocked"),
   b("N", "Pitch dark, except for a few oil lamps.", "mystery"),
   b("B", "Baba... what do we do?", "small"),
   b("F", "Nothing. Watch.", "warm", pause=1.0),
   b("N", "Within two minutes, Haru-da the liftman was pulling the generator cord. Mr Dutta ran out a cable.", "excited"),
   b("N", "Mishti's dad was up a ladder with a torch in his mouth. And the drummers never stopped.", "excited"),
   b("N", "With a cough and a roar, the generator started.", "excited", sfx="powerup", fx={"dark": 0.0, "swap_bg": "s4e07_pandal"}, set={"baby": {"expr": "surprised"}}),
   b("N", "The goddess shone again. Gold, and fierce, and calm. Everyone cheered.", "wonder", sfx="pop", pause=0.6),
   b("N", "Baby looked around. At Haru-da, wiping his hands. At the drummers. At the Kumartuli artists who made the goddess, standing quietly at the back.", "warm", set={"baby": {"expr": "think"}}),
   b("B", "Oh.", "small", pause=1.4),
  ], music="mystic", cast=DARK, cap_box=True, cam=CAM),
 shot("s4e07_pandal", [
   b("N", "Later that night, the pandal was quiet.", "warm", pause=0.6),
   b("B", "Ma. We didn't do it all ourselves, did we?", "small"),
   b("M", "What do you think?", "warm"),
   b("B", "The lights, the generator, the goddess, the drums, the money from every flat... We were just one part.", tts="[thinking]The lights, the generator, the goddess, the drums, the money from every flat... [disappointed]We were just one part."),
   b("M", "Do you know who that is?", "warm", set={"ma": {"expr": "smile"}}),
   b("B", "Durga.", "curious"),
   b("M", "In Bengal, we also call her Uma, who comes home from the Himalayas. And there's a story about Uma that's three thousand years old.", "warm"),
   b("M", "It's in the Kena Upanishad, which belongs to the Sama Veda, our song book. Your Grandpa told it to me at this very pandal.", "mystery"),
   b("B", "Tell me.", "curious", set={"baby": {"expr": "think"}}, pause=0.8),
  ], cast=NIGHT, cap_box=True, cam=CAM),
 shot("s4e07_spirit", [
   b("M", "Once, the gods won a great victory. And they boasted: this victory is ours. This greatness is ours.", "tease", sfx="gong"),
   b("M", "But the victory really came from Brahman. The power behind everything.", "mystery"),
   b("B", "Like us with the trophy.", "small"),
   b("M", "So Brahman appeared before them as a mysterious spirit. A yaksha. The gods had no idea what it was.", "mystery", sfx="twinkle", pause=0.8),
  ], cam=[[1.0, 0.5, 0.5], [1.08, 0.55, 0.55]]),
 shot("s4e07_agni", [
   b("M", "So they sent Agni, the god of fire. The spirit asked: who are you? And Agni said: I am Agni. I can burn up everything on this earth.", tts="[warm]So they sent Agni, the god of fire. [mystery]The spirit asked: who are you? [proud]And Agni said: I am Agni. I can burn up everything on this earth."),
   b("B", "Show-off.", "tease"),
   b("M", "So the spirit put down a single blade of grass. Burn this.", "mystery", sfx="sting"),
   b("M", "Agni rushed at it with all his speed... and he could not burn it.", "mystery", pause=0.6),
   b("B", "A blade of grass?!", "surprised", pause=0.6),
  ], cam=[[1.0, 0.45, 0.55], [1.1, 0.5, 0.6]]),
 shot("s4e07_vayu", [
   b("M", "Then they sent Vayu, the wind. I can blow away everything on this earth. Blow this away. And Vayu could not move it.", tts="[warm]Then they sent Vayu, the wind. [proud]I can blow away everything on this earth. [mystery]Blow this away. And Vayu could not move it.", sfx="whoosh"),
   b("B", "Even the wind? Raikva's great gatherer?!", tts="[surprised]Even the wind? [excited]Raikva's great gatherer?!", pause=0.6),
  ], cam=[[1.0, 0.45, 0.55], [1.1, 0.5, 0.6]]),
 shot("s4e07_uma", [
   b("M", "Then Indra, the king of the gods, went himself. And as he came near, the spirit vanished.", "mystery", pause=0.4),
   b("M", "And in that very same space, Indra found a woman of great beauty, shining. Uma, daughter of the Himalaya. Uma Haimavati.", "wonder", sfx="twinkle"),
   b("M", "Indra asked her: what was that spirit? And Uma said: that was Brahman. It was in Brahman's victory that you were feeling so great.", "mystery"),
   b("M", "So Uma was the first teacher of the gods. She told them where their power really came from.", "warm"),
   hold(3.0),
  ], cam=[[1.0, 0.5, 0.5], [1.1, 0.6, 0.5]]),
 shot("s4e07_pandal", [
   b("B", "So Agni's fire, and Vayu's wind... weren't really theirs either?", "thinking"),
   b("M", "Their power was real. Just like your lotuses were real, and beautiful. But it came from somewhere.", "warm", set={"ma": {"expr": "smile"}}),
   b("M", "The Kena Upanishad begins with a question. By whom is the mind sent forth? Who makes it fly?", "mystery"),
   b("M", "The same thing that was in the salt water. The same thing in the banyan seed.", "warm"),
   b("B", "Tat tvam asi.", "wonder", set={"baby": {"expr": "surprised"}}),
   b("M", "Exactly.", "warm", set={"ma": {"expr": "happy"}}, pause=1.4),
  ], cast=dict(NIGHT, baby=c(0.29, 0.95, "think")), cap_box=True, cam=CAM),
 shot("s4e07_entrance", [
   b("N", "Next morning, the kids moved the trophy to a table by the entrance, with a card.", "warm"),
   b("B", "Best Small Pandal. Made by... pretty much everyone. And five kids.", tts="[proud]Best Small Pandal. [warm]Made by... pretty much everyone. [small]And five kids."),
   b("mishti", "And Uma, who reminded us.", "warm", set={"mishti": {"enter": True}}),
   b("F", "That's a very good card.", "warm", set={"baba": {"enter": True}}),
   b("F", "There's a whole Veda about doing things together, step by step, and remembering who helped. The Veda of action.", "mystery"),
   b("B", "The Yajur Veda. Season 5!", "excited", set={"baby": {"expr": "happy"}}, hop=True),
   b("F", "The Yajur Veda. Season 5.", "laugh", set={"baba": {"expr": "laugh"}}, sfx="pop", pause=1.4),
  ], cast={"baby": c(0.29, 0.95, "smile"), "mishti": c(0.5, 0.7, "happy", y=0.92, z=-1), "baba": c(0.73, 1.0, "smile")}, music="fun", cap_box=True, cam=CAM),
]
CARDS = [
 drop(),
 verse("Kena Upanishad 1.1", "Kena Upanishad 1.1 · the opening question", "केनेषितं पतति\nप्रेषितं मनः", "keneṣitaṃ patati\npreṣitaṃ manaḥ", "By whom is the mind sent forth? Who makes it fly?"),
 verse("Kena Upanishad 3.6", "Kena Upanishad 3.6 · Agni and the grass", "तस्मै तृणं निदधौ\nएतद्दहेति", "tasmai tṛṇaṃ nidadhāv\netad daheti", "The spirit placed a blade of grass before him: \"Burn this.\""),
 verse("Kena Upanishad 3.12", "Kena Upanishad 3.12 · Uma appears", "उमां हैमवतीं तां\nहोवाच किमेतद्यक्षमिति", "umāṃ haimavatīṃ tāṃ\nhovāca kim etad yakṣam iti", "To Uma, daughter of the Himalaya, Indra said: \"What was that spirit?\""),
 verse("Kena Upanishad 4.1", "Kena Upanishad 4.1 · Uma's answer", "सा ब्रह्मेति होवाच\nब्रह्मणो वा एतद्विजये", "sā brahmeti hovāca\nbrahmaṇo vā etad vijaye", "\"It was Brahman,\" she said. \"In Brahman's victory you were rejoicing.\""),
 text("Nugget", ["Agni couldn't burn one blade of grass on his own.", "Every power comes from somewhere, so say thank you to everyone who made it happen."]),
 text("Explore with Baby", ["Think of something you're proud of. Make a credits list of everyone who helped.", "At the next Puja, find out who made the idol and who plays the drums. Thank one of them.", "Find a blade of grass. How many things did it need to grow?"]),
 text("Sources", ["Kena Upanishad 1.1, 3.6, 3.12, 4.1; the story is 3.1-4.3 (paraphrase). The Kena belongs to the Sama Veda (Jaiminiya school).", "Callbacks: Raikva (S4 Ep 5), Tat tvam asi (S4 Ep 6)."]),
 nxt("Next: The Partridge Problem", "Season 5 · Ep 1 · the Yajur Veda"),
]
save("s4e07", "The Mystery Spirit", S, CARDS)
