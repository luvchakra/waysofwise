import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
os.environ.setdefault("BB_EXT", "s6e03")
from episodes.build.dsl import *
TW = c(0.3, 0.92, "surprised", y=0.97, z=1)
LAND = {"twins": c(0.3, 0.92, "sad", y=0.97, z=1), "baba": c(0.76, 1.0, "smile"), "baby": c(0.55, 0.86, "think", y=0.9, z=-1)}
S = [
 title_shot("stairs", "Baba & Baby. Season 6: Everyday Magic", "Episode 3: Varuna Is the Third Person in the Room",
            "Episode three: Varuna Is the Third Person in the Room."),
 shot("stairs", [
   b("N", "It was the hottest Saturday in June, and the Ghosh twins had invented indoor cricket.", "tease"),
   b("N", "The stairs were the pitch. A rolled-up sock was the ball.", "neutral"),
   b("N", "And Bhulu was the fielder. Every time the sock went past him, he lay down on it and refused to give it back.", "laugh", sfx="boing", pause=0.8),
   b("N", "Baby sat on the top step with a book, pretending not to watch.", "tease", set={"baby": {"enter": True}}),
   b("N", "Then the twins found a real ball.", "mystery", sfx="sting", pause=1.0),
  ], cast={"twins": c(0.32, 0.92, "happy", "bat", y=0.97, z=1), "bhulu": c(0.72, 0.7, "happy", y=1.0, z=2), "baby": c(0.7, 0.86, "smile", "book", y=0.78, z=-1)}, music="fun"),
 shot("s6e03_landing", [
   b("N", "Thwack. Bonk. CRASH!", "surprised", sfx="boing", pause=0.6),
   b("N", "Ma's money plant, which she had grown for twelve years, was lying on its side like it had fainted. The pot was in four pieces.", "sad", pause=1.0),
   b("twins", "Nobody saw. We push the pieces behind the shoe rack.", "whisper", set={"twins": {"expr": "think"}}),
   b("twins", "And if anyone asks... Bhulu did it.", "whisper"),
   b("N", "Bhulu, who had done nothing except lie on a sock, wagged his tail.", "laugh", set={"bhulu": {"enter": True}}, pause=0.8),
   b("B", "Feluda mode: on.", "mystery", set={"baby": {"enter": True, "expr": "smug"}}, pause=1.0),
  ], cast={"twins": c(0.27, 0.92, "surprised", y=0.97, z=1), "bhulu": c(0.86, 0.7, "happy", y=1.0, z=2), "baby": c(0.72, 0.8, "think", "book", y=0.7, z=-1)}),
 shot("living", [
   b("B", "Baba. I have witnessed a crime. Two suspects. One innocent dog.", "mystery", hop=True),
   b("F", "Who's the victim?", "curious"),
   b("B", "Ma's money plant.", "sad", set={"baby": {"expr": "sad"}}),
   b("F", "Ah.", "disappointed", set={"baba": {"expr": "sad"}}, pause=0.6),
   b("B", "I should bust them. I'm going to bust them.", "excited", set={"baby": {"expr": "grin"}}),
   b("F", "Wait. Nobody needs busting. Come with me. Bring them some water. Breaking a pot is hot work.", "warm", set={"baba": {"expr": "smile"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "smug"), "baba": c(0.73, 1.0, "neutral", "tea")}),
 shot("s6e03_landing", [
   b("N", "The twins were holding the pot together with hope.", "laugh", set={"baba": {"enter": True}}),
   b("F", "Can I tell you something from the Atharva Veda? Book 4, Hymn 16. It's three thousand years old, and it says something funny.", "warm"),
   b("F", "When two people sit together and whisper... King Varuna knows it. He is there, as the third.", "mystery", sfx="gong", pause=1.2),
   b("twins", "Who's the third? Is he a spy?", "whisper", set={"twins": {"expr": "surprised"}}),
   b("twins", "Is he... Bhulu?", "surprised"),
   b("F", "Bhulu is not a Vedic god. Sorry, Bhulu.", "laugh", set={"baba": {"expr": "laugh"}}, pause=0.8),
  ], cast={"twins": c(0.3, 0.92, "sad", "s6e03_shards", y=0.97, z=1), "baba": c(0.76, 1.0, "smile"), "baby": c(0.55, 0.86, "think", y=0.9, z=-1)}),
 shot("s6e03_varuna", [
   b("B", "Wait. I know Varuna! Shunahshepa, the boy tied to the post. He called Varuna, and the ropes came loose!", "excited"),
   b("F", "Same Varuna. King of the sky and the waters, and keeper of the way things truly are.", "wonder", sfx="twinkle"),
   b("F", "That's why you can't whisper anything past him. Verse 5 says: he has counted the blinks of people's eyes.", "mystery", pause=1.0),
   b("twins", "Blink, blink, blink, blink! Count THAT, Varuna!", "laugh", sfx="pop"),
   b("F", "And then: as a gambler throws the dice, so he settles all these things.", "mystery"),
   b("B", "Dice! Like the Loot Box Trap! The gambler's hymn!", "surprised", pause=1.2),
  ], cam=[[1.0, 0.5, 0.42], [1.06, 0.5, 0.46]], cap_y=990, cap_box=True),
 shot("s6e03_landing", [
   b("twins", "So he knows. About the pot.", "small", set={"twins": {"expr": "sad"}}),
   b("F", "Here's the thing. This hymn isn't saying, be scared, someone is watching you.", "warm", set={"baba": {"expr": "soft"}}),
   b("F", "It's saying: when you hide something, there are never just two of you. The truth is always in the room too.", "warm"),
   b("F", "It's the third person. And it's very uncomfortable to sit next to the truth and pretend it isn't there.", "sure", pause=0.8),
   b("twins", "My tummy feels weird.", "small"),
   b("F", "That's the truth, tapping you on the shoulder.", "warm", pause=1.2),
  ], cast=LAND),
 shot("s6e03_landing", [
   b("N", "The twins picked up the pieces, two each, and knocked on Baby's door.", "neutral", set={"ma": {"enter": True}}),
   b("twins", "We broke it. It was us. Not Bhulu.", "small"),
   b("M", "Thank you for telling me. A pot can be glued. A secret is much harder to glue.", "warm", set={"ma": {"expr": "smile"}}),
   b("M", "And verse 1 of that same hymn says: the great overseer sees as if from close by. Whoever thinks he moves in secret, the gods know it all.", "mystery"),
   b("M", "My mother told me that when I hid my report card under the mattress. She knew all my hiding places.", "laugh", set={"ma": {"expr": "laugh"}}, pause=1.0),
  ], cast={"twins": c(0.3, 0.92, "sad", "s6e03_shards", y=0.97, z=1), "ma": c(0.76, 0.98, "soft"), "baby": c(0.55, 0.86, "smile", y=0.9, z=-1)}),
 shot("s6e03_glued", [
   b("N", "That afternoon, the twins helped glue the pot, and painted gold lines over every crack.", "warm", sfx="twinkle"),
   b("N", "Ma said it looked better than before.", "proud", pause=1.2),
  ], cast={"twins": c(0.25, 0.92, "happy", y=0.97, z=1), "ma": c(0.92, 0.98, "smile", z=-1)}, music="fun"),
 shot("kitchen_day", [
   b("N", "On Wednesday, Rhea came over. On the counter: a box of rosogollas, for Mrs Banerjee's visit. Do not touch.", "tease"),
   b("N", "The box had eight rosogollas. Then it had six.", "laugh", sfx="boing", pause=0.8),
   b("rhea", "If we squash the others apart, nobody will notice.", "whisper"),
   b("B", "We say the shop only gave us six.", "whisper", set={"baby": {"expr": "smug"}}),
   hold(1.0),
   b("B", "Wait. Rhea. Two of us. Sitting together. Whispering.", "thinking", set={"baby": {"expr": "think"}}),
   b("rhea", "So? Who's the third? Your dad?", "curious"),
   b("B", "Varuna. Also, my tummy feels weird.", "laugh", set={"baby": {"expr": "laugh"}, "rhea": {"expr": "laugh"}}),
   b("N", "They went to find Ma. Syrup and all.", "laugh", pause=0.6),
   b("M", "Then you two walk to the sweet shop and buy two more. With your own pocket money. And bring one for me.", "tease", set={"ma": {"enter": True}}, pause=1.0),
  ], cast={"baby": c(0.27, 0.9, "happy", "s6e03_sweets"), "rhea": c(0.72, 0.92, "happy"), "ma": c(0.52, 0.9, "smile", y=0.86, z=-1)}, music="fun"),
 shot("s6e03_sign", [
   b("N", "That night, Baby stuck a sign on the glued pot.", "warm"),
   b("B", "The third person in the room is the truth. Atharva Veda, Book 4. Not Bhulu.", "proud", set={"baby": {"expr": "grin"}}),
   b("N", "Bhulu wagged his tail.", "laugh", pause=0.8),
   b("N", "Then, from the floor below, came a sniffle. Another sniffle. And an enormous sneeze.", "mystery", sfx="boing"),
   b("tublu", "Ma! I think I'm getting a cold!", "upset", set={"tublu": {"enter": True}}, pause=1.2),
  ], cast={"baby": c(0.36, 0.9, "happy"), "bhulu": c(0.1, 0.7, "happy", y=1.0, z=2), "tublu": c(0.14, 0.8, "sad", y=0.8, z=-1)}, music="fun"),
]
CARDS = [
 drop(),
 verse("AV 4.16.2", "Atharva Veda · Book 4 · Hymn 16 · verse 2 · second half", "द्वौ संनिषद्य यन् मन्त्रयेते\nराजा तद्वेद वरुणस्तृतीयः", "dvau saṃniṣadya yan mantrayete\nrājā tad veda varuṇas tṛtīyaḥ", "What two people talk about, sitting together, King Varuna knows it: he is there as the third."),
 verse("AV 4.16.5", "Atharva Veda 4.16.5 · second half", "संख्याता अस्य निमिषो जनानाम्\nअक्षान् इव श्वघ्नी नि मिनोति तानि", "saṃkhyātā asya nimiṣo janānām\nakṣān iva śvaghnī ni minoti tāni", "He has counted the blinks of people's eyes. As a gambler throws the dice, so he settles all these things."),
 text("Nugget", ["When you whisper a secret plan, there are never just two of you.", "The truth is always in the room. Make friends with it."]),
 text("Explore with Baby", ["Blink count: count a friend's blinks for one minute. Now imagine counting everyone's.", "Gold-line repair: glue something broken and paint over the cracks.", "Third-person check: whispering a plan? Ask, would I be happy for the truth to hear this?"]),
 text("Sources", ["Atharva Veda 4.16.1, 4.16.2, 4.16.5, the hymn to Varuna (Whitney and Griffith translations).", "Callbacks: The Boy Tied to the Post (S3 Ep 4), The Loot Box Trap (S1 Ep 2)."]),
 nxt("Next: The Plant Doctors", "Season 6 · Ep 4"),
]
save("s6e03", "Varuna Is the Third Person in the Room", S, CARDS)
