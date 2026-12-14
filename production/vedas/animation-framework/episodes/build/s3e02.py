import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
WIN = {"baby": c(0.29, 0.95, "confused"), "baba": c(0.73, 1.0, "smile", "glass")}
S = [
 title_shot("rivers", "Baba & Baby. Season 3: Legends and Rebels", "Episode 2: Talking to Rivers", "Episode two: Talking to Rivers."),
 shot("lane_flood", [
   b("N", "The rain fell all night, like someone had left a tap open in the sky.", "mystery", sfx="whoosh"),
   b("N", "By seven, the lane outside was a river. Brown, knee-deep, with one floating slipper... and a cabbage.", "neutral", pause=0.8),
   b("B", "Is that MY cabbage? From the loot box episode?", tts="[shocked]Is that my cabbage?! [curious]From the loot box episode?", hop=True, set={"baby": {"expr": "shock"}}, sfx="boing"),
   b("F", "Not every cabbage is your cabbage, Baby.", "tease", set={"baba": {"expr": "laugh"}}),
   b("B", "Baba, I have a maths exam at nine. If I miss it, the retest is on Saturday. And Saturday is my LIFE.", tts="[upset]Baba, I have a maths exam at nine. [whine]If I miss it, the retest is on Saturday. [wail]And Saturday is my life!", set={"baby": {"expr": "wail"}}),
   b("F", "We'll go at eight. The water drops fast once the rain stops. Until then... you could try asking it politely.", tts="[warm]We'll go at eight. The water drops fast once the rain stops. [tease]Until then... you could try asking it politely.", set={"baba": {"expr": "smug"}}),
   b("B", "Asking WHO?", "surprised", set={"baby": {"expr": "confused"}}),
   b("F", "The river.", "sure", pause=0.8),
   b("B", "Baba. It's a lane. With a cabbage in it.", "disappointed", set={"baby": {"expr": "smug"}}),
   b("F", "A rishi once did exactly that, to two real rivers in flood. It's in the Rig Veda. Book 3, Hymn 33.", tts="[mystery]A rishi once did exactly that, to two real rivers in flood. [sure]It's in the Rig Veda. Book three, Hymn thirty-three.", sfx="gong"),
   b("B", "Okay. You have till eight.", "tease", set={"baby": {"expr": "think"}}, pause=0.8),
  ], cast=WIN),
 shot("rivers", [
   b("F", "The rishi is Vishvamitra. Remember him. He'll come back this season, with the most famous verse in the world.", "mystery"),
   b("F", "He was travelling with a whole tribe, the Bharatas, with wagons and cattle.", "neutral"),
   b("F", "They came to where two rivers meet. The Vipash and the Shutudri. Today we call them the Beas and the Sutlej, in Punjab.", "warm"),
   b("B", "The Shutudri was in the river roll call! Season 1!", tts="[surprised]The Shutudri was in the river roll call! [excited]Season one!"),
   b("F", "Exactly. And these two were in full flood. The hymn says...", "sure", pause=0.6),
   b("F", "Out of the lap of the mountains they rush, eager, like two mares let loose and racing... like two bright mother cows licking their calves.", "wonder", sfx="twinkle", pause=1.2),
   b("B", "That is way more poetic than what I'd say about our lane.", "laugh", pause=0.8),
  ], cam=[[1.0, 0.5, 0.45], [1.08, 0.5, 0.55]]),
 shot("lane_flood", [
   b("F", "So what does Vishvamitra do? He doesn't build a bridge. He doesn't curse the rivers.", "thinking"),
   b("F", "He talks to them. He calls them sisters. He calls them mothers. He praises them.", "warm"),
   b("B", "Rizz. He used rizz on a river.", tts="[surprised]Rizz. [laugh]He used rizz on a river.", set={"baby": {"expr": "grin"}}),
   b("N", "Baba laughed so hard he had to put his tea down.", "laugh", set={"baba": {"expr": "laugh"}}, sfx="boing"),
   b("F", "Sort of! And the rivers answer, like Sarama and the Panis. We are going where Indra sent us. Why should we stop?", tts="[laugh]Sort of! [sure]And the rivers answer, like Sarama and the Panis. [tease]We are going where Indra sent us. Why should we stop?"),
   b("F", "Then Vishvamitra says the lovely part. Listen, sisters, to the singer. I have come from far away, with wagon and chariot.", tts="[warm]Then Vishvamitra says the lovely part. [mystery]Listen, sisters, to the singer. I have come from far away, with wagon and chariot.", set={"baba": {"expr": "soft"}}),
   b("F", "Bow down low. Be easy to cross. Stay below our axles.", "wonder", pause=1.0),
   b("B", "Below the axles. So the water's low enough for the wheels to roll through.", "thinking", set={"baby": {"expr": "think"}}),
  ], cast=WIN),
 shot("living", [
   b("M", "They did. And their reply is the loveliest verse in the hymn.", "warm", set={"ma": {"enter": True}}, sfx="pop"),
   b("M", "Your Grandpa used to say it on the ferry. The rivers say: We will listen to your words, singer. You came from far away, with wagon and chariot.", "mystery"),
   b("M", "And then they promise to bend down for him, like a mother bending to feed her child.", "wonder", pause=1.0),
   b("B", "Like a mother bending down. So the river isn't defeated. She CHOOSES to help.", tts="[thinking]Like a mother bending down. [surprised]So the river isn't defeated. [wonder]She chooses to help.", set={"baby": {"expr": "surprised"}}),
   b("M", "That's the secret. Vishvamitra didn't beat the river. He asked. He was patient. And the river was kind.", "warm", set={"ma": {"expr": "smile"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.95, "think"), "baba": c(0.75, 0.95, "smile", "glass"), "ma": c(0.52, 0.92, "soft", "tea", y=0.88, z=-1)}),
 shot("lane_flood", [
   b("N", "The rain had stopped. The cabbage was drifting slowly towards the main road.", "neutral", sfx="whoosh"),
   b("B", "Dear Lane. Sister Lane. Mother Lane. You are very beautiful. And very brown.", tts="[warm]Dear Lane. Sister Lane. Mother Lane. [tease]You are very beautiful. And very brown.", set={"baby": {"expr": "soft"}}),
   b("B", "I have come from far away. Well... from the fourth floor. Please be easy to cross. Stay below my ankles.", tts="[proud]I have come from far away. [small]Well... from the fourth floor. [warm]Please be easy to cross. Stay below my ankles."),
   b("dutta", "Who are you talking to, Baby?", "surprised", set={"dutta": {"enter": True}}, sfx="pop"),
   b("B", "Not you, Uncle! The lane!", tts="[surprised]Not you, Uncle! [laugh]The lane!", set={"baby": {"expr": "laugh"}}, pause=0.8),
  ], cast={"baby": c(0.32, 0.95, "smile"), "dutta": c(0.78, 0.7, "confused", y=0.9, z=-1)}),
 shot("lane_flood", [
   b("N", "At 7:50, the water was at the knee. At 8:05, the shin. At 8:15... the ankle.", "mystery", tts="At seven fifty, the water was at the knee. At eight oh five, the shin. At eight fifteen... the ankle.", sfx="twinkle", pause=0.8),
   b("B", "She bowed. I asked, and she BOWED.", tts="[whisper]She bowed. [excited]I asked, and she bowed!", set={"baby": {"expr": "happy"}}, hop=True),
   b("F", "Or the drains are working, and the city pumps started at six.", "tease", set={"baba": {"expr": "smug"}}),
   b("B", "Baba. Let me have this.", "whine", set={"baby": {"expr": "smug"}}),
   b("F", "Fine. The lane bowed.", "laugh", set={"baba": {"expr": "laugh"}}, pause=1.0),
  ], cast=WIN, music="fun"),
 shot("street_dawn", [
   b("N", "On the way home from the exam, she stopped.", "neutral"),
   b("N", "A heap of plastic bags, chip packets and bottles was blocking the drain. The water around it was still deep.", "disappointed", pause=0.8),
   b("B", "Baba... if Vishvamitra talked to the river like a mother...", "thinking", set={"baby": {"expr": "sad"}}),
   b("B", "then this is like throwing your packets at your mother.", "sad", pause=1.2),
   b("N", "Baba didn't say anything. He just nodded.", "warm", set={"baba": {"expr": "soft"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.95, "think"), "baba": c(0.73, 1.0, "sad")}),
 shot("stairs", [
   b("N", "That weekend, Baby, Tublu, Mishti and Bonny made a poster for the notice board.", "warm"),
   b("B", "The lane is our sister. Don't block her drains. Source: Rig Veda, Book 3, Hymn 33. Kind of.", tts="[proud]The lane is our sister. Don't block her drains. [sure]Source: Rig Veda, Book three, Hymn thirty-three. [tease]Kind of.", pause=1.2, set={"baby": {"expr": "smug"}}),
  ], cast={"baby": c(0.5, 0.95, "happy", "poster"), "tublu": c(0.16, 0.7, "confused", y=1.02, z=-1), "mishti": c(0.84, 0.66, "happy", y=1.02, z=-1), "bonny": c(0.66, 0.6, "happy", y=0.9, z=-2)}, music="fun"),
]
CARDS = [
 drop(),
 verse("RV 3.33.1", "Rig Veda · Mandala 3 · Sukta 33 · Rik 1 · rishi Vishvamitra", "प्र पर्वतानामुशती उपस्थाद्\nअश्वे इव विषिते हासमाने", "pra parvatānām uśatī upasthād\naśve iva viṣite hāsamāne", "Forth from the lap of the mountains, eager, like two mares let loose and racing..."),
 verse("RV 3.33.1", "Rig Veda 3.33.1 · second half", "गावेव शुभ्रे मातरा रिहाणे\nविपाट्छुतुद्री पयसा जवेते", "gāveva śubhre mātarā rihāṇe\nvipāṭ chutudrī payasā javete", "...like two bright mother cows licking their calves, the Vipash and the Shutudri rush on with their waters."),
 verse("RV 3.33.9", "Rig Veda 3.33.9 (Vishvamitra asks)", "ओ षु स्वसारः कारवे शृणोत\nययौ वो दूरादनसा रथेन", "o ṣu svasāraḥ kārave śṛṇota\nyayau vo dūrād anasā rathena", "Listen well, sisters, to the singer; he has come to you from far away with wagon and chariot."),
 verse("RV 3.33.9", "Rig Veda 3.33.9 · second half", "नि षू नमध्वं भवता सुपारा\nअधोअक्षाः सिन्धवः स्रोत्याभिः", "ni ṣū namadhvaṃ bhavatā supārā\nadhoakṣāḥ sindhavaḥ srotyābhiḥ", "Bow down low, be easy to cross; stay below our axles, rivers, with your streams."),
 verse("RV 3.33.10", "Rig Veda 3.33.10 (the rivers answer; Ma's)", "आ ते कारो शृणवामा वचांसि\nययाथ दूरादनसा रथेन", "ā te kāro śṛṇavāmā vacāṃsi\nyayātha dūrād anasā rathena", "We will listen to your words, singer; you came from far away with wagon and chariot."),
 text("Nugget", ["Vishvamitra didn't fight the river. He asked kindly, and the river chose to help.", "Talk to nature like family, and treat it like family too."]),
 text("Explore with Baby", ["Find the Beas and the Sutlej on a map of India. Where do they meet?", "After the next rain, walk your block. Which drains are blocked, and by what?", "Write a short letter to the river nearest you. What would you promise it?"]),
 text("Sources", ["Rig Veda 3.33.1, 9, 10 (Vishvamitra and the rivers). Second half of 3.33.10 paraphrased.", "Callbacks: The River Roll Call (S1 Ep 7), Sarama crossing the Rasa (S3 Ep 1), the cabbage (S1 Ep 2)."]),
 nxt("Next: The Battle of Ten Kings", "Season 3 · Ep 3"),
]
save("s3e02", "Talking to Rivers", S, CARDS)
