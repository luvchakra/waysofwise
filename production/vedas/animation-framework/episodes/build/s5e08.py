import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
CAM = [[1.0, 0.5, 0.5], [1.05, 0.5, 0.52]]
PAIR = {"baby": c(0.29, 0.95, "think"), "baba": c(0.73, 1.0, "smile", "torch")}
S = [
 title_shot("s5e08_storm", "Baba & Baby. Season 5: The Action Manual", "Episode 8: Da Da Da", "Episode eight: Da, Da, Da."),
 shot("s5e08_storm", [
   b("N", "At five forty in the afternoon, the sky over Kolkata went the colour of a bruise.", "mystery"),
   b("N", "The April storm. Kalbaishakhi. Baby ran up to the roof to rescue her plants.", "excited", set={"baby": {"enter": True}}),
   b("N", "The wind came like a train. Somebody's bedsheet flew past like a ghost.", "excited", sfx="whoosh"),
   b("N", "Then, the first crack of thunder.", "whisper", sfx="s5e08_crack", sfx_at=0.6, pause=1.6, set={"baby": {"expr": "shock"}}),
   b("B", "Nope. Nope. Nope.", tts="[shocked]Nope. Nope. [wail]Nope!", hop=True),
   b("N", "She dropped the tulsi pot and ran back down with only the chilli plant.", "laugh", sfx="boing", pause=0.8),
  ], music="fun", cast={"baby": c(0.5, 1.15, "scared")}, cam=CAM),
 shot("s5e08_stairs", [
   b("N", "Halfway down the stairs, the lights went out.", "whisper", sfx="powerdown", pause=0.6),
   b("mishti", "Power cut!", "shocked"),
   b("bonny", "The lift! Someone's stuck in the lift!", "shocked", hop=True),
   b("N", "It was Haru-da, the liftman, stuck between two floors.", "disappointed", pause=0.6),
   b("N", "Soon half the building was sitting on the stairs. The Ghosh twins brought biscuits.", "warm"),
   b("N", "Mrs Chakraborty, who was eighty-one, sat on the bottom step in her shawl, looking very small.", "sad", set={"s5e08_chakra": {"enter": True}}, pause=0.6),
  ], cast={"mishti": c(0.27, 0.8, "shock", y=0.92), "bonny": c(0.73, 0.8, "shock", y=0.92), "s5e08_chakra": c(0.5, 0.82, "sad", y=0.94, z=-1)}, cam=CAM),
 shot("s5e08_stairs", [
   b("N", "And Tublu, who was seven, was having the tantrum of the century.", "tease", sfx="sting"),
   b("tublu", "My game was SAVING! It was at ninety-nine percent! The WiFi DIED! I'm going to lose EVERYTHING!", tts="[whine]My game was saving! [upset]It was at ninety-nine percent! [wail]The WiFi died! I'm going to lose everything!", set={"tublu": {"expr": "wail"}}),
   b("N", "He kicked the step. He threw his slipper. It hit Bonny.", "laugh", sfx="boing", set={"bonny": {"expr": "shock"}}),
   b("B", "Bro. Lock in.", tts="[tease]Bro. [sure]Lock in.", set={"baby": {"enter": True}}),
   b("N", "Then the thunder came again, long and low. The window rattled.", "mystery", sfx="s5e08_thunder", pause=1.4),
   b("N", "Da... da... da...", "whisper", tts="[whisper]Da... da... da...", pause=1.0),
  ], cast={"tublu": c(0.27, 0.85, "wail", y=0.92), "bonny": c(0.73, 0.82, "confused", y=0.92), "baby": c(0.5, 0.9, "smug", y=0.94, z=1)}, cam=CAM),
 shot("s5e08_stairs", [
   b("B", "Did you hear that? It sounded like it was saying something.", tts="[surprised]Did you hear that? [curious]It sounded like it was saying something."),
   b("F", "It was. It's been saying the same thing for about three thousand years.", "mystery", set={"baba": {"expr": "smug"}}),
   b("F", "Remember Yajnavalkya? The sage who walked off with King Janaka's thousand cows?", "tease"),
   b("B", "The cow prize guy. Obviously.", "proud", set={"baby": {"expr": "grin"}}),
   b("F", "He's the star of the Brihadaranyaka Upanishad, from the White Yajur Veda. And near the end, there's a very short story.", "warm", pause=0.8),
  ], cast=PAIR, cam=CAM),
 shot("s5e08_prajapati", [
   b("F", "Prajapati, the father of all creatures, had three kinds of children. The gods. The humans. And the asuras, the demons.", "mystery", sfx="gong"),
   b("F", "All three studied with him. At the end, they said: please, teach us something.", "warm"),
   b("rohan", "Like a final exam.", "curious"),
   b("F", "First the gods came. And Prajapati said just one syllable. Da. Then he asked: did you understand?", tts="[mystery]First the gods came. And Prajapati said just one syllable. [whisper]Da. [curious]Then he asked: did you understand?", sfx="twinkle"),
   b("B", "That's it? Da? That's like replying k to a really long message.", tts="[surprised]That's it? Da? [tease]That's like replying kay to a really long message.", sfx="pop"),
   b("F", "The gods said: we understood. You told us damyata. Control yourselves. The gods had everything, and never stopped.", tts="[sure]The gods said: we understood. You told us damyata. [mystery]Control yourselves. [warm]The gods had everything, and never stopped.", pause=0.6),
   b("N", "Tublu looked at his slipper.", "tease", pause=0.8),
   b("F", "Then the humans came. Da. And they heard datta. Give. Because humans are always holding on to things. Mine, mine, mine.", tts="[warm]Then the humans came. [whisper]Da. [mystery]And they heard datta. Give. [tease]Because humans are always holding on to things. Mine, mine, mine."),
   b("bonny", "And the demons?", "curious"),
   b("F", "The asuras came last. Da. And they heard dayadhvam. Be kind. Because the asuras were cruel.", tts="[mystery]The asuras came last. [whisper]Da. [mystery]And they heard dayadhvam. Be kind. [sad]Because the asuras were cruel."),
   b("F", "And each time, Prajapati said: Om. Yes. You have understood.", "warm", pause=1.0),
  ], cam=[[1.0, 0.5, 0.48], [1.08, 0.5, 0.55]]),
 shot("s5e08_three", [
   b("B", "One syllable. Three answers.", "wonder"),
   b("F", "Each one heard exactly what they needed. And the thunder still repeats it.", "mystery"),
   b("F", "Da, da, da. Control yourselves. Give. Be kind.", tts="[whisper]Da, da, da. [mystery]Control yourselves. Give. Be kind.", pause=0.4),
   b("N", "Right on cue, the thunder rolled again.", "excited", sfx="s5e08_crack", sfx_at=0.4, pause=1.4),
   b("twins", "Aaaah! The biscuits!", tts="[wail]Aaaah! [upset]The biscuits!", pause=0.8),
  ], cam=[[1.0, 0.5, 0.5], [1.06, 0.5, 0.56]]),
 shot("s5e08_stairs", [
   b("N", "From the lift shaft, very faintly, Haru-da called for help.", "mystery"),
   b("dutta", "The manual crank is in the machine room. I need two people and a torch.", "sure", set={"dutta": {"enter": True}}),
   b("N", "Baba went. Rohan's father went. Mishti's dad brought his tool bag. Somebody's mother made tea.", "excited"),
   b("N", "Twenty minutes later, the doors opened, and Haru-da stepped out, sweaty and grinning.", "excited", sfx="twinkle", set={"haru": {"enter": True}}),
   b("N", "Everyone clapped.", "laugh", pause=0.6),
   b("B", "Datta. Give. Everybody gave something.", tts="[whisper]Datta. [wonder]Give. Everybody gave something.", set={"baby": {"enter": True}}, pause=0.8),
  ], cast={"dutta": c(0.73, 0.9, "neutral", "lantern", y=0.92), "haru": c(0.27, 0.92, "happy", y=0.92), "baby": c(0.5, 0.82, "happy", y=0.95, z=1)}, cam=CAM),
 shot("s5e08_stairs", [
   b("N", "Meanwhile, Tublu had gone very quiet. He picked up his slipper.", "warm"),
   b("tublu", "Sorry I threw my slipper, Bonny. The game can restart. It's fine.", tts="[small]Sorry I threw my slipper, Bonny. [sure]The game can restart. It's fine."),
   b("bonny", "Okay. Biscuit?", "warm", set={"bonny": {"expr": "smile"}}),
   b("B", "Damyata. Control yourself. He actually did it.", tts="[whisper]Damyata. Control yourself. [surprised]He actually did it.", set={"baby": {"enter": True}}, pause=0.8),
  ], cast={"tublu": c(0.27, 0.85, "sad", y=0.92), "bonny": c(0.73, 0.82, "neutral", y=0.92), "baby": c(0.5, 0.9, "surprised", y=0.95, z=1)}, cam=CAM),
 shot("s5e08_stairs", [
   b("N", "And Baby noticed Mrs Chakraborty, shivering on the bottom step. Nobody had spoken to her in half an hour.", "sad"),
   b("N", "Baby sat down next to her, and gave her the last two biscuits.", "warm", set={"baby": {"enter": True}}),
   b("B", "Mrs Chakraborty, what's the biggest storm you remember?", "curious"),
   b("N", "Mrs Chakraborty told her about the cyclone of her childhood, when her father carried her to school on his shoulders through the flood.", "wonder", set={"s5e08_chakra": {"expr": "smile"}}),
   b("N", "It was a very good story. Baby asked four follow-up questions.", "laugh", set={"baby": {"expr": "happy"}}, pause=0.8),
  ], cast={"s5e08_chakra": c(0.73, 0.95, "sad"), "baby": c(0.29, 0.95, "soft")}, cam=CAM),
 shot("kitchen", [
   b("N", "At eight fifteen, the power came back. Tublu's game had, in fact, saved.", "laugh", sfx="powerup"),
   b("M", "I heard you all on the stairs. Do you know the last line of that story? Your Grandpa loved it.", "warm", set={"ma": {"enter": True}}),
   b("M", "After the thunder, the verse says: therefore, learn these three. Self-control. Giving. Kindness.", "mystery"),
   b("B", "Damam, danam, dayam. For everybody. Not just gods, or humans, or demons.", tts="[wonder]Damam, danam, dayam. [sure]For everybody. Not just gods, or humans, or demons."),
   b("M", "Because every one of us is a bit of all three.", "warm", set={"ma": {"expr": "soft"}}, pause=0.8),
  ], cast={"baby": c(0.29, 0.95, "think"), "ma": c(0.73, 0.95, "smile")}, cam=CAM),
 shot("kitchen", [
   b("M", "And a lovely thing: a hundred years ago, the poet T. S. Eliot ended one of the most famous English poems with these words.", "warm", set={"ma": {"enter": True}}),
   b("B", "Datta. Dayadhvam. Damyata. Shantih, shantih, shantih.", tts="[wonder]Datta. Dayadhvam. Damyata. [whisper]Shantih, shantih, shantih.", set={"baby": {"expr": "surprised"}}),
   b("B", "Peace, peace, peace. From the Kolkata thunder to an English poem.", "proud"),
   b("M", "Well. From Prajapati's thunder. But yes.", tts="[tease]Well. From Prajapati's thunder. [laugh]But yes.", set={"ma": {"expr": "laugh"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.95, "think"), "ma": c(0.73, 0.95, "smile", "s5e08_poem")}, cam=CAM),
 shot("bedroom", [
   b("N", "That night, Baby opened THE ACTION MANUAL and wrote:", "warm", sfx="pop"),
   b("B", "Rule eight. When the thunder says da, check which one you need. Control yourself. Give. Be kind. Probably all three.", tts="[proud]Rule eight. [mystery]When the thunder says da, check which one you need. [sure]Control yourself. Give. Be kind. [tease]Probably all three.", pause=1.0),
   b("N", "From the street below came the sound of Bhulu, barking at the dripping trees.", "warm", pause=0.6),
   b("N", "Then, suddenly, it stopped.", "whisper", set={"baby": {"expr": "confused"}}, pause=1.2),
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
 text("Nugget", ["The thunder says only \"Da\".", "Everyone hears what they need: control yourself, give, be kind. Listen for yours."]),
 text("Explore with Baby", ["Next storm, at every thunderclap, say which Da you need today.", "Make a chart: Control, Give, Kind. Add one thing a day.", "Ask the oldest person you know about their biggest storm. Ask four follow-up questions."]),
 text("Sources", ["Brihadaranyaka Upanishad 5.2.1-3 (White Yajur Veda). T. S. Eliot, The Waste Land (1922), last lines.", "Callbacks: The Cow Prize Debate (S5 Ep 7), Lead Me From Fake to Real (S5 Ep 6)."]),
 nxt("Next: The Boy Who Argued With Death", "Season 5 · Ep 9 · Finale"),
]
save("s5e08", "Da Da Da", S, CARDS)
