import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
os.environ.setdefault("BB_EXT", "s6e04")
from episodes.build.dsl import *
GARDEN = {"baby": c(0.29, 0.92, "happy"), "baba": c(0.73, 1.0, "smile", "glass")}
WITH_MA = {"baby": c(0.29, 0.92, "think"), "baba": c(0.73, 1.0, "smile", "glass"), "ma": c(0.52, 0.9, "smile", y=0.86, z=-1)}
S = [
 title_shot("s6e04_herbs", "Baba & Baby. Season 6: Everyday Magic", "Episode 4: The Plant Doctors", "Episode four: The Plant Doctors."),
 shot("lane_flood", [
   b("N", "Nine days of rain. And everybody, everybody, had a cold.", "tease"),
   b("N", "When Mrs Banerjee took the register, it went: Present. Present. Pre... ah... ah... CHOO!", tts="[tease]When Mrs Banerjee took the register, it went: [neutral]Present. Present. [surprised]Pre... ah... ah... [shocked]CHOO!", sfx="boing", pause=1.0),
  ], music="fun"),
 shot("stairs", [
   b("dutta", "Ginger, honey and tulsi. My mother's monsoon cure.", "warm"),
   b("dutta", "It makes me feel looked after. That's half the work.", "warm"),
   b("B", "And the other half?", "curious", set={"baby": {"expr": "think"}}),
   b("dutta", "Usually a doctor. But nobody writes songs about doctors.", tts="[sure]Usually a doctor. [tease]But nobody writes songs about doctors.", pause=0.6),
   b("B", "What if we made a garden on the roof? A pharmacy, but alive!", "excited", set={"baby": {"expr": "grin"}}),
   b("dutta", "I've been waiting ten years for someone to ask me that.", "laugh", set={"dutta": {"expr": "laugh"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "neutral"), "dutta": c(0.73, 1.0, "smile", "s6e04_tea")}),
 shot("stairs", [
   b("N", "Operation Plant Doctor! Baby carried soil up four floors in her school bag.", "proud", sfx="twinkle"),
   b("N", "On the third floor, the zip gave up.", "mystery", set={"baby": {"expr": "shock"}}, sfx="whoosh", pause=0.4),
   b("N", "Soil went everywhere. Mostly on Tublu, who sneezed, and turned into a chocolate cake.", "laugh", set={"tublu": {"expr": "shock"}}, sfx="boing", pause=0.6),
   b("dutta", "Well. Now the stairs are fertilised.", "tease", set={"dutta": {"enter": True}}, pause=1.0),
  ], cast={"baby": c(0.3, 0.92, "happy", "bag"), "tublu": c(0.62, 0.72, "neutral", y=1.02, z=1), "dutta": c(0.8, 1.0, "smile", y=0.9, z=-1)}, music="fun"),
 shot("s6e04_herbs", [
   b("dutta", "Mint is a bully. Give it one inch, it takes the roof.", "sure"),
   b("N", "By Sunday: two tulsi, one mint in jail, and a pencil-sized neem.", "warm", pause=1.0),
  ], cast={"baby": c(0.25, 0.9, "happy", "s6e04_pot"), "dutta": c(0.75, 1.0, "smile")}, music="fun"),
 shot("s6e04_herbs", [
   b("B", "Baba, be honest. Is plant medicine in the Vedas?", "curious"),
   b("F", "A whole hymn. Atharva Veda, Book 8, Hymn 7. Someone by a sick friend calls the plants for help.", tts="[sure]A whole hymn. Atharva Veda, Book eight, Hymn seven. [mystery]Someone by a sick friend calls the plants for help.", pause=0.6),
  ], cast=GARDEN),
 shot("s6e04_plants", [
   b("F", "The brown ones and the bright ones, the red ones and the spotted ones, the dark ones and the black ones...", "mystery", sfx="gong"),
   b("F", "All you plants, we call to you.", "wonder", pause=1.2),
   b("B", "Wait. That's a roll call! The rishi is taking attendance! Brown ones? Present!", tts="[surprised]Wait. That's a roll call! [excited]The rishi is taking attendance! [tease]Brown ones? Present!"),
   b("F", "Three thousand years before Mrs Banerjee.", "tease", pause=1.0),
  ], cam=[[1.0, 0.5, 0.45], [1.08, 0.5, 0.5]]),
 shot("s6e04_herbs", [
   b("B", "Brown, bright, purple... but no black one. Black ones: absent.", tts="[thinking]Brown, bright, purple... [disappointed]but no black one. Black ones: absent.", set={"baby": {"expr": "sad"}}),
   b("B", "Does your black umbrella count?", "curious", set={"baby": {"expr": "think"}}),
   b("F", "Not a plant.", "sure", set={"baba": {"expr": "smug"}}, sfx="boing", pause=0.8),
  ], cast=GARDEN),
 shot("s6e04_herbs", [
   b("M", "And verse 2 tells you the plants' family. Heaven has been their father. Earth, their mother. The ocean, their root.", tts="[warm]And verse two tells you the plants' family. [mystery]Heaven has been their father. Earth, their mother. The ocean, their root.", set={"ma": {"enter": True}}, sfx="twinkle"),
   b("B", "The ocean? Plants don't grow in the ocean.", "curious"),
   b("M", "Look at those clouds. Where did they come from?", "tease", set={"ma": {"expr": "smile"}}),
   b("B", "The sea! The monsoon comes from the sea!", "surprised", set={"baby": {"expr": "surprised"}}),
   b("M", "Rain from the sky, into the earth. And it began in the ocean. Your Grandpa taught me that.", "warm", pause=0.8),
   b("B", "So my neem's dad is the sky and its granny is the ocean. Biggest family group chat ever.", tts="[thinking]So my neem's dad is the sky and its granny is the ocean. [laugh]Biggest family group chat ever.", set={"baby": {"expr": "grin"}}),
   b("M", "And nobody fights about who hosts lunch.", "tease"),
   b("F", "Don't give them ideas.", "laugh", set={"baba": {"expr": "laugh"}}, pause=1.0),
  ], cast=WITH_MA),
 shot("s6e04_herbs", [
   b("F", "And verse 12: sweet is their root, sweet their tip, sweet their middle.", "warm"),
   b("B", "Does the hymn actually say tulsi? Or neem?", "curious"),
   b("F", "No. I'd love to say it does, but it doesn't. It names others, like Arundhati.", "sure"),
   b("B", "Respect for honesty. Big aura, Baba.", "proud", set={"baby": {"expr": "smug"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "happy"), "baba": c(0.73, 1.0, "smile", "glass"), "ma": c(0.52, 0.9, "smile", y=0.86, z=-1)}),
 shot("s6e04_herbs", [
   b("B", "I'll order twenty more tulsi online.", "sure"),
   b("dutta", "Why buy, when you can multiply?", "tease", set={"dutta": {"expr": "smug"}}),
   b("dutta", "Snip a tip as long as your hand, with no flowers. Pull off the bottom leaves.", "sure"),
   b("dutta", "Stand it in water, bottom leaf joint under. Change the water every two or three days. Roots in two or three weeks.", "warm"),
   b("B", "Can I have them in five minutes?", "whine", set={"baby": {"expr": "sad"}}),
   b("dutta", "Plants do not do five more minutes.", "laugh", set={"dutta": {"expr": "laugh"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "think"), "dutta": c(0.73, 1.0, "smile", "glass")}),
 shot("bedroom", [
   b("N", "On Tuesday, Baby woke up feeling like a wet sock.", "sad", sfx="boing"),
   b("M", "A hundred and one. You've got a fever.", "warm"),
   b("B", "I'm a plant doctor! Get me the tulsi, the mint, the neem!", "whine", set={"baby": {"expr": "sad"}}),
   b("F", "The neem is the size of a pencil. Leave it alone.", "tease", set={"baba": {"enter": True}}),
   b("N", "Ma made honey and ginger tea with tulsi. Then she got Baby's shoes.", "warm", set={"ma": {"prop": "s6e04_tea"}}),
   b("B", "But I've got the plants!", "upset", set={"baby": {"expr": "surprised"}}),
   b("M", "Verse 2 begins: may they protect this man from disease. Someone who cared wanted the best healing they knew.", tts="[warm]Verse two begins: [mystery]may they protect this man from disease. [warm]Someone who cared wanted the best healing they knew."),
   b("M", "Today, that includes a doctor. So we do both: the tea, and the doctor.", "warm", pause=1.0),
  ], cast={"baby": c(0.29, 0.9, "sad", "s6e04_thermo"), "ma": c(0.72, 0.98, "soft"), "baba": c(0.52, 0.9, "smile", y=0.86, z=-1)}),
 shot("s6e04_clinic", [
   b("N", "Doctor Roy said: a monsoon virus. Rest, water, medicine. Warm drinks are fine, but never skip the medicine.", "neutral"),
   b("N", "And never chew a leaf unless a grown-up knows what it is.", "sure"),
   b("N", "And aspirin's story begins with the bark of a willow tree.", "wonder", sfx="twinkle"),
   b("B", "So you're a plant doctor too! Do you have a black plant?", tts="[excited]So you're a plant doctor too! [curious]Do you have a black plant?", set={"baby": {"expr": "grin"}}),
   b("N", "She had a black stethoscope.", "tease"),
   b("B", "Doesn't count.", "disappointed", set={"baby": {"expr": "sad"}}, pause=1.0),
  ], cast={"baby": c(0.2, 0.8, "surprised", y=1.0, z=1), "ma": c(0.82, 0.8, "smile", y=1.0, z=1)}, cam=[[1.0, 0.5, 0.5], [1.04, 0.5, 0.52]]),
 shot("s6e04_sign", [
   b("N", "Two and a half weeks later: white roots, curly as noodles.", "wonder", sfx="twinkle"),
   b("B", "It worked! I made a plant!", "excited", hop=True),
   b("dutta", "The plant made a plant. And for your roll call: Krishna tulsi. The dark one.", tts="[tease]The plant made a plant. [warm]And for your roll call: [mystery]Krishna tulsi. The dark one.", set={"dutta": {"prop": "s6e04_pot"}}),
   b("B", "Black ones? Present!", "excited", set={"baby": {"expr": "grin"}}, hop=True, sfx="pop", pause=0.6),
   b("N", "And the mint had escaped. Again.", "laugh", sfx="boing"),
   b("B", "New rules. Water when the top soil is dry. Want more? Cut, water, wait. Really sick? See a doctor too. And keep the mint in jail.", "proud"),
   b("dutta", "Your mother would have liked my mother.", "laugh", set={"dutta": {"expr": "laugh"}}, pause=0.8),
   b("N", "Baby's phone beeped. Screen time: five minutes left.", "tease", set={"baby": {"prop": "phone_rec"}}, sfx="sting"),
   b("B", "Five more minutes. Please?", "whine", set={"baby": {"expr": "sad"}}),
   b("N", "The phone did not care. It was not a plant.", "laugh", pause=1.2),
  ], cast={"baby": c(0.29, 0.92, "happy", "glass"), "dutta": c(0.75, 1.0, "smile")}, music="fun"),
]
CARDS = [
 drop(),
 verse("AV 8.7.1", "Atharva Veda · Book 8 · Hymn 7 · verse 1 · first half", "या बभ्रवो याश्च शुक्रा\nरोहिणीरुत पृश्नयः", "yā babhravo yāś ca śukrā\nrohiṇīr uta pṛśnayaḥ", "The brown ones and the bright ones, the red ones and the spotted ones..."),
 verse("AV 8.7.1", "Atharva Veda 8.7.1 · second half", "असिक्नीः कृष्णा ओषधीः\nसर्वा अच्छावदामसि", "asiknīḥ kṛṣṇā oṣadhīḥ\nsarvā acchāvadāmasi", "...the dark and the black: all you healing plants, we call to you."),
 verse("AV 8.7.2", "Atharva Veda 8.7.2 · second half (Ma's)", "यासां द्यौः पिता पृथिवी माता\nसमुद्रो मूलं वीरुधां बभूव", "yāsāṃ dyauḥ pitā pṛthivī mātā\nsamudro mūlaṃ vīrudhāṃ babhūva", "The plants whose father is Heaven, whose mother is Earth, whose root is the ocean."),
 verse("AV 8.7.12", "Atharva Veda 8.7.12 · first half (8.7.11 in some editions)", "मधुमन् मूलं मधुमदग्रमासां\nमधुमन् मध्यं वीरुधां बभूव", "madhuman mūlaṃ madhumad agram āsāṃ\nmadhuman madhyaṃ vīrudhāṃ babhūva", "Sweet is their root, sweet their tip, sweet the middle of the plants."),
 text("Nugget", ["Every plant has the sky for a father, the earth for a mother and the ocean for a root.", "Look after them. And when you're really sick, see the doctor too."]),
 text("Explore with Baby", ["Colour roll call: find a brown, bright, red, spotted, dark and black plant near home.", "Grow a tulsi from a cutting: a 10-15 cm tip with no flowers, lower leaves off, node under water. Change the water every 2-3 days; pot it when roots show (2-3 weeks).", "Medicine detective: which everyday medicine's story starts with willow bark?"]),
 text("Sources", ["Atharva Veda 8.7.1, 8.7.2, 8.7.12 (Whitney 1905; Bloomfield 1897). It names plants like Arundhati, not tulsi or neem.", "Tulsi cuttings: Practical Self Reliance, How to Grow Tulsi. Callbacks: The Healing Chant (S3 Ep 8), Family Group Chat (S6 Ep 2)."]),
 nxt("Next: What Is Time?", "Season 6 · Ep 5"),
]
save("s6e04", "The Plant Doctors", S, CARDS)
