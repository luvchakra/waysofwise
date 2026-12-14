import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
os.environ.setdefault("BB_EXT", "s6e06")
from episodes.build.dsl import *
STEPS = {"baby": c(0.29, 0.95, "think", "s6e06_coin"), "baba": c(0.73, 1.0, "smile")}
S = [
 title_shot("s6e06_court", "Baba & Baby. Season 6: Everyday Magic", "Episode 6: Truth Alone Wins", "Episode six: Truth Alone Wins."),
 shot("s6e06_court", [
   b("N", "The fifteenth of August. Shanti Apartments smelled of marigolds and hot jalebis.", "warm"),
   b("dutta", "Wait. Your flag is standing on its head.", "tease", set={"dutta": {"enter": True}}),
   b("dutta", "Saffron always goes on top. My trick: the sun comes up first, so saffron goes up first.", "warm"),
   b("N", "One twin fixed his flag. The other twin turned his round too. Now his was upside down.", "laugh", set={"twins": {"expr": "confused"}}, sfx="boing", pause=0.6),
   b("dutta", "One, two, three!", "proud", set={"dutta": {"expr": "happy"}}, sfx="pop"),
   b("N", "The flag opened, and marigold petals rained down. Right onto Bhulu.", "wonder", sfx="twinkle", set={"bhulu": {"enter": True}}),
   b("N", "Everyone sang. Bhulu sneezed.", "laugh", sfx="boing", pause=1.0),
  ], cast={"baby": c(0.2, 0.86, "happy"), "twins": c(0.78, 0.7, "happy", y=1.0, z=1), "dutta": c(0.5, 0.86, "smile", y=0.9, z=-1), "bhulu": c(0.14, 0.6, y=1.0, z=1)}, music="fun"),
 shot("s6e06_court", [
   b("N", "Then the twins dropped their paper flags on the floor, and ran for the jalebis.", "tease", set={"twins": {"expr": "happy"}}),
   b("M", "Not on the ground. Our flag should never touch the ground, or the floor.", "warm", set={"ma": {"expr": "soft"}}),
   b("M", "And paper flags aren't thrown away after the celebration. Not here, not in the street. You take them home.", "sure"),
   b("twins", "And when they're old and torn?", "curious"),
   b("M", "A grown-up puts them away quietly, with respect. Not in the bin with the jalebi plates.", tts="[warm]A grown-up puts them away quietly, with respect. [tease]Not in the bin with the jalebi plates.", pause=1.0),
  ], cast={"baby": c(0.22, 0.86, "neutral"), "ma": c(0.73, 0.95, "smile", "s6e06_jalebi"), "twins": c(0.48, 0.7, "neutral", y=1.0, z=1)}),
 shot("s6e06_court", [
   b("B", "Baba. You said ask again on the fifteenth. Why are there lions on our money?", "curious"),
   b("F", "Four lions, back to back. But you only ever see three. The fourth one hides behind.", tts="[warm]Four lions, back to back. [mystery]But you only ever see three. [tease]The fourth one hides behind."),
   b("B", "Shy lion.", "tease", set={"baby": {"expr": "grin"}}, pause=0.6),
   b("M", "I've seen them at Sarnath, near Varanasi. Your Grandpa took me. Polished stone, so shiny you'd think it was metal.", "warm", set={"ma": {"enter": True}}),
  ], cast=dict(STEPS, ma=c(0.5, 0.86, "smile", y=0.9, z=-1))),
 shot("s6e06_sarnath", [
   b("M", "Emperor Ashoka put them on a pillar more than two thousand years ago.", "mystery", sfx="twinkle"),
   b("M", "And on the twenty-sixth of January, 1950, they became India's emblem.", "proud", pause=1.0),
  ], cam=[[1.0, 0.5, 0.5], [1.04, 0.5, 0.5]], cap_y=900, cap_box=True),
 shot("s6e06_coin", [
   b("B", "And the words underneath?", "curious"),
   b("F", "Satyameva Jayate. Truth alone wins.", tts="[mystery]Satyameva Jayate. [warm]Truth alone wins.", sfx="gong", pause=1.0),
   b("B", "Who said it first? Gandhi?", "curious"),
   b("F", "Much older. It's from the Mundaka Upanishad. Guess which Veda it belongs to.", tts="[sure]Much older. It's from the Mundaka Upanishad. [tease]Guess which Veda it belongs to."),
   b("B", "No way. Our Veda? The Atharva Veda?", "surprised"),
   b("F", "The very same.", "proud", pause=1.0),
  ], cam=[[1.0, 0.5, 0.5], [1.05, 0.5, 0.52]], cap_box=True),
 shot("s6e06_ashram", [
   b("F", "Long ago, Shaunaka went to the great teacher Angiras. In those days, you came to a teacher with firewood in your hands.", "mystery"),
   b("B", "Firewood? We bring a pencil box.", "surprised"),
   b("F", "Firewood said: I'm serious about learning.", "warm"),
   b("B", "Mrs Banerjee would prefer chocolate.", "tease", pause=0.6),
   b("F", "Shaunaka asked: what is the one thing that, if I know it, makes everything known? And in the answer comes this line.", "wonder", pause=0.6),
   b("F", "Truth alone wins, not falsehood. By truth, the path of the gods is laid out.", "mystery", sfx="gong", pause=1.2),
  ], cam=[[1.0, 0.5, 0.55], [1.08, 0.5, 0.6]]),
 shot("s6e06_court", [
   b("M", "On that path the wise ones walk, to where the greatest treasure of truth is kept.", "warm"),
   b("M", "In 1918, Madan Mohan Malaviya made those words famous across India. So they went under the lions.", "proud"),
   b("B", "So I've been carrying an Upanishad in my pocket. And spending it on chips.", tts="[wonder]So I've been carrying an Upanishad in my pocket. [tease]And spending it on chips.", set={"baby": {"expr": "surprised"}}, sfx="pop", pause=1.0),
  ], cast={"baby": c(0.27, 0.9, "think", "s6e06_coin"), "ma": c(0.73, 0.95, "smile")}),
 shot("s6e06_court_cricket", [
   b("N", "At eleven, cricket. Baby was on twenty-two.", "tease"),
   b("rohan", "Last ball. Ready?", "tease"),
   b("N", "Baby swung with everything she had. High. Far. It went...", "excited", set={"baby": {"expr": "grin"}}, pause=0.4),
   b("N", "Crash!", "shocked", sfx="scream", fx={"swap_bg": "s6e06_court_broken"}, set={"baby": {"expr": "shock"}, "rohan": {"expr": "shock"}, "twins": {"expr": "shock"}}, pause=1.2),
   b("N", "Straight through Mr Dutta's window. The twins ran.", "surprised", set={"twins": None}, sfx="whoosh"),
   b("rohan", "Nobody saw. We say it was the next building. Or... Bhulu.", tts="[whisper]Nobody saw. [sure]We say it was the next building. [tease]Or... Bhulu.", set={"bhulu": {"enter": True, "x": 0.5, "y": 1.0, "s": 0.55, "expr": "neutral"}}),
   b("N", "Bhulu, ball in mouth, looked deeply offended. Framed again!", "laugh", sfx="boing", pause=1.0),
  ], cast={"baby": c(0.29, 0.95, "happy", "bat"), "rohan": c(0.73, 0.95, "happy", "ball"), "twins": c(0.5, 0.7, "happy", y=0.95, z=-1)}, music="fun"),
 shot("s6e06_court_broken", [
   b("N", "Baby crouched behind the water pump. Hiding at the back, like the fourth lion.", "small", set={"baby": {"expr": "think"}}),
   b("N", "She felt the coin in her pocket, and thought of Satyakama, who told the truth even when it was hard.", "warm", pause=0.6),
   b("B", "Truth alone wins.", "small"),
   b("rohan", "What?", "curious"),
   b("B", "Nothing. It's on the coin.", "sure", set={"baby": {"expr": "smile"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.95, "sad"), "rohan": c(0.73, 0.95, "scared")}, music="mystic"),
 shot("s6e06_room", [
   b("B", "Mister Dutta. It was me. I'm really sorry. I'll pay. I have two hundred rupees. Well... a hundred and eighty.", tts="[small]Mister Dutta. It was me. [sad]I'm really sorry. [sure]I'll pay. I have two hundred rupees. [small]Well... a hundred and eighty.", set={"baby": {"enter": True}}),
   b("N", "His moustache twitched.", "mystery", pause=0.6),
   b("dutta", "I saw the whole thing from the Sens' balcony. Beautiful shot, by the way.", tts="[sure]I saw the whole thing from the Sens' balcony. [laugh]Beautiful shot, by the way.", set={"dutta": {"expr": "smile"}}),
   b("dutta", "I was waiting to see who would knock. You knocked. Truth alone wins. But truth also pays for half the glass.", tts="[warm]I was waiting to see who would knock. You knocked. [sure]Truth alone wins. [tease]But truth also pays for half the glass."),
   b("dutta", "And you water my tulsi for a week. And Bhulu gets a biscuit, for being falsely accused.", tts="[tease]And you water my holy basil for a week. [laugh]And Bhulu gets a biscuit, for being falsely accused.", set={"dutta": {"expr": "happy"}}),
   b("N", "Baby nodded so hard her paper cap fell off.", "laugh", set={"baby": {"expr": "happy"}}, sfx="pop", pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "scared"), "dutta": c(0.73, 1.0, "neutral")}),
 shot("s6e06_roof", [
   b("B", "Truth alone wins. But I'm down ninety rupees.", tts="[sure]Truth alone wins. [disappointed]But I'm down ninety rupees."),
   b("F", "What did you win?", "warm"),
   b("B", "Mr Dutta still smiles at me. Bhulu got a biscuit. And I don't have to remember who I told what.", tts="[thinking]Mr Dutta still smiles at me. [proud]Bhulu got a biscuit. [tease]And I don't have to remember who I told what.", set={"baby": {"expr": "smug"}}),
   b("M", "Your Grandpa used to say: a lie needs a very good memory. The truth needs none.", "warm", set={"ma": {"enter": True}}, pause=0.8),
   b("B", "Today I was the shy lion. Then I came out to the front.", tts="[small]Today I was the shy lion. [proud]Then I came out to the front.", set={"baby": {"expr": "grin"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.95, "smile", "s6e06_coin"), "baba": c(0.73, 1.0, "smile"), "ma": c(0.52, 0.86, "soft", y=0.86, z=-1)}),
 shot("s6e06_roof", [
   b("N", "On the clothes line, two little birds sat side by side. One pecked a crumb. The other just watched.", "wonder", sfx="twinkle"),
   b("M", "Remember the verse I told you one Christmas? Two birds on one tree? It comes back, in this same Upanishad.", tts="[mystery]Remember the verse I told you one Christmas? Two birds on one tree? [tease]It comes back, in this same Upanishad."),
   b("M", "Tomorrow, the lake. Five o'clock.", "sure"),
   b("B", "Five in the morning? Is that even a real time?", "shocked", set={"baby": {"expr": "shock"}}),
   b("M", "Put it in your budget.", "laugh", set={"ma": {"expr": "laugh"}}, pause=1.4),
  ], cast={"baby": c(0.29, 0.95, "smile"), "baba": c(0.73, 1.0, "smile"), "ma": c(0.52, 0.86, "soft", y=0.86, z=-1)}, music="fun"),
]
CARDS = [
 drop(),
 verse("Mundaka 3.1.6", "Mundaka Upanishad 3.1.6 · first half", "सत्यमेव जयते नानृतं\nसत्येन पन्था विततो देवयानः", "satyam eva jayate nānṛtaṃ\nsatyena panthā vitato devayānaḥ", "Truth alone wins, not falsehood. By truth the path of the gods is laid out."),
 verse("Mundaka 3.1.6", "Mundaka Upanishad 3.1.6 · second half (Ma's)", "येनाक्रमन्त्यृषयो ह्याप्तकामा\nयत्र तत् सत्यस्य परमं निधानम्", "yenākramanty ṛṣayo hy āptakāmā\nyatra tat satyasya paramaṃ nidhānam", "On it the sages, their wishes fulfilled, go to where the highest treasure of truth is kept."),
 text("Nugget", ["Every coin in India carries a line from an Upanishad of the Atharva Veda: Truth alone wins.", "Sometimes it costs ninety rupees. It's still worth it."]),
 text("Explore with Baby", ["Find the lions on a coin. How many can you see? Can you read सत्यमेव जयते?", "Flag check on 15 August: saffron on top? Nothing touching the ground? Paper flags taken home, not left on the street?", "Truth jar: a coin goes in each time someone owns up. Spend it together."]),
 text("Sources", ["Mundaka Upanishad 3.1.6; 1.1.3 and 1.2.12 (paraphrase). State Emblem adopted 26 Jan 1950 from Ashoka's Lion Capital, Sarnath. Malaviya, 1918.", "Flag Code of India 2002 (MHA FAQ, 2022). Callback: The Boy Who Told the Truth (S4 Ep 4)."]),
 nxt("Next: Two Birds, One Tree", "Season 6 · Ep 7"),
]
save("s6e06", "Truth Alone Wins", S, CARDS)
