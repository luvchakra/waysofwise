import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
# Rewrite 2026-12-14 (the founder: more humour, one real-life useful bit). Running gag: the app's automatic "BWAAAMP" beat drop
# (silent caption + powerup sfx). Physical: Bonny knocks Baba's tea; Baby runs out of breath on a Sama vowel.
# Useful bit: copyright in plain words (life + 60 years, recordings separate, Tagore free since 2002) and how to credit.
# Twist: Tagore's farewell song is set to Auld Lang Syne. Payoff: "Remixing. With drums. And credit." + one last BWAAAMP.
ROOF = {"baby": c(0.5, 0.9, "smug", "phone_rec"), "rohan": c(0.16, 0.8, "smug", y=1.02, z=-1), "mishti": c(0.84, 0.72, "happy", y=1.02, z=-1)}
BWAMP = dict(silent=True, sfx="powerup", pause=0.2)
S = [
 title_shot("samasingers", "Baba & Baby. Season 4: The Song Book", "Episode 1: Same Lyrics, New Beat", "Episode one: Same Lyrics, New Beat."),
 shot("rooftop_day", [
   b("N", "The school fest was in three weeks. And Baby had a plan.", "neutral", sfx="pop"),
   b("B", "A remix. Old song, new beat. Listen.", "excited"),
   b("N", "Tagore's farewell song. The one every Bengali family sings at every goodbye, usually with someone crying into a handkerchief. Now with drums.", "tease", pause=0.4),
   b("N", "BWAAAMP!", "excited", **BWAMP),
   b("mishti", "What was that?", "surprised", set={"mishti": {"expr": "surprised"}}),
   b("B", "The beat drop. The app does it automatically. I can't turn it off.", tts="[sure]The beat drop. The app does it automatically. [small]I can't turn it off."),
   b("rohan", "That's copying.", "sure", sfx="sting"),
   b("B", "It's REMIXING.", tts="[upset]It's remixing!", set={"baby": {"expr": "shock"}}),
   b("rohan", "Same words. Same tune. You just put drums on it. That's copying, with drums.", "tease"),
   b("F", "Rohan, you're going to hate this. The oldest remix in the world is three thousand years old. And it's one of the four Vedas.", "tease", set={"baba": {"enter": True}}),
   b("rohan", "What.", "shocked", set={"rohan": {"expr": "shock"}}, sfx="boing"),
   b("F", "Welcome to Season 4. The Sama Veda.", "mystery", sfx="gong", pause=0.3),
   b("N", "BWAAAMP!", "excited", set={"baby": {"expr": "grin"}}, **BWAMP),
  ], cast=dict(ROOF, baba=c(0.78, 0.95, "smug", "newspaper", y=0.9, z=-1))),
 shot("vyasa", [
   b("F", "Remember the four boxes? Vyasa divided the one Veda into four. Who got the Sama Veda?", "curious"),
   b("B", "Jaimini! The singing one.", "excited"),
   b("F", "Good. Now, here's the thing. Almost every verse in the Sama Veda is already in the Rig Veda.", "sure"),
   b("rohan", "So it IS copying.", tts="[tease]So it is copying."),
   b("F", "Wait for it. The Sama Veda has about eighteen hundred verses. All but about seventy-five come from the Rig Veda.", "warm"),
   b("F", "The Rig Veda gives you the lyrics. The Sama Veda gives you the songs. One priest recited. Another priest, the udgatri, sang.", "proud"),
   b("B", "So the udgatri was the playback singer!", "laugh", pause=0.8),
  ], cam=[[1.0, 0.5, 0.5], [1.08, 0.5, 0.6]]),
 shot("rooftop_day", [
   b("F", "Here's the very first verse of the Sama Veda. Agna a yahi vitaye.", "mystery"),
   b("B", "Agni again! The Rig Veda starts with Agni too!", tts="[surprised]Agni again! [excited]The Rig Veda starts with Agni too!", set={"baby": {"expr": "surprised"}}, hop=True),
   b("F", "It means: Come, Agni, to the feast. Sit down as our priest on the sacred grass. Now, where else does this exact verse appear?", "warm"),
   b("B", "In the Rig Veda?", "curious"),
   b("F", "Book 6, Hymn 16, verse 10. Word for word. Same lyrics.", "sure", sfx="gong", pause=0.8),
  ], cast=dict(ROOF, baba=c(0.78, 0.95, "smile", "newspaper", y=0.9, z=-1))),
 shot("samasingers", [
   b("M", "And then the Sama Veda sang it. First, the plain Rig Veda way. Agna a yahi vitaye.", "warm", tts="[warm]And then the Sama Veda sang it. [mystery]First, the plain Rig Veda way. [sure]Agna a yahi vitaye."),
   b("N", "Then Ma sang it. The vowels stretched out, long and wavy. Some notes climbed, some sank, some were held so long that Rohan forgot to look unimpressed.", "wonder", sfx="twinkle"),
   hold(3.5),
   b("N", "And in between the words came extra sounds, like ha-u, and o-va, that weren't in the verse at all.", "mystery", pause=0.8),
   b("M", "Those extra sounds are called stobhas. Like the oohs and yeahs in a pop song. They don't mean anything. They're there for the music.", "tease"),
   b("B", "So the Vedas have ad-libs!", "excited", hop=True, sfx="pop"),
   b("M", "The Vedas have ad-libs. Your Grandpa took me to hear Sama singers from Kerala. I practised for months.", "laugh", pause=0.6),
  ], cam=[[1.0, 0.5, 0.5], [1.06, 0.5, 0.55]]),
 shot("rooftop_day", [
   b("N", "Baby tried it at once. One huge breath.", "tease"),
   b("B", "Aaaaaaaaa...", tts="[wail]Aaaaaaaaa...", set={"baby": {"expr": "wail"}}),
   b("N", "She went red. Then purple. Then she sat down very suddenly.", "laugh", set={"baby": {"expr": "sleepy"}}, sfx="boing"),
   b("M", "Months of practice.", "tease", set={"ma": {"expr": "smile"}}, pause=0.8),
   b("rohan", "Fine. Maybe remixing isn't copying. But are you even allowed? My cousin used a song in his cricket video. Copyright strike.", "curious", set={"rohan": {"expr": "think"}, "baby": {"expr": "scared"}}),
   b("F", "Plain words? Copyright means whoever made something decides who copies it. For a song in India, that's the writer's whole life, plus sixty years.", "sure"),
   b("F", "Tagore died in 1941. The rights ran out at the end of 2001. His songs belong to everybody now.", "warm"),
   b("B", "YES!", tts="[excited]Yes!", set={"baby": {"expr": "happy"}}, hop=True),
   b("F", "But a recording is different. A famous singer's recording has its own copyright. That's probably what got your cousin.", "tease"),
   b("B", "I sang it myself. In the bathroom. For the echo. And the app says its drums are free, if I say where they came from.", "proud", pause=0.6),
  ], cast={"baby": c(0.5, 0.9, "think", "phone_rec"), "rohan": c(0.16, 0.8, "confused", y=1.02, z=-1), "baba": c(0.82, 0.95, "smile", y=0.9, z=-1), "ma": c(0.64, 0.9, "smile", "tea", y=0.86, z=-2)}),
 shot("rooftop_day", [
   b("F", "And here's the twist. Tagore's tune came from Scotland. It's the old New Year song, Auld Lang Syne. He loved it, and wrote Bengali words for it.", "mystery", sfx="twinkle"),
   b("rohan", "So Tagore... remixed a Scottish song.", "surprised", set={"rohan": {"expr": "shock"}}),
   b("mishti", "And Baby is remixing Tagore's remix!", tts="[laugh]And Baby is remixing Tagore's remix!", set={"mishti": {"expr": "laugh"}}),
   b("rohan", "It's remixes all the way down.", "disappointed", set={"rohan": {"expr": "wail"}}, sfx="sting"),
   b("B", "So the rule is: credit is good manners. Permission is the law.", "sure", set={"baby": {"expr": "smug"}}),
   b("M", "And you need both, when a song is still in copyright.", "warm"),
   b("rohan", "Then say Tagore at the start. And Scotland. The Sama Veda never pretends the words are new.", "sure", set={"rohan": {"expr": "smug"}}),
   b("B", "That's fair.", "warm", set={"baby": {"expr": "smile"}}, pause=0.6),
  ], cast={"baby": c(0.5, 0.9, "think", "phone_rec"), "rohan": c(0.16, 0.8, "confused", y=1.02, z=-1), "mishti": c(0.33, 0.62, "happy", y=0.96, z=-2), "ma": c(0.67, 0.6, "smile", y=0.86, z=-2), "baba": c(0.84, 0.95, "smile", y=0.9, z=-1)}),
 shot("stage", [
   b("N", "Three weeks later, at the school fest, Baby leaned into the microphone. And read from her hand.", "tease", sfx="pop"),
   b("B", "This song is by Rabindranath Tagore, to an old Scottish tune. Remix by me. Drums from a free app. Like the Sama Veda: words from the Rig Veda, new music. Credit matters.", "proud"),
   b("N", "The remix got the loudest clap of the morning. And one grandfather cried into his handkerchief, exactly as tradition demands.", "laugh", sfx="twinkle"),
   b("rohan", "Remixing. With drums. And credit.", "warm", set={"rohan": {"enter": True}}),
   b("N", "BWAAAMP!", "excited", set={"baby": {"expr": "laugh"}}, **BWAMP),
   b("B", "That was the app's ad-lib.", "laugh", pause=1.2),
  ], cast={"baby": c(0.45, 1.0, "happy", "mic+phone_rec"), "rohan": c(0.84, 0.75, "smile", y=1.0, z=-1)}, music="fun"),
]
CARDS = [
 drop(),
 verse("SV 1.1 = RV 6.16.10", "Sama Veda 1.1 = Rig Veda 6.16.10 · rishi Bharadvaja", "अग्न आ याहि वीतये\nगृणानो हव्यदातये", "agna ā yāhi vītaye\ngṛṇāno havyadātaye", "Come, Agni, to the feast; praised by us, come to the offering."),
 verse("SV 1.1 = RV 6.16.10", "Sama Veda 1.1 · third line", "नि होता सत्सि बर्हिषि", "ni hotā satsi barhiṣi", "Sit down as our priest on the sacred grass."),
 text("The Sama Veda in one card", ["About 1,875 verses (Kauthuma) in two parts, Purvarchika and Uttararchika. All but about 75 come from the Rig Veda, mostly Books 8 and 9.", "Tunes live in the song books (ganas); sung syllables like hā-u are stobhas. Living schools: Kauthuma, Ranayaniya, Jaiminiya."], 14),
 text("Nugget", ["The Rig Veda is the lyrics. The Sama Veda is the song.", "Same words, new music, and always credit the original."]),
 text("Copyright in plain words", ["India: a song's copyright lasts the writer's life + 60 years. A recording has its own copyright: 60 years.", "Tagore's songs are free for all since 2002. Credit = song, writer, recording, remix by you, where the beats came from."], 14),
 text("Explore with Baby", ["Say a short poem, then sing it to a tune you make up. How does it feel?", "Find the stobhas in your favourite song: the oohs, yeahs and la-las.", "Copyright detective: is your favourite song still in copyright? Write it a proper credit."]),
 text("Sources", ["Sama Veda 1.1 (Kauthuma) = Rig Veda 6.16.10. Tagore's song uses the tune of Auld Lang Syne (Scots Tagore Network).", "Copyright Act 1957, sections 22 and 27. Callbacks: The First Word (S1 Ep 10), Vyasa's four boxes (S2 Ep 4)."]),
 nxt("Next: Where Music Was Born", "Season 4 · Ep 2"),
]
save("s4e01", "Same Lyrics, New Beat", S, CARDS)
