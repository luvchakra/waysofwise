import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
# Rewrite 2026-12-14 (more humour + one real-life useful bit): SIFT fact-check moves, "Forwarded many times",
# Baba nearly forwarding to his office group, the ten-rupee note, the pinned comment, and the payoff where Baby's
# post itself gets "Forwarded many times".
BED = {"baby": c(0.29, 0.95, "sad", "s5e06_phone"), "baba": c(0.73, 1.0, "neutral")}
CAPCAM = [[1.0, 0.5, 0.5], [1.03, 0.5, 0.5]]
S = [
 title_shot("bedroom", "Baba & Baby. Season 5: The Action Manual", "Episode 6: Lead Me From Fake to Real", "Episode six: Lead Me From Fake to Real."),
 shot("s5e06_chat", [
   b("N", "The video was eleven seconds long. A brown dog jumps at a man's ankle.", "mystery", sfx="sting"),
   b("N", "Someone posted it in the building group. Stray dog bites man. Is this our Bhulu? Seven p.m. tonight!", tts="[neutral]Someone posted it in the building group. [tease]Stray dog bites man. Is this our Bhulu? Seven p.m. tonight!"),
   b("N", "At the top, in grey: forwarded many times.", "mystery"),
   b("N", "Within an hour, forty-three messages.", "tease", sfx="pop", pause=0.8),
  ], music="fun", cap_y=830, cap_box=True, cam=CAPCAM),
 shot("bedroom", [
   b("N", "Baby had a fever. Ninety-nine.", "warm"),
   b("B", "Baba. They're going to send Bhulu away.", tts="[upset]Baba. [sad]They're going to send Bhulu away."),
   b("F", "It does look like a brown dog.", "thinking", set={"baba": {"expr": "think"}}),
   b("B", "Every dog in Kolkata is a brown dog.", "sure", set={"baby": {"expr": "smug"}}, pause=0.5),
   b("N", "Baby's thumbs were already flying. This is fake, you are all...", tts="[tease]Baby's thumbs were already flying. [angry]This is fake, you are all...", sfx="whoosh"),
   b("F", "Stop.", "sure", set={"baba": {"expr": "neutral"}}, pause=0.4),
   b("B", "I haven't even finished the insult.", "whine", set={"baby": {"expr": "confused"}}),
   b("F", "That's the first move. Stop. See those two arrows? Forwarded many times means it went through five or more chats.", tts="[sure]That's the first move. Stop. [curious]See those two arrows? [warm]Forwarded many times means it went through five or more chats."),
   b("B", "So this video has been passed around more than a ten-rupee note.", "tease", set={"baby": {"expr": "grin"}}),
   b("F", "Fact-checkers use four moves. SIFT. Stop. Investigate who posted it. Find better coverage. Trace it to the original.", tts="[sure]Fact-checkers use four moves. [tease]Sift. [sure]Stop. Investigate who posted it. Find better coverage. Trace it to the original."),
   b("B", "Like Ma sifting flour. The lumps stay in the sieve. Topshe, get me the torch!", tts="[proud]Like Ma sifting flour. The lumps stay in the sieve. [excited]Topshe, get me the torch!"),
   b("F", "Yes, Feluda.", "tease", set={"baba": {"expr": "grin", "prop": "torch"}}, sfx="pop", pause=1.0),
  ], cast=BED, music="fun"),
 shot("s5e06_date", [
   b("B", "Clue one. The date, in the corner.", tts="[sure]Clue one. [curious]The date, in the corner."),
   b("F", "Fourteen... zero seven.", "thinking"),
   b("B", "The fourteenth of July. It's December, Topshe! This happened in the monsoon.", tts="[surprised]The fourteenth of July. [excited]It's December, Topshe! [sure]This happened in the monsoon.", pause=0.8),
  ], cap_y=852, cap_box=True, cam=CAPCAM),
 shot("s5e06_shadow", [
   b("B", "Clue two. His shadow is tiny, right under his feet. Midday.", tts="[sure]Clue two. [curious]His shadow is tiny, right under his feet. [sure]Midday."),
   b("B", "The message says seven p.m. But in December, the sun goes down before five!", tts="[tease]The message says seven p.m. [excited]But in December, the sun goes down before five!"),
   b("F", "Feluda would be proud.", "warm"),
   b("B", "Feluda IS proud.", tts="[proud]Feluda is proud.", sfx="pop", pause=0.6),
  ], cap_y=852, cap_box=True, cam=CAPCAM),
 shot("s5e06_collar", [
   b("B", "Clue three. The collar. It's blue. And both ears straight up.", tts="[sure]Clue three. The collar. [surprised]It's blue. [curious]And both ears straight up."),
  ], cap_y=852, cap_box=True, cam=CAPCAM),
 shot("s5e06_compare", [
   b("B", "Bhulu's collar is red. One ear up, one ear down. Always. Even when you say biscuit.", tts="[sure]Bhulu's collar is red. One ear up, one ear down. Always. [tease]Even when you say biscuit.", sfx="twinkle"),
   b("N", "A dog downstairs heard biscuit, and barked hopefully.", "laugh", pause=0.8),
  ], cap_y=830, cap_box=True, cam=CAPCAM),
 shot("bedroom", [
   b("F", "Now trace it. Search with a picture. Let me show you.", "sure", set={"baba": {"prop": "s5e06_phone"}}),
   b("N", "Baba pressed the video. Then something else. A list of chats popped up. Office Team, fifty-two people. His thumb hovered.", tts="[neutral]Baba pressed the video. [mystery]Then something else. A list of chats popped up. [tease]Office Team, fifty-two people. His thumb hovered."),
   b("B", "BABA. That's FORWARD!", tts="[shocked]Baba! That's forward!", set={"baby": {"expr": "shock"}}, hop=True),
   b("N", "Baba froze, like a man holding a cobra. Very, very slowly, he pressed cancel.", "laugh", set={"baba": {"expr": "shock"}}, sfx="boing", pause=0.6),
   b("F", "And that is how easy it is.", tts="[small]And that is how easy it is.", pause=0.8),
  ], cast={"baby": c(0.29, 0.95, "smile"), "baba": c(0.73, 1.0, "neutral")}, music="fun"),
 shot("s5e06_compare", [
   b("N", "Baby searched with the picture. First result: a news story, two years old, from another city.", "wonder"),
   b("N", "And no Kolkata news had a word about Shanti Apartments.", "warm"),
   b("B", "Better coverage, zero. Original, another city. Not our Bhulu.", tts="[sure]Better coverage, zero. Original, another city. [wonder]Not our Bhulu.", pause=1.0),
  ], cap_y=830, cap_box=True, cam=CAPCAM),
 shot("stairs", [
   b("N", "Then Mr Dutta posted a photo: Bhulu, asleep on his doormat.", "warm", sfx="pop"),
   b("dutta", "He has been here all evening. With me.", "warm", pause=0.8),
  ], cast={"dutta": c(0.68, 1.0, "smile"), "bhulu": c(0.3, 0.8, "sleepy", y=0.96)}),
 shot("s5e06_proof", [
   b("N", "Baby deleted, you are all. Then she posted her clues. Check before you share.", tts="[tease]Baby deleted, you are all. [proud]Then she posted her clues. [sure]Check before you share.", sfx="whoosh"),
   b("N", "Mr Ghosh wrote: sorry, everyone. I just forwarded it.", tts="[neutral]Mr Ghosh wrote: [small]sorry, everyone. I just forwarded it.", pause=0.6),
  ], cap_y=830, cap_box=True, cam=CAPCAM),
 shot("stairs", [
   b("dutta", "Thank you, Baby. Bhulu says thank you also.", tts="[warm]Thank you, Baby. [laugh]Bhulu says thank you also.", set={"bhulu": {"expr": "happy"}}, pause=1.0),
  ], cast={"dutta": c(0.68, 1.0, "happy"), "bhulu": c(0.3, 0.8, "neutral", y=0.96)}),
 shot("bedroom", [
   b("N", "Baby lay back, feeling about two degrees less feverish. And then... every light in the building went out.", "warm", fx={"dark": 0.85}, sfx="powerdown", pause=0.8),
   b("B", "Ma?", "small", pause=0.6),
   b("N", "Ma came in with the old oil lamp.", "mystery", set={"ma": {"enter": True}}, sfx="pop"),
   b("N", "Baby watched the flame, and said it.", "wonder", pause=0.4),
   b("B", "Asato ma sad gamaya. Tamaso ma jyotir gamaya. Mrityor ma amritam gamaya.", tts="[mystery]Asato ma sad gamaya. Tamaso ma jyotir gamaya. Mrityor ma amritam gamaya.", pause=1.2),
   b("M", "You remember.", "warm", set={"ma": {"expr": "soft"}}),
   b("B", "The Brihadaranyaka Upanishad. The great forest book. The White Yajur Veda. That's this season!", tts="[proud]The Brihadaranyaka Upanishad. The great forest book. [surprised]The White Yajur Veda. [excited]That's this season!", set={"baby": {"expr": "surprised"}}, pause=0.8),
  ], cast={"baby": c(0.29, 0.95, "smile", lit=True), "baba": c(0.73, 1.0, "smile", lit=True), "ma": c(0.52, 0.9, "smile", "lantern", y=0.86, z=-1, lit=True)}),
 shot("s5e06_soma", [
   b("M", "Your Grandpa told me this verse was once a chant called the Pavamana. The one that purifies.", "warm"),
   b("M", "In a big Soma ceremony, these three lines were whispered softly as the singing began.", "mystery", sfx="gong"),
   b("F", "Lead me from the unreal to the real. From darkness to light. From death to immortality.", "mystery", pause=1.0),
   b("M", "And right after it, the Upanishad explains its own prayer. The unreal and the darkness mean death. The real and the light mean what never dies.", tts="[warm]And right after it, the Upanishad explains its own prayer. [wonder]The unreal and the darkness mean death. The real and the light mean what never dies."),
   b("M", "So all three lines are one wish. Make me something that lasts.", "warm", pause=0.8),
  ], cam=[[1.0, 0.5, 0.5], [1.08, 0.5, 0.56]]),
 shot("bedroom", [
   b("B", "So the Upanishad wrote its own explainer. Like a pinned comment.", tts="[surprised]So the Upanishad wrote its own explainer. [tease]Like a pinned comment.", set={"baby": {"expr": "grin"}}),
   b("M", "Three thousand years before pinned comments.", "laugh", set={"ma": {"expr": "laugh"}}, pause=0.6),
   b("F", "The old meaning is much bigger. But that video was darkness wearing a light costume. You stopped, you checked, you traced it. Every check is one step from the unreal to the real.", tts="[warm]The old meaning is much bigger. [mystery]But that video was darkness wearing a light costume. [sure]You stopped, you checked, you traced it. [warm]Every check is one step from the unreal to the real."),
   b("B", "From fake to real.", "wonder"),
   b("N", "With a clunk and a hum, the lights came back. Somewhere downstairs, Bhulu barked once. About time.", "laugh", fx={"dark": 0.0}, sfx="powerup", set={"baby": {"expr": "laugh"}}, pause=1.0),
  ], cast={"baby": c(0.29, 0.95, "smile", lit=True), "baba": c(0.73, 1.0, "smile", lit=True), "ma": c(0.52, 0.9, "smile", "lantern", y=0.86, z=-1, lit=True)}, dark=0.85),
 shot("bedroom", [
   b("N", "Before she slept, Baby wrote Rule 6 in THE ACTION MANUAL.", tts="[warm]Before she slept, Baby wrote Rule six in the Action Manual.", set={"baby": {"prop": "s5e06_manual"}}),
  ], cast={"baby": c(0.5, 1.15, "smile", "s5e06_manual")}),
 shot("s5e06_manual", [
   b("B", "Rule 6. Before you share it, check it.", tts="[proud]Rule six. [sure]Before you share it, check it.", sfx="twinkle"),
   b("B", "Date. Shadows. Collar. Lead it from fake to real.", tts="[sure]Date. Shadows. Collar. [warm]Lead it from fake to real."),
   b("B", "And Bhulu is innocent.", "tease", pause=1.0),
  ], cap_y=830, cap_box=True, cam=CAPCAM),
 shot("bedroom", [
   b("N", "Baba's phone buzzed. His office group. Somebody's cousin's neighbour had sent them Baby's post.", tts="[neutral]Baba's phone buzzed. [surprised]His office group. [tease]Somebody's cousin's neighbour had sent them Baby's post.", set={"baba": {"expr": "laugh", "prop": "s5e06_phone"}}, sfx="pop"),
   b("F", "And look at the top. Forwarded many times.", "laugh"),
   b("B", "Finally. Something real went viral.", tts="[surprised]Finally. [proud]Something real went viral.", set={"baby": {"expr": "smug"}}, pause=0.8),
   b("N", "Then Rohan texted. Inter-school quiz next month. A giant trophy. And the Maitra boy's team is in.", tts="[tease]Then Rohan texted. [excited]Inter-school quiz next month. A giant trophy. [mystery]And the Maitra boy's team is in.", set={"baby": {"prop": "s5e06_phone"}}, sfx="pop"),
   b("B", "Oh. It's on.", tts="[tease]Oh. [excited]It's on.", set={"baby": {"expr": "grin"}}, hop=True, pause=1.2),
  ], cast={"baby": c(0.29, 0.95, "smile", "s5e06_manual"), "baba": c(0.73, 1.0, "smile")}, music="fun"),
]
CARDS = [
 drop(),
 verse("BU 1.3.28", "Brihadaranyaka Upanishad 1.3.28 · line 1", "असतो मा सद्गमय", "asato mā sad gamaya", "Lead me from the unreal to the real."),
 verse("BU 1.3.28", "Brihadaranyaka Upanishad 1.3.28 · line 2", "तमसो मा ज्योतिर्गमय", "tamaso mā jyotir gamaya", "Lead me from darkness to light."),
 verse("BU 1.3.28", "Brihadaranyaka Upanishad 1.3.28 · line 3", "मृत्योर्माऽमृतं गमय", "mṛtyor mā 'mṛtaṃ gamaya", "Lead me from death to immortality."),
 text("Nugget", ["A fake is darkness wearing a light costume.", "Before you share it, check it. Every check is one step from the unreal to the real."]),
 text("Explore with Baby", ["SIFT it: Stop. Investigate who posted it. Find better coverage. Trace it to the original.", "Be Feluda: check any forwarded photo for date, shadows and one detail that doesn't fit.", "Next power cut, light a lamp and say the three lines together."]),
 text("Sources", ["Brihadaranyaka Upanishad 1.3.28, the Pavamana chant, and its own explanation (paraphrase). White Yajur Veda, end of the Shatapatha Brahmana.", "SIFT: Mike Caulfield, 2019. \"Forwarded many times\": WhatsApp Help Centre. Callbacks: S2 Ep 5, S5 Ep 5."]),
 nxt("Next: The Cow Prize Debate", "Season 5 · Ep 7"),
]
save("s5e06", "Lead Me From Fake to Real", S, CARDS)
