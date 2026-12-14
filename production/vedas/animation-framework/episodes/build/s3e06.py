import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
HOME = {"baby": c(0.25, 0.9, "think", "notebook"), "ma": c(0.75, 0.95, "smile")}
S = [
 title_shot("rishikas", "Baba & Baby. Season 3: Legends and Rebels", "Episode 6: Girls Who Wrote the Veda", "Episode six: Girls Who Wrote the Veda."),
 shot("party", [
   b("N", "It started at Rhea's birthday party, over chocolate cake.", "neutral", sfx="pop"),
   b("arjun", "All the old holy books were written by men. Every single one. Women weren't allowed. That's just history.", tts="[sure]All the old holy books were written by men. Every single one. [tease]Women weren't allowed. That's just history.", set={"arjun": {"expr": "smug"}}),
   b("rhea", "That's my cousin Arjun. He's in Class 9. He thinks he knows everything.", "whisper"),
   b("B", "Source?", "curious", set={"baby": {"expr": "smug"}}, sfx="sting"),
   b("arjun", "What?", "surprised"),
   b("B", "Source. Where did you read that?", "sure"),
   b("arjun", "Everyone knows it.", "tease"),
   b("B", "Everyone knowing it isn't a source. That's what my Baba says.", "proud"),
   b("arjun", "Fine. Prove me wrong, then.", "tease", set={"arjun": {"expr": "grin"}}),
   b("B", "Fine. I will.", "sure", hop=True, sfx="gong", pause=0.8),
  ], cast={"baby": c(0.27, 0.92, "think"), "arjun": c(0.75, 1.0, "smug"), "rhea": c(0.52, 0.66, "confused", y=0.92, z=-1)}, music="fun"),
 shot("living", [
   b("B", "Baba! Were there any women rishis in the Rig Veda? Because I just bet Arjun that there were, and I need...", tts="[excited]Baba! [curious]Were there any women rishis in the Rig Veda? [small]Because I just bet Arjun that there were, and I need..."),
   b("N", "Baba lowered his newspaper. And looked towards the kitchen.", "tease", set={"baba": {"expr": "smug"}}, pause=0.6),
   b("F", "Don't ask me. Ask your Ma. This is her department.", "tease", sfx="pop"),
   b("M", "Sit down, Baby. I've been waiting ten years for you to ask me this.", "warm", set={"ma": {"enter": True}}, pause=0.8),
  ], cast={"baby": c(0.27, 0.92, "surprised"), "baba": c(0.75, 0.95, "neutral", "newspaper"), "ma": c(0.52, 0.92, "smile", y=0.88, z=-1)}),
 shot("living", [
   b("M", "Do you remember the Anukramani? The index that tags every hymn with its rishi?", "curious"),
   b("B", "Season 2! Every hymn has an address and a name tag.", "excited"),
   b("M", "Good detective. In that index, there are hymns tagged with women's names. Tradition counts about twenty of them. Women seers. Rishikas.", "proud", pause=0.8),
   b("M", "One. Ghosha. People said no one would marry her because of a skin illness. She made two hymns to the Ashvins, the twin doctors. Book 10, Hymns 39 and 40. And the story goes, they healed her.", "warm"),
   b("M", "Two. Apala. Book 8, Hymn 91. On her way to the river, she found the soma plant and offered it to Indra herself. No priests. No ceremony.", "proud"),
   b("B", "Independent queen.", "tease"),
   b("M", "Three. Lopamudra. Book 1, Hymn 179. A conversation with her husband, the great sage Agastya. And her words come first. She starts it.", "sure"),
   b("M", "And Vishvavara, in Book 5, who lit the sacred fire herself.", "warm"),
   b("N", "Baby was writing so fast her pencil nearly snapped.", "laugh", set={"baby": {"expr": "grin"}}, sfx="whoosh", pause=0.6),
  ], cast=HOME),
 shot("rishikas", [
   b("M", "But my favourite is the boldest hymn in the whole Rig Veda. Book 10, Hymn 125. The rishika is Vak. And Vak means speech.", "mystery", sfx="gong"),
   b("M", "The hymn is spoken in the voice of Speech herself.", "wonder", pause=1.0),
   b("M", "I am the queen, the gatherer of treasures, the first of those worthy of worship. The gods have set me in many places.", "proud", sfx="twinkle", pause=1.4),
   b("B", "She says I AM THE QUEEN? In the Rig Veda?", tts="[surprised]She says, I am the queen? [shocked]In the Rig Veda?!"),
   b("M", "She says more. Verse five. Whoever I love, I make mighty. I make them a priest. A rishi. A wise one.", "mystery", pause=1.2),
   b("B", "Whoa. She doesn't just get to BE a rishi. She MAKES people rishis.", tts="[whisper]Whoa. [surprised]She doesn't just get to be a rishi. [excited]She makes people rishis."),
  ], cam=[[1.0, 0.5, 0.52], [1.12, 0.5, 0.52]]),
 shot("living", [
   b("M", "That's the power of speech. Every story you tell, every chant, every song, every argument at a birthday party. Vak is in all of it.", "warm", set={"ma": {"expr": "smile"}}),
   b("F", "This hymn is so important, it's chanted at Durga Puja. The Devi Sukta. The Chandi in Grandpa's trunk is recited with it.", "warm", set={"baba": {"enter": True}}, teach=True),
   b("B", "The Chandi! Haricharan's copy! The Origin Files!", tts="[surprised]The Chandi! [excited]Haricharan's copy! The Origin Files!", hop=True, sfx="pop"),
   b("M", "Everything connects.", "mystery", pause=1.0),
  ], cast=dict(HOME, baba=c(0.52, 0.92, "smile", "newspaper", y=0.88, z=-1))),
 shot("school", [
   b("N", "Baby worked on her project for two weeks. Five portraits, drawn with Mishti. Ghosha, Apala, Lopamudra, Vishvavara. And in the middle, bigger than the rest... Vak, with a crown made of letters.", "proud"),
   b("B", "Sources: Rig Veda. Anukramani. And my Ma.", "proud", set={"baby": {"expr": "happy"}}),
   b("banerjee", "Full marks. And this poster is going in the school corridor.", "warm", sfx="twinkle", pause=0.8),
  ], cast={"baby": c(0.29, 0.92, "smile", "poster"), "banerjee": c(0.73, 0.95, "smile")}),
 shot("living", [
   b("N", "Then she sent a photo to Arjun. Book 10, Hymn 125. I am the queen. Source attached.", "tease", sfx="pop"),
   b("N", "A few minutes later, he replied.", "mystery", pause=0.6),
   b("arjun", "Okay. That's actually really cool. I didn't know that. Can you send me the Ghosha one too?", tts="[small]Okay. [surprised]That's actually really cool. I didn't know that. [curious]Can you send me the Ghosha one too?", set={"arjun": {"enter": True}}),
   b("B", "Look, Ma. He didn't get angry. He just learned something.", "warm", set={"baby": {"expr": "happy"}}),
   b("M", "That's the best way to win an argument. The other person ends up knowing more than when they started.", "warm"),
   b("B", "Vak would be proud.", "proud"),
   b("M", "Vak... is always proud.", "tease", set={"ma": {"expr": "smug"}}, sfx="pop", pause=1.2),
  ], cast={"baby": c(0.27, 0.92, "smile", "phone_spin"), "ma": c(0.75, 0.95, "smile"), "arjun": c(0.52, 0.6, "soft", y=0.9, z=-2)}, music="fun"),
]
CARDS = [
 drop(),
 verse("RV 10.125.3", "Rig Veda · Mandala 10 · Sukta 125 · Rik 3 · rishika Vak (Ma's)", "अहं राष्ट्री सङ्गमनी वसूनां\nचिकितुषी प्रथमा यज्ञियानाम्", "ahaṃ rāṣṭrī saṅgamanī vasūnāṃ\ncikituṣī prathamā yajñiyānām", "I am the queen, the gatherer of treasures, the most thoughtful, first of those worthy of worship."),
 verse("RV 10.125.3", "Rig Veda 10.125.3 · second half", "तां मा देवा व्यदधुः पुरुत्रा\nभूरिस्थात्रां भूर्यावेशयन्तीम्", "tāṃ mā devā vy adadhuḥ purutrā\nbhūristhātrāṃ bhūry āveśayantīm", "The gods have set me in many places, with many homes to live in and enter."),
 verse("RV 10.125.5", "Rig Veda 10.125.5 · second half", "यं कामये तंतमुग्रं कृणोमि\nतं ब्रह्माणं तमृषिं तं सुमेधाम्", "yaṃ kāmaye taṃ-tam ugraṃ kṛṇomi\ntaṃ brahmāṇaṃ tam ṛṣiṃ taṃ sumedhām", "Whoever I love, I make mighty; I make them a priest, a rishi, a wise one."),
 text("The rishikas (Paraphrase)", ["Ghosha: RV 10.39-40. Apala: RV 8.91. Lopamudra (with Agastya): RV 1.179.", "Vishvavara: RV 5.28. Vak, daughter of Ambhrina: RV 10.125. All tagged in the Anukramani."], 13),
 text("Nugget", ["The Rig Veda has women seers, and one speaks as Speech itself: I am the queen.", "Before you believe a claim, ask for the source."]),
 text("Explore with Baby", ["When someone says everyone knows that, ask politely: where did you read it?", "Ask the women in your family for a song or saying they learned from their mothers.", "Write three sentences that start with I am... and read them out proudly."]),
 text("Sources", ["Rig Veda 10.125.3, 10.125.5 (Vak Sukta, also called the Devi Sukta). Rishikas as listed in the Anukramani.", "Callbacks: the Anukramani (S2 Ep 6), Haricharan's Chandi (S2 Ep 8)."]),
 nxt("Next: The Song Everyone Knows", "Season 3 · Ep 7"),
]
save("s3e06", "Girls Who Wrote the Veda", S, CARDS)
