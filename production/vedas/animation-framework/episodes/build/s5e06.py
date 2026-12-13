import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
BED = {"baby": c(0.29, 0.95, "sad", "s5e06_phone"), "baba": c(0.73, 1.0, "neutral")}
S = [
 title_shot("bedroom", "Baba & Baby. Season 5: The Action Manual", "Episode 6: Lead Me From Fake to Real", "Episode six: Lead Me From Fake to Real."),
 shot("s5e06_chat", [
   b("N", "The video was eleven seconds long. A brown dog. A gate.", "mystery", sfx="sting"),
   b("N", "A man walks past, and the dog jumps at his ankle.", "mystery"),
   b("N", "Someone posted it in the Shanti Apartments group.", "neutral"),
   b("N", "Stray dog bites man. Is this our Bhulu? Seven p.m. tonight!", "tease"),
   b("N", "Within an hour, there were forty-three messages.", "tease", sfx="pop", pause=0.8),
  ], music="fun", cap_y=830, cap_box=True, cam=[[1.0, 0.5, 0.5], [1.03, 0.5, 0.5]]),
 shot("bedroom", [
   b("N", "Baby was still in bed with a fever. Ninety-nine.", "warm"),
   b("B", "Baba. They're saying call the corporation. They're going to send Bhulu away.", tts="[upset]Baba. They're saying call the corporation. [sad]They're going to send Bhulu away."),
   b("F", "It does look like a brown dog.", "thinking", set={"baba": {"expr": "think"}}),
   b("B", "Every dog in Kolkata is a brown dog.", "sure", set={"baby": {"expr": "smug", "prop": "s5e06_phone"}}, pause=0.5),
   b("N", "Baby sat up. Her eyes went narrow.", "mystery", sfx="whoosh"),
   b("B", "Topshe. Get me the torch. We're doing this properly.", tts="[sure]Topshe. [excited]Get me the torch. [sure]We're doing this properly."),
   b("F", "Yes, Feluda.", "tease", set={"baba": {"expr": "grin", "prop": "torch"}}, sfx="pop", pause=1.0),
  ], cast=BED, music="fun"),
 shot("s5e06_date", [
   b("B", "Clue one. The date. Bottom corner.", tts="[sure]Clue one. The date. [curious]Bottom corner."),
   b("B", "It's a CCTV camera, and cameras print the date.", "sure"),
   b("F", "Fourteen... zero seven.", "thinking"),
   b("B", "July. Two years ago.", "surprised"),
   b("B", "This didn't happen tonight. It happened two monsoons ago!", "excited", pause=0.8),
  ], cap_y=852, cap_box=True, cam=[[1.0, 0.5, 0.5], [1.03, 0.5, 0.5]]),
 shot("s5e06_shadow", [
   b("B", "Clue two. Shadows. Look at the man's shadow.", tts="[sure]Clue two. Shadows. [curious]Look at the man's shadow."),
   b("B", "Tiny. Right under his feet. That's the middle of the day.", tts="[curious]Tiny. Right under his feet. [sure]That's the middle of the day."),
   b("B", "The message says seven p.m. Baba, it's December.", tts="[tease]The message says seven p.m. [sure]Baba, it's December."),
   b("B", "The sun goes down before five!", "excited"),
   b("F", "Feluda would be proud.", "warm"),
   b("B", "Feluda IS proud.", tts="[proud]Feluda is proud.", sfx="pop", pause=0.6),
  ], cap_y=852, cap_box=True, cam=[[1.0, 0.5, 0.5], [1.03, 0.5, 0.5]]),
 shot("s5e06_collar", [
   b("B", "Clue three. The collar. It's blue. And look, both ears straight up.", tts="[sure]Clue three. The collar. [surprised]It's blue. [curious]And look, both ears straight up."),
  ], cap_y=852, cap_box=True, cam=[[1.0, 0.5, 0.5], [1.03, 0.5, 0.5]]),
 shot("s5e06_compare", [
   b("B", "Bhulu's collar is red. One ear up, one ear down.", "sure", sfx="twinkle"),
   b("B", "Always. Even when you say biscuit.", tts="[sure]Always. [tease]Even when you say biscuit."),
   b("N", "Then Baba showed her how to search with a picture.", "neutral"),
   b("N", "The first result: a news story, two years old.", "wonder"),
   b("N", "Another city, two thousand kilometres away.", "wonder"),
   b("N", "That dog went to a shelter, and was fine.", "warm"),
   b("B", "Not our Bhulu. Not even our city.", "wonder", pause=1.0),
  ], cap_y=830, cap_box=True, cam=[[1.0, 0.5, 0.5], [1.03, 0.5, 0.5]]),
 shot("stairs", [
   b("N", "Then Mr Dutta posted a photo from downstairs. Bhulu, asleep on his doormat. Red collar. One ear up, one ear down.", "warm", sfx="pop"),
   b("dutta", "He has been here all evening. With me.", "warm", pause=0.8),
  ], cast={"dutta": c(0.68, 1.0, "smile"), "bhulu": c(0.3, 0.8, "sleepy", y=0.96)}),
 shot("s5e06_proof", [
   b("N", "Baby typed for ten minutes. Then she posted it.", "proud", sfx="whoosh"),
   b("N", "This is not Bhulu. Date, shadows, collar. Check before you share.", "sure"),
   b("N", "Then Mr Ghosh, the twins' father, wrote:", "neutral"),
   b("N", "Sorry, everyone. I just forwarded it.", "small", pause=0.6),
  ], cap_y=830, cap_box=True, cam=[[1.0, 0.5, 0.5], [1.03, 0.5, 0.5]]),
 shot("stairs", [
   b("dutta", "Thank you, Baby. Bhulu says thank you also.", tts="[warm]Thank you, Baby. [laugh]Bhulu says thank you also.", set={"bhulu": {"expr": "happy"}}, pause=1.0),
  ], cast={"dutta": c(0.68, 1.0, "happy"), "bhulu": c(0.3, 0.8, "neutral", y=0.96)}),
 shot("bedroom", [
   b("N", "Baby lay back, feeling about two degrees less feverish. And then... every light in the building went out.", "warm", fx={"dark": 0.85}, sfx="powerdown", pause=0.8),
   b("B", "Ma?", "small", pause=0.6),
   b("N", "A match scratched. Ma came in with the old oil lamp from the prayer shelf.", "mystery", set={"ma": {"enter": True}}, sfx="pop"),
   b("N", "Baby watched the flame. And without really deciding to, she said it.", "wonder", pause=0.4),
   b("B", "Asato ma sad gamaya. Tamaso ma jyotir gamaya. Mrityor ma amritam gamaya.", tts="[mystery]Asato ma sad gamaya. Tamaso ma jyotir gamaya. Mrityor ma amritam gamaya.", pause=1.2),
   b("M", "You remember.", "warm", set={"ma": {"expr": "soft"}}),
   b("B", "You told me, on the roof. The four floors of a Veda. It's from the Brihadaranyaka Upanishad. The great forest book.", tts="[proud]You told me, on the roof. The four floors of a Veda. [sure]It's from the Brihadaranyaka Upanishad. The great forest book."),
   b("B", "Wait. It's the last part of the Shatapatha Brahmana. The White Yajur Veda. That's this season!", tts="[surprised]Wait. [curious]It's the last part of the Shatapatha Brahmana. The White Yajur Veda. [excited]That's this season!", set={"baby": {"expr": "surprised"}}, pause=0.8),
  ], cast={"baby": c(0.29, 0.95, "smile", lit=True), "baba": c(0.73, 1.0, "smile", lit=True), "ma": c(0.52, 0.9, "smile", "lantern", y=0.86, z=-1, lit=True)}),
 shot("s5e06_soma", [
   b("M", "And here's something lovely your Grandpa told me.", "warm"),
   b("M", "In the Yajur Veda, this prayer was once a chant called the Pavamana.", "warm"),
   b("M", "It means the one that purifies.", "wonder"),
   b("M", "At the start of a big Soma ceremony, while the singers sang...", "mystery", sfx="gong"),
   b("M", "the person who asked for the ceremony said these three lines, softly.", "mystery"),
   b("F", "Lead me from the unreal to the real. From darkness to light. From death to immortality.", "mystery", pause=1.0),
   b("M", "And the Upanishad explains its own prayer, right after it.", "warm"),
   b("M", "The unreal means death. The real means what never dies.", "wonder"),
   b("M", "Darkness means death. Light means what never dies.", "wonder"),
   b("M", "So all three lines are one wish. Make me something that lasts.", "warm", pause=1.2),
  ], cam=[[1.0, 0.5, 0.5], [1.08, 0.5, 0.56]]),
 shot("bedroom", [
   b("B", "So it's not actually about fake videos.", "thinking", set={"baby": {"expr": "think"}}),
   b("F", "The old meaning is much bigger. But that video was darkness wearing a light costume. It looked real. It wasn't.", "warm"),
   b("F", "You didn't just shout fake. You checked. Every check is one small step from the unreal to the real.", "sure"),
   b("B", "From fake to real.", "wonder"),
   b("M", "From fake to real.", "warm", pause=0.8),
   b("N", "With a clunk and a hum, the lights came back. Somewhere downstairs, Bhulu barked once. About time.", "laugh", fx={"dark": 0.0}, sfx="powerup", set={"baby": {"expr": "laugh"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.95, "smile", lit=True), "baba": c(0.73, 1.0, "smile", lit=True), "ma": c(0.52, 0.9, "smile", "lantern", y=0.86, z=-1, lit=True)}, dark=0.85),
 shot("bedroom", [
   b("N", "Before she slept, Baby opened THE ACTION MANUAL, and wrote Rule 6.", "warm", set={"baby": {"prop": "s5e06_manual"}}),
  ], cast={"baby": c(0.5, 1.15, "smile", "s5e06_manual")}),
 shot("s5e06_manual", [
   b("B", "Rule 6. Before you share it, check it.", tts="[proud]Rule six. [sure]Before you share it, check it.", sfx="twinkle"),
   b("B", "Date. Shadows. Collar. Lead it from fake to real.", tts="[sure]Date. Shadows. Collar. [warm]Lead it from fake to real."),
   b("B", "And Bhulu is innocent.", "tease", pause=1.0),
  ], cap_y=830, cap_box=True, cam=[[1.0, 0.5, 0.5], [1.03, 0.5, 0.5]]),
 shot("bedroom", [
   b("N", "Her phone buzzed one last time. Rohan. Inter-school quiz next month. A giant trophy. And the Maitra boy's team is in.", "tease", set={"baby": {"prop": "s5e06_phone"}}, sfx="pop"),
   b("B", "Oh. It's on.", tts="[tease]Oh. [excited]It's on.", set={"baby": {"expr": "grin"}}, hop=True, pause=1.2),
  ], cast={"baby": c(0.5, 1.15, "smile", "s5e06_phone")}, music="fun"),
]
CARDS = [
 drop(),
 verse("BU 1.3.28", "Brihadaranyaka Upanishad 1.3.28 · line 1", "असतो मा सद्गमय", "asato mā sad gamaya", "Lead me from the unreal to the real."),
 verse("BU 1.3.28", "Brihadaranyaka Upanishad 1.3.28 · line 2", "तमसो मा ज्योतिर्गमय", "tamaso mā jyotir gamaya", "Lead me from darkness to light."),
 verse("BU 1.3.28", "Brihadaranyaka Upanishad 1.3.28 · line 3", "मृत्योर्माऽमृतं गमय", "mṛtyor mā 'mṛtaṃ gamaya", "Lead me from death to immortality."),
 text("Nugget", ["A fake is darkness wearing a light costume.", "Before you share it, check it. Every check is one step from the unreal to the real."]),
 text("Explore with Baby", ["Be Feluda: check any forwarded photo for date, shadows and one detail that doesn't fit.", "With a grown-up, search with a picture. Where did it first appear?", "Next power cut, light a lamp and say the three lines together."]),
 text("Sources", ["Brihadaranyaka Upanishad 1.3.28, the Pavamana chant, and its own explanation (paraphrase). White Yajur Veda, end of the Shatapatha Brahmana.", "Callbacks: The Four Floors of a Veda (S2 Ep 5), Five Layers of Baby (S5 Ep 5)."]),
 nxt("Next: The Cow Prize Debate", "Season 5 · Ep 7"),
]
save("s5e06", "Lead Me From Fake to Real", S, CARDS)
