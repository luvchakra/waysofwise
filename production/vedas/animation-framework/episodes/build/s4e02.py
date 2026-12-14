import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
ROOM = {"shuktara": c(0.72, 0.95, "smile", "harmonium"), "baby": c(0.27, 0.9, "scared"), "mishti": c(0.5, 0.62, "happy", y=0.92, z=-2)}
S = [
 title_shot("musicroom", "Baba & Baby. Season 4: The Song Book", "Episode 2: Where Music Was Born", "Episode two: Where Music Was Born."),
 shot("musicroom", [
   b("N", "Baby had one rule about singing. She didn't.", "tease", sfx="sting"),
   b("B", "I can't. I'm tone deaf. When I sing happy birthday, the cake gets scared.", tts="[whine]I can't. I'm tone deaf. [tease]When I sing happy birthday, the cake gets scared."),
   b("shuktara", "Nobody is tone deaf. Some people just haven't been introduced to their voice yet. Sit.", tts="[warm]Nobody is tone deaf. [sure]Some people just haven't been introduced to their voice yet. [tease]Sit.", set={"shuktara": {"expr": "smug"}}),
   b("N", "Shuktara-di was about sixty, with big glasses, a sari printed with music notes, and a harmonium older than Shanti Apartments.", "warm"),
   b("N", "She pressed one key. A long, warm note filled the room.", "wonder", sfx="gong", pause=0.6),
   b("shuktara", "Sa. Everyone, sing Sa.", "sure"),
   b("N", "Baby's Sa came out somewhere between a cough... and a goat.", "laugh", set={"baby": {"expr": "wail"}}, sfx="boing", pause=0.6),
   b("shuktara", "Good. Now, Re.", "sure", pause=1.0),
  ], cast=ROOM),
 shot("musicroom", [
   b("N", "Half an hour of Sa Re Ga Ma Pa Dha Ni Sa later, Baby's Sa sounded slightly less like a goat.", "tease", sfx="twinkle"),
   b("B", "Baba. Who even invented Sa Re Ga Ma? Who decided there are seven notes?", "curious", set={"baby": {"expr": "think"}}),
   b("F", "Ask Shuktara-di. She knows more than me.", "warm", set={"baba": {"enter": True}}),
   b("shuktara", "A big question. Do you want the tradition's answer?", "tease"),
   b("B", "Always.", "sure"),
   b("shuktara", "Then it starts with the Vedas. Mishti told me you learned about the Sama Veda last week. The song book.", "warm"),
   b("B", "Same lyrics, new beat.", "proud"),
   b("shuktara", "The old books on sound, like the Naradiya Shiksha, connect the notes of music to the notes of Sama chanting. Over time, those became our seven. Sa, Re, Ga, Ma, Pa, Dha, Ni.", "mystery"),
   b("shuktara", "So every Sa you sing today has a great-great-great-grandparent in the Sama Veda.", "warm", pause=0.8),
   b("N", "Baby looked at the harmonium with new respect.", "wonder", set={"baby": {"expr": "surprised"}}, pause=0.8),
  ], cast=dict(ROOM, baba=c(0.5, 0.88, "smile", y=0.88, z=-1))),
 shot("musicroom", [
   b("shuktara", "And there's an even bigger story. Where theatre, dance and music came from. It's in the oldest book on the performing arts we have. The Natyashastra, by the sage Bharata.", "mystery"),
   b("F", "A two-thousand-year-old guide to acting.", "tease", set={"baba": {"enter": True}}),
   b("shuktara", "In the first chapter, the gods go to Brahma and say: the Vedas are wonderful, but not everyone can study them. Make us something everyone can enjoy. Something to see, and to hear.", "warm"),
   b("shuktara", "So Brahma makes a fifth Veda. The Natya Veda, the Veda of drama. And he takes one thing from each of the four Vedas.", "mystery", pause=0.8),
  ], cast=dict(ROOM, baba=c(0.5, 0.88, "smile", y=0.88, z=-1))),
 shot("natya", [
   b("shuktara", "He took words to recite from the Rig Veda. Song from the Sama Veda. Acting from the Yajur Veda. And from the Atharva Veda, he took the feelings. The rasas.", "wonder", sfx="twinkle", pause=1.4),
   b("B", "So every film... every play... every song...", "wonder"),
   b("shuktara", "Is a little bit of all four Vedas. Words from the Rig. Music from the Sama. Action from the Yajur. Feeling from the Atharva.", "proud", pause=1.0),
   b("tublu", "Wait. What's the Atharva Veda? We haven't done that one yet.", "curious"),
   b("B", "Season 6. I mean... later.", tts="[sure]Season six. [small]I mean... later.", sfx="pop", pause=0.8),
  ], cam=[[1.0, 0.5, 0.45], [1.08, 0.5, 0.55]]),
 shot("musicroom", [
   b("M", "And do you know what Krishna says about the Sama Veda?", "tease", set={"ma": {"enter": True}}, sfx="pop"),
   b("B", "Krishna talks about the Sama Veda?", "surprised", set={"baby": {"expr": "surprised"}}),
   b("M", "In the Bhagavad Gita, chapter 10, Krishna tells Arjuna: I am the best of everything. Among mountains, I am the Himalaya.", "warm"),
   b("M", "And he says: Among the Vedas, I am the Sama Veda. Among the gods, I am Indra.", "mystery", sfx="gong", pause=1.0),
   b("mishti", "Why the Sama Veda? Why not the Rig? It's the oldest.", "curious"),
   b("M", "Your Grandpa used to say: because a song reaches places that words can't. The same words, sung, go straight to your heart.", "warm", set={"ma": {"expr": "soft"}}),
   b("shuktara", "Your mother is right. That's why we sing.", "warm", pause=1.0),
  ], cast={"baby": c(0.27, 0.9, "think"), "ma": c(0.73, 0.95, "smile"), "shuktara": c(0.5, 0.85, "soft", y=0.9, z=-1)}),
 shot("musicroom", [
   b("N", "At the end of the class, everyone sang one line of a Tagore song, one at a time. Then it was Baby's turn.", "neutral"),
   b("N", "She thought about the Sama singers, three thousand years ago, stretching their vowels. She thought about a song reaching places that words can't. And she sang.", "wonder", set={"baby": {"expr": "sleepy"}}),
   hold(3.5),
   b("N", "It wasn't perfect. It wobbled in the middle. But it was definitely a song. And not a goat.", "laugh", set={"baby": {"expr": "happy"}}, sfx="twinkle"),
   b("shuktara", "There. Introduced.", "proud", set={"shuktara": {"expr": "happy"}}, pause=1.0),
  ], cast=ROOM),
 shot("street_dawn", [
   b("N", "On the walk home, Baby was humming.", "warm"),
   b("B", "Baba, I don't think I'm tone deaf. I think I was just doing the Rig Veda version. Now I'm doing the Sama Veda version.", "proud", set={"baby": {"expr": "smug"}}),
   b("F", "That is the most Baby explanation possible.", "laugh", set={"baba": {"expr": "laugh"}}, sfx="pop", pause=1.2),
  ], cast={"baby": c(0.29, 0.95, "happy"), "baba": c(0.73, 1.0, "smile")}, music="fun"),
]
CARDS = [
 drop(),
 verse("Natyashastra 1.17", "Natyashastra 1.17 · Bharata", "जग्राह पाठ्यमृग्वेदात्\nसामभ्यो गीतमेव च", "jagrāha pāṭhyam ṛgvedāt\nsāmabhyo gītam eva ca", "He took recitation from the Rig Veda, and song from the Sama;"),
 verse("Natyashastra 1.17", "Natyashastra 1.17 · second half", "यजुर्वेदादभिनयान्\nरसानाथर्वणादपि", "yajurvedād abhinayān\nrasān ātharvaṇād api", "acting from the Yajur Veda, and emotion (rasa) from the Atharva."),
 verse("Gita 10.22", "Bhagavad Gita 10.22 · first half (Ma's)", "वेदानां सामवेदोऽस्मि\nदेवानामस्मि वासवः", "vedānāṃ sāmavedo 'smi\ndevānām asmi vāsavaḥ", "Among the Vedas I am the Sama Veda; among the gods I am Indra."),
 text("Nugget", ["Words from the Rig, song from the Sama, action from the Yajur, feeling from the Atharva.", "Every song and every story has all four Vedas inside it."]),
 text("Explore with Baby", ["Sing Sa Re Ga Ma Pa Dha Ni Sa, up and down, with someone who knows music.", "Pick a film. Find its words, music, acting and feelings.", "Sing one line of any song to your family. Your voice just needs an introduction."]),
 text("Sources", ["Natyashastra 1.17 (Bharata); Bhagavad Gita 10.22. Naradiya Shiksha links Sama notes with the seven notes (paraphrase).", "Callbacks: Same Lyrics, New Beat (S4 Ep 1), Shiksha (S2 Ep 7)."]),
 nxt("Next: The Dogs Who Sang for Food", "Season 4 · Ep 3"),
]
save("s4e02", "Where Music Was Born", S, CARDS)
