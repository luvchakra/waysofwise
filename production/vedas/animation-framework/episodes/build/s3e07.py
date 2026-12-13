import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
CER = {"baby": c(0.25, 0.85, "think", y=1.02), "ma": c(0.75, 0.9, "smile", y=1.02)}
S = [
 title_shot("gayatri24", "Baba & Baby. Season 3: Legends and Rebels", "Episode 7: The Song Everyone Knows", "Episode seven: The Song Everyone Knows."),
 shot("thread_ceremony", [
   b("N", "Cousin Bumba's sacred-thread ceremony was loud, smoky, crowded, and full of food.", "neutral"),
   b("N", "Bumba was twelve. His head had been shaved, which made him look like a very surprised egg.", "laugh", sfx="boing"),
   b("N", "Then the priest leaned towards Bumba, and began to whisper a chant into his ear.", "mystery", pause=0.6),
   b("priest", "Om bhur bhuvah svah...", "whisper", pause=1.0),
   b("B", "Ma. I KNOW this one. Morning assembly. Mr Dutta's phone alarm. That car ad with the sunrise!", tts="[whisper]Ma. [surprised]I know this one. [excited]Morning assembly. Mr Dutta's phone alarm. That car ad with the sunrise!", set={"baby": {"expr": "surprised"}}),
   b("M", "That's the Gayatri.", "whisper"),
   b("B", "It's literally everywhere. But I don't know what it means. Or who wrote it. Or ANYTHING.", tts="[surprised]It's literally everywhere. [disappointed]But I don't know what it means. Or who wrote it. Or anything."),
   b("F", "Then you have a case, Feluda. You've got until lunch is served.", "tease", set={"baba": {"enter": True}}, sfx="sting"),
   b("B", "Case: The Song Everyone Knows. Deadline: lunch.", "proud", set={"baby": {"expr": "smug", "prop": "notebook"}}, pause=0.8),
  ], cast={"priest": c(0.72, 0.8, "soft", y=0.95, z=-1), "bumba": c(0.42, 0.72, "scared", y=0.95, z=-1), "baby": c(0.2, 0.85, "think", y=1.03), "baba": c(0.85, 0.85, "smile", y=1.03)}),
 shot("street_dawn", [
   b("N", "Clue one. On the bench outside.", "mystery", sfx="pop"),
   b("F", "Who wrote it? Think about this season. Which rishi could talk so beautifully that rivers bowed down to him?", "curious"),
   b("B", "Vishvamitra wrote the GAYATRI?", tts="[shocked]Vishvamitra wrote the Gayatri?!", hop=True, set={"baby": {"expr": "shock"}}, sfx="boing"),
   b("F", "Book 3, Hymn 62, verse 10. Book 3 is his family's book. Same as the river hymn.", "sure"),
   b("B", "He's like the secret main character of this season.", "tease", set={"baby": {"expr": "grin"}}, pause=0.6),
   b("B", "Clue two. What does it MEAN?", "curious"),
  ], cast={"baby": c(0.29, 0.95, "think", "notebook"), "baba": c(0.73, 1.0, "smile")}),
 shot("gayatri24", [
   b("F", "Word by word. Tat: that. Savitur: of Savitar, the sun who wakes everything up. Varenyam: the best, the one to choose.", "warm"),
   b("F", "Bhargo: the brilliance. Devasya: of the god. Dhimahi: we hold it in our mind.", "mystery"),
   b("F", "Dhiyo: our thoughts. Yo: who. Nah: our. Prachodayat: may he inspire.", "wonder", tts="[wonder]Dhiyo: our thoughts. Yo: who. Our. Prachodayat: may he inspire.", pause=1.0),
   b("B", "We hold in our mind that brilliant light of Savitar. May he inspire our minds.", "wonder", pause=1.0),
   b("B", "That's it? It's not asking for money? Or exam marks?", tts="[surprised]That's it? [curious]It's not asking for money? Or exam marks?"),
   b("F", "It asks for one thing. A bright mind. Everything else comes after.", "warm", pause=1.2),
  ], cam=[[1.0, 0.5, 0.45], [1.04, 0.5, 0.48]]),
 shot("thread_ceremony", [
   b("N", "Clue three. In the dining hall, as lunch was laid out on banana leaves.", "mystery", sfx="pop"),
   b("M", "You noticed something, didn't you? When the priest chanted it.", "tease", set={"ma": {"expr": "smug"}}),
   b("B", "Yes! He said va-re-ni-yam. With an extra bit. But you and Baba say varenyam. Is he wrong?", tts="[excited]Yes! He said va-re-ni-yam. [thinking]With an extra bit. But you and Baba say varenyam. [curious]Is he wrong?"),
   b("M", "He's right! This is my favourite secret about the Gayatri. The verse has three lines of eight syllables. Twenty-four. Count the first line with me.", "excited", set={"ma": {"expr": "happy"}}),
   b("B", "Tat-sa-vi-tur-va-ren-yam. Seven. But it has to be eight!", tts="[thinking]Tat-sa-vi-tur-va-ren-yam. [surprised]Seven. [curious]But it has to be eight!"),
   b("M", "So the chanters stretch varenyam into va-re-ni-yam. They don't change a single letter. They stretch the sound to fit the beat the rishi heard.", "warm"),
   b("M", "Remember the helpers of the Veda? Sound and beat. That's them at work.", "proud", pause=0.8),
  ], cast=CER),
 shot("gayatri24", [
   b("B", "Tat-sa-vi-tur-va-re-ni-yam. Eight. Bhar-go-de-vas-ya-dhi-ma-hi. Eight. Dhi-yo-yo-nah-pra-cho-da-yat. Eight! Twenty-four!", tts="[thinking]Tat-sa-vi-tur-va-re-ni-yam. Eight. Bhar-go-de-vas-ya-dhi-ma-hi. Eight. Dhi-yo-yo-nah-pra-cho-da-yat. [excited]Eight! Twenty-four!", sfx="twinkle"),
   b("B", "And the beginning? Om bhur bhuvah svah?", "curious"),
   b("M", "That's not part of the Rig Veda verse. It's added from the Yajur Veda tradition. Earth, sky and heaven. From the ground beneath me to the sky above... and then the verse begins.", "mystery"),
   b("B", "So it's like an intro. Before the song drops.", "tease", pause=1.0),
  ], cam=[[1.04, 0.5, 0.48], [1.0, 0.5, 0.45]]),
 shot("thread_ceremony", [
   b("B", "Ma. Bumba got the Gayatri today, with the thread. I didn't get a ceremony. Am I allowed to say it?", "small", set={"baby": {"expr": "sad"}}),
   b("M", "For a long time, in many families, the thread ceremony was only for boys. But today many families and teachers teach the Gayatri to girls too.", "warm", set={"ma": {"expr": "soft"}}),
   b("M", "Your Grandpa taught it to me. And I'm teaching it to you. And look at what the verse asks for. Our minds. Plural.", "proud"),
   b("B", "Not only HIS mind. Ours.", tts="[thinking]Not only his mind. [warm]Ours.", set={"baby": {"expr": "soft"}}, pause=1.0),
  ], cast=CER),
 shot("rooftop_eve", [
   b("N", "That evening, as the sun went down behind the water tank, Baby chanted it with Baba and Ma for the first time.", "warm"),
   b("F", "Tat savitur varenyam. Bhargo devasya dhimahi. Dhiyo yo nah prachodayat.", "mystery", tts="[mystery]Tat-sa-vi-tur-va-re-ni-yam. Bhargo devasya dhimahi. Dhiyo yo nah prachodayat.", sfx="gong", pause=1.6),
   b("B", "It's weird. It's the most famous verse in the world. And it's just asking the sun to help you think clearly.", "wonder"),
   b("F", "Maybe that's why it's the most famous.", "warm", set={"baba": {"expr": "smile"}}, pause=0.8),
   b("B", "Case closed. Writer: Vishvamitra. Ask: a bright mind, for all of us. Syllables: twenty-four.", "proud", set={"baby": {"expr": "happy", "prop": "notebook"}}, pause=1.2),
  ], cast={"baby": c(0.29, 0.95, "soft"), "baba": c(0.73, 1.0, "soft"), "ma": c(0.52, 0.92, "soft", y=0.88, z=-1)}),
]
CARDS = [
 drop(),
 verse("RV 3.62.10", "Rig Veda · Mandala 3 · Sukta 62 · Rik 10 · rishi Vishvamitra", "तत्सवितुर्वरेण्यं\nभर्गो देवस्य धीमहि", "tat savitur vareṇyaṃ\nbhargo devasya dhīmahi", "We hold in our minds that excellent light of the god Savitar..."),
 verse("RV 3.62.10", "Rig Veda 3.62.10 · third line (gayatri meter: 3 × 8)", "धियो यो नः प्रचोदयात्", "dhiyo yo naḥ pracodayāt", "...may he inspire our minds."),
 verse("VS 36.3", "Opening, from the Yajur Veda tradition (Vajasaneyi Samhita 36.3)", "ॐ भूर्भुवः स्वः", "oṃ bhūr bhuvaḥ svaḥ", "Om. Earth, sky, heaven. Added before the verse; not part of the Rig Veda verse.", 10),
 text("Nugget", ["The world's most famous verse asks for just one thing:", "a bright mind, for all of us."]),
 text("Explore with Baby", ["Count the Gayatri on your fingers. Then write your own three lines of eight syllables.", "Watch one sunrise and say the Gayatri slowly while you watch.", "Where do you hear the Gayatri this week? Make a list."]),
 text("Sources", ["Rig Veda 3.62.10 (rishi Vishvamitra); Vajasaneyi Samhita 36.3. In chant, vareṇyam is sounded vareṇiyam to make eight.", "Callbacks: Vishvamitra (S3 Ep 2 and 4), Shiksha and Chandas (S2 Ep 7)."]),
 nxt("Next: The Healing Chant", "Season 3 · Ep 8, the finale"),
]
save("s3e07", "The Song Everyone Knows", S, CARDS)
