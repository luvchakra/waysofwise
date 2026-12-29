import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
# Rewrite 2026-12-14 (the founder: more humour, one real-life useful bit). Running gags: Baby's goat-Sa ("Good."), Baba "carrying
# the snacks" (the box empties; payoff "On the inside."). Physical: Tublu leans on the harmonium (HONK, "Ni. Slightly flat.").
# Ancient-modern: Brahma's fifth Veda = "the first streaming platform, rated U". Useful bit: Sa Re Ga = Do Re Mi, Do Re Mi
# came from a hymn (Guido of Arezzo), find your own Sa, white keys from C.
ROOM = {"shuktara": c(0.72, 0.95, "smile", "harmonium"), "baby": c(0.27, 0.9, "scared"), "mishti": c(0.5, 0.62, "happy", y=0.92, z=-2)}
ROOM2 = {"shuktara": c(0.74, 0.95, "smile", "harmonium"), "baby": c(0.25, 0.9, "think"), "baba": c(0.5, 0.88, "smile", "box", y=0.88, z=-1),
         "bonny": c(0.38, 0.6, "happy", y=0.96, z=-2), "tublu": c(0.62, 0.62, "grin", y=0.96, z=-2)}
S = [
 title_shot("musicroom", "Baba & Baby. Season 4: The Song Book", "Episode 2: Where Music Was Born", "Episode two: Where Music Was Born."),
 shot("musicroom", [
   b("N", "Baby had one rule about singing. She didn't.", "tease", sfx="sting"),
   b("B", "I can't. I'm tone deaf. When I sing happy birthday, the cake gets scared.", tts="[whine]I can't. I'm tone deaf. [tease]When I sing happy birthday, the cake gets scared."),
   b("shuktara", "Nobody is tone deaf. Some people just haven't been introduced to their voice yet. Sit.", tts="[warm]Nobody is tone deaf. [sure]Some people just haven't been introduced to their voice yet. [tease]Sit.", set={"shuktara": {"expr": "smug"}}),
   b("N", "Baba came too. To carry the snacks. He held the box very protectively.", "tease", set={"baba": {"enter": True}}),
   b("shuktara", "Sa. Everyone, sing Sa.", "sure", sfx="gong"),
   b("N", "Baby's Sa came out somewhere between a cough... and a goat.", "laugh", set={"baby": {"expr": "wail"}}, sfx="boing", pause=0.4),
   b("shuktara", "Good. Now, Re.", "sure", pause=0.4),
   b("N", "Her Re came out like a slightly more confident goat.", "laugh", set={"baby": {"expr": "confused"}}, sfx="boing"),
   b("shuktara", "Good.", "sure", pause=0.8),
  ], cast=dict(ROOM, baba=c(0.5, 0.88, "smile", "box", y=0.88, z=-1))),
 shot("musicroom", [
   b("B", "Who even invented Sa Re Ga Ma? Who decided there are seven notes?", "curious", set={"baby": {"expr": "think"}}),
   b("N", "Baba was chewing. The snack box was already lighter.", "tease", set={"baba": {"expr": "smug"}}),
   b("shuktara", "The tradition says it starts with the Sama Veda. The old books on sound link the notes of music to the notes of Sama chanting.", "mystery"),
   b("shuktara", "Each note has a long name, and we sing the first bit. Sa, Re, Ga, Ma, Pa, Dha, Ni. So every Sa you sing has a great-great-grandparent in the Sama Veda.", "warm"),
   b("bonny", "But that's just do re mi! Our piano teacher sings do, re, mi, fa, so, la, ti, do.", "surprised", set={"bonny": {"expr": "surprised"}}),
   b("shuktara", "Same ladder, different names. Sa is Do. Ga is Mi. Pa is Sol. And do re mi was born in a prayer-song too.", "tease", pause=0.6),
   b("shuktara", "A thousand years ago in Italy, a monk called Guido taught boys to sing with a hymn where every line starts one note higher. He named the notes after the lines. Ut, re, mi, fa, sol, la.", "mystery"),
   b("tublu", "Ut?", tts="[confused]Ut?"),
   b("shuktara", "Nobody liked ut. Too hard to sing. So later it became do.", "laugh"),
   b("B", "So both sets of notes came out of prayer-songs!", "wonder", set={"baby": {"expr": "surprised"}}, sfx="twinkle", pause=0.6),
  ], cast=ROOM2),
 shot("musicroom", [
   b("shuktara", "And the most useful thing of all. Your Sa is not a fixed note. You choose it. Hum something easy. Not too high, not too low. That is your Sa.", "warm"),
   b("shuktara", "Once you choose it, Sa and Pa never move. And if this white key is Sa, the seven pure notes are just the seven white keys. Any keyboard. Try it at home.", "sure"),
   b("B", "So I've been singing somebody else's Sa. That's why I sound like a goat. It's not my size!", "surprised", set={"baby": {"expr": "shock"}}),
   b("shuktara", "Exactly right.", "proud", set={"shuktara": {"expr": "happy"}}, pause=0.4),
   b("N", "Tublu leaned on the harmonium to see better. A bit too far.", "tease", set={"tublu": {"expr": "scared"}}),
   b("N", "HOOOONNNK!", "shocked", silent=True, sfx="sting", set={"baby": {"expr": "shock"}, "bonny": {"expr": "shock"}, "tublu": {"expr": "shock"}}, pause=0.2),
   b("shuktara", "Ni. Slightly flat. Good.", "sure", set={"shuktara": {"expr": "smug"}}, pause=0.8),
  ], cast=ROOM2),
 shot("natya", [
   b("shuktara", "And the bigger story is in the Natyashastra, the oldest book on the performing arts. The gods asked Brahma: make us something everyone can enjoy. Something to see, and to hear.", "mystery"),
   b("B", "Basically the first streaming platform. Rated U.", "tease"),
   b("shuktara", "So Brahma made a fifth Veda, of drama. He took words to recite from the Rig Veda. Song from the Sama. Acting from the Yajur. And from the Atharva, the feelings.", "wonder", sfx="twinkle", pause=0.8),
   b("tublu", "Wait. What's the Atharva Veda? We haven't done that one yet.", "curious"),
   b("B", "Season 6. I mean... later.", tts="[sure]Season six. [small]I mean... later.", sfx="pop", pause=0.8),
  ], cam=[[1.0, 0.5, 0.45], [1.08, 0.5, 0.55]]),
 shot("musicroom", [
   b("M", "And do you know what Krishna says about the Sama Veda? In the Gita, chapter 10, he says: Among the Vedas, I am the Sama Veda. Among the gods, I am Indra.", "mystery", set={"ma": {"enter": True}}, sfx="gong"),
   b("mishti", "Why the Sama? Why not the Rig? It's the oldest.", "curious"),
   b("M", "Your Grandpa used to say: because a song reaches places that words can't.", "warm", set={"ma": {"expr": "soft"}}),
   b("shuktara", "Your mother is right. That's why we sing.", "warm", pause=0.8),
  ], cast={"baby": c(0.27, 0.9, "think"), "ma": c(0.73, 0.95, "smile"), "shuktara": c(0.5, 0.85, "soft", y=0.9, z=-1), "mishti": c(0.38, 0.62, "happy", y=0.96, z=-2)}),
 shot("musicroom", [
   b("N", "At the end, it was Baby's turn to sing one line. First, she hummed quietly, until she found the note her voice liked best. Her Sa. Then she sang.", "wonder", set={"baby": {"expr": "sleepy"}}),
   hold(3.0),
   b("N", "It wobbled in the middle. But it was definitely a song. And definitely not a goat.", "laugh", set={"baby": {"expr": "happy"}}, sfx="twinkle"),
   b("shuktara", "There. Introduced.", "proud", set={"shuktara": {"expr": "happy"}}, pause=0.6),
   b("N", "Then she opened the snack box. It was completely empty.", "tease", set={"shuktara": {"expr": "surprised"}}, sfx="sting"),
   b("shuktara", "You came to carry the snacks.", "sure"),
   b("F", "I did carry them. On the inside.", "proud", set={"baba": {"expr": "smug"}}, sfx="boing", pause=1.0),
  ], cast=dict(ROOM, baba=c(0.5, 0.88, "smile", "box", y=0.88, z=-1))),
 shot("street_dawn", [
   b("B", "Baba, I'm not tone deaf. I was doing the Rig Veda version, in somebody else's Sa. Now I'm doing the Sama Veda version. In mine.", "proud", set={"baby": {"expr": "smug"}}),
   b("F", "That is the most Baby explanation possible.", "laugh", set={"baba": {"expr": "laugh"}}),
   b("B", "Next week is the door-to-door visits. Sweets at every flat. And Tublu says we'll sing slowly.", "tease"),
   b("F", "Tublu said that?", tts="[surprised]Tublu said that?", sfx="pop", pause=1.2),
  ], cast={"baby": c(0.29, 0.95, "happy"), "baba": c(0.73, 1.0, "smile")}, music="fun"),
]
CARDS = [
 drop(),
 verse("Natyashastra 1.17", "Natyashastra 1.17 · Bharata", "जग्राह पाठ्यमृग्वेदात्\nसामभ्यो गीतमेव च", "jagrāha pāṭhyam ṛgvedāt\nsāmabhyo gītam eva ca", "He took recitation from the Rig Veda, and song from the Sama;"),
 verse("Natyashastra 1.17", "Natyashastra 1.17 · second half", "यजुर्वेदादभिनयान्\nरसानाथर्वणादपि", "yajurvedād abhinayān\nrasān ātharvaṇād api", "acting from the Yajur Veda, and emotion (rasa) from the Atharva."),
 verse("Gita 10.22", "Bhagavad Gita 10.22 · first half (Ma's)", "वेदानां सामवेदोऽस्मि\nदेवानामस्मि वासवः", "vedānāṃ sāmavedo 'smi\ndevānām asmi vāsavaḥ", "Among the Vedas I am the Sama Veda; among the gods I am Indra."),
 text("Nugget", ["Words from the Rig, song from the Sama, action from the Yajur, feeling from the Atharva.", "Every song has all four Vedas inside it. And your Sa is yours: find it first."]),
 text("Two names, one ladder", ["Sa Re Ga Ma Pa Dha Ni = Do Re Mi Fa Sol La Ti. Your Sa is the note you choose; then Sa and Pa stay put.", "Do Re Mi: Guido of Arezzo, 11th century, from a hymn's lines (ut, re, mi, fa, sol, la). Ut became do."], 14),
 text("Explore with Baby", ["Find your Sa: hum an easy note, then sing Sa Re Ga Ma Pa Dha Ni Sa up and down.", "On a keyboard, call C your Sa (or Do) and play the next seven white keys. Sing them both ways.", "Pick a film. Find its words, music, acting and feelings."]),
 text("Sources", ["Natyashastra 1.17 (Bharata); Bhagavad Gita 10.22. Naradiya Shiksha links Sama notes with the seven notes (paraphrase, tradition).", "Sargam and solfège: Wikipedia, Swara; Ut queant laxis. Callbacks: Same Lyrics, New Beat (S4 Ep 1), Shiksha (S2 Ep 7)."]),
 nxt("Next: The Dogs Who Sang for Food", "Season 4 · Ep 3"),
]
save("s4e02", "Where Music Was Born", S, CARDS)
