import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
TWO = lambda be="smug", fe="smile", bp=None, fp=None: {"baby": c(0.29, 0.95, be, bp), "baba": c(0.73, 1.0, fe, fp)}
MA2 = lambda be="smug", me="smile", bp=None, mp=None: {"baby": c(0.29, 0.95, be, bp), "ma": c(0.73, 0.98, me, mp)}
OLD = {"s4e06_uddalaka": c(0.72, 1.0, "soft"), "s4e06_shveta": c(0.29, 0.95, "smug")}
S = [
 title_shot("kitchen_day", "Baba & Baby. Season 4: The Song Book", "Episode 6: The Salt in the Water", "Episode six: The Salt in the Water."),
 shot("kitchen_day", [
   b("N", "Baby came back from Junior Science Camp a different person.", "tease", sfx="sting"),
   b("B", "Actually, Baba, toast doesn't go brown because it's burning. It's the Maillard reaction. Proteins and sugars.",
     tts="[sure]Actually, Baba, toast doesn't go brown because it's burning. [proud]It's the my-yard reaction. Proteins and sugars.", set={"baby": {"expr": "smug"}}),
   b("F", "Okay.", "small", set={"baba": {"expr": "confused"}}, pause=0.6),
   b("B", "And actually, Ma, rice doesn't get soft because of the water. It's starch gelatinisation.", "proud"),
   b("M", "Okay.", "small", set={"ma": {"enter": True, "expr": "smile"}}, pause=0.8),
  ], cast={"baby": c(0.29, 0.95, "happy", "s4e06_cert"), "baba": c(0.73, 1.0, "smile", "tea"), "ma": c(0.52, 0.86, "smile", z=-1, y=0.86)}),
 shot("rooftop_day", [
   b("B", "Actually, Tublu, the sky isn't blue because it reflects the sea. It's Rayleigh scattering. I have a certificate.",
     tts="[sure]Actually, Tublu, the sky isn't blue because it reflects the sea. [proud]It's Rayleigh scattering. I have a certificate.", set={"baby": {"expr": "smug"}}),
   b("tublu", "I didn't say anything.", "disappointed", set={"tublu": {"expr": "confused"}}, sfx="boing", pause=0.6),
   b("N", "By the second evening, even Bhulu the stray dog was avoiding her on the stairs.", "laugh", set={"bhulu": None}, sfx="whoosh", pause=0.8),
  ], cast={"baby": c(0.29, 0.95, "happy", "s4e06_cert"), "tublu": c(0.72, 0.8, "neutral", y=0.94), "bhulu": c(0.52, 0.6, "neutral", y=1.0, z=1)}, music="fun"),
 shot("kitchen", [
   b("N", "That night, Baba and Ma looked at each other across the dining table.", "mystery"),
   b("F", "Shvetaketu?", "whisper", set={"baba": {"expr": "think"}}, pause=0.6),
   b("M", "Shvetaketu.", "warm", set={"ma": {"expr": "grin"}}, pause=1.2),
  ], cast={"baba": c(0.29, 1.0, "smile"), "ma": c(0.73, 0.98, "smile", flip=True)}),
 shot("kitchen_day", [
   b("M", "An experiment, for a scientist. Stir a spoon of salt into this water and leave it overnight. Don't touch it till tomorrow.", "tease", set={"ma": {"expr": "smug"}}),
   b("B", "It'll just dissolve. That's basic.", "sure", set={"baby": {"expr": "smug"}}),
   b("M", "Then it'll be easy.", "tease", set={"ma": {"expr": "grin"}}, pause=1.0),
  ], cast=MA2("think", "smile", "s4e06_salt", "steelbowl")),
 shot("s4e06_banyan", [
   b("N", "That evening, Baba sat on the roof under the giant banyan that grew out of the old house next door. He held up something small and red.", "warm"),
   b("F", "Baby. Break this open.", "sure"),
   b("N", "It was a banyan fruit, the size of a marble. Inside were dozens of tiny seeds, like grains of sand.", "wonder", set={"baby": {"prop": "s4e06_split", "expr": "surprised"}}, sfx="pop"),
   b("F", "Now break one seed. What do you see?", "curious"),
   b("B", "Nothing. It's just... gone. There's nothing in it.", "small", set={"baby": {"expr": "confused"}}, pause=0.6),
   b("F", "From that nothing, this whole tree stands.", "wonder", set={"baba": {"expr": "soft"}}, sfx="gong", pause=1.4),
  ], cast=TWO("think", "smile", None, "s4e06_fig"), cam=[[1.0, 0.5, 0.48], [1.08, 0.5, 0.52]]),
 shot("s4e06_forest", [
   b("F", "Three thousand years ago, in the Chandogya Upanishad, a father named Uddalaka did this with his son, Shvetaketu.", "mystery", sfx="twinkle"),
   b("F", "Shvetaketu studied the Vedas for twelve years. He came home at twenty-four, very, very proud. He thought he knew everything.", "tease", set={"s4e06_shveta": {"expr": "smug"}}),
   b("B", "Okay. I get it.", "disappointed", tts="[disappointed]Okay... [small]I get it."),
   b("F", "So his father asked: did you learn the thing by which the unheard becomes heard, and the unknown becomes known? And Shvetaketu said: what is that, sir?",
     "mystery", set={"s4e06_shveta": {"expr": "confused"}}, pause=0.8),
   b("F", "So the father taught him with experiments. Bring me a banyan fruit. Break it. Break a seed. What do you see? Nothing at all, sir.", "warm", set={"s4e06_uddalaka": {"expr": "smile"}}),
   b("F", "And he said: My dear, from this finest essence that you cannot see, this great banyan stands.", "wonder", sfx="gong", pause=1.4),
  ], cast=OLD, cam=[[1.0, 0.5, 0.5], [1.06, 0.5, 0.46]]),
 shot("kitchen_day", [
   b("N", "Next morning, Ma brought down the glass.", "neutral"),
   b("M", "Okay, scientist. Take out the salt.", "tease"),
   b("B", "I can't. It's dissolved. It's not there anymore.", "sure"),
   b("M", "Taste it from the top.", "warm", pause=0.4),
   b("B", "Salty.", "surprised", set={"baby": {"expr": "surprised"}}),
   b("M", "Now the middle. Now the bottom.", "warm"),
   b("B", "Salty. Salty! Ma, it's everywhere. It's in all of it.", "excited", set={"baby": {"expr": "shock"}}, hop=True, pause=0.6),
  ], cast=MA2("think", "smile", "s4e06_salt")),
 shot("s4e06_salt", [
   b("M", "You can't see it, and you can't pick it out. But it's in every single drop.", "warm", sfx="twinkle"),
   b("M", "That was Uddalaka's next experiment. Put salt in water, bring it in the morning. Taste it from the top, the middle, the bottom. Salty, salty, salty.", "tease"),
  ], cam=[[1.0, 0.5, 0.5], [1.1, 0.5, 0.48]], cap_box=True),
 shot("s4e06_forest", [
   b("M", "And he said: In the same way, my dear, you don't see the truth that is here, but it is right here.", "mystery", set={"s4e06_uddalaka": {"expr": "soft"}}),
   b("M", "That finest essence, the whole world has it as its Self. That is the truth. And you are that, Shvetaketu.", "wonder", set={"s4e06_shveta": {"expr": "surprised"}}, sfx="gong", pause=1.2),
   b("F", "Tat tvam asi. You are that. Some of the most famous words in all of Indian thought.", "whisper", set={"baba": {"enter": True}}, pause=1.0),
  ], cast=dict(OLD, baba=c(0.5, 0.85, "soft", y=0.9, z=-1))),
 shot("kitchen_day", [
   b("B", "So the thing that makes the banyan, and the thing in all the water that you can't see... I'm made of that too?", "wonder", set={"baby": {"expr": "think"}}),
   b("M", "That's what Uddalaka told his son. Nine times, with nine experiments. It's in the Upanishad of the Sama Veda, the same book as Satyakama, the boy who told the truth. And every time, he ended the same way. You are that.", "warm", set={"ma": {"expr": "soft"}}, pause=1.2),
  ], cast=MA2("think", "smile", "s4e06_salt")),
 shot("kitchen", [
   b("B", "Ma... sorry for saying actually about the rice.", "small", set={"baby": {"expr": "sad"}}),
   b("M", "Starch gelatinisation is very interesting, actually.", "laugh", set={"ma": {"expr": "laugh"}}, sfx="pop"),
   b("B", "I thought camp taught me everything. Then a glass of water and a tiny seed taught me something way bigger.", "warm", set={"baby": {"expr": "smile"}}),
   b("M", "That's what Shvetaketu learned too. The more you learn, the more you find out how much is still invisible.", "warm", pause=1.2),
  ], cast=MA2("sad", "smile")),
 shot("bedroom", [
   b("N", "That night, on the last page of her camp notebook, under all the formulas, Baby wrote:", "warm"),
   b("B", "Experiment one. Banyan seed. Nothing visible. A whole tree comes from it.", "sure", set={"baby": {"expr": "think"}}),
   b("B", "Experiment two. Salt in water. Can't see it. It's in every drop.", "sure"),
   b("B", "Conclusion. Tat tvam asi. You are that. Source: Chandogya Upanishad, Book 6. Also, Ma.", "proud", set={"baby": {"expr": "grin"}}, sfx="twinkle", pause=1.4),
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
 text("Explore with Baby", ["Stir salt into water, leave it overnight, and taste the top, middle and bottom.", "Break open a banyan or peepal fruit. How many seeds can you count?", "List five things that are real but you can't see. How do you know they're there?"]),
 text("Sources", ["Chandogya Upanishad 6.1 (paraphrase), 6.8.7, 6.12.1-2, 6.13.1-2.", "Callbacks: The Boy Who Told the Truth (S4 Ep 4, same Upanishad), Junior Science Camp experiments like Season 1."]),
 nxt("Next: The Mystery Spirit", "Season 4 · Ep 7"),
]
save("s4e06", "The Salt in the Water", S, CARDS)
