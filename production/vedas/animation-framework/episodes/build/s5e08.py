import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
# Rewrite 2026-12-14 (more humour + one real-life useful bit): flash-to-thunder counting ("one rasgulla, two
# rasgulla", divide by three for kilometres), "when thunder roars, go indoors", stay off the roof, wait 30 minutes;
# Prajapati's one-word homework; payoff: Tublu's game had, in fact, saved, and he wants actual rasgullas.
CAM = [[1.0, 0.5, 0.5], [1.05, 0.5, 0.52]]
PAIR = {"baby": c(0.29, 0.95, "think"), "baba": c(0.73, 1.0, "smile", "torch")}
S = [
 title_shot("s5e08_storm", "Baba & Baby. Season 5: The Action Manual", "Episode 8: Da Da Da", "Episode eight: Da, Da, Da."),
 shot("s5e08_storm", [
   b("N", "At five forty, the sky over Kolkata went the colour of a bruise. The April storm. Kalbaishakhi.", "mystery"),
   b("N", "Baby ran up to the roof to rescue her plants. Somebody's bedsheet flew past like a ghost.", "excited", set={"baby": {"enter": True}}, sfx="whoosh"),
   b("N", "Then a white flash, and a crack of thunder.", "whisper", sfx="s5e08_crack", sfx_at=0.4, pause=1.4, set={"baby": {"expr": "shock"}}),
   b("B", "Nope. Nope. Nope.", tts="[shocked]Nope. Nope. [wail]Nope!", hop=True),
   b("N", "She dropped the tulsi pot and ran back down with only the chilli plant.", "laugh", sfx="boing", pause=0.6),
  ], music="fun", cast={"baby": c(0.5, 1.15, "scared")}, cam=CAM),
 shot("s5e08_stairs", [
   b("F", "Never the roof, in lightning. Not for the tulsi. Not for anything.", "sure", set={"baba": {"expr": "neutral"}}),
   b("B", "The chilli was very brave, though.", "small"),
   b("F", "The chilli is a chilli. You are the only Baby we have.", tts="[sure]The chilli is a chilli. [warm]You are the only Baby we have.", set={"baba": {"expr": "smile"}}),
   b("N", "Then the lights went out.", "whisper", sfx="powerdown", pause=0.6),
  ], cast={"baby": c(0.29, 0.95, "sad"), "baba": c(0.73, 1.0, "neutral")}, cam=CAM),
 shot("s5e08_stairs", [
   b("mishti", "Power cut!", "shocked"),
   b("bonny", "The lift! Haru-da's stuck in the lift!", "shocked", hop=True),
   b("N", "Soon half the building was on the stairs. The Ghosh twins brought biscuits.", "warm"),
   b("N", "Mrs Chakraborty, who was eighty-one, sat on the bottom step in her shawl, looking very small.", "sad", set={"s5e08_chakra": {"enter": True}}, pause=0.6),
  ], cast={"mishti": c(0.27, 0.8, "shock", y=0.92), "bonny": c(0.73, 0.8, "shock", y=0.92), "s5e08_chakra": c(0.5, 0.82, "sad", y=0.94, z=-1)}, cam=CAM),
 shot("s5e08_stairs", [
   b("N", "And Tublu, who was seven, was having the tantrum of the century.", "tease", sfx="sting"),
   b("tublu", "My game was SAVING! Ninety-nine percent! The WiFi DIED!", tts="[whine]My game was saving! [upset]Ninety-nine percent! [wail]The WiFi died!", set={"tublu": {"expr": "wail"}}),
   b("N", "He threw his slipper. It hit Bonny.", "laugh", sfx="boing", set={"bonny": {"expr": "shock"}}),
   b("B", "Bro. Lock in.", tts="[tease]Bro. [sure]Lock in.", set={"baby": {"enter": True}}, pause=0.6),
  ], cast={"tublu": c(0.27, 0.85, "wail", y=0.92), "bonny": c(0.73, 0.82, "confused", y=0.92), "baby": c(0.5, 0.9, "smug", y=0.94, z=1)}, cam=CAM),
 shot("s5e08_stairs", [
   b("N", "The window flashed white.", "mystery", sfx="twinkle"),
   b("F", "Count. Out loud.", "sure"),
   b("B", "One rasgulla. Two rasgulla. Three rasgulla. Four rasgulla. Five rasgulla. Six...", tts="[curious]One rasgulla. Two rasgulla. Three rasgulla. Four rasgulla. Five rasgulla. [surprised]Six...", sfx="s5e08_crack", sfx_at=0.9),
   b("F", "Six seconds. Divide by three: two kilometres. Light reaches us at once, but sound walks. About three seconds for every kilometre.", tts="[sure]Six seconds. Divide by three: two kilometres. [warm]Light reaches us at once, but sound walks. [sure]About three seconds for every kilometre."),
   b("F", "If you can hear thunder, lightning can reach you. When thunder roars, go indoors. No roofs, no trees.", "sure"),
   b("B", "And rasgullas, because one Mississippi is too far from Kolkata.", "tease", set={"baby": {"expr": "grin"}}),
   b("tublu", "Now I'm hungry.", "whine", sfx="pop", pause=0.6),
  ], cast={"baby": c(0.29, 0.95, "think"), "baba": c(0.73, 1.0, "smile", "torch"), "tublu": c(0.5, 0.8, "sad", y=0.94, z=-1)}, cam=CAM),
 shot("s5e08_stairs", [
   b("N", "Then the thunder rolled again, long and low.", "mystery", sfx="s5e08_thunder", pause=1.2),
   b("N", "Da... da... da...", "whisper", tts="[whisper]Da... da... da...", pause=0.8),
   b("B", "It sounded like it was saying something.", "curious"),
   b("F", "It was. Remember Yajnavalkya, who walked off with the thousand cows? In his Upanishad, the Brihadaranyaka, from the White Yajur Veda, there's a very short story.", tts="[mystery]It was. [tease]Remember Yajnavalkya, who walked off with the thousand cows? [warm]In his Upanishad, the Brihadaranyaka, from the White Yajur Veda, there's a very short story.", pause=0.6),
  ], cast=PAIR, cam=CAM),
 shot("s5e08_prajapati", [
   b("F", "Prajapati, the father of all creatures, had three kinds of children. The gods. The humans. And the asuras, the demons.", "mystery", sfx="gong"),
   b("F", "At the end, they said: teach us something.", "warm"),
   b("F", "To the gods, Prajapati said just one syllable. Da. Did you understand?", tts="[mystery]To the gods, Prajapati said just one syllable. [whisper]Da. [curious]Did you understand?", sfx="twinkle"),
   b("B", "Da? That's like replying k to a really long message.", tts="[surprised]Da? [tease]That's like replying kay to a really long message.", sfx="pop"),
   b("F", "The gods said: you told us damyata. Control yourselves. They had everything, and never stopped.", tts="[sure]The gods said: you told us damyata. [mystery]Control yourselves. [warm]They had everything, and never stopped."),
   b("N", "Tublu looked at his slipper.", "tease", pause=0.6),
   b("F", "The humans heard datta. Give. Because humans hold on to things. Mine, mine, mine.", tts="[warm]The humans heard datta. Give. [tease]Because humans hold on to things. Mine, mine, mine."),
   b("N", "The twins loosened their grip on the biscuits. Slightly.", "laugh"),
   b("F", "The asuras heard dayadhvam. Be kind. Because they were cruel. And each time, Prajapati said: Om. You have understood.", tts="[mystery]The asuras heard dayadhvam. Be kind. [sad]Because they were cruel. [warm]And each time, Prajapati said: Om. You have understood.", pause=0.8),
  ], cam=[[1.0, 0.5, 0.48], [1.08, 0.5, 0.55]]),
 shot("s5e08_three", [
   b("B", "One syllable. Three answers. Prajapati invented one-word homework.", tts="[wonder]One syllable. Three answers. [tease]Prajapati invented one-word homework."),
   b("F", "And the thunder still repeats it. Da, da, da. Control yourselves. Give. Be kind.", tts="[mystery]And the thunder still repeats it. [whisper]Da, da, da. [mystery]Control yourselves. Give. Be kind.", pause=0.4),
   b("B", "One rasg...", "curious", sfx="s5e08_crack", sfx_at=0.3, pause=1.2),
   b("twins", "Aaaah! The biscuits!", tts="[wail]Aaaah! [upset]The biscuits!"),
   b("B", "Less than one rasgulla. That was right on top of us.", "whisper", pause=0.8),
  ], cam=[[1.0, 0.5, 0.5], [1.06, 0.5, 0.56]]),
 shot("s5e08_stairs", [
   b("dutta", "The manual crank is in the machine room. I need two people and a torch.", "sure", set={"dutta": {"enter": True}}),
   b("N", "Baba went. Mishti's dad switched off the lift's power first. Somebody's mother made tea. Twenty minutes later, Haru-da stepped out, sweaty and grinning.", tts="[excited]Baba went. [sure]Mishti's dad switched off the lift's power first. [warm]Somebody's mother made tea. [excited]Twenty minutes later, Haru-da stepped out, sweaty and grinning.", sfx="twinkle", set={"haru": {"enter": True}}),
   b("B", "Datta. Give. Everybody gave something.", tts="[whisper]Datta. [wonder]Give. Everybody gave something.", set={"baby": {"enter": True}}, pause=0.8),
  ], cast={"dutta": c(0.73, 0.9, "neutral", "lantern", y=0.92), "haru": c(0.27, 0.92, "happy", y=0.92), "baby": c(0.5, 0.82, "happy", y=0.95, z=1)}, cam=CAM),
 shot("s5e08_stairs", [
   b("tublu", "Sorry I threw my slipper, Bonny. The game can restart. It's fine.", tts="[small]Sorry I threw my slipper, Bonny. [sure]The game can restart. It's fine."),
   b("bonny", "Okay. Biscuit?", "warm", set={"bonny": {"expr": "smile"}}),
   b("B", "Damyata. Control yourself. He actually did it.", tts="[whisper]Damyata. Control yourself. [surprised]He actually did it.", set={"baby": {"enter": True}}, pause=0.8),
  ], cast={"tublu": c(0.27, 0.85, "sad", y=0.92), "bonny": c(0.73, 0.82, "neutral", y=0.92), "baby": c(0.5, 0.9, "surprised", y=0.95, z=1)}, cam=CAM),
 shot("s5e08_stairs", [
   b("N", "Baby sat beside Mrs Chakraborty, and gave her the last two biscuits.", "warm", set={"baby": {"enter": True}}),
   b("B", "Mrs Chakraborty, what's the biggest storm you remember?", "curious"),
   b("N", "A cyclone, when her father carried her to school through the flood. Baby asked four follow-up questions.", "laugh", set={"s5e08_chakra": {"expr": "smile"}, "baby": {"expr": "happy"}}, pause=0.8),
  ], cast={"s5e08_chakra": c(0.73, 0.95, "sad"), "baby": c(0.29, 0.95, "soft")}, cam=CAM),
 shot("kitchen", [
   b("N", "At eight fifteen, the power came back. Tublu's game had, in fact, saved.", "laugh", sfx="powerup"),
   b("B", "Flash. One rasgulla, two rasgulla... thirty-one! Ten kilometres. It's going.", tts="[curious]Flash. One rasgulla, two rasgulla... [excited]thirty-one! [sure]Ten kilometres. It's going.", sfx="s5e08_thunder", sfx_at=0.8),
   b("F", "Then we wait thirty minutes after the last thunder, before anyone goes up for a tulsi pot.", "sure"),
   b("B", "The tulsi is very patient.", "tease", pause=0.6),
  ], cast={"baby": c(0.29, 0.95, "think"), "baba": c(0.73, 1.0, "smile")}, cam=CAM),
 shot("kitchen", [
   b("M", "Do you know the last line of that verse? Your Grandpa loved it. Therefore, learn these three. Self-control. Giving. Kindness.", tts="[warm]Do you know the last line of that verse? Your Grandpa loved it. [mystery]Therefore, learn these three. Self-control. Giving. Kindness.", set={"ma": {"enter": True}}),
   b("M", "And a hundred years ago, the poet T. S. Eliot ended a famous English poem with these words.", "warm"),
   b("B", "Datta. Dayadhvam. Damyata. Shantih, shantih, shantih. Peace, peace, peace.", tts="[wonder]Datta. Dayadhvam. Damyata. [whisper]Shantih, shantih, shantih. [warm]Peace, peace, peace."),
   b("tublu", "Aunty? Are there any actual rasgullas?", tts="[curious]Aunty? [whine]Are there any actual rasgullas?", set={"tublu": {"enter": True}}, sfx="pop"),
   b("M", "In the fridge. Self-control. Giving. One each.", tts="[laugh]In the fridge. [tease]Self-control. Giving. One each.", set={"ma": {"expr": "laugh"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.95, "think"), "ma": c(0.73, 0.95, "smile", "s5e08_poem"), "tublu": c(0.5, 0.8, "smile", y=0.94, z=-1)}, cam=CAM),
 shot("bedroom", [
   b("B", "Rule eight. When the thunder says da, check which one you need. Control. Give. Kind. Probably all three. And stay off the roof.", tts="[proud]Rule eight. [mystery]When the thunder says da, check which one you need. [sure]Control. Give. Kind. [tease]Probably all three. [sure]And stay off the roof.", pause=0.8),
   b("N", "From the street came the sound of Bhulu, barking at the dripping trees. Then, suddenly, it stopped.", tts="[warm]From the street came the sound of Bhulu, barking at the dripping trees. [whisper]Then, suddenly, it stopped.", set={"baby": {"expr": "confused"}}, pause=1.2),
  ], cast={"baby": c(0.5, 1.15, "smile", "s5e08_manual")}, cam=CAM),
 shot("s5e08_gate", [
   b("N", "The next morning, Bhulu's food bowl by the gate was still full.", "sad", pause=1.6),
  ], music="mystic", cap_box=True, cam=[[1.0, 0.5, 0.5], [1.1, 0.3, 0.6]]),
]
CARDS = [
 drop(),
 verse("BU 5.2.1", "Brihadaranyaka Upanishad 5.2.1", "तेभ्यो हैतदक्षरमुवाच\nद इति", "tebhyo haitad akṣaram uvāca\nda iti", "To them (the gods) he said the syllable: \"Da\"."),
 verse("BU 5.2.3", "Brihadaranyaka Upanishad 5.2.3", "तदेतदेवैषा दैवी वागनुवदति\nस्तनयित्नुर्द द द इति", "tad etad evaiṣā daivī vāg anuvadati\nstanayitnur da da da iti", "The divine voice, the thunder, repeats it: \"Da, Da, Da\"."),
 verse("BU 5.2.3", "Brihadaranyaka Upanishad 5.2.3", "दाम्यत दत्त दयध्वमिति", "dāmyata datta dayadhvam iti", "Control yourselves. Give. Be kind."),
 verse("BU 5.2.3", "Brihadaranyaka Upanishad 5.2.3 · Ma's line", "तदेतत्त्रयं शिक्षेद्\nदमं दानं दयामिति", "tad etat trayaṃ śikṣed\ndamaṃ dānaṃ dayām iti", "So learn these three: self-control, giving, kindness."),
 text("Nugget", ["The thunder says only \"Da\".", "Everyone hears what they need: control yourself, give, be kind. Listen for yours, from indoors."]),
 text("Explore with Baby", ["From indoors, count seconds from flash to thunder. Divide by 3 = kilometres away. Coming or going?", "Hear thunder? Go indoors, off roofs, away from trees and taps. Wait 30 minutes after the last one.", "At every thunderclap, say which Da you need today: control, give or kind."]),
 text("Sources", ["Brihadaranyaka Upanishad 5.2.1-3 (White Yajur Veda). T. S. Eliot, The Waste Land (1922), last lines.", "Lightning safety: NOAA / US National Weather Service; India's NDMA. Callbacks: S5 Ep 7, S5 Ep 6."]),
 nxt("Next: The Boy Who Argued With Death", "Season 5 · Ep 9 · Finale"),
]
save("s5e08", "Da Da Da", S, CARDS)
