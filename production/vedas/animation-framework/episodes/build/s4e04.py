import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
A = "s4e04_aditya"
LUNCH = {"baby": c(0.29, 0.95, "think"), A: c(0.72, 0.95, "sad", "s4e04_form")}
KITCHEN = {"baby": c(0.29, 0.92, "sad"), "ma": c(0.73, 1.0, "soft", "s4e04_roti")}
KITCHEN3 = {"baby": c(0.27, 0.9, "think"), "ma": c(0.73, 1.0, "soft"), "baba": c(0.5, 0.9, "smile", y=0.9, z=-1)}
S = [
 title_shot("school", "Baba & Baby. Season 4: The Song Book", "Episode 4: The Boy Who Told the Truth About His Dad",
            "Episode four: The Boy Who Told the Truth About His Dad."),
 shot("s4e04_form", [
   b("N", "The form came home on Monday, in everyone's school bag.", "neutral", sfx="whoosh"),
   b("N", "Annual Record Update. Father's name. Mother's name. Fill in all details.", "neutral", pause=0.6),
   b("N", "Baby filled hers in at the dining table in five minutes. But on Tuesday, she noticed Aditya hadn't handed his in.", "mystery", pause=0.8),
  ], cam=[[1.0, 0.5, 0.55], [1.1, 0.5, 0.6]], cap_box=True),
 shot("school", [
   b("B", "You okay?", "curious"),
   b(A, "I don't have anything to write. In the father bit.", "small", pause=0.8),
   b("N", "Baby didn't say anything. She waited.", "warm", hold=None, pause=1.0),
   b(A, "My dad left before I was born. I've never met him. My Ma does everything. She's a nurse. She works night shifts.",
     tts="[sad]My dad left before I was born. I've never met him. [proud]My Ma does everything. She's a nurse. [small]She works night shifts."),
   b(A, "Pratik said I should just write a fake name. Like Mr Rajesh Kumar, Businessman.",
     tts="[small]Pratik said I should just write a fake name. [tease]Like Mr Rajesh Kumar, Businessman."),
   b("B", "Do you want to write a fake name?", "warm", set={"baby": {"expr": "soft"}}),
   b(A, "No. But I don't want everyone to know, either. What if Ma'am reads it out?", tts="[sure]No. [upset]But I don't want everyone to know, either. [small]What if Ma'am reads it out?", set={A: {"expr": "scared"}}),
   b("B", "Can I ask my Ma? She's really good with... stuff like this.", "warm", pause=0.6),
   b("N", "Aditya shrugged. Which, Baby knew, meant yes.", "warm", pause=1.0),
  ], cast=LUNCH),
 shot("kitchen", [
   b("N", "That evening, Baby told Ma everything, sitting on the kitchen counter while Ma made dinner.", "warm"),
   b("N", "Ma listened. She didn't interrupt. Then she turned off the gas and sat down.", "warm", sfx="pop", set={"ma": {"prop": None}}, pause=0.6),
   b("M", "Baby, there's a story I've been saving for you. It's from the Chandogya Upanishad, the same book with the singing dogs. It's about a boy exactly like Aditya.",
     tts="[warm]Baby, there's a story I've been saving for you. [mystery]It's from the Chandogya Upanishad, the same book with the singing dogs. [warm]It's about a boy exactly like Aditya."),
   b("N", "Baba, who had been pretending to read the newspaper, quietly came and sat down too.", "tease", set={"baba": {"enter": True}}, pause=0.6),
   b("M", "There was a boy called Satyakama. His name means one who loves the truth. To join a teacher's school, you had to say your gotra, your father's family line.", "mystery"),
   b("B", "Like the form.", "small", set={"baby": {"expr": "think"}}),
   b("M", "Like the form.", "warm", pause=0.8),
  ], cast=KITCHEN3 | {"ma": c(0.73, 1.0, "soft", "s4e04_roti")}),
 shot("s4e04_hut", [
   b("M", "So Satyakama asked his mother, Jabala: Mother, what is my family line?", "mystery", pause=0.6),
   b("M", "She told him the truth. I don't know, my son. When I was young, I worked in many houses, and that is when I had you.", "sad", pause=0.6),
   b("M", "But my name is Jabala, and your name is Satyakama. So call yourself Satyakama Jabala.", "warm", sfx="twinkle", pause=1.2),
  ], cam=[[1.0, 0.5, 0.5], [1.08, 0.6, 0.55]]),
 shot("kitchen", [
   b("B", "She gave him her name.", "wonder", set={"baby": {"expr": "surprised"}}),
   b("M", "She gave him her name, and she gave him the truth. Both.", "warm", pause=0.8),
  ], cast=KITCHEN3),
 shot("s4e04_ashram", [
   b("M", "He went to a sage called Gautama and asked to be his student. And Gautama asked the question. What is your family line, my dear?", "mystery", pause=0.6),
   b("N", "Baby held her breath.", "whisper", pause=1.0),
   b("M", "Satyakama said exactly what his mother said. I do not know, sir. Her name is Jabala, my name is Satyakama. So I am Satyakama Jabala.", "sure", pause=1.2),
   hold(2.0),
   b("M", "And the teacher said: Only a true seeker could speak this honestly. Go and fetch firewood, my dear. I will take you as my student. You have not turned away from the truth.", "warm", sfx="gong", pause=1.4),
  ], cam=[[1.0, 0.5, 0.5], [1.1, 0.55, 0.58]]),
 shot("kitchen", [
   b("B", "He got in. Because he told the truth.", tts="[wonder]He got in. [surprised]Because he told the truth.", set={"baby": {"expr": "happy"}}),
   b("M", "Because he told the truth. Not in spite of it. The teacher didn't care who his father was. He cared that this boy could say something hard and true.", "sure", pause=0.8),
   b("F", "Like Shunahshepa, remember? A sage chose him as a son. Family isn't only a name on a form.", "warm", set={"baba": {"expr": "soft"}}),
   b("F", "And then the teacher gave Satyakama four hundred thin, weak cows. Look after these. And Satyakama said: I won't come back until they become a thousand.", "mystery", pause=0.8),
  ], cast=KITCHEN3),
 shot("s4e04_cows", [
   b("F", "He lived in the forest for years. And a bull, a fire, a swan and a water bird each taught him something.", "wonder", sfx="twinkle", pause=0.8),
   b("B", "Nature taught him.", "wonder", pause=1.0),
  ], cam=[[1.0, 0.5, 0.5], [1.08, 0.5, 0.45]]),
 shot("s4e04_return", [
   b("F", "When he came back with a thousand cows, the teacher said: My dear, you shine like someone who knows the truth.", "warm", sfx="gong", pause=1.4),
  ], cam=[[1.0, 0.5, 0.5], [1.1, 0.62, 0.55]]),
 shot("kitchen", [
   b("N", "Baby sat on the counter for a long time, swinging her legs.", "warm", pause=0.8),
   b("B", "Ma. Can I tell Aditya this story?", "small"),
   b("M", "I think that would be a very good thing to do.", "warm", set={"ma": {"expr": "smile"}}, pause=1.0),
  ], cast=KITCHEN3),
 shot("school", [
   b("N", "On Wednesday, Baby told Aditya the whole story.", "warm"),
   b(A, "You have not turned away from the truth.", "wonder", set={A: {"expr": "think"}}, pause=0.8),
   b("B", "That's what the teacher said.", "warm", pause=1.0),
  ], cast={"baby": c(0.29, 0.95, "smile"), A: c(0.72, 0.95, "sad")}),
 shot("s4e04_form_done", [
   b("N", "Aditya picked up his pencil. Under Father's name, he wrote: Not applicable. I live with my mother.", "warm"),
   b("N", "And under Mother's job: Nurse. Night shift. She is the best.", "proud", sfx="twinkle", pause=1.2),
  ], cam=[[1.0, 0.5, 0.55], [1.1, 0.5, 0.6]], cap_box=True),
 shot("school", [
   b("N", "He walked up to Mrs Banerjee's desk with his back very straight.", "sure"),
   b("banerjee", "Thank you, Aditya. Tell your mother we said thank you for her work.", "warm", set={"banerjee": {"expr": "smile"}}),
   b("N", "That was all. Nobody read anything out.", "warm", pause=1.2),
  ], cast={A: c(0.29, 0.95, "smile", "s4e04_form"), "banerjee": c(0.72, 1.0, "neutral")}),
 shot("street_dawn", [
   b(A, "Hey, Baby. Is there a version where Satyakama becomes really famous?", "curious"),
   b("B", "He does. Later he becomes a great teacher himself, with students of his own.", "proud"),
   b(A, "Satyakama Jabala. Good name.", "happy", set={A: {"expr": "grin"}}),
   b("B", "Aditya, son of a nurse. Also a good name.", tts="[tease]Aditya, son of a nurse. [warm]Also a good name.", set={"baby": {"expr": "grin"}}, sfx="pop", pause=1.4),
  ], cast={"baby": c(0.29, 0.95, "smile"), A: c(0.72, 0.95, "happy")}, music="fun"),
]
CARDS = [
 drop(),
 verse("Chandogya Up. 4.4.2", "Chandogya Up. 4.4.2 · Jabala", "जबाला तु नामाहमस्मि\nसत्यकामो नाम त्वमसि", "jabālā tu nāmāham asmi\nsatyakāmo nāma tvam asi", "My name is Jabala, and your name is Satyakama."),
 verse("Chandogya Up. 4.4.4", "Chandogya Up. 4.4.4 · Satyakama", "नाहमेतद्वेद भो\nयद्गोत्रोऽहमस्मि", "nāham etad veda bho\nyadgotro 'ham asmi", "I do not know this, sir, what family line I am from."),
 verse("Chandogya Up. 4.4.4", "Chandogya Up. 4.4.4 · end", "सोऽहं सत्यकामो\nजाबालोऽस्मि भो", "so 'haṃ satyakāmo\njābālo 'smi bho", "So I am Satyakama Jabala, sir."),
 verse("Chandogya Up. 4.4.5", "Chandogya Up. 4.4.5 · Gautama", "नैतदब्राह्मणो\nविवक्तुमर्हति", "naitad abrāhmaṇo\nvivaktum arhati", "Only a true seeker could speak like this."),
 verse("Chandogya Up. 4.4.5", "Chandogya Up. 4.4.5 · continued", "समिधं सोम्याहरोप त्वा\nनेष्ये न सत्यादगा इति", "samidhaṃ somyāharopa tvā\nneṣye na satyād agā iti", "Bring firewood, my dear; I will take you as my student. You have not turned away from the truth."),
 text("Nugget", ["Satyakama didn't have a father's name to give.", "He had the truth, and that was enough to open the door."]),
 text("Explore with Baby", ["Is your mother's name, your father's name, or both in your full name? Ask why.", "Think of a time you told a hard truth. How did you feel before, and after?", "Make a thank-you card for someone who works while you sleep."]),
 text("Sources", ["Chandogya Upanishad 4.4.1-5 (Satyakama and Jabala); 4.5-4.9 (the cows and four teachers, paraphrase).", "Callbacks: The Boy Tied to the Post (S3 Ep 4), The Dogs Who Sang for Food (S4 Ep 3)."]),
 nxt("Next: The Man Under the Cart", "Season 4 · Ep 5"),
]
save("s4e04", "The Boy Who Told the Truth About His Dad", S, CARDS)
