import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from episodes.build.dsl import *
VINE = {"mishti": c(0.27, 0.85, "sad"), "baby": c(0.5, 0.8, "soft", y=0.92, z=-1), "baba": c(0.76, 0.95, "soft", "book")}
S = [
 title_shot("rooftop_vine", "Baba & Baby. Season 3: Legends and Rebels", "Episode 8, the season finale: The Healing Chant", "Episode eight, the season finale: The Healing Chant."),
 shot("stairs", [
   b("N", "Mishti didn't come up to the roof on Monday. Or Tuesday.", "sad"),
   b("N", "On Wednesday, Baby found her on the stairs between the third and fourth floors, hugging her knees.", "sad", pause=0.6),
   b("mishti", "Grandpa fell in the bathroom. He's in hospital. His hip is broken and he needs an operation, and he's seventy-eight.", "sad"),
   b("mishti", "And Ma keeps crying in the kitchen when she thinks I can't hear.", "small", pause=1.2),
   b("N", "Baby sat down next to her. Baba always said that sometimes the best thing to say is nothing. Just sitting.", "warm", pause=1.6),
   b("B", "Do you want to come and see the cucumbers? I think they're ready.", "warm", set={"baby": {"expr": "soft"}}, pause=0.8),
  ], cast={"mishti": c(0.3, 0.9, "sad"), "baby": c(0.72, 0.9, "soft")}, music="mystic"),
 shot("rooftop_vine", [
   b("N", "In the monsoon, they had planted one cucumber seed in an old paint bucket. Nobody expected much.", "neutral"),
   b("N", "But the vine had climbed the whole wall. And now four cucumbers hung from it.", "wonder", sfx="twinkle"),
   b("mishti", "How do we know if they're ripe?", "small"),
   b("F", "Try pulling one. Gently.", "warm"),
   b("N", "Mishti tugged the biggest one. It came off in her hand with a little snap. No struggle. The vine didn't break.", "wonder", set={"mishti": {"prop": "cucumber", "expr": "surprised"}}, sfx="pop"),
   b("F", "When it's ripe, the cucumber is ready to leave the vine. You don't have to rip it. It just slips free.", "warm"),
   b("F", "There's a famous verse about exactly that. People have chanted it for thousands of years when someone they love is unwell.", "mystery"),
   b("F", "Would you like to hear it?", "warm", pause=0.6),
   b("N", "Mishti nodded.", "small", pause=0.8),
  ], cast=VINE),
 shot("rooftop_vine", [
   b("F", "It's by Vasishtha, the rishi of the ten kings and the frog choir. Book 7, Hymn 59.", "sure"),
   b("F", "Tryambakam yajamahe, sugandhim pushtivardhanam. Urvarukam iva bandhanan, mrityor mukshiya mamritat.", "mystery", sfx="gong", pause=1.6),
   b("mishti", "What does it mean?", "small"),
   b("F", "We worship the three-eyed one, fragrant, who makes us grow strong and healthy.", "warm"),
   b("F", "Like a cucumber from its vine, may I be freed from death... but not from what never dies.", "wonder", pause=1.4),
   b("F", "Urvarukam means cucumber. Bandhanat: from the stem that holds it.", "warm"),
   b("mishti", "So the prayer is... let me go easily? Like the ripe one?", "small", pause=1.0),
  ], cast=VINE, cam=[[1.0, 0.5, 0.55], [1.06, 0.5, 0.57]]),
 shot("rooftop_vine", [
   b("M", "This verse is a prayer for two things, Mishti.", "warm", set={"ma": {"enter": True}}),
   b("M", "The first part: make us healthy and strong. That's what we chant for your Grandpa right now. That he gets strong again.", "warm"),
   b("mishti", "And the second part?", "small"),
   b("M", "The second part is about not being afraid. Baby's Grandpa taught me this.", "warm"),
   b("M", "When something is ripe, it doesn't have to be torn. Whatever happens in life, may we not be torn away in fear. May we hold on to what never dies.", "mystery", pause=1.0),
   b("mishti", "What never dies?", "curious"),
   b("M", "Love. Stories. The things your Grandpa taught you. Baby's Grandpa isn't here any more, but every verse he taught me still is.", "warm", pause=1.0),
   b("mishti", "Grandpa taught me chess. And how to make tea. And all the capitals of Europe.", "small", set={"mishti": {"expr": "soft"}}),
   b("M", "Then those are in you now. Nobody can pull those off the vine.", "warm", set={"ma": {"expr": "smile"}}, sfx="twinkle", pause=1.4),
  ], cast={"mishti": c(0.27, 0.85, "sad", "cucumber"), "ma": c(0.73, 0.95, "soft", "steelbowl")}),
 shot("rooftop_eve", [
   b("N", "That evening, the four of them sat on the roof and chanted the verse together, eleven times, as the sky went orange, then purple.", "warm"),
   b("N", "Mishti stumbled on the words at first. Then she got them. And every time, her shoulders came down a little.", "wonder", pause=0.8),
   b("B", "Like Shunahshepa's knots. Every time, one gets looser.", "whisper", set={"baby": {"expr": "soft"}}, pause=1.2),
  ], cast={"mishti": c(0.27, 0.85, "soft"), "baby": c(0.5, 0.8, "soft", y=0.92, z=-1), "baba": c(0.76, 0.95, "soft"), "ma": c(0.62, 0.72, "soft", y=0.86, z=-2)}),
 shot("rooftop_day", [
   b("N", "Grandpa's operation was on Friday. It went well.", "warm", sfx="twinkle"),
   b("N", "On Sunday, Mishti took him the biggest cucumber, sliced, with salt and a little chilli, the way he liked it. He ate the whole thing.", "laugh"),
   b("mishti", "He said it was the best cucumber of his LIFE. And guess what. He knew the verse! His mother used to say it every morning.", tts="[excited]He said it was the best cucumber of his life! [surprised]And guess what. He knew the verse! [warm]His mother used to say it every morning.", set={"mishti": {"expr": "happy"}}, hop=True),
   b("B", "Of course he knew it. It's one of the oldest chants in the world.", "proud", set={"baby": {"expr": "happy"}}, pause=0.8),
  ], cast={"mishti": c(0.27, 0.9, "happy"), "baby": c(0.73, 0.92, "happy")}, music="fun"),
 shot("rooftop_eve", [
   b("F", "What a season of legends. Sarama, the rivers, the ten kings, Shunahshepa, the Ribhus, the rishikas, the Gayatri, and now this.", "proud"),
   b("F", "Do you know what all of them have in common?", "curious"),
   b("M", "They were all sung. Every one. Not just spoken. Sung, with a melody that rises and falls.", "mystery"),
   b("B", "Then I want the songs. The actual tunes. Where are they?", "curious", set={"baby": {"expr": "think"}}),
   b("N", "Baba and Ma looked at each other.", "tease", set={"baba": {"expr": "smug"}, "ma": {"expr": "smug"}}, pause=0.6),
   b("F", "That is a whole other Veda. The Sama Veda. The song book.", "mystery", sfx="gong"),
   b("B", "Season 4. Let's go.", "excited", set={"baby": {"expr": "grin"}}, hop=True, sfx="pop", pause=1.2),
  ], cast={"baby": c(0.29, 0.92, "think"), "baba": c(0.73, 1.0, "smile"), "ma": c(0.52, 0.9, "smile", y=0.86, z=-1)}),
]
CARDS = [
 drop(),
 verse("RV 7.59.12", "Rig Veda · Mandala 7 · Sukta 59 · Rik 12 · rishi Vasishtha", "त्र्यम्बकं यजामहे\nसुगन्धिं पुष्टिवर्धनम्", "tryambakaṃ yajāmahe\nsugandhiṃ puṣṭivardhanam", "We worship the three-eyed one, the fragrant, who increases strength and health."),
 verse("RV 7.59.12", "Rig Veda 7.59.12 · second half", "उर्वारुकमिव बन्धनान्\nमृत्योर्मुक्षीय मामृतात्", "urvārukam iva bandhanān\nmṛtyor mukṣīya māmṛtāt", "Like a cucumber from its stem, may I be freed from death, not from immortality."),
 text("Nugget", ["A ripe cucumber slips off the vine without being torn.", "Pray for strength for the ones you love, and let go of fear. What they taught you never falls off."]),
 text("Explore with Baby", ["Plant a cucumber, gourd or bean seed in a pot. Watch the tendrils climb.", "Learn how to tell when a mango, banana or cucumber is ripe.", "Make a card for an older person who isn't well, or visit with something they love."]),
 text("Sources", ["Rig Veda 7.59.12 (rishi Vasishtha), the Mahamrityunjaya verse, to Tryambaka.", "Callbacks: the ten kings (S3 Ep 3), the frogs (S1 Ep 9), Shunahshepa's knots (S3 Ep 4)."]),
 nxt("Next season: The Song Book", "Season 4 · Ep 1: Same Lyrics, New Beat"),
]
save("s3e08", "The Healing Chant", S, CARDS)
