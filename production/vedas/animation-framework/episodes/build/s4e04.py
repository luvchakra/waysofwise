import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
# Rewrite 2026-12-14 (the founder: more humour, one real-life useful bit). Jokes stay away from Aditya's family: Baby can't spell
# "Engineer" (payoff: Aditya spells "nurse" first time, "Show-off."), Baba's upside-down newspaper (payoff: right way up,
# "Progress."), the one-question admission form / firewood entrance exam, 400 to 1,000 cows = 150 percent growth, a report
# card signed by a duck. Useful bit: write "Not applicable" (N/A) on a form, never invent; ask the teacher quietly; since
# December 2016 an Indian passport form needs only one parent's name (father, mother or legal guardian).
A = "s4e04_aditya"
KITCHEN3 = {"baby": c(0.27, 0.9, "think"), "ma": c(0.73, 1.0, "soft"), "baba": c(0.5, 0.9, "smile", "newspaper", y=0.9, z=-1)}
S = [
 title_shot("school", "Baba & Baby. Season 4: The Song Book", "Episode 4: The Boy Who Told the Truth About His Dad",
            "Episode four: The Boy Who Told the Truth About His Dad."),
 shot("s4e04_form", [
   b("N", "The form came home on Monday. Father's name and job. Mother's name and job.", "neutral", sfx="whoosh"),
   b("F", "Engineer. E, N, G, I, N, E, E, R.", "sure"),
   b("N", "Baby wrote E, A, R.", "tease", sfx="boing"),
   b("F", "Two E's at the end. Not E, A.", "warm"),
   b("N", "Baby wrote three E's.", "laugh", sfx="boing"),
   b("F", "Two. Not three. You've built a longer engineer.", "tease", pause=0.6),
   b("N", "Third try: correct. Plus a hole from the eraser.", "laugh", pause=0.8),
  ], cam=[[1.0, 0.5, 0.55], [1.1, 0.5, 0.6]], cap_box=True),
 shot("school", [
   b("N", "But on Tuesday, Aditya hadn't handed his in.", "mystery"),
   b("B", "You okay?", "curious"),
   b(A, "I don't have anything to write. In the father bit.", "small", pause=0.6),
   b(A, "My dad left before I was born. I've never met him. My Ma does everything. She's a nurse. She works night shifts.",
     tts="[sad]My dad left before I was born. I've never met him. [proud]My Ma does everything. She's a nurse. [small]She works night shifts."),
   b(A, "Someone said I should just write a fake name. Like Mr Rajesh Kumar, Businessman.",
     tts="[small]Someone said I should just write a fake name. [tease]Like Mr Rajesh Kumar, Businessman."),
   b("B", "Do you want to write a fake name?", "warm", set={"baby": {"expr": "soft"}}),
   b(A, "No. But I don't want everyone to know, either.", tts="[sure]No. [upset]But I don't want everyone to know, either.", set={A: {"expr": "scared"}}),
   b("B", "Can I ask my Ma? She's really good with... stuff like this.", "warm"),
   b("N", "Aditya shrugged. Which, Baby knew, meant yes.", "warm", pause=0.8),
  ], cast={"baby": c(0.29, 0.95, "think"), A: c(0.72, 0.95, "sad", "s4e04_form")}),
 shot("kitchen", [
   b("N", "That evening, Ma rolled rotis while Baby told her everything. Ma's were perfect circles. Baby's looked like Australia.", "tease", sfx="pop"),
   b("M", "Baby, there's a story I've been saving for you. From the same book as the singing dogs.",
     tts="[warm]Baby, there's a story I've been saving for you. [mystery]From the same book as the singing dogs.", set={"ma": {"prop": None}}),
   b("N", "Baba came in too, pretending to read the newspaper. Upside down. Ma turned it the right way up without a word.", "laugh", set={"baba": {"enter": True}}, sfx="boing", pause=0.6),
   b("M", "There was a boy called Satyakama, one who loves the truth. To join a teacher's school, you had to say your gotra, your father's family line.", "mystery"),
   b("B", "Like the form.", "small", set={"baby": {"expr": "think"}}, pause=0.6),
  ], cast=dict(KITCHEN3, ma=c(0.73, 1.0, "soft", "s4e04_roti"))),
 shot("s4e04_hut", [
   b("M", "So he asked his mother, Jabala. And she told him the truth. I don't know, my son. When I was young, I worked in many houses, and that is when I had you.", "sad", pause=0.6),
   b("M", "But my name is Jabala, and your name is Satyakama. So call yourself Satyakama Jabala.", "warm", sfx="twinkle", pause=1.0),
  ], cam=[[1.0, 0.5, 0.5], [1.08, 0.6, 0.55]]),
 shot("s4e04_ashram", [
   b("M", "He went to a sage called Gautama. And Gautama asked: what is your family line, my dear?", "mystery"),
   b("F", "The shortest admission form in history. One question.", "tease"),
   b("M", "Satyakama said exactly what his mother said. I do not know, sir. So I am Satyakama Jabala.", "sure", pause=1.0),
   hold(1.5),
   b("M", "And the teacher said: Only a true seeker could speak this honestly. Go and fetch firewood, my dear. I will take you as my student. You have not turned away from the truth.", "warm", sfx="gong", pause=1.2),
  ], cam=[[1.0, 0.5, 0.5], [1.1, 0.55, 0.58]]),
 shot("kitchen", [
   b("B", "He got in. Because he told the truth.", tts="[wonder]He got in. [surprised]Because he told the truth.", set={"baby": {"expr": "happy"}}),
   b("M", "Because he told the truth. Not in spite of it. The teacher didn't care who his father was.", "sure"),
   b("F", "And the entrance exam was firewood.", "tease", set={"baba": {"expr": "smug"}}),
   b("B", "Like Shunahshepa. Family isn't only a name on a form.", "warm", pause=0.6),
   b("F", "Then the teacher gave him four hundred thin cows. And Satyakama said: I won't come back until they become a thousand.", "mystery"),
   b("B", "Four hundred to a thousand. That's a hundred and fifty percent growth!", "surprised", set={"baby": {"expr": "surprised"}}, pause=0.4),
  ], cast=KITCHEN3),
 shot("s4e04_cows", [
   b("F", "He lived in the forest for years. A bull, a fire, a swan and a diving bird each taught him something.", "wonder", sfx="twinkle"),
   b("B", "Imagine your report card signed by a duck.", "laugh", pause=0.8),
  ], cam=[[1.0, 0.5, 0.5], [1.08, 0.5, 0.45]]),
 shot("s4e04_return", [
   b("M", "When he came back with a thousand cows, the teacher said: you shine like someone who knows the truth.", "warm", sfx="gong", pause=1.2),
  ], cam=[[1.0, 0.5, 0.5], [1.1, 0.62, 0.55]]),
 shot("kitchen", [
   b("B", "But what should Aditya actually write?", "curious", set={"baby": {"expr": "think"}}),
   b("M", "Here's something useful. If a question doesn't fit your family, never invent anything. Write: Not applicable. N, A, for short.", "warm"),
   b("M", "Not blank, so they know you didn't skip it. Not made up, because a signed form promises it's all true. Unsure? Ask the teacher quietly.", "sure"),
   b("M", "Even an Indian passport form, since 2016, needs only one parent's name. Father, mother, or guardian.", "proud", set={"ma": {"expr": "smile"}}),
   b("B", "So the passport office agrees with Satyakama's teacher.", "tease"),
   b("F", "It just took them a little longer.", "laugh", set={"baba": {"expr": "laugh"}}, sfx="pop", pause=0.8),
  ], cast=KITCHEN3),
 shot("school", [
   b("N", "On Wednesday, Baby told Aditya everything. From Jabala to the duck.", "warm"),
   b(A, "You have not turned away from the truth.", "wonder", set={A: {"expr": "think"}}, pause=0.6),
  ], cast={"baby": c(0.29, 0.95, "smile"), A: c(0.72, 0.95, "sad")}),
 shot("s4e04_form_done", [
   b("N", "Under Father's name, he wrote: Not applicable. I live with my mother.", "warm"),
   b("N", "And under Mother's job: Nurse. Night shift. She is the best.", "proud", sfx="twinkle", pause=1.0),
  ], cam=[[1.0, 0.5, 0.55], [1.1, 0.5, 0.6]], cap_box=True),
 shot("school", [
   b("B", "You spelled nurse right first time.", "surprised"),
   b(A, "It's five letters.", "smug", set={A: {"expr": "smug"}}),
   b("B", "Show-off.", "tease", set={"baby": {"expr": "grin"}}, sfx="pop"),
   b("banerjee", "Thank you, Aditya. Tell your mother thank you for her work.", "warm", set={"banerjee": {"enter": True}}),
   b("N", "That was all. Nobody read anything out.", "warm", pause=1.0),
  ], cast={"baby": c(0.22, 0.92, "smile"), A: c(0.5, 0.95, "smile", "s4e04_form"), "banerjee": c(0.8, 1.0, "smile")}),
 shot("street_dawn", [
   b(A, "Satyakama Jabala. Good name.", "happy", set={A: {"expr": "grin"}}),
   b("B", "Aditya, son of a nurse. Also a good name.", tts="[tease]Aditya, son of a nurse. [warm]Also a good name.", set={"baby": {"expr": "grin"}}, pause=0.8),
  ], cast={"baby": c(0.29, 0.95, "smile"), A: c(0.72, 0.95, "happy")}, music="fun"),
 shot("kitchen", [
   b("N", "That evening, Baba was reading the newspaper. The right way up.", "tease", sfx="twinkle"),
   b("M", "Progress.", "laugh", set={"ma": {"expr": "laugh"}}),
   b("F", "Next in the Upanishad: a rich king who has to find a man who lives under a cart.", "mystery"),
   b("B", "Under a CART?", tts="[shocked]Under a cart?!", set={"baby": {"expr": "shock"}}, sfx="boing", pause=1.2),
  ], cast=KITCHEN3, music="fun"),
]
CARDS = [
 drop(),
 verse("Chandogya Up. 4.4.2", "Chandogya Up. 4.4.2 · Jabala", "जबाला तु नामाहमस्मि\nसत्यकामो नाम त्वमसि", "jabālā tu nāmāham asmi\nsatyakāmo nāma tvam asi", "My name is Jabala, and your name is Satyakama."),
 verse("Chandogya Up. 4.4.4", "Chandogya Up. 4.4.4 · Satyakama", "नाहमेतद्वेद भो\nयद्गोत्रोऽहमस्मि", "nāham etad veda bho\nyadgotro 'ham asmi", "I do not know this, sir, what family line I am from."),
 verse("Chandogya Up. 4.4.4", "Chandogya Up. 4.4.4 · end", "सोऽहं सत्यकामो\nजाबालोऽस्मि भो", "so 'haṃ satyakāmo\njābālo 'smi bho", "So I am Satyakama Jabala, sir."),
 verse("Chandogya Up. 4.4.5", "Chandogya Up. 4.4.5 · Gautama", "नैतदब्राह्मणो\nविवक्तुमर्हति", "naitad abrāhmaṇo\nvivaktum arhati", "Only a true seeker could speak like this."),
 verse("Chandogya Up. 4.4.5", "Chandogya Up. 4.4.5 · continued", "समिधं सोम्याहरोप त्वा\nनेष्ये न सत्यादगा इति", "samidhaṃ somyāharopa tvā\nneṣye na satyād agā iti", "Bring firewood, my dear; I will take you as my student. You have not turned away from the truth."),
 text("Nugget", ["Satyakama didn't have a father's name to give.", "He had the truth, and that was enough to open the door."]),
 text("Filling in a form honestly", ["Doesn't fit you? Write \"Not applicable\" (N/A). Never blank, never made up. Unsure? Ask the teacher quietly.", "Since December 2016, an Indian passport form asks for one parent's name: father, mother or legal guardian."], 14),
 text("Explore with Baby", ["Is your mother's name, your father's name, or both in your full name? Ask why.", "Practise on an old form: answer honestly, and write N/A wherever a question doesn't fit.", "Make a thank-you card for someone who works while you sleep."]),
 text("Sources", ["Chandogya Upanishad 4.4.1-5 (Satyakama and Jabala); 4.5-4.9 (the cows and four teachers, paraphrase).", "Passport rule: MEA, 23 Dec 2016. Callbacks: The Boy Tied to the Post (S3 Ep 4), The Dogs Who Sang for Food (S4 Ep 3)."]),
 nxt("Next: The Man Under the Cart", "Season 4 · Ep 5"),
]
save("s4e04", "The Boy Who Told the Truth About His Dad", S, CARDS)
