import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
os.environ.setdefault("BB_EXT", "s5e01")
from bbanim import ext; ext.load("s5e01")
from episodes.build.dsl import *
SOFA = {"baby": c(0.29, 0.92, "think"), "baba": c(0.73, 1.0, "smile")}
S = [
 title_shot("s5e01_sunhorse", "Baba & Baby. Season 5: The Action Manual", "Episode 1: The Partridge Problem", "Episode one: The Partridge Problem."),
 shot("living", [
   b("N", "The week after Durga Puja, Baba put a fat notebook on Baby's desk.", "neutral"),
   b("B", "The Action Manual? Homework? In the holidays? That's crazy work, Baba.", "whine", set={"baby": {"expr": "confused"}}),
   b("F", "It's empty. This season, the Yajur Veda, the Veda of action. Every rule you learn, you write in.", "warm"),
   b("B", "Bold of you to assume I'll learn two hundred rules.", "tease", set={"baby": {"expr": "smug"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "surprised", "s5e01_manual"), "baba": c(0.73, 1.0, "smile")}),
 shot("stairs", [
   b("N", "Baby and Rohan split a project on Sundarbans tigers, and met on the stairs to staple it.", "neutral"),
   b("B", "Bro. What is this?", "shocked", set={"baby": {"expr": "shock"}}, sfx="sting"),
   b("rohan", "The answers. Plus why.", "sure"),
   b("B", "Arrows. Bubbles. A tiger doing the backstroke. And a coffee ring!", "upset"),
   b("rohan", "Tea. It's a tea ring. Coffee would be disrespectful.", "sure", set={"rohan": {"expr": "smug"}}),
   b("N", "They made a bet. Lower mark carries the winner's school bag for a week.", "tease", sfx="boing", pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "happy", "s5e01_neat"), "rohan": c(0.73, 0.95, "happy", "s5e01_messy")}, music="fun"),
 shot("school", [
   b("banerjee", "Baby: eighteen out of twenty. Clear.", "warm"),
   b("banerjee", "Rohan: eighteen out of twenty. Explains things. Please keep your coffee away from my projects.", "tease", pause=0.4),
   b("rohan", "Tea!", "upset", set={"rohan": {"expr": "shock"}}, hop=True),
   b("B", "A tie?! Nobody carries anybody's bag?", "shocked", set={"baby": {"expr": "shock"}}, pause=1.0),
  ], cast={"baby": c(0.22, 0.85, "happy", y=0.98), "banerjee": c(0.52, 1.0, "smile"), "rohan": c(0.8, 0.85, "happy", y=0.98)}, music="fun"),
 shot("living", [
   b("F", "You and Rohan just did exactly what happened to the Yajur Veda. That's why there are two of them.", "tease", set={"baba": {"expr": "grin"}}),
   b("B", "Two Yajur Vedas? Okay. Spill.", "curious", set={"baby": {"expr": "surprised"}}, pause=0.8),
  ], cast=SOFA),
 shot("vyasa", [
   b("F", "Remember Vyasa's four boxes? The Yajur box went to Vaishampayana.", "warm"),
   b("B", "Tublu asked if it came with a hammer.", "laugh"),
   b("F", "His star student was a brilliant, very confident boy called Yajnavalkya.", "warm", pause=0.8),
  ], cam=[[1.0, 0.5, 0.5], [1.08, 0.5, 0.55]]),
 shot("s5e01_ashram", [
   b("F", "The Vishnu Purana tells it. One day the teacher made a terrible mistake, and needed help to put it right.", "mystery"),
   b("F", "Yajnavalkya stood up and said: why tire yourself with these weak students? I'll do it all myself.", "sure"),
   b("B", "Oof. The kid in every group project who says, just let me do it.", "tease"),
   b("F", "His teacher was furious. Then give back everything I taught you!", "upset", sfx="gong"),
   b("B", "How do you give back a lesson? Return to sender?", "curious", pause=0.6),
   b("F", "He threw it up.", "whisper", sfx="boing"),
   b("B", "What?!", "shocked", hop=True),
   b("F", "Every mantra, right there on the ground. Then he walked out.", "mystery", pause=1.0),
  ], cam=[[1.0, 0.5, 0.5], [1.06, 0.45, 0.55]]),
 shot("s5e01_partridges", [
   b("F", "The other students turned into partridges. Tittiri. And pecked up every last mantra.", "wonder", sfx="twinkle"),
   b("B", "Bird mode. First students in history to copy notes off the floor.", "laugh"),
   b("F", "That's why that Yajur Veda is called the Taittiriya. The partridge one.", "warm", pause=1.0),
  ], cam=[[1.0, 0.5, 0.55], [1.08, 0.5, 0.62]]),
 shot("living", [
   b("M", "Your Grandpa showed me this. In the Taittiriya, each mantra comes with lines on why you say it. All mixed together.", "warm", set={"ma": {"enter": True}}),
   b("B", "That's Rohan's project! Answers plus why!", "surprised", set={"baby": {"expr": "surprised"}}),
   b("M", "So people call it the Black Yajur Veda. Not bad. Just mixed, like ink all over the page.", "warm"),
   b("B", "So the Black Yajur is the copy with the comments switched on.", "tease", set={"baby": {"expr": "smug"}}),
   b("M", "Your Grandpa would have liked that.", "laugh", set={"ma": {"expr": "laugh"}}, pause=0.6),
   b("B", "And Yajnavalkya? Just a boy with no Veda now?", "sad", set={"baby": {"expr": "sad"}}, pause=0.6),
  ], cast={"baby": c(0.29, 0.92, "think"), "baba": c(0.73, 1.0, "smile"), "ma": c(0.52, 0.9, "smile", "tea", y=0.86, z=-1)}),
 shot("s5e01_sunhorse", [
   b("F", "He went to the Sun, and asked for the Yajur Veda fresh, the way no one had learned it before.", "mystery"),
   b("F", "And the Sun came as a horse. A Vaji. It taught him new mantras, clean and on their own. The Vajasaneyi. The horse one.", "wonder", sfx="twinkle"),
   hold(2.5),
  ], cam=[[1.0, 0.5, 0.5], [1.1, 0.5, 0.45]]),
 shot("s5e01_twoyajur", [
   b("F", "People call it the White Yajur Veda.", "warm"),
   b("B", "Clean answers. Numbered. In blue gel pen.", "thinking"),
   b("M", "Forty chapters, still recited two ways, the Madhyandina and the Kanva. And its last chapter has some of India's most famous lines.", "warm", pause=1.0),
  ], cap_box=True, cam=[[1.0, 0.5, 0.5], [1.04, 0.5, 0.52]]),
 shot("rooftop_day", [
   b("B", "Sun! Send me a clean version of my maths homework!", "excited", set={"baby": {"expr": "happy"}}),
   b("F", "Stop! Never look straight at the Sun. Not even with sunglasses. It can hurt your eyes without you feeling it.", "upset", set={"baba": {"enter": True, "expr": "shock"}}, sfx="whoosh"),
   b("N", "Baby stepped back, straight into Ma's wet bedsheet. Instant ghost.", "laugh", set={"baby": {"expr": "shock"}}, sfx="boing"),
   b("B", "Then how do you look at it?", "small"),
   b("F", "Look at its picture. Shoebox, pinhole at one end, white paper at the other. Back to the Sun.", "sure", set={"baba": {"expr": "smile", "prop": "shoebox"}}),
   b("N", "On the white paper, a small glowing circle appeared.", "wonder", sfx="twinkle"),
   b("F", "That light left the Sun about eight minutes and twenty seconds ago. Just to land on your paper.", "wonder"),
   b("B", "So the Sun is always eight minutes late. Like Rohan.", "laugh", set={"baby": {"expr": "grin"}}, pause=1.0),
  ], cast={"baby": c(0.3, 0.92, "happy"), "baba": c(0.72, 1.0, "smile")}),
 shot("stairs", [
   b("B", "So both are right. The partridges and the horse both saved the Veda.", "thinking", set={"baby": {"expr": "think"}}),
   b("F", "Two ways of doing the same thing right. That's the first rule of action.", "warm"),
   b("B", "Even Rohan's coffee one.", "tease", set={"baby": {"expr": "smug"}}),
   b("rohan", "Tea!", "upset", set={"rohan": {"enter": True, "expr": "shock"}}, sfx="pop", hop=True),
   b("N", "Next morning, they each carried the other's bag. Like two very tired partridges.", "laugh", pause=1.0),
  ], cast={"baby": c(0.22, 0.9, "happy"), "baba": c(0.52, 0.9, "smile", y=0.86, z=-1), "rohan": c(0.8, 0.85, "happy", y=1.0, z=1)}, music="fun"),
 shot("bedroom", [
   b("N", "That night, Baby opened The Action Manual to page one.", "warm"),
   b("B", "Rule one. There's more than one right way to do it. Respect both.", "proud", set={"baby": {"expr": "smile"}}),
   b("B", "Also. Do not throw up your homework. And never look at the Sun. Not even to download a Veda.", "laugh", set={"baby": {"expr": "grin"}}),
   b("F", "Next week, there's a fish.", "mystery", set={"baba": {"enter": True}}),
   b("B", "A fish? In the Yajur Veda?", "surprised", set={"baby": {"expr": "surprised"}}),
   b("F", "A very small fish. Who grows.", "tease", pause=1.4),
  ], cast={"baby": c(0.29, 0.92, "think", "s5e01_manual"), "baba": c(0.73, 1.0, "smile")}),
]
CARDS = [
 drop(),
 verse("BhP 12.6.65", "Bhagavata Purana · 12.6.65 · first half", "यजूंषि तित्तिरा भूत्वा\nतल्लोलुपतयाददुः", "yajūṃṣi tittirā bhūtvā\ntal-lolupatayādaduḥ", "Eager for those Yajus mantras, they became partridges and picked them up."),
 verse("BhP 12.6.65", "Bhagavata Purana · 12.6.65 · second half", "तैत्तिरीया इति यजुः-\nशाखा आसन् सुपेशलाः", "taittirīyā iti yajuḥ-\nśākhā āsan supeśalāḥ", "So these beautiful branches of the Yajur Veda were called Taittiriya."),
 verse("BhP 12.6.73", "Bhagavata Purana · 12.6.73 · first half", "एवं स्तुतः स भगवान्\nवाजिरूपधरो रविः", "evaṃ stutaḥ sa bhagavān\nvāji-rūpa-dharo raviḥ", "Praised like this, the Sun took the form of a horse..."),
 verse("BhP 12.6.73", "Bhagavata Purana · 12.6.73 · second half", "यजूंष्ययातयामानि\nमुनयेऽदात् प्रसादितः", "yajūṃṣy ayāta-yāmāni\nmunaye 'dāt prasāditaḥ", "...and, pleased, gave the sage fresh Yajus mantras no one had learned before."),
 text("Nugget", ["One Yajur Veda came out mixed with its explanations (the partridges' Black one). The other came out clean (the horse's White one).", "Both are right. There's more than one right way to do a thing."]),
 text("Explore with Baby", ["Write how to make tea twice: just the steps, then with a 'why' after each step.", "Sun in a shoebox: pinhole at one end, white paper at the other, your back to the Sun. Never look at the Sun itself, not even with sunglasses.", "Start your own Action Manual. Write Rule 1 on page one."]),
 text("Sources", ["Vishnu Purana 3.5 (Wilson); Bhagavata Purana 12.6.61-74 (verses 65, 73, 74). White Yajur: Vajasaneyi, 40 chapters. Black: Taittiriya, Maitrayani, Kathaka.", "Sun safety: NASA Eclipse Safety and Box Pinhole Projector. Light from the Sun takes about 8 min 20 s: Smithsonian Air and Space Museum.", "Callback: One Veda, Four Boxes (S2 Ep 4)."]),
 nxt("Next: The Fish That Grew", "Season 5 · Ep 2"),
]
save("s5e01", "The Partridge Problem", S, CARDS)
