import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
CROWD = {"baby": c(0.27, 0.9, "happy"), "baba": c(0.73, 1.0, "smile", "phone_rec"), "ma": c(0.5, 0.86, "smile", "s6e06_jalebi", y=0.9, z=-1)}
STEPS = {"baby": c(0.29, 0.95, "think", "s6e06_coin"), "baba": c(0.73, 1.0, "smile")}
S = [
 title_shot("s6e06_court", "Baba & Baby. Season 6: Everyday Magic", "Episode 6: Truth Alone Wins", "Episode six: Truth Alone Wins."),
 shot("s6e06_court", [
   b("N", "The fifteenth of August, eight in the morning. Shanti Apartments smelled of marigolds and hot jalebis.", "warm"),
   b("dutta", "Everyone ready? One, two, three!", "proud", set={"dutta": {"enter": True}}, sfx="pop"),
   b("N", "Mr Dutta pulled the string. The flag opened, and marigold petals rained down. Right onto Bhulu.", "wonder", sfx="twinkle", set={"bhulu": {"enter": True}}),
   b("N", "Everyone clapped. Everyone sang. Bhulu sneezed.", "laugh", sfx="boing", pause=1.0),
  ], cast=dict(CROWD, dutta=c(0.5, 0.86, "happy", y=0.9, z=-1), bhulu=c(0.14, 0.6, y=1.0, z=1)), music="fun"),
 shot("s6e06_court", [
   b("B", "Baba. It's the fifteenth of August. You said ask you again. Why are there lions on our money?", "curious"),
   b("F", "Four lions, standing back to back. But you can only ever see three. The fourth one is hiding behind.", tts="[warm]Four lions, standing back to back. [mystery]But you can only ever see three. [tease]The fourth one is hiding behind."),
   b("B", "Shy lion.", "tease", set={"baby": {"expr": "grin"}}, pause=0.6),
   b("F", "Ma has actually seen them.", "warm"),
   b("M", "In the museum at Sarnath, near Varanasi. Your Grandpa took me. The real lions are polished stone, so shiny you'd think they were metal.", "warm", set={"ma": {"enter": True}}),
  ], cast=dict(STEPS, ma=c(0.5, 0.86, "smile", y=0.9, z=-1))),
 shot("s6e06_sarnath", [
   b("M", "Emperor Ashoka put them on top of a tall pillar, more than two thousand years ago.", "mystery", sfx="twinkle"),
   b("M", "And on the twenty-sixth of January, 1950, the day India's Constitution began, those lions became the emblem of India.", "proud", pause=1.0),
  ], cam=[[1.0, 0.5, 0.5], [1.04, 0.5, 0.5]], cap_y=900, cap_box=True),
 shot("s6e06_coin", [
   b("B", "Okay, that's aura. But what are the words underneath?", "curious"),
   b("F", "Satyameva Jayate. Truth alone wins.", tts="[mystery]Satyameva Jayate. [warm]Truth alone wins.", sfx="gong", pause=1.0),
   b("B", "Who said it first? Gandhi?", "curious"),
   b("F", "Much older. It's from the Mundaka Upanishad. And guess which Veda the Mundaka Upanishad belongs to.", tts="[sure]Much older. It's from the Mundaka Upanishad. [tease]And guess which Veda the Mundaka Upanishad belongs to."),
   b("B", "No way. Our Veda? The Atharva Veda? The home and health one?", "surprised"),
   b("F", "The very same.", "proud", pause=1.0),
  ], cam=[[1.0, 0.5, 0.5], [1.05, 0.5, 0.52]], cap_box=True),
 shot("s6e06_ashram", [
   b("F", "Long ago, a householder called Shaunaka went to a great teacher called Angiras, firewood in his hands, with one huge question.", "mystery"),
   b("F", "Sir, what is the one thing that, if I know it, makes everything else known?", "wonder", pause=0.8),
   b("B", "Big question for breakfast.", "tease"),
   b("F", "The whole Upanishad is the answer. And in the middle of it comes this line. Truth alone wins, not falsehood. By truth, the path of the gods is laid out.", tts="[warm]The whole Upanishad is the answer. And in the middle of it comes this line. [mystery]Truth alone wins, not falsehood. By truth, the path of the gods is laid out.", sfx="gong", pause=1.2),
  ], cam=[[1.0, 0.5, 0.55], [1.08, 0.5, 0.6]]),
 shot("s6e06_court", [
   b("M", "And the rest goes: on that path the wise ones walk, their wishes all fulfilled, to where the greatest treasure of truth is kept.", "warm"),
   b("M", "In 1918, Madan Mohan Malaviya made those first words famous all over India. So when India got its emblem, they went right under the lions.", "proud"),
   b("B", "So I've been carrying an Upanishad around in my pocket. And spending it on chips.", tts="[wonder]So I've been carrying an Upanishad around in my pocket. [tease]And spending it on chips.", set={"baby": {"expr": "surprised"}}, sfx="pop", pause=1.0),
  ], cast={"baby": c(0.27, 0.9, "think", "s6e06_coin"), "ma": c(0.73, 0.95, "smile")}),
 shot("s6e06_court_cricket", [
   b("N", "At eleven, there was cricket. Baby and Rohan against the Ghosh twins. Baby was on twenty-two.", "tease"),
   b("rohan", "Last ball. Ready?", "tease"),
   b("N", "Baby swung with everything she had. It was the best shot of her life. It went high. It went far. It went...", "excited", set={"baby": {"expr": "grin"}}, pause=0.4),
   b("N", "Crash!", "shocked", sfx="scream", fx={"swap_bg": "s6e06_court_broken"}, set={"baby": {"expr": "shock"}, "rohan": {"expr": "shock"}, "twins": {"expr": "shock"}}, pause=1.2),
   b("N", "Straight through Mr Dutta's window. The twins ran. Rohan grabbed Baby's arm.", "surprised", set={"twins": None}, sfx="whoosh"),
   b("rohan", "Nobody saw. Mr Dutta's upstairs. We say it was a ball from the next building. Or... Bhulu.", tts="[whisper]Nobody saw. Mr Dutta's upstairs. [sure]We say it was a ball from the next building. [tease]Or... Bhulu.", set={"bhulu": {"enter": True, "x": 0.5, "y": 1.0, "s": 0.55, "expr": "neutral"}}),
   b("N", "Bhulu, who had the ball in his mouth, looked deeply offended.", "laugh", sfx="boing", pause=1.0),
  ], cast={"baby": c(0.29, 0.95, "happy", "bat"), "rohan": c(0.73, 0.95, "happy", "ball"), "twins": c(0.5, 0.7, "happy", y=0.95, z=-1)}, music="fun"),
 shot("s6e06_court_broken", [
   b("N", "Baby didn't say anything. The coin was in her pocket. She could feel its edge under her thumb.", "small", set={"baby": {"expr": "think"}}),
   b("N", "She thought about Satyakama, the boy who told his teacher the whole truth about his family, even though it was hard. And the teacher took him in because of it.", "warm", pause=0.6),
   b("B", "Truth alone wins.", "small"),
   b("rohan", "What?", "curious"),
   b("B", "Nothing. It's on the coin.", "sure", set={"baby": {"expr": "smile"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.95, "sad"), "rohan": c(0.73, 0.95, "scared")}, music="mystic"),
 shot("s6e06_room", [
   b("B", "Mister Dutta. It was me. I hit it. I'm really sorry. I'll pay for it. I have two hundred rupees. Well... a hundred and eighty.", tts="[small]Mister Dutta. It was me. I hit it. [sad]I'm really sorry. [sure]I'll pay for it. I have two hundred rupees. [small]Well... a hundred and eighty.", set={"baby": {"enter": True}}),
   b("N", "Mr Dutta looked at her for a long moment. Then his moustache twitched.", "mystery", pause=0.6),
   b("dutta", "I was on the Sens' balcony. I saw the whole thing. A beautiful shot, by the way.", tts="[sure]I was on the Sens' balcony. I saw the whole thing. [laugh]A beautiful shot, by the way.", set={"dutta": {"expr": "smile"}}),
   b("B", "You saw?", "surprised", set={"baby": {"expr": "surprised"}}),
   b("dutta", "I was waiting to see who would knock. You knocked. Satyameva Jayate. Truth alone wins. But truth also pays for half the glass.", tts="[warm]I was waiting to see who would knock. You knocked. [sure]Satyameva Jayate. Truth alone wins. [tease]But truth also pays for half the glass."),
   b("dutta", "And you water my tulsi for a week. The plant doctor knows how.", tts="[tease]And you water my holy basil for a week. [warm]The plant doctor knows how.", set={"dutta": {"expr": "happy"}}),
   b("N", "Baby nodded so hard her paper cap fell off.", "laugh", set={"baby": {"expr": "happy"}}, sfx="pop", pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "scared"), "dutta": c(0.73, 1.0, "neutral")}),
 shot("s6e06_roof", [
   b("B", "Truth alone wins. But I'm down ninety rupees.", tts="[sure]Truth alone wins. [disappointed]But I'm down ninety rupees."),
   b("F", "You lost ninety rupees. What did you win?", "warm"),
   b("B", "Mr Dutta still smiles at me. Rohan says I'm weirdly brave. And I don't have to remember who I told what.", tts="[thinking]Mr Dutta still smiles at me. [proud]Rohan says I'm weirdly brave. [tease]And I don't have to remember who I told what.", set={"baby": {"expr": "smug"}}),
   b("M", "Your Grandpa used to say: a lie needs a very good memory. The truth needs no memory at all.", "warm", set={"ma": {"enter": True}}, pause=1.0),
   b("N", "On the clothes line, two little birds sat side by side. One pecked at a crumb. The other just watched.", "wonder", sfx="twinkle"),
   b("M", "Do you remember the verse I told you on Park Street, years ago? About two birds on one tree?", "mystery"),
   b("M", "It's coming back. In an Upanishad.", "tease", set={"baby": {"expr": "surprised"}}, pause=1.4),
  ], cast={"baby": c(0.29, 0.95, "smile"), "baba": c(0.73, 1.0, "smile"), "ma": c(0.52, 0.86, "soft", y=0.86, z=-1)}),
]
CARDS = [
 drop(),
 verse("Mundaka 3.1.6", "Mundaka Upanishad 3.1.6 · first half", "सत्यमेव जयते नानृतं\nसत्येन पन्था विततो देवयानः", "satyam eva jayate nānṛtaṃ\nsatyena panthā vitato devayānaḥ", "Truth alone wins, not falsehood. By truth the path of the gods is laid out."),
 verse("Mundaka 3.1.6", "Mundaka Upanishad 3.1.6 · second half (Ma's)", "येनाक्रमन्त्यृषयो ह्याप्तकामा\nयत्र तत् सत्यस्य परमं निधानम्", "yenākramanty ṛṣayo hy āptakāmā\nyatra tat satyasya paramaṃ nidhānam", "On it the sages, their wishes fulfilled, go to where the highest treasure of truth is kept."),
 text("Nugget", ["Every coin in India carries a line from an Upanishad of the Atharva Veda: Truth alone wins.", "Sometimes it costs ninety rupees. It's still worth it."]),
 text("Explore with Baby", ["Find the lions on a coin. How many can you see? Can you read सत्यमेव जयते?", "Truth jar: a coin goes in each time someone owns up. Spend it together.", "Write a four-word motto for your family."]),
 text("Sources", ["Mundaka Upanishad 3.1.6; 1.1.3 (Shaunaka's question, paraphrase). State Emblem adopted 26 Jan 1950 from Ashoka's Lion Capital, Sarnath. Malaviya, 1918.", "Callback: The Boy Who Told the Truth (S4 Ep 4)."]),
 nxt("Next: Two Birds, One Tree", "Season 6 · Ep 7"),
]
save("s6e06", "Truth Alone Wins", S, CARDS)
