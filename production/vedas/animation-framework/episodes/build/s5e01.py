import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
os.environ.setdefault("BB_EXT", "s5e01")
from bbanim import ext; ext.load("s5e01")
from episodes.build.dsl import *
SOFA = {"baby": c(0.29, 0.92, "think"), "baba": c(0.73, 1.0, "smile")}
S = [
 title_shot("s5e01_sunhorse", "Baba & Baby. Season 5: The Action Manual", "Episode 1: The Partridge Problem", "Episode one: The Partridge Problem."),
 shot("living", [
   b("N", "The day after Kali Puja, Baba put a fat notebook on Baby's desk.", "neutral"),
   b("B", "The Action Manual? Homework? On a holiday? That's crazy work, Baba.", "whine", set={"baby": {"expr": "confused"}}),
   b("F", "It's empty. This season is the Yajur Veda, the Veda of action.", "warm"),
   b("F", "Every time you learn a rule for doing things, you write it in.", "warm"),
   b("B", "Bold of you to assume I'll learn two hundred rules.", "tease", set={"baby": {"expr": "smug"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "surprised", "s5e01_manual"), "baba": c(0.73, 1.0, "smile")}),
 shot("stairs", [
   b("N", "The group project was on Sundarbans tigers. Baby and Rohan split it, and met on the stairs to staple it together.", "neutral"),
   b("N", "That's when they saw the problem.", "mystery", sfx="sting", pause=0.6),
   b("B", "Bro. What is this?", "shocked", set={"baby": {"expr": "shock"}}),
   b("rohan", "It's the answers. Plus why.", "sure"),
   b("B", "Arrows. Bubbles. A swimming tiger. And a coffee ring!", "upset"),
   b("rohan", "It's tea. And answers without why are just vibes.", "tease", set={"rohan": {"expr": "smug"}}),
   b("N", "They agreed to hand in both. The loser carries the winner's bag for a week.", "tease", sfx="boing", pause=1.0),
  ], cast={"baby": c(0.29, 0.92, "happy", "s5e01_neat"), "rohan": c(0.73, 0.95, "happy", "s5e01_messy")}, music="fun"),
 shot("school", [
   b("banerjee", "Baby: eighteen out of twenty. Yours is clear.", "warm"),
   b("banerjee", "Rohan: eighteen out of twenty. Yours explains. And please keep tea away from my projects.", "tease", pause=0.4),
   b("B", "A tie?!", "shocked", set={"baby": {"expr": "shock"}}, hop=True),
   b("rohan", "Nobody carries anybody's bag.", "disappointed", set={"rohan": {"expr": "sad"}}, pause=1.0),
  ], cast={"baby": c(0.22, 0.85, "happy", y=0.98), "banerjee": c(0.52, 1.0, "smile"), "rohan": c(0.8, 0.85, "happy", y=0.98)}, music="fun"),
 shot("living", [
   b("B", "Both right, Baba. Make it make sense.", "whine", set={"baby": {"expr": "sad"}}),
   b("F", "You and Rohan just did exactly what happened to the Yajur Veda. That's why there are two of them.", "tease", set={"baba": {"expr": "grin"}}),
   b("B", "Two Yajur Vedas? Okay. Spill.", "curious", set={"baby": {"expr": "surprised"}}, pause=0.8),
  ], cast=SOFA),
 shot("vyasa", [
   b("F", "Remember Vyasa, from Grandpa's trunk? He split the Veda into four boxes.", "warm"),
   b("B", "And the Yajur box went to Vaishampayana. Tublu wanted to know if it came with a hammer.", "laugh"),
   b("F", "Vaishampayana taught it to his students. The star student was a brilliant, very confident boy called Yajnavalkya.", "warm", pause=1.0),
  ], cam=[[1.0, 0.5, 0.5], [1.08, 0.5, 0.55]]),
 shot("s5e01_ashram", [
   b("F", "The Vishnu Purana tells it. One day the teacher made a terrible mistake, and needed a hard ritual to put it right.", "mystery"),
   b("F", "Yajnavalkya stood up and said: why tire yourself with these weak students? I'll do it all myself.", "sure"),
   b("B", "Oof. Main character energy.", "tease"),
   b("F", "His teacher was furious. You insult my other students? Then give back everything I taught you.", "upset", sfx="gong"),
   b("B", "How do you give back a lesson?", "curious", pause=0.6),
   b("F", "He threw it up.", "whisper", sfx="boing"),
   b("B", "What?!", "shocked", hop=True),
   b("F", "Every mantra, right there on the ground. Then he walked out.", "mystery", pause=1.0),
  ], cam=[[1.0, 0.5, 0.5], [1.06, 0.45, 0.55]]),
 shot("s5e01_partridges", [
   b("F", "The other students didn't want those mantras wasted. But nobody picks up something that's been thrown up.", "tease"),
   b("F", "So they turned into partridges. Tittiri. And pecked up every last one.", "wonder", sfx="twinkle"),
   b("B", "Bird mode. Respect.", "laugh"),
   b("F", "That's why that Yajur Veda is called the Taittiriya. The partridge one.", "warm", pause=1.0),
  ], cam=[[1.0, 0.5, 0.55], [1.08, 0.5, 0.62]]),
 shot("living", [
   b("M", "And look inside it. Your Grandpa showed me this.", "warm", set={"ma": {"enter": True}}),
   b("M", "In the Taittiriya, each mantra comes with lines on why you say it. Mantras and explanations, mixed together.", "warm"),
   b("B", "That's Rohan's project! Answers plus why!", "surprised", set={"baby": {"expr": "surprised"}}),
   b("M", "So people call it the Black Yajur Veda. Not bad. Just mixed, like ink in the page.", "warm"),
   b("M", "There are other Black ones too. The Maitrayani, and the Kathaka.", "sure", pause=0.8),
   b("B", "And Yajnavalkya? Just a boy with no Veda now?", "sad", set={"baby": {"expr": "sad"}}, pause=0.6),
  ], cast={"baby": c(0.29, 0.92, "think"), "baba": c(0.73, 1.0, "smile"), "ma": c(0.52, 0.9, "smile", "tea", y=0.86, z=-1)}),
 shot("s5e01_sunhorse", [
   b("F", "He went to the Sun. He praised him, and asked for the Yajur Veda fresh, the way no one had learned it before.", "mystery"),
   b("F", "And the Sun came to him as a horse. A Vaji.", "wonder", sfx="twinkle"),
   b("F", "The horse taught him new mantras, clean and on their own. So that one is the Vajasaneyi. The horse one.", "wonder"),
   hold(3),
  ], cam=[[1.0, 0.5, 0.5], [1.1, 0.5, 0.45]]),
 shot("s5e01_twoyajur", [
   b("F", "People call it the White Yajur Veda.", "warm"),
   b("B", "Clean answers. Numbered. In blue gel pen.", "thinking"),
   b("M", "Forty chapters. It still lives in two ways of reciting it, the Madhyandina and the Kanva.", "warm"),
   b("M", "And some of India's most famous lines are in its last chapter. You'll meet them soon.", "mystery", pause=1.0),
  ], cap_box=True, cam=[[1.0, 0.5, 0.5], [1.04, 0.5, 0.52]]),
 shot("living", [
   b("B", "So Mrs Banerjee was right. Answers, or answers plus why. Both saved the Veda.", "thinking", set={"baby": {"expr": "think"}}),
   b("F", "Two ways of doing the same thing right. That's the first rule of action.", "warm"),
   b("B", "Even Rohan's coffee one.", "tease", set={"baby": {"expr": "smug"}}),
   b("rohan", "Tea!", "upset", set={"rohan": {"enter": True, "expr": "shock"}}, sfx="pop", hop=True),
   b("N", "He had obviously been listening on the stairs.", "laugh", pause=1.0),
  ], cast={"baby": c(0.22, 0.9, "happy"), "baba": c(0.52, 0.9, "smile", y=0.86, z=-1), "ma": c(0.7, 0.88, "smile", y=0.86, z=-1), "rohan": c(0.8, 0.85, "happy", y=1.0, z=1)}),
 shot("bedroom", [
   b("N", "That night, Baby opened The Action Manual to page one.", "warm"),
   b("B", "Rule one. There's more than one right way to do it. Respect both. And never insult the rest of the class.", "proud", set={"baby": {"expr": "smile"}}),
   b("B", "Also. Do not throw up your homework.", "laugh", set={"baby": {"expr": "grin"}}),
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
 text("Explore with Baby", ["Write how to make tea twice: just the steps, then with a 'why' after each step.", "Draw the two Yajur Vedas as a partridge and a horse.", "Start your own Action Manual. Write Rule 1 on page one."]),
 text("Sources", ["Vishnu Purana 3.5 (Wilson's translation) tells the story; Bhagavata Purana 12.6.61-74 tells it too (verses 65, 73, 74).", "White Yajur: Vajasaneyi, 40 chapters. Black: Taittiriya, Maitrayani, Kathaka.", "Callback: One Veda, Four Boxes (S2 Ep 4)."]),
 nxt("Next: The Fish That Grew", "Season 5 · Ep 2"),
]
save("s5e01", "The Partridge Problem", S, CARDS)
