import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
TWO = lambda be="smug", fe="smile", bp=None, fp=None: {"baby": c(0.29, 0.95, be, bp), "baba": c(0.73, 1.0, fe, fp)}
MA2 = lambda be="smug", me="smile", bp=None, mp=None: {"baby": c(0.29, 0.95, be, bp), "ma": c(0.73, 0.98, me, mp)}
OLD = {"s4e06_uddalaka": c(0.72, 1.0, "soft"), "s4e06_shveta": c(0.29, 0.95, "smug")}
S = [
 title_shot("kitchen_day", "Baba & Baby. Season 4: The Song Book", "Episode 6: The Salt in the Water", "Episode six: The Salt in the Water."),
 shot("kitchen_day", [
   b("N", "Baby came back from Junior Science Camp a different person.", "tease", sfx="sting"),
   b("B", "Actually, Baba, toast doesn't go brown because it's burning. It's the Maillard reaction.",
     tts="[sure]Actually, Baba, toast doesn't go brown because it's burning. [proud]It's the my-yard reaction.", set={"baby": {"expr": "smug"}}),
   b("F", "Okay.", "small", set={"baba": {"expr": "confused"}}, pause=0.6),
   b("B", "And actually, Ma, rice doesn't get soft because of the water. It's starch gelatinisation.", "proud"),
   b("M", "Okay.", "small", set={"ma": {"enter": True, "expr": "smile"}}, pause=0.8),
  ], cast={"baby": c(0.29, 0.95, "happy", "s4e06_cert"), "baba": c(0.73, 1.0, "smile", "tea"), "ma": c(0.52, 0.86, "smile", z=-1, y=0.86)}),
 shot("rooftop_day", [
   b("B", "Actually, Tublu, the sky isn't blue because it reflects the sea. It's Rayleigh scattering. I have a certificate.",
     tts="[sure]Actually, Tublu, the sky isn't blue because it reflects the sea. [proud]It's Rayleigh scattering. I have a certificate.", set={"baby": {"expr": "smug"}}),
   b("tublu", "I didn't say anything.", "disappointed", set={"tublu": {"expr": "confused"}}, sfx="boing", pause=0.6),
   b("N", "By the second evening, even Bhulu the stray dog was avoiding her on the stairs.", "laugh", set={"bhulu": None}, sfx="whoosh", pause=0.6),
  ], cast={"baby": c(0.29, 0.95, "happy", "s4e06_cert"), "tublu": c(0.72, 0.8, "neutral", y=0.94), "bhulu": c(0.52, 0.6, "neutral", y=1.0, z=1)}, music="fun"),
 shot("kitchen", [
   b("N", "And on the fridge, Baba stuck up a sign. Actually Count. Baby: twenty-three.", "tease", sfx="pop"),
   b("B", "That's not scientific. Actually...", "sure", set={"baby": {"expr": "smug"}}),
   b("N", "Twenty-four.", "laugh", sfx="boing", set={"baby": {"expr": "shock"}}, pause=0.6),
   b("F", "Shvetaketu?", "whisper", set={"baba": {"expr": "think"}}, pause=0.6),
   b("M", "Shvetaketu.", "warm", set={"ma": {"expr": "grin"}}, pause=1.0),
  ], cast={"baby": c(0.5, 0.82, "smug", y=0.92, z=-1), "baba": c(0.27, 1.0, "smile"), "ma": c(0.75, 0.98, "smile", flip=True)}, music="fun"),
 shot("kitchen_day", [
   b("M", "An experiment, for a scientist. Stir a spoon of salt into this water and leave it overnight.", "tease", set={"ma": {"expr": "smug"}}),
   b("B", "It'll just dissolve. That's basic.", "sure", set={"baby": {"expr": "smug"}}),
   b("M", "Then it'll be easy.", "tease", set={"ma": {"expr": "grin"}}, pause=1.0),
  ], cast=MA2("think", "smile", "s4e06_salt", "steelbowl")),
 shot("s4e06_banyan", [
   b("N", "That evening, under the giant banyan next door, Baba held up a small red fruit.", "warm"),
   b("F", "Break this open. Now break one seed. What do you see?", "curious", set={"baby": {"prop": "s4e06_split", "expr": "surprised"}}, sfx="pop"),
   b("B", "Nothing. There's nothing in it.", "small", set={"baby": {"expr": "confused"}}, pause=0.6),
   b("F", "From that nothing, this whole tree stands.", "wonder", set={"baba": {"expr": "soft"}}, sfx="gong", pause=1.0),
   b("B", "Okay, that's actually... wait. That doesn't count.", tts="[surprised]Okay, that's actually... [sure]wait. That doesn't count."),
   b("F", "It counts. Twenty-five.", "tease", set={"baba": {"expr": "smug"}}, sfx="boing", pause=0.8),
  ], cast=TWO("think", "smile", None, "s4e06_fig"), cam=[[1.0, 0.5, 0.48], [1.08, 0.5, 0.52]]),
 shot("s4e06_forest", [
   b("F", "Three thousand years ago, in the Chandogya Upanishad, a father named Uddalaka did this with his son, Shvetaketu.", "mystery", sfx="twinkle"),
   b("F", "Shvetaketu studied the Vedas for twelve years. He came home at twenty-four, very, very pleased with himself.", "tease", set={"s4e06_shveta": {"expr": "smug"}}),
   b("F", "The Upanishad even has a special word for him. Someone who thinks he's a great scholar.", "tease"),
   b("B", "There's a word for that? From three thousand years ago?", "surprised", pause=0.6),
   b("F", "His father asked: did you learn the thing by which the unknown becomes known? And Shvetaketu said: what is that, sir?", "mystery", set={"s4e06_shveta": {"expr": "confused"}}),
   b("F", "So the father said: break a seed. What do you see? Nothing at all, sir. My dear, from this finest essence you cannot see, this great banyan stands.", "wonder", set={"s4e06_uddalaka": {"expr": "smile"}}, sfx="gong"),
   b("F", "And Shvetaketu said: explain it to me more, sir. So his father did. Again and again.", "warm", pause=0.6),
   b("B", "He wanted one more episode. Respect.", "laugh", pause=1.0),
  ], cast=OLD, cam=[[1.0, 0.5, 0.5], [1.06, 0.5, 0.46]]),
 shot("kitchen_day", [
   b("M", "Okay, scientist. Take out the salt.", "tease"),
   b("N", "Baby tried a spoon. Then two fingers. Then she poured the whole glass through the tea strainer.", "laugh", set={"baby": {"expr": "confused", "prop": "spoon"}}, sfx="boing"),
   b("N", "Nothing. Just a wet strainer and a very damp scientist.", "laugh", sfx="sting", pause=0.6),
   b("M", "In the very same verse, Shvetaketu felt about for it too, and couldn't find it. Now taste it from the top.", "warm"),
   b("B", "Salty.", "surprised", set={"baby": {"expr": "surprised", "prop": "s4e06_salt"}}),
   b("M", "Now the middle. Now the bottom.", "warm"),
   b("B", "Salty. Salty! Ma, it's everywhere.", "excited", set={"baby": {"expr": "shock"}}, hop=True, pause=0.6),
  ], cast=MA2("think", "smile")),
 shot("s4e06_forest", [
   b("M", "And Uddalaka said: in the same way, my dear, you don't see the truth that is here, but it is right here.", "mystery", set={"s4e06_uddalaka": {"expr": "soft"}}),
   b("M", "That finest essence, the whole world has it as its Self. That is the truth. And you are that, Shvetaketu.", "wonder", set={"s4e06_shveta": {"expr": "surprised"}}, sfx="gong", pause=1.0),
   b("F", "Tat tvam asi. You are that. Some of the most famous words in all of Indian thought.", "whisper", set={"baba": {"enter": True}}, pause=1.0),
  ], cast=dict(OLD, baba=c(0.5, 0.85, "soft", y=0.9, z=-1))),
 shot("kitchen_day", [
   b("B", "But tasting isn't proof. Actually...", "sure", set={"baby": {"expr": "smug"}}),
   b("M", "Twenty-six. Want proof? Pour a little onto a steel plate and leave it in the sun.", "tease", set={"ma": {"expr": "grin"}}, sfx="boing"),
   b("N", "Two days later, the water was gone. The plate had a thin white crust.", "wonder", set={"baby": {"prop": "magnifier", "expr": "surprised"}}, sfx="twinkle"),
   b("B", "Ma! Tiny squares! Little cubes!", "excited", hop=True),
   b("M", "Salt crystals. The water goes up into the air. The salt can't, so it stays. That's how sea salt is made in salt pans.", "warm"),
   b("M", "Uddalaka said that too. Throw the water away, and the salt is still there. Always there.", "mystery"),
   b("M", "And in 1930, Gandhi walked twenty-four days to the beach at Dandi, picked up salty mud, and boiled it in seawater. Salt. Your experiment.", "warm", set={"ma": {"expr": "soft"}}),
   b("B", "My windowsill is a freedom movement!", "proud", set={"baby": {"expr": "grin"}}, pause=1.0),
  ], cast=MA2("think", "smile")),
 shot("kitchen", [
   b("B", "Ma... sorry for saying actually about the rice.", "small", set={"baby": {"expr": "sad"}}),
   b("M", "Starch gelatinisation is very interesting, actually.", "laugh", set={"ma": {"expr": "laugh"}}, sfx="pop"),
   b("N", "Baby ran to the fridge and wrote a new line. Ma: one.", "laugh", set={"baby": {"expr": "grin"}}, sfx="boing", pause=0.6),
   b("B", "Then a glass of water and a tiny seed taught me something way bigger than camp.", "warm", set={"baby": {"expr": "smile"}}),
   b("M", "That's what Shvetaketu learned too. The more you learn, the more you find out how much is still invisible.", "warm", pause=1.0),
  ], cast=MA2("sad", "smile")),
 shot("bedroom", [
   b("B", "Experiment one. Banyan seed. Nothing visible. A whole tree comes from it.", "sure", set={"baby": {"expr": "think"}}),
   b("B", "Experiment two. Salt in water. Can't see it. It's in every drop. Got it back on a plate.", "sure"),
   b("B", "Conclusion. Tat tvam asi. You are that. Source: Chandogya Upanishad, Book 6. Also, Ma.", "proud", set={"baby": {"expr": "grin"}}, sfx="twinkle", pause=1.0),
   b("N", "Next morning, Tublu burst in. A Puja contest! Best Small Pandal! Two hundred paper lotuses needed!", "excited", sfx="pop"),
   b("B", "Easy. We'll make it all ourselves. No help needed.", "proud", set={"baby": {"expr": "smug"}}, pause=1.4),
  ], cast={"baby": c(0.5, 1.15, "smile", "notebook")}, music="fun"),
]
CARDS = [
 drop(),
 verse("Chandogya 6.12.1", "Chandogya Upanishad 6.12.1 · Uddalaka and Shvetaketu", "न्यग्रोधफलमत आहरेति\nइदं भगव इति भिन्द्धीति", "nyagrodhaphalam ata āhareti\nidaṃ bhagava iti bhinddhīti", "Uddalaka: \"Bring a banyan fruit.\" Shvetaketu: \"Here it is, sir.\" Uddalaka: \"Break it.\""),
 verse("Chandogya 6.12.1", "Chandogya Upanishad 6.12.1 · the seed", "किमत्र पश्यसीति\nन किंचन भगव इति", "kim atra paśyasīti\nna kiṃcana bhagava iti", "Uddalaka: \"What do you see in it?\" Shvetaketu: \"Nothing at all, sir.\""),
 verse("Chandogya 6.12.2", "Chandogya Upanishad 6.12.2", "एतस्य वै सोम्यैषोऽणिम्न\nएवं महान्यग्रोधस्तिष्ठति", "etasya vai somyaiṣo 'ṇimna\nevaṃ mahān nyagrodhas tiṣṭhati", "From this finest essence, my dear, which you cannot see, this great banyan stands."),
 verse("Chandogya 6.13.2", "Chandogya Upanishad 6.13.2 · the salt (Ma's)", "अङ्गास्यान्तादाचामेति\nकथमिति लवणमिति", "aṅgāsyāntād ācāmeti\nkatham iti lavaṇam iti", "\"My dear, sip from the top of it. How is it?\" \"Salty.\""),
 verse("Chandogya 6.8.7", "Chandogya Upanishad 6.8.7 · the refrain", "स य एषोऽणिमैतदात्म्यमिदं सर्वं\nतत्सत्यं स आत्मा", "sa ya eṣo 'ṇimaitad ātmyam idaṃ sarvaṃ\ntat satyaṃ sa ātmā", "That finest essence: the whole world has it as its Self. That is the truth. That is the Self."),
 verse("Chandogya 6.8.7", "Chandogya Upanishad 6.8.7 · second half", "तत्त्वमसि श्वेतकेतो इति", "tat tvam asi śvetaketo iti", "You are that, Shvetaketu."),
 text("Nugget", ["You can't see the salt, but it's in every drop. You can't see the seed's essence, but a whole banyan stands on it.", "Tat tvam asi: you are that."]),
 text("Explore with Baby", ["Get the salt back: put a little salt water on a steel plate in the sun. After a day or two, look with a magnifying glass. What shape are the crystals?", "Break open a banyan or peepal fruit. How many seeds can you count?", "List five things that are real but you can't see. How do you know they're there?"]),
 text("Sources", ["Chandogya Upanishad 6.1.2 and 6.13.1-2 (paraphrase), 6.8.7, 6.12.1-2, 6.13.2.", "Salt crystals: American Chemical Society, Inquiry in Action. Dandi, 6 April 1930: Salt March (Wikipedia).", "Callbacks: The Man Under the Cart (S4 Ep 5), The Boy Who Told the Truth (S4 Ep 4, same Upanishad)."]),
 nxt("Next: The Mystery Spirit", "Season 4 · Ep 7"),
]
save("s4e06", "The Salt in the Water", S, CARDS)
