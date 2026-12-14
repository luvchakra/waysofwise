import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
os.environ.setdefault("BB_EXT", "s6e03")
from episodes.build.dsl import *
TW = c(0.3, 0.92, "surprised", y=0.97, z=1)
LAND = {"twins": c(0.3, 0.92, "sad", y=0.97, z=1), "baba": c(0.76, 1.0, "smile"), "baby": c(0.55, 0.86, "think", y=0.9, z=-1)}
S = [
 title_shot("stairs", "Baba & Baby. Season 6: Everyday Magic", "Episode 3: Varuna Is the Third Person in the Room",
            "Episode three: Varuna Is the Third Person in the Room."),
 shot("stairs", [
   b("N", "The hottest Saturday in June. The Ghosh twins invented indoor cricket: the stairs for a pitch, a rolled-up sock for a ball.", "tease"),
   b("N", "And Bhulu was the fielder. Every time the sock went past him, he lay down on it and refused to give it back.", "laugh", sfx="boing", pause=0.6),
   b("N", "Baby, on the top step, pretended not to watch.", "tease", set={"baby": {"enter": True}}),
   b("N", "Then the twins found a real ball.", "mystery", sfx="sting", pause=0.8),
  ], cast={"twins": c(0.32, 0.92, "happy", "bat", y=0.97, z=1), "bhulu": c(0.72, 0.7, "happy", y=1.0, z=2), "baby": c(0.7, 0.86, "smile", "book", y=0.78, z=-1)}, music="fun"),
 shot("s6e03_landing", [
   b("N", "Thwack. Bonk. CRASH!", "surprised", sfx="boing", pause=0.6),
   b("N", "Ma's money plant, twelve years old, was lying on its side like it had fainted. The pot was in four pieces.", "sad", pause=0.8),
   b("twins", "Nobody saw. We push the pieces behind the shoe rack.", "whisper", set={"twins": {"expr": "think"}}),
   b("twins", "And if anyone asks... Bhulu did it.", "whisper"),
   b("N", "Bhulu, who had done nothing except lie on a sock, wagged his tail.", "laugh", set={"bhulu": {"enter": True}}, pause=0.6),
   b("B", "Feluda mode: on.", "mystery", set={"baby": {"enter": True, "expr": "smug"}}, pause=0.8),
  ], cast={"twins": c(0.27, 0.92, "surprised", y=0.97, z=1), "bhulu": c(0.86, 0.7, "happy", y=1.0, z=2), "baby": c(0.72, 0.8, "think", "book", y=0.7, z=-1)}),
 shot("living", [
   b("B", "Baba. I have witnessed a crime. Two suspects. One innocent dog.", "mystery", hop=True),
   b("F", "Who's the victim?", "curious"),
   b("B", "Ma's money plant. I'm going to bust them.", tts="[sad]Ma's money plant. [excited]I'm going to bust them.", set={"baby": {"expr": "grin"}}),
   b("F", "Nobody needs busting. Come with me. Breaking a pot is hot work. Bring them some water.", "warm", set={"baba": {"expr": "smile"}}, pause=0.8),
  ], cast={"baby": c(0.29, 0.92, "smug"), "baba": c(0.73, 1.0, "neutral", "tea")}),
 shot("s6e03_landing", [
   b("N", "The twins were holding the pot together with hope. They saw Baba, jumped, and let go.", "tease", set={"baba": {"enter": True}}),
   b("N", "The pot fell apart again, very politely, one piece at a time. Clonk. Clonk. Clonk. Clonk.", "laugh", set={"twins": {"expr": "shock"}}, sfx="boing", pause=0.6),
   b("F", "Here's something from the Atharva Veda, Book 4, Hymn 16. When two people sit together and whisper... King Varuna knows it. He is there, as the third.", tts="[warm]Here's something from the Atharva Veda, Book four, Hymn sixteen. [mystery]When two people sit together and whisper... King Varuna knows it. He is there, as the third.", sfx="gong", pause=1.0),
   b("twins", "Who's the third? Is he a spy? Is he... Bhulu?", "whisper", set={"twins": {"expr": "surprised"}}),
   b("F", "Bhulu is not a Vedic god. Sorry, Bhulu.", "laugh", set={"baba": {"expr": "laugh"}}, pause=0.6),
  ], cast={"twins": c(0.3, 0.92, "sad", "s6e03_shards", y=0.97, z=1), "baba": c(0.76, 1.0, "smile"), "baby": c(0.55, 0.86, "think", y=0.9, z=-1)}),
 shot("s6e03_varuna", [
   b("B", "Wait. I know Varuna! Shunahshepa, the boy tied to the post. He called Varuna, and the ropes came loose!", "excited"),
   b("F", "Same Varuna. King of sky and waters, keeper of the way things truly are. Verse 5 says: he has counted the blinks of people's eyes.", tts="[wonder]Same Varuna. King of sky and waters, keeper of the way things truly are. [mystery]Verse five says: he has counted the blinks of people's eyes.", sfx="twinkle", pause=0.6),
   b("twins", "Blink, blink, blink, blink! Count THAT, Varuna!", "laugh", sfx="pop"),
   b("F", "And then: as a gambler throws the dice, so he settles all these things.", "mystery"),
   b("B", "Dice, like the Loot Box Trap! So Varuna puts two blue ticks on every secret.", tts="[surprised]Dice, like the Loot Box Trap! [laugh]So Varuna puts two blue ticks on every secret.", pause=0.4),
   b("F", "Three thousand years before WhatsApp.", "tease", pause=0.8),
  ], cam=[[1.0, 0.5, 0.42], [1.06, 0.5, 0.46]], cap_y=990, cap_box=True),
 shot("s6e03_landing", [
   b("twins", "So he knows. About the pot.", "small", set={"twins": {"expr": "sad"}}),
   b("F", "This hymn isn't saying, be scared, someone's watching. It's saying: when you hide something, there are never just two of you.", "warm", set={"baba": {"expr": "soft"}}),
   b("F", "The truth is always in the room, the third person. And it's very uncomfortable to sit next to it and pretend it isn't there.", "sure", pause=0.6),
   b("twins", "My tummy feels weird.", "small"),
   b("F", "That's the truth, tapping you on the shoulder.", "warm", pause=1.0),
  ], cast=LAND),
 shot("s6e03_landing", [
   b("twins", "We broke it. It was us. Not Bhulu.", "small", set={"ma": {"enter": True}}),
   b("M", "Thank you for telling me. A pot can be glued. A secret is much harder to glue.", "warm", set={"ma": {"expr": "smile"}}),
   b("M", "Verse 1 says: whoever thinks he moves in secret, the gods know it all. My mother said that when I hid my report card under my mattress.", "mystery"),
   b("M", "I was sleeping on it. Bad hiding place.", "laugh", set={"ma": {"expr": "laugh"}}, pause=0.8),
  ], cast={"twins": c(0.3, 0.92, "sad", "s6e03_shards", y=0.97, z=1), "ma": c(0.76, 0.98, "soft"), "baby": c(0.55, 0.86, "smile", y=0.9, z=-1)}),
 shot("s6e03_glued", [
   b("N", "That afternoon, the twins glued the pot and painted gold lines over every crack. Ma said it looked better than before.", "warm", sfx="twinkle", pause=1.0),
  ], cast={"twins": c(0.25, 0.92, "happy", y=0.97, z=1), "ma": c(0.92, 0.98, "smile", z=-1)}, music="fun"),
 shot("kitchen_day", [
   b("N", "On Wednesday: a box of rosogollas, for Mrs Banerjee's visit. Do not touch. It had eight. Then it had six.", tts="[tease]On Wednesday: a box of rosogollas, for Mrs Banerjee's visit. Do not touch. [laugh]It had eight. Then it had six.", sfx="boing", pause=0.6),
   b("rhea", "If we squash the others apart, nobody will notice.", "whisper"),
   b("B", "We say the shop only gave us six.", "whisper", set={"baby": {"expr": "smug"}}),
   hold(1.0),
   b("B", "Wait. Rhea. Two of us. Whispering. Who's the third?", "thinking", set={"baby": {"expr": "think"}}),
   b("rhea", "Your dad?", "curious"),
   b("B", "Varuna. Also, my tummy feels weird.", "laugh", set={"baby": {"expr": "laugh"}, "rhea": {"expr": "laugh"}}),
   b("M", "Then buy two more, with your own pocket money. And one for me.", "tease", set={"ma": {"enter": True}}, pause=0.6),
   b("B", "Ma, is every secret bad? We're planning your birthday.", "curious"),
   b("M", "A surprise is a good secret. Like a present. It ends soon, and everyone smiles.", "warm", set={"ma": {"expr": "smile"}}),
   b("M", "A bad secret makes you feel sad, worried or frightened. Or someone says, don't tell your Ma and Baba. Those you never keep. Tell a grown-up you trust, even if someone said not to.", tts="[warm]A bad secret makes you feel sad, worried or frightened. [sure]Or someone says, don't tell your Ma and Baba. Those you never keep. [warm]Tell a grown-up you trust, even if someone said not to."),
   b("rhea", "So, the tummy test. Happy tummy, surprise. Weird tummy, tell.", "sure"),
   b("M", "Exactly. And I'll act very surprised.", "tease", pause=0.8),
  ], cast={"baby": c(0.27, 0.9, "happy", "s6e03_sweets"), "rhea": c(0.72, 0.92, "happy"), "ma": c(0.52, 0.9, "smile", y=0.86, z=-1)}, music="fun"),
 shot("s6e03_sign", [
   b("B", "The third person in the room is the truth. Atharva Veda, Book 4. Not Bhulu.", "proud", set={"baby": {"expr": "grin"}}),
   b("N", "On the landing, the twins were whispering again, with a parcel.", "mystery", set={"twins": {"enter": True}}),
   b("B", "Third person!", "surprised", set={"baby": {"expr": "surprised"}}),
   b("twins", "It's a good secret. A surprise for your Ma. Happy tummy.", "proud"),
   b("N", "Next morning, Ma found a tiny gold-striped pot with a money-plant cutting. The note: from the two of us. And the third.", "warm", sfx="twinkle"),
   b("N", "Bhulu lay on the note.", "laugh", pause=0.6),
   b("N", "Downstairs: a sniffle, then an enormous sneeze.", "mystery", sfx="boing"),
   b("tublu", "Ma! I think I'm getting a cold!", "upset", set={"tublu": {"enter": True}}, pause=1.2),
  ], cast={"baby": c(0.36, 0.9, "happy"), "twins": c(0.72, 0.9, "happy", "box", y=0.95, z=1), "bhulu": c(0.1, 0.7, "happy", y=1.0, z=2), "tublu": c(0.14, 0.8, "sad", y=0.8, z=-1)}, music="fun"),
]
CARDS = [
 drop(),
 verse("AV 4.16.2", "Atharva Veda · Book 4 · Hymn 16 · verse 2 · second half", "द्वौ संनिषद्य यन् मन्त्रयेते\nराजा तद्वेद वरुणस्तृतीयः", "dvau saṃniṣadya yan mantrayete\nrājā tad veda varuṇas tṛtīyaḥ", "What two people talk about, sitting together, King Varuna knows it: he is there as the third."),
 verse("AV 4.16.5", "Atharva Veda 4.16.5 · second half", "संख्याता अस्य निमिषो जनानाम्\nअक्षान् इव श्वघ्नी नि मिनोति तानि", "saṃkhyātā asya nimiṣo janānām\nakṣān iva śvaghnī ni minoti tāni", "He has counted the blinks of people's eyes. As a gambler throws the dice, so he settles all these things."),
 text("Nugget", ["When you whisper a secret plan, there are never just two of you.", "The truth is always in the room. Keep surprises; tell the secrets that give you a weird tummy."]),
 text("Explore with Baby", ["Surprise or tell? A present: surprise. A secret that makes you worried or scared: tell a grown-up you trust.", "Name three safe grown-ups you could tell anything.", "Gold-line repair: own up, glue something broken, paint over the cracks."]),
 text("Sources", ["Atharva Veda 4.16.1, 4.16.2, 4.16.5, the hymn to Varuna (Whitney and Griffith translations).", "Good and bad secrets: NSPCC, the PANTS rule. Callbacks: S3 Ep 4, S1 Ep 2, S6 Ep 2."]),
 nxt("Next: The Plant Doctors", "Season 6 · Ep 4"),
]
save("s6e03", "Varuna Is the Third Person in the Room", S, CARDS)
