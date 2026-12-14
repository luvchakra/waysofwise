import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
os.environ.setdefault("BB_EXT", "s6e05")
from episodes.build.dsl import *
TWO = lambda bx="neutral", fx="smile", bp=None, fp=None: {"baby": c(0.29, 0.95, bx, bp), "baba": c(0.73, 1.0, fx, fp)}
THREE = lambda bp=None: {"baby": c(0.29, 0.95, "think", bp), "ma": c(0.73, 0.95, "smile", "s6e05_flag"), "baba": c(0.52, 0.88, "smile", y=0.86, z=-1)}
S = [
 title_shot("s6e05_market", "Baba & Baby. Season 6: Everyday Magic", "Episode 5: What Is Time?", "Episode five: What Is Time?"),
 shot("bedroom", [
   b("N", "A rainy July afternoon. Baby was one level away from beating Mishti's high score.", "tease"),
   b("N", "Then her phone spoke. Screen time. Five minutes left.", "mystery", sfx="sting", pause=0.6),
   b("B", "Five more minutes. Please.", tts="[whine]Five more minutes... [small]Please.", set={"baby": {"expr": "sad"}}),
   b("B", "Ma! Can I borrow five minutes? I'll pay them back tomorrow.", "whine"),
   b("M", "With interest?", "tease", set={"ma": {"enter": True}}, sfx="pop", pause=0.6),
   b("B", "Baba? Can you give me five minutes? Officially?", "curious"),
   b("F", "I can't. I don't have any spare. Nobody does.", tts="[tease]I can't. [sure]I don't have any spare. Nobody does.", set={"baba": {"enter": True}}),
   b("B", "Bruh. It's just a setting.", "disappointed", set={"baby": {"expr": "smug"}}),
   b("F", "The timer is a setting. Time isn't. Want to meet the boss of time?", tts="[sure]The timer is a setting. Time isn't. [mystery]Want to meet the boss of time?"),
   b("B", "Is this a trick to get me off my phone?", "curious", set={"baby": {"expr": "think"}}),
   b("F", "Yes. Is it working?", tts="[sure]Yes. [tease]Is it working?", set={"baba": {"expr": "grin"}}),
   b("N", "It was.", "laugh", sfx="boing", pause=0.8),
  ], cast={"baby": c(0.29, 0.95, "neutral", "s6e05_timer"), "baba": c(0.73, 1.0, "smile"), "ma": c(0.52, 0.86, "smile", y=0.86, z=-1)}, music="fun"),
 shot("s6e05_market", [
   b("N", "They took the Metro to New Market. Ma needed a flag for the fifteenth of August.", "warm"),
   b("F", "This clock came all the way from Huddersfield, in England. Then, about ten years ago, it stopped.", tts="[warm]This clock came all the way from Huddersfield, in England. [mystery]Then, about ten years ago... it stopped."),
   b("B", "The clock died?", "shocked", set={"baby": {"expr": "shock"}}),
   b("F", "Then people who loved it fixed it. This New Year's Day, it chimed again.", tts="[warm]Then people who loved it fixed it. [proud]This New Year's Day, it chimed again."),
   b("B", "So time stopped for ten years in New Market?", "curious", set={"baby": {"expr": "think"}}),
   b("F", "The clock stopped. Time didn't. Kids still grew up. Cakes still got eaten.", tts="[sure]The clock stopped. Time didn't. [tease]Kids still grew up. Cakes still got eaten.", pause=0.8),
  ], cast=TWO("happy", "smile"), cam=[[1.0, 0.5, 0.5], [1.06, 0.5, 0.46]]),
 shot("s6e05_market", [
   b("N", "They sat on the steps with plum cake. Baba lifted his slice...", "warm"),
   b("N", "Right on cue, the clock struck four.", "mystery", sfx="gong", pause=0.4),
   b("N", "Baba jumped. The slice flew. A pigeon caught it in mid-air, like a fielder at Eden Gardens.", "laugh", set={"baba": {"expr": "shock"}}, sfx="whoosh", pause=0.6),
   b("B", "That pigeon has better timing than you.", "tease", set={"baby": {"expr": "smug"}}),
   b("F", "Okay. That's aura.", tts="[disappointed]Okay. [proud]That's aura.", set={"baba": {"expr": "sad"}}, pause=1.0),
  ], cast=TWO("happy", "smile", "s6e05_cake"), cam=[[1.08, 0.5, 0.62], [1.12, 0.5, 0.64]], music="fun"),
 shot("s6e05_market", [
   b("B", "So who's the boss of time? Big Ben? That pigeon?", "tease"),
   b("F", "Time itself. The Atharva Veda has two hymns to Time. Book 19, Hymns 53 and 54. In Sanskrit, Time is Kala.", tts="[warm]Time itself. [mystery]The Atharva Veda has two hymns to Time. Book nineteen, Hymns fifty-three and fifty-four. In Sanskrit, Time is Kala.", pause=0.6),
  ], cast=TWO("think", "smile", "s6e05_cake"), cam=[[1.08, 0.5, 0.62], [1.12, 0.5, 0.64]]),
 shot("s6e05_kala", [
   b("F", "Time drives on like a horse with seven reins. Thousand-eyed. Never growing old.", "mystery", sfx="twinkle", pause=0.8),
   b("F", "The wise ones climb on. Its wheels are all the worlds.", "wonder", pause=1.4),
  ], cam=[[1.0, 0.5, 0.5], [1.1, 0.5, 0.52]], lead=0.6),
 shot("s6e05_market", [
   b("B", "Seven reins, and still no pause button.", "disappointed", set={"baby": {"expr": "think"}}),
   b("F", "Not one. And a thousand eyes.", "sure"),
   b("B", "Like my screen-time app. It sees everything.", "tease", set={"baby": {"expr": "smug"}}),
   b("F", "We're all on Time's cart. Mr Dutta, Bhulu, the clock. And the pigeon with my cake.", tts="[warm]We're all on Time's cart. Mr Dutta, Bhulu, the clock. [disappointed]And the pigeon with my cake.", pause=0.8),
  ], cast=TWO("think", "smile", "s6e05_cake"), cam=[[1.08, 0.5, 0.62], [1.12, 0.5, 0.64]]),
 shot("s6e05_market", [
   b("M", "Verse 5. Time gave birth to the sky up there, and to these earths.", tts="[warm]Verse five. [mystery]Time gave birth to the sky up there, and to these earths.", set={"ma": {"enter": True}}, sfx="pop"),
   b("M", "And verse 6. In Time the sun burns. In Time are all beings.", tts="[warm]And verse six. [mystery]In Time the sun burns. In Time are all beings.", pause=0.6),
   b("B", "So Time is older than the sky?!", "surprised", set={"baby": {"expr": "surprised"}}),
   b("M", "That's what the poet felt. Your Grandpa said it every evening, winding his watch: the horse is still running.", "warm", set={"ma": {"expr": "soft"}}, pause=1.0),
   b("B", "Like the dawn verse! How Old Is Old?", "excited"),
   b("F", "Gone are the people who saw the earlier dawns...", "mystery"),
   b("B", "And others are coming. Same horse. Different riders.", tts="[wonder]And others are coming. [proud]Same horse. Different riders."),
   b("M", "Same horse.", "warm", set={"ma": {"expr": "happy"}}, pause=1.2),
  ], cast=THREE("s6e05_cake")),
 shot("kitchen", [
   b("B", "A day is 1,440 minutes. And I can't get five more.", tts="[thinking]A day is one thousand four hundred and forty minutes. [disappointed]And I can't get five more."),
   b("M", "Like pocket money. Everyone gets the same amount. Even the pigeon.", "warm"),
   b("B", "Then I need a budget. But maths homework took me three hours yesterday.", tts="[sure]Then I need a budget. [whine]But maths homework took me three hours yesterday."),
   b("M", "How much was maths, and how much was your phone?", "tease", set={"ma": {"expr": "smug"}}),
   b("N", "Baby did not answer that.", "laugh", sfx="boing", pause=0.6),
   b("M", "Try the tomato. A student in Italy, in the 1980s, had a kitchen timer shaped like a tomato.", "warm"),
   b("M", "Twenty-five minutes on one job, phone away. Then a five-minute break. After four tomatoes, a long break. In Italian, tomato is pomodoro.", tts="[sure]Twenty-five minutes on one job, phone away. Then a five-minute break. After four tomatoes, a long break. [warm]In Italian, tomato is pomodoro."),
   b("B", "So I've been fighting the timer. And the answer was a tomato?", "surprised", set={"baby": {"expr": "surprised"}}),
   b("M", "The timer is a bad boss. Make it work for you.", "warm", pause=0.8),
  ], cast={"baby": c(0.29, 0.95, "neutral", "s6e05_timer"), "baba": c(0.73, 1.0, "smile"), "ma": c(0.52, 0.86, "smile", y=0.86, z=-1)}, music="fun"),
 shot("s6e05_budget", [
   b("N", "That night: maths in two tomatoes. Fifty minutes, and one biscuit.", "proud", sfx="twinkle"),
   b("B", "Two tomatoes. I am a genius.", "proud", set={"baby": {"expr": "grin"}}),
   b("F", "You're a tomato.", "tease", pause=0.6),
   b("N", "And the fridge got a new poster. Phone: sixty minutes. Not sixty-five.", "tease", sfx="pop"),
   b("F", "Doing nothing is in the budget?", "surprised"),
   b("B", "Most important line. Nobody climbs on the horse if they're too busy to look at it.", tts="[sure]Most important line. [wonder]Nobody climbs on the horse if they're too busy to look at it.", pause=1.0),
  ], cast={"baby": c(0.12, 0.7, "smug"), "baba": c(0.9, 0.7, "surprised")}, music="fun", cap_box=True, cam=[[1.0, 0.5, 0.56], [1.04, 0.5, 0.56]]),
 shot("rooftop_eve", [
   b("N", "The next evening, the phone buzzed. Screen time. Five minutes left.", "mystery", sfx="pop"),
   b("B", "Keep them. I've got a budget.", "sure", set={"baby": {"expr": "smile"}}),
   b("N", "She switched it off herself, and went up to the roof.", "warm", set={"baby": {"expr": "soft"}}, sfx="powerdown"),
   b("B", "Clouds. Sixty minutes.", "proud"),
   b("N", "Baba just moved over.", "warm", set={"baba": {"expr": "soft"}}, pause=0.6),
   b("B", "Ma. I owe you five minutes. Here's ten. With interest.", tts="[warm]Ma. I owe you five minutes. [tease]Here's ten. With interest.", set={"ma": {"enter": True}}, pause=1.0),
   hold(2.0),
  ], cast={"baby": c(0.29, 0.95, "neutral", "s6e05_timer"), "baba": c(0.73, 1.0, "smile"), "ma": c(0.52, 0.86, "smile", "s6e05_flag", y=0.86, z=-1)}),
 shot("rooftop_eve", [
   b("N", "A coin rolled out of Ma's purse. Lions, back to back. And words underneath.", "mystery", set={"baby": {"expr": "think"}}, sfx="twinkle"),
   b("B", "Baba. Why are there lions on our money?", "curious"),
   b("F", "Ask me again... on the fifteenth of August.", tts="[tease]Ask me again... [mystery]on the fifteenth of August.", set={"baba": {"expr": "smug"}}, pause=1.2),
  ], cast={"baby": c(0.29, 0.95, "surprised", "s6e05_coin"), "baba": c(0.73, 1.0, "smile"), "ma": c(0.52, 0.86, "smile", "s6e05_flag", y=0.86, z=-1)}, music="fun"),
]
CARDS = [
 drop(),
 verse("AV 19.53.1", "Atharva Veda 19.53.1 · first half", "कालो अश्वो वहति सप्तरश्मिः\nसहस्राक्षो अजरो भूरिरेताः", "kālo aśvo vahati saptaraśmiḥ\nsahasrākṣo ajaro bhūriretāḥ", "Time drives on like a horse with seven reins, thousand-eyed, never ageing, full of seed."),
 verse("AV 19.53.1", "Atharva Veda 19.53.1 · second half", "तमा रोहन्ति कवयो विपश्चित-\nस्तस्य चक्रा भुवनानि विश्वा", "tam ā rohanti kavayo vipaścitas\ntasya cakrā bhuvanāni viśvā", "The wise poets climb onto him; his wheels are all the worlds."),
 verse("AV 19.53.5", "Atharva Veda 19.53.5 · first half (Ma's)", "कालोऽमूं दिवमजनयत्\nकाल इमाः पृथिवीरुत", "kālo 'mūṃ divam ajanayat\nkāla imāḥ pṛthivīr uta", "Time gave birth to the sky up there, and Time to these earths."),
 verse("AV 19.53.6", "Atharva Veda 19.53.6 · second half (Ma's)", "काले ह विश्वा भूतानि\nकाले चक्षुर्वि पश्यति", "kāle ha viśvā bhūtāni\nkāle cakṣur vi paśyati", "In Time are all beings; in Time the eye looks out."),
 text("Nugget", ["Nobody can give you five more minutes, not even Baba.", "Time is a horse that never stops, so choose well how you ride it."]),
 text("Explore with Baby", ["Make your own 1,440-minute (24 x 60) time budget. Keep a line for doing nothing.", "Try the tomato: phone in another room, 25 minutes on one piece of homework, then a 5-minute break. How many tomatoes did it take?", "Find the oldest clock in your home, school or city. Who made it?"]),
 text("Sources", ["Atharva Veda 19.53.1, 5, 6 (Whitney 1905). New Market: opened 1874; clock from Huddersfield, chiming again from New Year's Day 2026.", "Pomodoro Technique: Francesco Cirillo, late 1980s. Callback: How Old Is Old? (S2 Ep 3, Rig Veda 1.113.11)."]),
 nxt("Next: Truth Alone Wins", "Season 6 · Ep 6"),
]
save("s6e05", "What Is Time?", S, CARDS)
