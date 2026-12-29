import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
from bbanim import ext; ext.load("s4e03")
# Rewrite 2026-12-14 (the founder: more humour, one real-life useful bit). Running gag: Bhulu joins the choir and "aroooos" at
# the high note (silent caption). Physical: Tublu drops a sandesh, lunges at Bhulu, FREEZES on one leg; four kids "be a tree".
# Ancient-modern: "The Vedas had a conga line." Payoff: Mr Dutta's "song or train announcement?" comes back as "Now THAT
# was a song." Useful bit: dog safety (CHOP "act like a tree"; WHO: wash a bite or scratch 15 minutes with soap and
# running water, tell a grown-up, doctor the same day).
KIDS = {"baby": c(0.16, 0.72, "happy", y=0.9), "tublu": c(0.39, 0.74, "grin", "s4e03_tiffin", y=0.9),
        "mishti": c(0.62, 0.72, "smile", y=0.9), "bonny": c(0.85, 0.72, "happy", y=0.9)}
DOOR4 = {"tublu": c(0.17, 0.66, "grin", "s4e03_tiffin", y=0.92), "baby": c(0.37, 0.66, "happy", y=0.92),
         "mishti": c(0.57, 0.64, "smile", y=0.93, z=-1), "bonny": c(0.27, 0.62, "happy", y=0.95, z=-2),
         "bhulu": c(0.5, 0.5, "happy", y=1.06, z=1)}
STAIRS = {"baby": c(0.2, 0.75, "think", y=0.9), "tublu": c(0.42, 0.72, "grin", "s4e03_tiffin", y=0.92), "mishti": c(0.6, 0.7, "smile", y=0.94, z=-1),
          "bonny": c(0.32, 0.66, "happy", y=0.97, z=-2), "baba": c(0.8, 0.95, "smile"), "bhulu": c(0.55, 0.55, "neutral", y=1.05, z=1)}
