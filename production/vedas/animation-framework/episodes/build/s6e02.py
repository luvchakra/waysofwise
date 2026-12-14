import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
TWO = {"baby": c(0.29, 0.95, "shock", "s6e02_phone"), "baba": c(0.73, 1.0, "neutral")}
ROOM = {"baby": c(0.29, 0.95, "think"), "baba": c(0.73, 1.0, "smile")}
S = [
 title_shot("living", "Baba & Baby. Season 6: Everyday Magic", "Episode 2: Family Group Chat Peace Treaty", "Episode two: Family Group Chat Peace Treaty."),
 shot("living", [
   b("N", "Back from the Sundarbans, Baby's phone would not stop buzzing.", "tease", sfx="pop"),
   b("B", "Two hundred and twelve new messages. In the family group chat. Bruh.", tts="[shocked]Two hundred and twelve new messages. [surprised]In the family group chat. [disappointed]Bruh."),
   b("F", "Read it to me. Slowly. Like a war reporter.", tts="[tease]Read it to me. [warm]Slowly. Like a war reporter.", pause=0.6),
  ], cast=TWO, music="fun"),
 shot("s6e02_chat", [
   b("B", "Okay. Grandma's knees are bad, so she can't cook the son-in-law lunch this year.", tts="[sure]Okay. [disappointed]Grandma's knees are bad, so she can't cook the son-in-law lunch this year."),
   b("B", "Aunt Rina says she'll host it. Aunt Mitu says no, she'll host it.", "tease"),
   b("B", "Then: your flat is too far. Your AC sounds like a helicopter. Eleven angry faces.", tts="[tease]Then: your flat is too far. [laugh]Your AC sounds like a helicopter. [shocked]Eleven angry faces.", sfx="boing"),
   b("B", "Uncle Bapi posted a fish and a goat and asked everyone to vote.", "laugh"),
   b("B", "And then... Grandma left the group.", tts="[small]And then... [disappointed]Grandma left the group.", sfx="sting", pause=1.0),
  ], cap_box=True, cap_y=880, cam=[[1.0, 0.5, 0.42], [1.08, 0.5, 0.6]]),
 shot("living", [
   b("M", "Grandma left?", "shocked", set={"ma": {"enter": True}}, pause=1.0),
   b("N", "Ma looked out of the window, and didn't say anything for a long time.", "sad", pause=1.2),
  ], cast={"baby": c(0.29, 0.95, "sad", "s6e02_phone"), "baba": c(0.73, 1.0, "sad"), "ma": c(0.52, 0.95, "sad", y=0.86, z=-1)}),
 shot("s6e02_wall", [
   b("N", "That night, Baby turned her room into a detective's office.", "mystery", sfx="whoosh"),
   b("B", "Topshe. Help me find patient zero. The very first message.", tts="[sure]Topshe. [mystery]Help me find patient zero. The very first message."),
   b("F", "Why am I always Topshe?", "whine"),
   b("B", "Because you're the son-in-law. Every son-in-law is the trophy in this war.", tts="[tease]Because you're the son-in-law. [laugh]Every son-in-law is the trophy in this war."),
   b("F", "I am a trophy.", "proud", set={"baba": {"expr": "smug"}}, pause=0.8),
   b("B", "Wait. Aunt Rina: Ma, I'll do the lunch this year. Aunt Mitu, one minute later: the exact same thing.", tts="[surprised]Wait. [curious]Aunt Rina: Ma, I'll do the lunch this year. [surprised]Aunt Mitu, one minute later: the exact same thing.", set={"baby": {"expr": "surprised"}}),
   b("F", "That's the funny thing about family fights. Nobody starts them on purpose.", "warm", pause=1.0),
  ], cast={"baby": c(0.29, 0.95, "think"), "baba": c(0.73, 1.0, "neutral")}, cap_box=True),
 shot("bedroom", [
   b("M", "When Rina and Mitu were small, they drew a chalk line down the middle of their room. And every night, Mitu crossed it, because she was scared of the dark.", "warm", set={"ma": {"enter": True}}),
   b("M", "Do you know, there's a group chat rule that's about three thousand years old?", "tease", pause=0.6),
   b("B", "In the Atharva Veda? The everyday-life one?", "surprised", set={"baby": {"expr": "surprised"}}),
   b("M", "Book 3, Hymn 30. Your Grandpa read it at every family wedding. Everyone pretended to be bored, and then everyone cried.", tts="[warm]Book 3, Hymn 30. Your Grandpa read it at every family wedding. [laugh]Everyone pretended to be bored, [warm]and then everyone cried.", pause=0.8),
  ], cast={"baby": c(0.29, 0.95, "sad"), "ma": c(0.73, 0.95, "soft", "tea")}),
 shot("s6e02_cowcalf", [
   b("M", "I make you one heart, one mind, free from hatred. Love one another, as a cow loves the calf just born to her.", "mystery", sfx="gong", pause=1.2),
   b("M", "A cow licks her newborn calf again and again. She doesn't care how messy it is. Not polite love. Messy love.", "warm"),
   b("F", "So the family should lick each other.", "tease"),
   b("B", "Baba!", "upset", pause=0.8),
   b("M", "And verse 3 is for my sisters. Let brother not hate brother, nor sister hate sister. Come together, share one purpose, and speak kindly.", "mystery", pause=1.0),
   b("M", "And verse 6. Let your drinking water be the same, and your food be shared, together. Like spokes around a wheel.", "wonder", pause=1.2),
  ], cam=[[1.0, 0.5, 0.5], [1.08, 0.4, 0.6]]),
 shot("bedroom", [
   b("B", "It's literally about Aunt Rina and Aunt Mitu. Three thousand years in advance.", tts="[wonder]It's literally about Aunt Rina and Aunt Mitu. [surprised]Three thousand years in advance."),
   b("B", "Wait. This is like Same Vibe, Same Team! Come together, speak together!", tts="[surprised]Wait. [excited]This is like Same Vibe, Same Team! Come together, speak together!", hop=True, set={"baby": {"expr": "happy"}}),
   b("F", "The very last hymn of the Rig Veda. Book 10, Hymn 191.", "proud", set={"baba": {"enter": True}}),
   b("M", "A cousin hymn. The Rig Veda says it to a whole people. The Atharva Veda says it to one family, in one house.", "warm"),
   b("B", "Same vibe. Smaller team. Time for diplomacy.", tts="[tease]Same vibe. Smaller team. [sure]Time for diplomacy.", set={"baby": {"expr": "smug", "prop": "s6e02_phone"}}, sfx="pop", pause=0.8),
  ], cast={"baby": c(0.27, 0.9, "think"), "ma": c(0.73, 0.95, "smile", "tea"), "baba": c(0.5, 0.88, "smile", y=0.88, z=-1)}),
 shot("s6e02_treaty", [
   b("N", "Half an hour later, Baby posted the Family Group Chat Peace Treaty.", "proud", sfx="twinkle"),
   b("N", "Article one: one heart, one mind, no hatred. Article two: no sister hates her sister. Article three: shared water, shared food. Lunch at Grandma's. Aunt Rina brings the fish. Aunt Mitu brings the mutton.", "warm"),
   b("N", "Article four: Grandma does not cook. Then Baby added Grandma back to the group.", "tease", pause=0.8),
   hold(2.0),
   b("N", "Two hearts. Then fourteen. Then Grandma typed, very slowly: Good girl. I will frame it.", "wonder", sfx="twinkle", pause=1.2),
  ], cap_box=True, cap_y=880, cam=[[1.0, 0.5, 0.42], [1.08, 0.5, 0.62]]),
 shot("s6e02_lunch", [
   b("N", "On the day of the lunch, fourteen people sat around Grandma's big chair, like spokes around a wheel.", "warm", sfx="gong"),
   b("F", "And the trophy got the biggest piece of fish.", "proud", set={"baba": {"expr": "laugh"}}),
   b("B", "Ma, the last verse says: morning and evening, be good-hearted. Verse 7, right?", "curious"),
   b("M", "You read the whole hymn!", "surprised", set={"ma": {"expr": "happy"}}),
   b("B", "Peace ambassadors do their research.", "proud", pause=1.0),
  ], cast={"baby": c(0.22, 0.85, "happy"), "ma": c(0.5, 0.85, "smile", y=0.9, z=-1), "baba": c(0.78, 0.9, "happy")}, music="fun"),
 shot("stairs", [
   b("N", "On the way home, on the stairs of Shanti Apartments, the Ghosh twins were crouched together, heads touching.", "mystery", set={"twins": {"enter": True}}),
   b("twins", "Shh. Nobody will ever know...", "whisper"),
   b("B", "Topshe. Did you hear that?", "mystery", set={"baby": {"expr": "think"}}, sfx="sting", pause=1.2),
  ], cast={"baby": c(0.27, 0.9, "neutral"), "baba": c(0.73, 0.95, "neutral"), "twins": c(0.5, 0.8, "scared", y=0.95, z=-1)}),
]
CARDS = [
 drop(),
 verse("AV 3.30.1", "Atharva Veda 3.30.1 · first half", "सहृदयं सांमनस्यम्\nअविद्वेषं कृणोमि वः", "sahṛdayaṃ sāṃmanasyam\navidveṣaṃ kṛṇomi vaḥ", "I make you one heart, one mind, free from hatred."),
 verse("AV 3.30.1", "Atharva Veda 3.30.1 · second half", "अन्यो अन्यमभि हर्यत\nवत्सं जातमिवाघ्न्या", "anyo anyam abhi haryata\nvatsaṃ jātam ivāghnyā", "Love one another as a cow loves the calf just born to her."),
 verse("AV 3.30.3", "Atharva Veda 3.30.3 · first half (Ma's)", "मा भ्राता भ्रातरं द्विक्षन्\nमा स्वसारमुत स्वसा", "mā bhrātā bhrātaraṃ dvikṣan\nmā svasāram uta svasā", "Let brother not hate brother, nor sister hate sister."),
 verse("AV 3.30.6", "Atharva Veda 3.30.6 · first half", "समानी प्रपा\nसह वोऽन्नभागः", "samānī prapā\nsaha vo 'nnabhāgaḥ", "Let your drinking place be the same, and your share of food together."),
 text("Nugget", ["Family fights usually start with two people trying to help.", "One heart, one mind, one table: love each other like a cow loves her calf."]),
 text("Explore with Baby", ["Next family argument: find patient zero. Were both people trying to help?", "Write a three-article peace treaty for your home. Get everyone to sign it.", "At dinner, sit in a circle. Everyone says one kind thing about the person on their left."]),
 text("Sources", ["Atharva Veda (Shaunaka) 3.30.1, 3.30.3, 3.30.6; verses 2 and 7 paraphrased. Sanskrit checked on Sanskrit Wikisource.", "Callback: Same Vibe, Same Team (S1 Ep 5, Rig Veda 10.191)."]),
 nxt("Next: Varuna Is the Third Person in the Room", "Season 6 · Ep 3"),
]
save("s6e02", "Family Group Chat Peace Treaty", S, CARDS)
