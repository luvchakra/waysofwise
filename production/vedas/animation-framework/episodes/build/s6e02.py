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
   b("B", "Aunt Rina says she'll host it. Aunt Mitu says no, she'll host it. Your AC sounds like a helicopter!", tts="[tease]Aunt Rina says she'll host it. Aunt Mitu says no, she'll host it. [laugh]Your AC sounds like a helicopter!", sfx="boing"),
   b("B", "Then Uncle Bapi posted a poll. A fish and a goat. Vote now.", "laugh"),
   b("B", "Then he forwarded this. Doctors say fish and mutton on the same day is very bad for the knees. Share with ten people!", tts="[tease]Then he forwarded this. [shocked]Doctors say fish and mutton on the same day is very bad for the knees. [laugh]Share with ten people!"),
   b("B", "Aunt Rina's bringing fish. Aunt Mitu's bringing mutton. Eleven angry faces. And then... Grandma left the group.", tts="[surprised]Aunt Rina's bringing fish. Aunt Mitu's bringing mutton. [shocked]Eleven angry faces. [small]And then... [disappointed]Grandma left the group.", sfx="sting", pause=1.0),
  ], cap_box=True, cap_y=880, cam=[[1.0, 0.5, 0.42], [1.08, 0.5, 0.6]]),
 shot("living", [
   b("M", "Grandma left?", "shocked", set={"ma": {"enter": True}}, pause=1.0),
   b("N", "Ma looked out of the window, and didn't say anything for a long time.", "sad", pause=1.2),
  ], cast={"baby": c(0.29, 0.95, "sad", "s6e02_phone"), "baba": c(0.73, 1.0, "sad"), "ma": c(0.52, 0.95, "sad", y=0.86, z=-1)}),
 shot("s6e02_wall", [
   b("N", "That night, Baby printed all two hundred and twelve messages, and joined them up with red wool.", "mystery", sfx="whoosh"),
   b("B", "Topshe. Help me find patient zero.", tts="[sure]Topshe. [mystery]Help me find patient zero."),
   b("N", "Baba stepped forward, caught his foot in the red wool, and brought down half of Tuesday.", tts="[tease]Baba stepped forward, [surprised]caught his foot in the red wool, [laugh]and brought down half of Tuesday.", set={"baba": {"expr": "shock"}}, sfx="boing"),
   b("B", "Topshe. You are contaminating the crime scene.", "tease"),
   b("F", "Why am I always Topshe?", "whine"),
   b("B", "Because you're the son-in-law. Every son-in-law is the trophy in this war.", tts="[tease]Because you're the son-in-law. [laugh]Every son-in-law is the trophy in this war."),
   b("F", "I am a trophy.", "proud", set={"baba": {"expr": "smug"}}, pause=0.6),
   b("B", "Wait. Aunt Rina: I'll do the lunch this year. Aunt Mitu, one minute later: the exact same thing.", tts="[surprised]Wait. [curious]Aunt Rina: I'll do the lunch this year. [surprised]Aunt Mitu, one minute later: the exact same thing.", set={"baby": {"expr": "surprised"}}),
   b("F", "That's the funny thing about family fights. Nobody starts them on purpose.", "warm", pause=0.6),
   b("B", "And the fish forward has a little double arrow. What does that mean?", "curious", set={"baby": {"expr": "think"}}),
   b("F", "Look it up. Don't take my word for it.", "tease"),
   b("B", "Forwarded many times. It's been passed along more than five times, so nobody in our family wrote it. Now it can only go to one chat at a time, to slow rumours down.", tts="[thinking]Forwarded many times. [sure]It's been passed along more than five times, so nobody in our family wrote it. [wonder]Now it can only go to one chat at a time, to slow rumours down."),
   b("B", "And no real doctor says that. A fake forward started a real fight.", tts="[surprised]And no real doctor says that. [disappointed]A fake forward started a real fight.", pause=0.8),
  ], cast={"baby": c(0.29, 0.95, "think"), "baba": c(0.73, 1.0, "neutral")}, cap_box=True),
 shot("bedroom", [
   b("M", "When Rina and Mitu were small, they drew a chalk line across their room. Every night, Mitu crossed it, scared of the dark.", "warm", set={"ma": {"enter": True}}),
   b("M", "There's a group chat rule that's about three thousand years old. Atharva Veda, Book 3, Hymn 30.", "tease", pause=0.4),
   b("M", "Your Grandpa read it at every family wedding. Everyone pretended to be bored, and then everyone cried.", tts="[warm]Your Grandpa read it at every family wedding. [laugh]Everyone pretended to be bored, [warm]and then everyone cried.", pause=0.8),
  ], cast={"baby": c(0.29, 0.95, "sad"), "ma": c(0.73, 0.95, "soft", "tea")}),
 shot("s6e02_cowcalf", [
   b("M", "I make you one heart, one mind, free from hatred. Love one another, as a cow loves the calf just born to her.", "mystery", sfx="gong", pause=1.0),
   b("M", "A cow licks her newborn calf again and again. Not polite love. Messy love.", "warm"),
   b("F", "So the family should lick each other.", "tease"),
   b("B", "Baba!", "upset", pause=0.6),
   b("M", "And verse 3 is for my sisters. Let brother not hate brother, nor sister hate sister. Come together, and speak kindly.", "mystery", pause=0.6),
   b("B", "Speak kindly. Not forward angrily.", "tease", pause=0.4),
   b("M", "And verse 6. Let your drinking water be the same, and your food be shared, together. Like spokes around a wheel.", "wonder", pause=1.0),
  ], cam=[[1.0, 0.5, 0.5], [1.08, 0.4, 0.6]]),
 shot("bedroom", [
   b("B", "Wait. This is like Same Vibe, Same Team! Come together, speak together!", tts="[surprised]Wait. [excited]This is like Same Vibe, Same Team! Come together, speak together!", hop=True, set={"baby": {"expr": "happy"}}),
   b("F", "The very last hymn of the Rig Veda. Book 10, Hymn 191.", "proud", set={"baba": {"enter": True}}),
   b("M", "A cousin hymn. The Rig Veda says it to a whole people. The Atharva Veda says it to one family.", "warm"),
   b("B", "Same vibe. Smaller team. Basically the Vedas had group admins.", tts="[tease]Same vibe. Smaller team. [laugh]Basically the Vedas had group admins.", set={"baby": {"expr": "smug", "prop": "s6e02_phone"}}, sfx="pop", pause=0.6),
  ], cast={"baby": c(0.27, 0.9, "think"), "ma": c(0.73, 0.95, "smile", "tea"), "baba": c(0.5, 0.88, "smile", y=0.88, z=-1)}),
 shot("s6e02_treaty", [
   b("N", "Half an hour later, Baby posted the Family Group Chat Peace Treaty.", "proud", sfx="twinkle"),
   b("N", "One heart, one mind, no hatred. No sister hates her sister. Shared food: lunch at Grandma's. Fish and mutton, same day. Knees will survive.", tts="[warm]One heart, one mind, no hatred. No sister hates her sister. Shared food: lunch at Grandma's. [laugh]Fish and mutton, same day. Knees will survive."),
   b("N", "And Article five: before you forward, ask. Is it true? Is it kind? Is it needed? Uncle Bapi, this means you.", tts="[sure]And Article five: before you forward, ask. Is it true? Is it kind? Is it needed? [tease]Uncle Bapi, this means you.", pause=0.6),
   hold(1.5),
   b("N", "Two hearts. Then Uncle Bapi's poll: is this treaty excellent? Yes, or also yes.", tts="[warm]Two hearts. [laugh]Then Uncle Bapi's poll: is this treaty excellent? Yes, or also yes.", sfx="pop"),
   b("N", "Then Grandma came back, and typed very slowly: Good girl. I will frame it.", "wonder", sfx="twinkle", pause=1.0),
  ], cap_box=True, cap_y=880, cam=[[1.0, 0.5, 0.42], [1.08, 0.5, 0.62]]),
 shot("s6e02_lunch", [
   b("N", "At the lunch, fourteen people sat around Grandma's big chair, like spokes around a wheel.", "warm", sfx="gong"),
   b("F", "And the trophy got the biggest piece of fish.", "proud", set={"baba": {"expr": "laugh"}}),
   b("B", "Ma, the last verse says: morning and evening, be good-hearted. Verse 7, right?", "curious"),
   b("M", "You read the whole hymn!", "surprised", set={"ma": {"expr": "happy"}}),
   b("B", "Peace ambassadors check before they speak.", "proud", pause=0.4),
   b("N", "Every phone buzzed. Uncle Bapi had forwarded the treaty to his office, his school friends and his walking club.", "laugh", sfx="boing"),
   b("B", "Finally. A forward worth forwarding.", "laugh", set={"baby": {"expr": "laugh"}}, pause=0.8),
  ], cast={"baby": c(0.22, 0.85, "happy"), "ma": c(0.5, 0.85, "smile", y=0.9, z=-1), "baba": c(0.78, 0.9, "happy")}, music="fun"),
 shot("stairs", [
   b("N", "On the stairs of Shanti Apartments, the Ghosh twins were crouched together, heads touching.", "mystery", set={"twins": {"enter": True}}),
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
 text("Nugget", ["Family fights usually start with two people trying to help, and a forward nobody checked.", "One heart, one mind, one table."]),
 text("Explore with Baby", ["Next family argument: find patient zero. Were both people trying to help?", "Double arrow on a forward? Ask: is it true, kind, needed? Can't check it? Don't send it.", "Write a three-article peace treaty for your home. Get everyone to sign it."]),
 text("Sources", ["Atharva Veda (Shaunaka) 3.30.1, 3.30.3, 3.30.6; verses 2 and 7 paraphrased.", "WhatsApp: 'Forwarded many times' = passed on more than five times; one chat at a time since April 2020. Callback: S1 Ep 5 (Rig Veda 10.191)."]),
 nxt("Next: Varuna Is the Third Person in the Room", "Season 6 · Ep 3"),
]
save("s6e02", "Family Group Chat Peace Treaty", S, CARDS)
