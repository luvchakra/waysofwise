import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
os.environ.setdefault("BB_EXT", "s6e04")
from episodes.build.dsl import *
GARDEN = {"baby": c(0.29, 0.92, "happy"), "baba": c(0.73, 1.0, "smile", "glass")}
S = [
 title_shot("s6e04_herbs", "Baba & Baby. Season 6: Everyday Magic", "Episode 4: The Plant Doctors", "Episode four: The Plant Doctors."),
 shot("lane_flood", [
   b("N", "It had rained for nine days straight.", "neutral"),
   b("N", "And everybody, everybody, had a cold. Half of Class 5 was absent.", "tease", sfx="boing", pause=0.6),
   b("N", "Even Bhulu the dog sneezed once, looked very surprised at himself, and went back to sleep.", "laugh", pause=1.0),
  ], music="fun"),
 shot("stairs", [
   b("dutta", "Ginger, honey and tulsi leaves. My mother made it for me every monsoon.", "warm"),
   b("B", "Does it actually work?", "curious"),
   b("dutta", "It makes me feel looked after. That's half the work.", "warm", pause=0.8),
   b("B", "Mr Dutta... what if we made a garden on the roof? Like a pharmacy, but alive.", "excited", set={"baby": {"expr": "grin"}}),
   b("dutta", "I've been waiting ten years for someone to ask me that.", "laugh", set={"dutta": {"expr": "laugh"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "think"), "dutta": c(0.73, 1.0, "smile", "s6e04_tea")}),
 shot("s6e04_herbs", [
   b("N", "They called it Operation Plant Doctor.", "proud", sfx="twinkle"),
   b("N", "The Ghosh twins were in charge of worms.", "laugh", set={"twins": {"enter": True}}),
   b("twins", "We found eleven! One is called Kevin.", "excited", hop=True, sfx="pop"),
   b("N", "By Sunday: two tulsi, one mint, and a neem tree no taller than a pencil.", "warm", pause=1.0),
  ], cast={"baby": c(0.25, 0.9, "happy", "s6e04_pot"), "dutta": c(0.75, 1.0, "smile"), "twins": c(0.5, 0.8, "happy", y=0.94, z=1)}, music="fun"),
 shot("s6e04_herbs", [
   b("B", "Baba. Be honest. Is plant medicine in the Vedas? Or did Mr Dutta's mum make it up?", "curious"),
   b("F", "There's a whole hymn. In the Atharva Veda, Book 8, Hymn 7. A hymn to the healing plants.", "sure"),
   b("B", "Calls them? Like, on the phone?", "tease", set={"baby": {"expr": "smug"}}),
   b("F", "Like calling a friend. Listen.", "mystery", pause=0.6),
  ], cast=GARDEN),
 shot("s6e04_plants", [
   b("F", "The brown ones and the bright ones, the red ones and the spotted ones, the dark ones and the black ones...", "mystery", sfx="gong"),
   b("F", "All you plants, we call to you.", "wonder", pause=1.4),
   b("B", "Wait. That's a roll call! Like the rivers!", "surprised"),
   hold(2.5),
  ], cam=[[1.0, 0.5, 0.45], [1.08, 0.5, 0.5]]),
 shot("s6e04_herbs", [
   b("B", "Brown stems. Bright green neem. Purple bits on the tulsi.", "thinking", set={"baby": {"expr": "think"}}),
   b("B", "Okay. I don't have a black one. I'm missing a black one.", "disappointed", set={"baby": {"expr": "sad"}}),
   b("F", "The rishi didn't want to leave anyone out. Every colour. Even the plants nobody notices.", "warm", pause=1.0),
  ], cast=GARDEN),
 shot("s6e04_herbs", [
   b("M", "And verse 2 tells you the plants' family.", "warm", set={"ma": {"enter": True}}),
   b("M", "Heaven has been their father. Earth, their mother. The ocean, their root.", "mystery", sfx="twinkle"),
   b("B", "The ocean? Plants don't grow in the ocean.", "curious"),
   b("M", "Look at those clouds. Where do you think they come from?", "tease", set={"ma": {"expr": "smile"}}),
   b("B", "The sea! The monsoon comes from the sea!", "surprised", set={"baby": {"expr": "surprised"}}),
   b("M", "Rain from the sky, the father, into the soil, the mother. And the water began in the ocean, the root.", "warm"),
   b("M", "The whole water cycle, in one plant. Your Grandpa taught me that, on this roof.", "warm", pause=1.0),
   b("B", "So my neem's dad is the sky. That's a big family.", "laugh", set={"baby": {"expr": "grin"}}),
  ], cast={"baby": c(0.29, 0.92, "think"), "baba": c(0.73, 1.0, "smile", "glass"), "ma": c(0.52, 0.9, "smile", y=0.86, z=-1)}),
 shot("s6e04_herbs", [
   b("F", "And verse 12: sweet is their root, sweet their tip, sweet their middle.", "warm"),
   b("B", "Last question. Does the hymn actually say tulsi? Or neem?", "curious"),
   b("F", "No. I'd love to say it does, but it doesn't. It names other plants, like one called Arundhati.", "sure"),
   b("B", "Respect for honesty. Big aura, Baba.", "proud", set={"baby": {"expr": "smug"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "happy"), "baba": c(0.73, 1.0, "smile", "glass"), "ma": c(0.52, 0.9, "smile", y=0.86, z=-1)}),
 shot("bedroom", [
   b("N", "On Tuesday, Baby woke up feeling like a wet sock.", "sad", sfx="boing"),
   b("M", "A hundred and one. You've got a fever, sweetheart.", "warm"),
   b("B", "It's fine. I'm a plant doctor now. Get me the tulsi. Get me the mint. Get me the neem.", "whine", set={"baby": {"expr": "sad"}}),
   b("F", "The neem is the size of a pencil. Leave it alone.", "tease", set={"baba": {"enter": True}}),
   b("N", "Ma brought warm honey and ginger, with two tulsi leaves. Then she got Baby's shoes.", "warm", set={"ma": {"prop": "s6e04_tea"}}),
   b("B", "But I've got the plants!", "upset", set={"baby": {"expr": "surprised"}}),
   b("M", "That hymn was said for a sick person, by someone looking for the best healing they knew.", "warm"),
   b("M", "Today, the best healing we know includes a doctor. So we do both. The tea, and the doctor.", "warm", pause=1.0),
  ], cast={"baby": c(0.29, 0.9, "sad", "s6e04_thermo"), "ma": c(0.72, 0.98, "soft"), "baba": c(0.52, 0.9, "smile", y=0.86, z=-1)}),
 shot("s6e04_clinic", [
   b("N", "Doctor Roy listened to Baby's chest. A monsoon virus. Rest, lots of water, medicine if the fever goes high.", "neutral"),
   b("N", "Warm drinks are fine, she said. Just don't skip the medicine.", "sure"),
   b("N", "And lots of medicines started as plants. Aspirin first came from willow bark.", "wonder", sfx="twinkle"),
   b("B", "So you're a plant doctor too!", "excited", set={"baby": {"expr": "grin"}}, pause=1.0),
  ], cast={"baby": c(0.2, 0.8, "surprised", y=1.0, z=1), "ma": c(0.82, 0.8, "smile", y=1.0, z=1)}, cam=[[1.0, 0.5, 0.5], [1.04, 0.5, 0.52]]),
 shot("bedroom", [
   b("N", "Mishti came with a sliced cucumber, and said the healing chant from the roof. Baby said it back, very croakily.", "warm", set={"mishti": {"enter": True}}),
   b("mishti", "Get strong. That's the first half.", "warm", set={"mishti": {"expr": "smile"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.9, "soft"), "mishti": c(0.72, 0.9, "smile", "cucumber")}),
 shot("s6e04_sign", [
   b("N", "By Saturday Baby was back. The neem had one new leaf. The mint had tried to escape.", "laugh", sfx="pop"),
   b("B", "Rule one: water us every day. Two: say thank you to the sky, the earth and the ocean.", "proud"),
   b("B", "Three: don't eat us without asking Ma. Four: if you're really sick, see a real doctor too.", "proud", set={"baby": {"expr": "grin"}}),
   b("dutta", "Your mother would have liked my mother.", "laugh", set={"dutta": {"expr": "laugh"}}, pause=0.8),
   b("N", "Then Baby's phone beeped. Screen time: five minutes left.", "tease", sfx="sting"),
   b("B", "Five more minutes. Please?", "whine", set={"baby": {"expr": "sad"}}),
   b("N", "The phone did not care.", "laugh", pause=1.2),
  ], cast={"baby": c(0.29, 0.92, "happy", "phone_rec"), "dutta": c(0.75, 1.0, "smile")}, music="fun"),
]
CARDS = [
 drop(),
 verse("AV 8.7.1", "Atharva Veda · Book 8 · Hymn 7 · verse 1 · first half", "या बभ्रवो याश्च शुक्रा\nरोहिणीरुत पृश्नयः", "yā babhravo yāś ca śukrā\nrohiṇīr uta pṛśnayaḥ", "The brown ones and the bright ones, the red ones and the spotted ones..."),
 verse("AV 8.7.1", "Atharva Veda 8.7.1 · second half", "असिक्नीः कृष्णा ओषधीः\nसर्वा अच्छावदामसि", "asiknīḥ kṛṣṇā oṣadhīḥ\nsarvā acchāvadāmasi", "...the dark and the black: all you healing plants, we call to you."),
 verse("AV 8.7.2", "Atharva Veda 8.7.2 · second half", "यासां द्यौः पिता पृथिवी माता\nसमुद्रो मूलं वीरुधां बभूव", "yāsāṃ dyauḥ pitā pṛthivī mātā\nsamudro mūlaṃ vīrudhāṃ babhūva", "The plants whose father is Heaven, whose mother is Earth, whose root is the ocean."),
 verse("AV 8.7.12", "Atharva Veda 8.7.12 · first half", "मधुमन् मूलं मधुमदग्रमासां\nमधुमन् मध्यं वीरुधां बभूव", "madhuman mūlaṃ madhumad agram āsāṃ\nmadhuman madhyaṃ vīrudhāṃ babhūva", "Sweet is their root, sweet their tip, sweet the middle of the plants."),
 text("Nugget", ["Every plant has the sky for a father, the earth for a mother and the ocean for a root.", "Look after them. And when you're really sick, see the doctor too."]),
 text("Explore with Baby", ["Colour roll call: find a brown, bright, red, spotted, dark and black plant near home.", "Grow tulsi or mint in a pot with a hole at the bottom. Draw it every week.", "Medicine detective: which everyday medicine first came from a plant? (Hint: willow bark.)"]),
 text("Sources", ["Atharva Veda 8.7.1, 8.7.2, 8.7.12, the hymn to healing plants (Whitney's translation). It names plants like Arundhati, not tulsi or neem.", "Callback: The Healing Chant (S3 Ep 8)."]),
 nxt("Next: What Is Time?", "Season 6 · Ep 5"),
]
save("s6e04", "The Plant Doctors", S, CARDS)