AROO = dict(silent=True, sfx="boing", pause=0.2)
S = [
 title_shot("s4e03_door", "Baba & Baby. Season 4: The Song Book", "Episode 3: The Dogs Who Sang for Food", "Episode three: The Dogs Who Sang for Food."),
 shot("stairs", [
   b("tublu", "Sweets. Every flat. Every family. Sweets.", tts="[excited]Sweets! [sure]Every flat. Every family. [excited]Sweets!", hop=True, sfx="pop"),
   b("N", "After Durga Puja, the kids visited every flat, sang one song, and got sweets.", "warm"),
   b("mishti", "And we're singing Shuktara-di's autumn song. Slowly.", "sure", set={"mishti": {"expr": "smug"}}),
   b("tublu", "Obviously.", "sure"),
   b("N", "Then Bhulu, the building dog, got up, wagged once, and followed them.", "tease", set={"bhulu": {"enter": True}}, sfx="boing"),
   b("bonny", "He's in the choir now.", "laugh", set={"bonny": {"expr": "laugh"}}, pause=0.6),
  ], cast=dict(KIDS, bhulu=c(0.5, 0.5, "happy", y=1.06, z=1)), music="fun"),
 shot("s4e03_door", [
   b("N", "At the first flat, they sang beautifully. Bhulu sat on the doormat like a very serious conductor.", "warm", sfx="twinkle"),
   hold(2.5, set={"baby": {"expr": "sleepy"}, "mishti": {"expr": "sleepy"}}),
   b("N", "At the second flat, at the high note, Bhulu joined in.", "tease", set={"baby": {"expr": "happy"}, "mishti": {"expr": "happy"}}),
   b("N", "Aroooooo!", "excited", set={"bhulu": {"expr": "laugh"}}, **AROO),
   b("B", "He's doing the ad-libs!", "laugh", set={"baby": {"expr": "laugh"}}),
   b("N", "By the fourth flat, Tublu was singing twice as fast. By the sixth, it sounded like this.", "tease", set={"tublu": {"expr": "grin"}}, sfx="whoosh"),
   b("tublu", "Autumnleavessunshine goldenskyokay thankyousweetsplease!", tts="[excited]Autumn leaves sunshine golden sky okay thank you sweets please!", sfx="whoosh", pause=0.6),
  ], cast=DOOR4, music="fun", cam=[[1.0, 0.5, 0.5], [1.06, 0.45, 0.55]]),
 shot("s4e03_door", [
   b("dutta", "What was that? Was that a song, or a train announcement?", tts="[surprised]What was that? [tease]Was that a song, or a train announcement?", set={"dutta": {"enter": True}}, sfx="sting"),
   b("tublu", "It was a song, Uncle.", "sure", set={"tublu": {"expr": "grin"}}),
   b("N", "Mr Dutta gave them one naru each. Very. Slowly.", "tease", set={"dutta": {"expr": "smug"}}, pause=0.8),
  ], cast={"tublu": c(0.2, 0.7, "grin", "s4e03_tiffin", y=0.92), "baby": c(0.42, 0.68, "confused", y=0.93), "dutta": c(0.76, 0.95, "confused")}, music="fun"),
 shot("stairs", [
   b("N", "On the stairs, Tublu dropped a sandesh. Bhulu ate it in one gulp.", "tease", sfx="pop"),
   b("tublu", "My sandesh!", tts="[wail]My sandesh!", set={"tublu": {"expr": "wail"}, "bhulu": {"expr": "happy"}}, hop=True),
   b("F", "Tublu. FREEZE.", tts="[sure]Tublu. [angry]Freeze.", set={"baba": {"enter": True}, "tublu": {"expr": "shock"}}, sfx="sting"),
   b("N", "Tublu froze, one leg in the air. Bhulu gave a very small, very low grumble.", "whisper", set={"bhulu": {"expr": "neutral"}}),
   b("F", "Slowly. Hands back. Step away.", "whisper"),
   b("tublu", "He grumbled at me. Our Bhulu!", "upset", set={"tublu": {"expr": "sad"}}),
   b("F", "Because you went for his food. Even a friendly dog can snap when it's eating, sleeping, or has puppies. Never touch a dog then. And never take food from its mouth.", "sure"),
   b("B", "And if it's a dog we don't know?", "curious", set={"baby": {"expr": "think"}}),
   b("F", "Don't run. Don't scream. Be a tree. Feet together. Fists under your chin. Elbows in. Trees are boring. The dog sniffs, and goes away.", "warm", pause=0.4),
   b("N", "Four children became trees on the landing. Bhulu sniffed each one, found them extremely boring, and lay down.", "laugh", set={"baby": {"expr": "sleepy"}, "tublu": {"expr": "sleepy"}, "mishti": {"expr": "sleepy"}, "bonny": {"expr": "sleepy"}, "bhulu": {"expr": "sleepy"}}, sfx="boing", pause=0.6),
  ], cast=STAIRS),
 shot("stairs", [
   b("M", "And if a dog ever bites or scratches you, don't hide it. Wash it with soap and running water for fifteen whole minutes. Then tell a grown-up.", "warm", set={"ma": {"enter": True}}),
   b("M", "A doctor decides that same day if you need injections, because of rabies. Your Grandpa was very strict about that.", "sure"),
   b("bonny", "Fifteen minutes is a long time.", "whine"),
   b("M", "About five times through your autumn song. Sung slowly.", "tease", set={"ma": {"expr": "smile"}}),
   b("F", "There's a story about dogs singing for food. In the Chandogya Upanishad, part of the Sama Veda. And it's really funny.", "tease"),
   b("bonny", "The Upanishads are funny?", "surprised", set={"bonny": {"expr": "surprised"}}),
   b("B", "Go.", "excited", set={"baby": {"expr": "grin"}}, pause=0.4),
  ], cast={"baby": c(0.2, 0.75, "think", y=0.9), "bonny": c(0.4, 0.68, "happy", y=0.95, z=-1), "ma": c(0.6, 0.92, "smile", y=0.88, z=-1), "baba": c(0.82, 0.95, "smile")}),
 shot("s4e03_village", [
   b("F", "There was a student called Baka Dalbhya. One morning, at the edge of a village, a white dog appeared.", "mystery", sfx="twinkle"),
   b("B", "A dog! Sarama's family again!", tts="[excited]A dog! [laugh]Sarama's family again!"),
   b("F", "Some hungry dogs came to the white dog. Sir, please sing for us, so we can get food. The white dog said: come back tomorrow morning.", "tease", pause=0.6),
  ], cam=[[1.0, 0.5, 0.55], [1.1, 0.45, 0.62]]),
 shot("s4e03_parade", [
   b("F", "Next morning, the dogs lined up, each holding the tail of the dog in front in its mouth, and marched in a circle, like priests walking round the fire singing the Sama Veda.", "wonder", sfx="boing"),
   b("B", "The Vedas had a conga line!", tts="[laugh]The Vedas had a conga line!"),
   b("F", "Then they sat, and began the chant with a long hum. And this is what they sang.", "mystery", pause=0.4),
   b("F", "Om! Let us eat! Om! Let us drink! Om! May the god Varuna, Prajapati and Savitar bring food here!", tts="[mystery]Om! Let us eat! Om! Let us drink! [proud]Om! May the god Varuna, Prajapati and Savitar bring food here!", sfx="gong"),
   b("F", "O Lord of food, bring food here! Bring it! Bring it! Om!", tts="[proud]O Lord of food, bring food here! [excited]Bring it! Bring it! [mystery]Om!", pause=0.8),
  ], cam=[[1.0, 0.5, 0.5], [1.04, 0.48, 0.53]]),
 shot("stairs", [
   b("bonny", "That's Tublu! That's literally Tublu!", tts="[laugh]That's Tublu! That's literally Tublu!", sfx="boing"),
   b("tublu", "I don't hold anyone's tail in my mouth.", "proud", set={"tublu": {"expr": "smug"}}),
   b("B", "But why is that in a holy book? It's a joke.", tts="[thinking]But why is that in a holy book? [curious]It's a joke.", set={"baby": {"expr": "think"}}),
   b("F", "Scholars still argue. Some say it's a joke about priests who sang only for fees. Others find a deeper meaning.", "warm"),
   b("M", "Your Grandpa said the dogs are a mirror. The march, the hum, the Om. Perfect form. But all they thought about was the food.", "warm"),
   b("mishti", "Like us at the sixth flat.", "small", set={"mishti": {"expr": "sad"}}),
   b("M", "Hungry is honest. But if you only sing for the reward, you lose the best part. Among the Vedas, Krishna says, I am the Sama Veda. The song itself is the treasure.", "mystery", set={"ma": {"expr": "soft"}}, sfx="twinkle", pause=0.8),
  ], cast={"baby": c(0.2, 0.75, "laugh", y=0.9), "tublu": c(0.42, 0.72, "grin", "s4e03_tiffin", y=0.92), "mishti": c(0.6, 0.7, "laugh", y=0.94, z=-1),
           "bonny": c(0.32, 0.66, "laugh", y=0.97, z=-2), "ma": c(0.74, 0.9, "smile", y=0.88, z=-2), "baba": c(0.86, 0.95, "laugh"), "bhulu": c(0.55, 0.55, "sleepy", y=1.05, z=1)}),
 shot("s4e03_door_top", [
   b("mishti", "Slow. Like we mean it.", "sure", set={"mishti": {"expr": "smug"}}),
   b("N", "They sang every word. Even Bhulu kept it to a polite hum.", "wonder", set={"bonny": {"expr": "sleepy"}, "baby": {"expr": "sleepy"}, "mishti": {"expr": "sleepy"}, "tublu": {"expr": "sleepy"}}),
   hold(3.0),
   b("N", "Old Mrs Chakraborty, who was eighty-five, had tears in her eyes.", "warm", set={"s4e03_dida": {"enter": True}, "bonny": {"expr": "soft"}, "baby": {"expr": "soft"}, "mishti": {"expr": "soft"}, "tublu": {"expr": "soft"}}),
   b("s4e03_dida", "My husband used to sing that song. Every autumn. Thank you.", "sad"),
   b("N", "She brought warm coconut naru for the kids. And for Bhulu, a plain roti. People sweets are not dog food.", "warm", set={"s4e03_dida": {"prop": "s4e03_naru", "expr": "smile"}, "bhulu": {"expr": "happy"}}, sfx="twinkle", pause=0.8),
  ], cast={"tublu": c(0.17, 0.66, "neutral", "s4e03_tiffin", y=0.92), "baby": c(0.37, 0.66, "happy", y=0.92),
           "mishti": c(0.57, 0.64, "smile", y=0.93, z=-1), "bonny": c(0.27, 0.62, "happy", y=0.95, z=-2), "s4e03_dida": c(0.8, 0.92, "soft"),
           "bhulu": c(0.55, 0.5, "neutral", y=1.06, z=1)},
  music="mystic"),
 shot("s4e03_door", [
   b("N", "On the way down, they sang it once more outside Mr Dutta's door. Slowly. Just because.", "warm"),
   b("dutta", "Now THAT was a song.", tts="[surprised]Now that [proud]was a song.", set={"dutta": {"enter": True}}, sfx="twinkle"),
   b("tublu", "That was the best one. And not because of the naru.", tts="[thinking]That was the best one. [warm]And not because of the naru."),
   b("B", "Good boy, Tublu. Om.", tts="[tease]Good boy, Tublu. [laugh]Om.", set={"baby": {"expr": "grin"}}),
   b("tublu", "Don't.", "upset", set={"tublu": {"expr": "smug"}}),
   b("N", "Aroooo-m.", "laugh", set={"bhulu": {"expr": "laugh"}}, **AROO),
  ], cast={"tublu": c(0.2, 0.7, "think", "s4e03_tiffin", y=0.92), "baby": c(0.42, 0.68, "happy", y=0.93), "dutta": c(0.76, 0.95, "smile"),
           "bhulu": c(0.3, 0.5, "happy", y=1.06, z=1)}, music="fun"),
]
CARDS = [
 drop(),
 verse("Chandogya 1.12.5", "Chandogya Upanishad 1.12.5 · the dogs' chant", "ओ३मदा३मों३पिबा३मों३\nदेवो वरुणः प्रजापतिः",
       "o3m adā3m o3m pibā3m o3m\ndevo varuṇaḥ prajāpatiḥ", "Om, let us eat! Om, let us drink! Om! May the god Varuna, Prajapati"),
 verse("Chandogya 1.12.5", "Chandogya Upanishad 1.12.5 · second half", "सविता२न्नमिहा२हरद्\nअन्नपते३ऽन्नमिहा२हरा२हरो३मिति",
       "savitā2nnam ihā2harad\nannapate3 'nnam ihā2harā2haro3m iti", "and Savitar bring food here! Lord of food, bring food here, bring it, bring it, Om!"),
 text("Nugget", ["The dogs had perfect form but were thinking only about food.", "Sing for the song, not just for the sweets."]),
 text("Three dog rules", ["1. Never touch a dog that's eating, sleeping or with puppies. Never take food from its mouth.", "2. A strange dog comes? Don't run. Be a tree. 3. Bite or scratch? Soap and running water, 15 minutes, tell a grown-up today."], 14),
 text("Explore with Baby", ["Sing a song you always rush (like Happy Birthday) slowly, thinking about every word.", "Practise being a tree with a grown-up, and say the three dog rules out loud.", "Sing for an older person in your family or building. Ask if it reminds them of anything."]),
 text("Sources", ["Chandogya Upanishad 1.12.1-5 (Sama Veda). The numbers in the Sanskrit mark long, sung vowels. Gita 10.22.", "Dog safety: Children's Hospital of Philadelphia; WHO, Animal bites. Callbacks: Sarama (S3 Ep 1), Where Music Was Born (S4 Ep 2)."]),
 nxt("Next: The Boy Who Told the Truth About His Dad", "Season 4 · Ep 4"),
]
save("s4e03", "The Dogs Who Sang for Food", S, CARDS)
