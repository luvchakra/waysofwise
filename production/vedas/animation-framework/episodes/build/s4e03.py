import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
from bbanim import ext; ext.load("s4e03")
KIDS = {"baby": c(0.16, 0.72, "happy", y=0.9), "tublu": c(0.39, 0.74, "grin", "s4e03_tiffin", y=0.9),
        "mishti": c(0.62, 0.72, "smile", y=0.9), "bonny": c(0.85, 0.72, "happy", y=0.9)}
DOOR4 = {"tublu": c(0.17, 0.66, "grin", "s4e03_tiffin", y=0.92), "baby": c(0.37, 0.66, "happy", y=0.92),
         "mishti": c(0.57, 0.64, "smile", y=0.93, z=-1), "bonny": c(0.27, 0.62, "happy", y=0.95, z=-2)}
S = [
 title_shot("s4e03_door", "Baba & Baby. Season 4: The Song Book", "Episode 3: The Dogs Who Sang for Food", "Episode three: The Dogs Who Sang for Food."),
 shot("stairs", [
   b("N", "After Durga Puja, Tublu had one favourite week of the year. For one reason only.", "tease"),
   b("tublu", "Sweets. Every flat. Every family. Sweets.", tts="[excited]Sweets! [sure]Every flat. Every family. [excited]Sweets!", hop=True, sfx="pop"),
   b("N", "The Shanti Apartments rule was simple. Visit every flat, touch the elders' feet, sing one song. Get sweets.", "warm"),
   b("N", "Sandesh. Rosogolla. Coconut naru. And sweet yoghurt from the Senguptas, if you were lucky.", "wonder", pause=0.6),
   b("mishti", "And we're singing Shuktara-di's autumn song. Slowly.", "sure", set={"mishti": {"expr": "smug"}}, pause=0.6),
  ], cast=KIDS, music="fun"),
 shot("s4e03_door", [
   b("N", "At the first flat, they sang it beautifully.", "warm", sfx="twinkle"),
   hold(3.0, set={"baby": {"expr": "sleepy"}, "mishti": {"expr": "sleepy"}}),
   b("N", "Mrs Ghosh clapped, and gave them four sandesh each.", "warm", set={"baby": {"expr": "happy"}, "mishti": {"expr": "happy"}}),
   b("N", "By the fourth flat, Tublu was singing twice as fast.", "tease", set={"tublu": {"expr": "grin"}}, sfx="whoosh"),
   b("N", "By the sixth flat, it sounded like this.", "tease", pause=0.3),
   b("tublu", "Autumnleavessunshine goldenskyokay thankyousweetsplease!", tts="[excited]Autumn leaves sunshine golden sky okay thank you sweets please!", sfx="whoosh", pause=0.6),
  ], cast=DOOR4, music="fun", cam=[[1.0, 0.5, 0.5], [1.06, 0.45, 0.55]]),
 shot("s4e03_door", [
   b("dutta", "What was that? Was that a song, or a train announcement?", tts="[surprised]What was that? [tease]Was that a song, or a train announcement?", set={"dutta": {"enter": True}}, sfx="sting"),
   b("tublu", "It was a song, Uncle.", "sure", set={"tublu": {"expr": "grin"}}),
   b("N", "Mr Dutta gave them one naru each. Very. Slowly.", "tease", set={"dutta": {"expr": "smug"}}, pause=1.0),
  ], cast={"tublu": c(0.2, 0.7, "grin", "s4e03_tiffin", y=0.92), "baby": c(0.42, 0.68, "confused", y=0.93), "dutta": c(0.76, 0.95, "confused")}, music="fun"),
 shot("stairs", [
   b("N", "Baba was waiting at the top of the stairs. The tiffin boxes were full. The song was destroyed.", "tease", set={"baba": {"enter": True}}),
   b("F", "How did it go?", "warm"),
   b("tublu", "Amazing.", tts="[laugh]Amazing.", set={"tublu": {"expr": "laugh"}}),
   b("mishti", "Mr Dutta said we sounded like a train announcement.", "small", set={"mishti": {"expr": "sad"}}),
   b("F", "There's a story about this in the Upanishads. About singing just for food. And it's really funny.", tts="[tease]There's a story about this in the Upanishads. [warm]About singing just for food. [laugh]And it's really funny."),
   b("bonny", "The Upanishads are funny?", "surprised", set={"bonny": {"expr": "surprised"}}),
   b("F", "This bit is. It's in the Chandogya Upanishad, part of the Sama Veda. The singing Veda. So of course, its joke is about singing.", "warm", pause=0.6),
   b("B", "Go.", "excited", set={"baby": {"expr": "grin"}}),
  ], cast={"baby": c(0.2, 0.75, "think", y=0.9), "tublu": c(0.42, 0.72, "grin", "s4e03_tiffin", y=0.92), "mishti": c(0.6, 0.7, "smile", y=0.94, z=-1),
           "bonny": c(0.32, 0.66, "happy", y=0.97, z=-2), "baba": c(0.8, 0.95, "smile")}),
 shot("s4e03_village", [
   b("F", "There was a student called Baka Dalbhya. One morning, he went to the edge of a village to study his chants.", "mystery"),
   b("F", "And while he was sitting there, a white dog appeared.", "mystery", sfx="twinkle"),
   b("B", "A dog! Sarama's family again!", tts="[excited]A dog! [laugh]Sarama's family again!"),
   b("F", "Then some hungry dogs came to the white dog. Sir, please sing for us, so we can get food.", "tease"),
   b("F", "The white dog said: come back here tomorrow morning.", "mystery", pause=0.8),
  ], cam=[[1.0, 0.5, 0.55], [1.1, 0.45, 0.62]]),
 shot("s4e03_parade", [
   b("F", "Next morning, the student came back to watch. The dogs lined up, each one holding the tail of the dog in front in its mouth.", "wonder"),
   b("F", "And they marched in a circle, exactly like the priests who walked around the fire singing the Sama Veda at the big ceremonies.", "tease", sfx="boing"),
   b("mishti", "Dogs doing a priest parade!", tts="[laugh]Dogs doing a priest parade!"),
   b("F", "Then they sat down, and began the chant with a long hum, like the Sama singers. And this is what they sang.", "mystery", pause=0.6),
   b("F", "Om! Let us eat! Om! Let us drink! Om! May the god Varuna, Prajapati and Savitar bring food here!", tts="[mystery]Om! Let us eat! Om! Let us drink! [proud]Om! May the god Varuna, Prajapati and Savitar bring food here!", sfx="gong"),
   b("F", "O Lord of food, bring food here! Bring it! Bring it! Om!", tts="[proud]O Lord of food, bring food here! [excited]Bring it! Bring it! [mystery]Om!", pause=1.0),
  ], cam=[[1.0, 0.5, 0.5], [1.04, 0.48, 0.53]]),
 shot("stairs", [
   b("N", "The kids were rolling on the stairs.", "laugh", sfx="boing", set={"baby": {"expr": "laugh"}, "mishti": {"expr": "laugh"}, "bonny": {"expr": "laugh"}}),
   b("bonny", "That's Tublu! That's literally Tublu!", tts="[laugh]That's Tublu! That's literally Tublu!"),
   b("tublu", "I don't hold anyone's tail in my mouth.", "proud", set={"tublu": {"expr": "smug"}}),
   b("N", "He said it with great dignity, still holding his tiffin box.", "tease", pause=0.8),
   b("B", "But wait. Why is that in a holy book? It's a joke.", tts="[thinking]But wait. [curious]Why is that in a holy book? It's a joke.", set={"baby": {"expr": "think"}}),
   b("F", "Scholars still argue about that. Some say it's a joke about priests who sang only for fees and food. Others find a deeper meaning, about food and life. The Upanishad doesn't explain. It just moves on.", "warm", set={"baba": {"expr": "smile"}}, pause=0.6),
  ], cast={"baby": c(0.2, 0.75, "laugh", y=0.9), "tublu": c(0.42, 0.72, "grin", "s4e03_tiffin", y=0.92), "mishti": c(0.6, 0.7, "laugh", y=0.94, z=-1),
           "bonny": c(0.32, 0.66, "laugh", y=0.97, z=-2), "baba": c(0.8, 0.95, "laugh")}),
 shot("stairs", [
   b("M", "I think it's both. But your Grandpa always said the dogs are a mirror.", "warm", set={"ma": {"enter": True}}, sfx="pop"),
   b("M", "Look at the dogs. The march, the hum, the Om. Perfect form. But all they thought about was the food.", "tease"),
   b("mishti", "Like us at the sixth flat.", "small", set={"mishti": {"expr": "sad"}}),
   b("M", "Exactly. The Sama Veda is the Veda of song. A song sung without heart, just to get something, is like...", "warm"),
   b("B", "Dogs doing a priest parade.", "tease", set={"baby": {"expr": "smug"}}),
   b("M", "It's not wrong to want sweets. Hungry is honest. But if you only sing for the reward, you lose the best part.", "warm"),
   b("M", "Remember what Krishna says in the Gita? Among the Vedas, I am the Sama Veda. The song itself is the treasure.", "mystery", set={"ma": {"expr": "soft"}}, sfx="twinkle", pause=1.0),
  ], cast={"baby": c(0.2, 0.75, "think", y=0.9), "mishti": c(0.42, 0.7, "smile", y=0.93), "baba": c(0.8, 0.95, "smile"), "ma": c(0.6, 0.92, "smile", y=0.88, z=-1)}),
 shot("s4e03_door_top", [
   b("N", "There were still four flats left on the top floor.", "neutral"),
   b("mishti", "Slow. Like Shuktara-di taught us. Like we mean it.", "sure", set={"mishti": {"expr": "smug"}}),
   b("N", "They sang it slowly. Every word. Bonny even closed her eyes at the high note.", "wonder", set={"bonny": {"expr": "sleepy"}, "baby": {"expr": "sleepy"}, "mishti": {"expr": "sleepy"}, "tublu": {"expr": "sleepy"}}),
   hold(3.5),
   b("N", "Old Mrs Chakraborty, who was eighty-five, had tears in her eyes.", "warm", set={"s4e03_dida": {"enter": True}, "bonny": {"expr": "soft"}, "baby": {"expr": "soft"}, "mishti": {"expr": "soft"}, "tublu": {"expr": "soft"}}),
   b("s4e03_dida", "My husband used to sing that song. Every autumn. Thank you.", "sad"),
   b("N", "She came back with a whole plate of homemade coconut naru, still warm.", "warm", set={"s4e03_dida": {"prop": "s4e03_naru", "expr": "smile"}}, sfx="twinkle", pause=1.0),
  ], cast={"tublu": c(0.17, 0.66, "neutral", "s4e03_tiffin", y=0.92), "baby": c(0.37, 0.66, "happy", y=0.92),
           "mishti": c(0.57, 0.64, "smile", y=0.93, z=-1), "bonny": c(0.27, 0.62, "happy", y=0.95, z=-2), "s4e03_dida": c(0.8, 0.92, "soft")},
  music="mystic"),
 shot("stairs", [
   b("N", "Walking back down, Tublu was quiet for a long time.", "warm"),
   b("tublu", "That was the best one. And not because of the naru.", tts="[thinking]That was the best one. [warm]And not because of the naru."),
   b("B", "Good boy, Tublu. Om.", tts="[tease]Good boy, Tublu. [laugh]Om.", set={"baby": {"expr": "grin"}}),
   b("tublu", "Don't.", "upset", set={"tublu": {"expr": "smug"}}, sfx="boing", pause=1.2),
  ], cast={"baby": c(0.29, 0.9, "happy"), "tublu": c(0.71, 0.9, "think", "s4e03_tiffin")}, music="fun"),
]
CARDS = [
 drop(),
 verse("Chandogya 1.12.5", "Chandogya Upanishad 1.12.5 · the dogs' chant", "ओ३मदा३मों३पिबा३मों३\nदेवो वरुणः प्रजापतिः",
       "o3m adā3m o3m pibā3m o3m\ndevo varuṇaḥ prajāpatiḥ", "Om, let us eat! Om, let us drink! Om! May the god Varuna, Prajapati"),
 verse("Chandogya 1.12.5", "Chandogya Upanishad 1.12.5 · second half", "सविता२न्नमिहा२हरद्\nअन्नपते३ऽन्नमिहा२हरा२हरो३मिति",
       "savitā2nnam ihā2harad\nannapate3 'nnam ihā2harā2haro3m iti", "and Savitar bring food here! Lord of food, bring food here, bring it, bring it, Om!"),
 text("Nugget", ["The dogs had perfect form but were thinking only about food.", "Sing for the song, not just for the sweets."]),
 text("Explore with Baby", ["Sing a song you always rush (like Happy Birthday) slowly, thinking about every word.", "Sing for an older person in your family or building. Ask if it reminds them of anything.", "Find a funny story that's really making a serious point."]),
 text("Sources", ["Chandogya Upanishad 1.12.1-5 (Sama Veda). The numbers in the Sanskrit mark long, sung vowels. Gita 10.22.", "Callbacks: Sarama (S3 Ep 1), the Upanishad floor (S2 Ep 5), Where Music Was Born (S4 Ep 2)."]),
 nxt("Next: The Boy Who Told the Truth About His Dad", "Season 4 · Ep 4"),
]
save("s4e03", "The Dogs Who Sang for Food", S, CARDS)
