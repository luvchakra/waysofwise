# The Ways of Science · Season 1: Superstitions

*10 reels · about 90 to 110 seconds each · vertical 9:16 · animated, voiceover-led*

---

## Series bible

**The idea.** Every episode takes one belief that most Indian families have heard at home, has a laugh with it (never at the people who hold it), tests it like a scientist would, and then asks the kinder question: *why did people start believing this?* Each one ends with one of **Kaalu's Rules**, a short line of scientific temper that the season builds up, rule by rule.

**Where it happens.** Gully No. 7, a lively colony lane in a North Indian town. Pappu General Store on the ground floor, Dadi's courtyard with a tulsi plant behind it, and a rooftop with a blue water tank where Kaalu runs his "lab".

**Characters**

| Character | Who they are | Voice for TTS |
| --- | --- | --- |
| **Kaalu** (narrator) | A black street cat. The colony blames him for every bad thing that happens, so he has quietly become its best scientist. Puts on tiny round glasses when "Kaalu's Lab" opens. Deadpan, patient, a little smug. | Calm, dry, low-mid male, slight Indian English, comic timing with pauses |
| **Tara** | 11, Pappu's niece. Carries a battered notebook labelled *LAB BOOK*. Her catchphrase is **"How do we know?"** | Bright, quick, curious girl |
| **Pappu Chacha** | 40s, runs the store, top graduate of "WhatsApp University". Lovable, dramatic, believes everything. Catchphrase: **"Arre, it's tested over generations!"** | Loud, warm, Hinglish, big reactions |
| **Dadi** | Tara's grandmother. Has seen everything. Often the surprise ally of science, because she remembers *why* a custom began. | Slow, warm, wise, a bit wicked |

**Episode shape (same every time)**

1. **Cold open** (0:00–0:10): the superstition causes a comic disaster.
2. **The belief** (about 0:10–0:25): Pappu states it. Tara asks "How do we know?"
3. **Kaalu's Lab** (about 0:25–0:60): glasses on, simple test, the real science.
4. **So why did people believe it?** (about 0:60–0:80): the origin, told with respect.
5. **Punchline + Kaalu's Rule** (about 0:80–end): the gag pays off, the Rule card appears, sign-off.

**Recurring bits**

- Lab sting: Kaalu's glasses *ting*, the rooftop turns into a chalkboard world.
- End card: *"Kaalu's Rule #N"* in chalk on the water tank, then the series sign-off, read by Kaalu: **"Don't just believe. Don't just disbelieve. Test. This was The Ways of Science."**
- Running gag: something goes wrong and everyone turns to look at Kaalu.

**Visual style for the AI video pipeline.** Warm 2D storybook animation with soft 3D lighting, Indian colony details (cable wires, potted plants, scooters, steel utensils), golden-hour palette for story scenes, chalkboard blue and white for Kaalu's Lab. Characters must stay consistent across shots; use the same character reference images in every scene prompt.

**Format of each script below**

- Header fields match the `episodes.json` rows in the waysofwise site (`id`, `title`, `len`, `blurb`, `nugget`, `source`).
- Each scene has **Visual** (the prompt for the image/video generator), **Voice** (speaker: line, for the voiceover), and **On screen** (text overlay).

---

## Episode 1 · The Cat Who Ruined Everything

- **id:** wos-s1e01 · **target length:** 1:40
- **Superstition:** A black cat crossing your path brings bad luck.
- **Blurb:** Kaalu sits in the middle of Gully No. 7. Pappu Chacha takes a 3 km detour to avoid him, reaches the bank late, and finds it shut. Guess who gets blamed.
- **Nugget (Kaalu's Rule #1):** Coincidence is not cause. Count before you conclude.
- **Source:** Confirmation bias and illusory correlation (cognitive psychology); black cat folklore in Europe, Britain and Japan.

**Scene 1 · 0:00–0:10 · Cold open**
- Visual: Morning lane. Pappu on a red scooter, file of bank papers under his arm, screeches to a halt. A black cat sits calmly in the middle of the road, licking a paw.
- Voice: PAPPU: "Nahi nahi nahi! Kaali billi!" *(scooter reverses at high speed)*
- On screen: —

**Scene 2 · 0:10–0:22 · Meet Kaalu**
- Visual: Close-up of the cat looking at camera, unimpressed.
- Voice: KAALU: "Hi. I'm Kaalu. Black cat. Professional bad luck. I was crossing the road to get fish. Pappu Chacha was going to the bank. He took a three-kilometre detour... reached late... and the bank was closed."
- On screen: "KAALU · Black cat · Blamed for everything"

**Scene 3 · 0:22–0:32 · The belief**
- Visual: Pappu back at the store, fanning himself, pointing at Kaalu on the shutter. Tara on the counter with her LAB BOOK.
- Voice: PAPPU: "That cat ruined my whole day! Arre, it's tested over generations!" TARA: "Chacha... how do we know?"
- On screen: —

**Scene 4 · 0:32–0:55 · Kaalu's Lab**
- Visual: *Ting.* Kaalu puts on tiny round glasses. Rooftop becomes chalkboard. Tara's LAB BOOK shows a week-long tally: two columns, "Kaalu crossed" and "Kaalu didn't", with bad-luck marks in both, roughly equal. Pappu's flat tyre on Tuesday is circled: no cat that day.
- Voice: KAALU: "Tara kept score for one week. Bad things happened on cat days. Bad things happened on no-cat days. Same amount. Your brain is a pattern machine. It remembers the one time a cat crossed and things went wrong, and forgets the ninety-nine times nothing happened. Scientists call it confirmation bias."
- On screen: "Confirmation bias: remembering the hits, forgetting the misses"

**Scene 5 · 0:55–1:05 · The real culprit**
- Visual: Map animation: Pappu's scooter going the long way round, clock spinning.
- Voice: KAALU: "And notice what actually made him late. Not me. The detour. Sometimes a superstition creates its own bad luck."
- On screen: "Bad luck ≠ cat. Bad luck = detour."

**Scene 6 · 1:05–1:22 · So why did people believe it?**
- Visual: Dadi in the courtyard, shelling peas. Sepia flashback: a village path at night, no streetlights, two glowing eyes in the dark.
- Voice: DADI: "Earlier there were no streetlights. Two glowing eyes on a dark road could mean a snake, a jackal, a thief. Stopping was smart." KAALU: "And in medieval Europe, black cats were called witches' pets. In Japan and parts of Britain, black cats are lucky. Same cat. Different PR team."
- On screen: "Europe: unlucky · Japan: lucky · Kaalu: hungry"

**Scene 7 · 1:22–1:40 · Punchline + Rule**
- Visual: Next morning. Kaalu crosses again. Pappu shuts his eyes, grits teeth, rides straight on. Cut to Pappu outside the bank, waving an approved loan paper. Cut to Pappu dropping a fish in front of Kaalu.
- Voice: KAALU: "He went straight to the bank. Loan approved. And for the first time in history... I got paid." KAALU: "Kaalu's Rule number one. Coincidence is not cause. Count before you conclude. Don't just believe. Don't just disbelieve. Test. This was The Ways of Science."
- On screen: Chalk on water tank: "KAALU'S RULE #1 · Coincidence is not cause. Count before you conclude."

---

## Episode 2 · Achoo! Journey Cancelled

- **id:** wos-s1e02 · **target length:** 1:35
- **Superstition:** Sneezing just as someone leaves the house is a bad omen; sit down and wait before going.
- **Blurb:** The family is all dressed up for a wedding when Pappu sneezes at the door. Everyone sits down. Then he steps into the sunlight and sneezes again. And again.
- **Nugget (Kaalu's Rule #2):** Your nose is cleaning house, not reading the future.
- **Source:** Sneeze reflex physiology; photic sneeze reflex (ACHOO syndrome), seen in roughly 1 in 4 people; MIT research (Bourouiba) on how far sneeze droplets travel.

**Scene 1 · 0:00–0:10 · Cold open**
- Visual: Family at the front door in wedding clothes, Pappu in a shiny sherwani. He steps out. "AAACHOO!" Everyone freezes mid-step like a paused video.
- Voice: PAPPU: "Aaa... CHOO!" DADI *(sighing)*: "Sit. Everyone sit."
- On screen: —

**Scene 2 · 0:10–0:22 · The belief**
- Visual: Everyone squeezed on the sofa in full wedding gear, sipping water. Clock ticking.
- Voice: PAPPU: "A sneeze before a journey means something bad will happen! Tested over generations!" TARA: "How do we know?" KAALU *(from the window)*: "He then stepped back into the sun..."
- On screen: —

**Scene 3 · 0:22–0:30 · Sun sneeze gag**
- Visual: Pappu steps into bright sunlight. "ACHOO! ACHOO! ACHOO!" Everyone sits back down each time, like a comic loop.
- Voice: KAALU: "...and at this rate, the wedding will be over before they leave."
- On screen: "Departure attempt #4"

**Scene 4 · 0:30–1:00 · Kaalu's Lab**
- Visual: *Ting.* Chalkboard diagram of a nose: dust, pollen, pepper, cold air entering; nerve signal shooting to the brain; WHOOSH out. Then a sun icon with an eye and a crossed nerve wire.
- Voice: KAALU: "A sneeze is your nose's emergency cleaning system. Dust, pollen, pepper, cold air: the nerves inside your nose sound the alarm, and your body blasts it out. And about one in four people sneeze when they step into bright light. It's called the photic sneeze reflex. The nerves for eyes and nose run close together, and sometimes the wires get crossed. Pappu Chacha isn't cursed. He's wired."
- On screen: "Photic sneeze reflex · about 1 in 4 people"

**Scene 5 · 1:00–1:12 · The real risk**
- Visual: Slow-motion droplet cloud flying across the room, landing on a plate of laddoos.
- Voice: KAALU: "Here's the scary part, and it's real. A sneeze cloud can travel several metres. So the actual science rule is: cover your sneeze."
- On screen: "Droplets can travel up to ~8 m · Use your elbow!"

**Scene 6 · 1:12–1:25 · So why did people believe it?**
- Visual: Dadi with her chai, flashback of old travellers on bullock carts.
- Voice: DADI: "In the old days, a sneeze could mean a fever was coming. And a journey meant days on the road with no doctor. So waiting a little made sense." KAALU: "Many cultures had sneeze beliefs. Some even thought your soul could slip out. That's why people say 'bless you'."
- On screen: —

**Scene 7 · 1:25–1:35 · Punchline + Rule**
- Visual: Dadi starts her tadka in the kitchen: red chilli hits hot oil. The whole family sneezes in chorus. Kaalu sneezes too.
- Voice: KAALU: "By this logic, nobody in Dadi's house would ever leave. Kaalu's Rule number two. Your nose is cleaning house, not reading the future. Cover it, and go."
- On screen: "KAALU'S RULE #2 · Your nose is cleaning house, not reading the future."

---

## Episode 3 · The Lemon Security Guard

- **id:** wos-s1e03 · **target length:** 1:40
- **Superstition:** Hanging a lemon and seven green chillies (nimbu-mirchi) at a shop or door wards off the evil eye (nazar).
- **Blurb:** Pappu's store has a security guard: one lemon, seven chillies, salary twenty rupees a week. After a slow week, Pappu decides the guard is tired. Tara opens a rival lemonade stand.
- **Nugget (Kaalu's Rule #3):** Feeling safe and being safe are two different experiments.
- **Source:** Placebo and comfort rituals (psychology of superstition); the popular "it repels insects" claim has little evidence.

**Scene 1 · 0:00–0:10 · Cold open**
- Visual: Pappu General Store. A lemon and seven chillies hang on a thread over the door, swinging like a guard on duty. Kaalu salutes it.
- Voice: KAALU: "Meet the hardest-working security guard in Gully No. 7. One lemon. Seven chillies. Salary: twenty rupees a week."
- On screen: "SECURITY GUARD · Est. every Saturday"

**Scene 2 · 0:10–0:25 · The belief**
- Visual: Pappu looking at an empty shop, sad. He replaces the dried lemon with a fresh one, very seriously.
- Voice: PAPPU: "Sales are down. The guard is tired. Nimbu-mirchi keeps away nazar, the evil eye! Tested over generations!" TARA: "How do we know?"
- On screen: —

**Scene 3 · 0:25–0:55 · Kaalu's Lab**
- Visual: *Ting.* Split screen. Left: Pappu's store with nimbu-mirchi. Right: Tara's tiny lemonade stand, no charm. A chalk graph of sales for both, rising and falling together. Icons pop up on the peaks and dips: a rain cloud, a cricket match on TV, a "50% OFF" sign at the supermarket.
- Voice: KAALU: "Tara ran an experiment. Two stalls, same lane. One with a guard, one without. Sales went up and down together. When it rained, both fell. During the India match, both crashed. When Tara cut her price, she sold out. Sales listen to weather, cricket and price. Not chillies."
- On screen: "What moved sales: rain · cricket · price"

**Scene 4 · 0:55–1:10 · The money maths**
- Visual: Tara's LAB BOOK: ₹20 × 52 weeks = ₹1,040. A pile of dried lemons in a dustbin.
- Voice: TARA: "Chacha, that's over a thousand rupees a year. On lemons that go in the bin."
- On screen: "₹20 × 52 = ₹1,040 a year"

**Scene 5 · 1:10–1:25 · So why did people believe it?**
- Visual: Dadi at the counter. Gentle flashback of a busy old bazaar, a shopkeeper anxious about a jealous neighbour.
- Voice: DADI: "Shopkeepers worried about jealousy and bad days. Nazar was a name for that worry. Hanging a charm was a way to say 'I'm scared' out loud, and feel better." KAALU: "Some say it keeps insects away. There's little evidence even for that. But it does make people feel calm, and feelings are real. They just don't sell biscuits."
- On screen: —

**Scene 6 · 1:25–1:40 · Punchline + Rule**
- Visual: Pappu squeezes the fresh lemon into a glass of shikanji, takes a sip, smiles. Tara puts a "FRESH SHIKANJI ₹10" board outside. A queue forms.
- Voice: KAALU: "The guard got a promotion. From security... to sales. Kaalu's Rule number three. Feeling safe and being safe are two different experiments. For safety, use a lock. For sales, use a good price."
- On screen: "KAALU'S RULE #3 · Feeling safe and being safe are two different experiments."

---

## Episode 4 · Nails After Dark

- **id:** wos-s1e04 · **target length:** 1:35
- **Superstition:** Never cut your nails (or hair) after sunset.
- **Blurb:** Tara clips her nails at night and Pappu nearly faints. Dadi tells the real story: lanterns, blades, and a village with no electricity.
- **Nugget (Kaalu's Rule #4):** Ask why a rule began. If the reason is gone, the rule can retire.
- **Source:** Nails are keratin (dead cells, no nerves); history of household lighting and grooming tools.

**Scene 1 · 0:00–0:10 · Cold open**
- Visual: Night. Tara on the sofa with a nail clipper. *Click.* Pappu, entering with a tray of chai, drops the tray in slow motion.
- Voice: PAPPU: "TARA! After SUNSET?!"
- On screen: —

**Scene 2 · 0:10–0:22 · The belief**
- Visual: Pappu dramatically hiding the clipper in a drawer, then locking it.
- Voice: PAPPU: "Cutting nails at night brings bad luck! Lakshmi goes away! Tested over generations!" TARA: "How do we know?" DADI *(calmly)*: "Wait. I'll tell you why that rule exists."
- On screen: —

**Scene 3 · 0:22–0:45 · So why did people believe it? (Dadi's flashback)**
- Visual: Sepia flashback: a village home lit by one flickering lantern. A man cuts nails with a small blade, squinting. Clippings fall into a plate of rice. A child steps on a sharp clipping on the mud floor.
- Voice: DADI: "When I was small, there was no electricity. One lantern for the whole house. Nails were cut with a blade, not a clipper. In the dark you could cut your finger, and the clippings fell everywhere: in the food, on the floor. So the elders said: not after sunset."
- On screen: "No electricity · sharp blades · one lantern"

**Scene 4 · 0:45–1:00 · Kaalu translates**
- Visual: Kaalu with a clipboard, stamping "SAFETY RULE" on the flashback image.
- Voice: KAALU: "It was a safety manual... without a manual. To make sure people followed it, someone added: Lakshmi will leave. Fear is a great way to make a rule stick."
- On screen: "Safety rule + fear = superstition"

**Scene 5 · 1:00–1:20 · Kaalu's Lab**
- Visual: *Ting.* Chalkboard close-up of a fingernail in layers: "keratin, dead cells, no nerves". Then a modern room: bright LED bulb, safety clipper with a catcher.
- Voice: KAALU: "Your nail is keratin. The same stuff as hair, and my claws. Dead cells. No nerves, no feelings, no opinion about the time. Today you have a bright bulb and a clipper with a little catcher. The reason the rule existed is gone."
- On screen: "LED bulb + nail clipper = risk solved"

**Scene 6 · 1:20–1:35 · Punchline + Rule**
- Visual: Pappu unlocks the drawer, hands back the clipper, sighs. Then, suspicious: "But what about cutting hair on Tuesday?" Kaalu looks at the camera.
- Voice: PAPPU: "Okay... but what about hair on Tuesday?" KAALU: "That's season two. Kaalu's Rule number four. Ask why a rule began. If the reason is gone, the rule can retire."
- On screen: "KAALU'S RULE #4 · Ask why a rule began. If the reason is gone, the rule can retire."

---

## Episode 5 · The Itchy Palm Lottery

- **id:** wos-s1e05 · **target length:** 1:35
- **Superstition:** An itchy right palm means money is coming; an itchy left palm means money is going.
- **Blurb:** Pappu's right palm itches, so he buys a lottery ticket. Then the left palm itches. Then both. It's December, and he handles coins all day.
- **Nugget (Kaalu's Rule #5):** Your skin is talking about weather, not wealth.
- **Source:** Causes of itch: dry skin in low winter humidity, detergents, nickel allergy from coins (contact dermatitis), histamine.

**Scene 1 · 0:00–0:10 · Cold open**
- Visual: Pappu at the counter scratching his right palm, eyes lighting up with rupee symbols. He sprints to a lottery stall.
- Voice: PAPPU: "Right hand itching! Paisa aa raha hai! Money is coming!"
- On screen: —

**Scene 2 · 0:10–0:22 · Left hand twist**
- Visual: Back at the store, holding the ticket proudly. Now his left palm itches. Horror. Then both. He holds both hands up like a confused superhero.
- Voice: PAPPU: "Left one means money going!" KAALU: "Both hands. So the money is... coming and going? That's just a shop."
- On screen: "Money status: ↔"

**Scene 3 · 0:22–0:30 · The belief**
- Visual: Tara writing in LAB BOOK, looking at a wall calendar: DECEMBER.
- Voice: TARA: "Chacha, how do we know it's money? It's December."
- On screen: —

**Scene 4 · 0:30–1:00 · Kaalu's Lab**
- Visual: *Ting.* Chalkboard zooms into skin: cracked dry layer, a cold wind icon, a soap bottle, a pile of coins with "Ni" (nickel) glowing, histamine molecules waving tiny flags at nerve endings.
- Voice: KAALU: "Itching is a nerve signal. In winter the air is dry, your skin loses water and cracks a little, and nerves complain. Soap and detergent make it worse. And Pappu Chacha touches coins all day. Many coins contain nickel, and lots of people are allergic to nickel. So his palms itch... because of money. Just not the way he thinks."
- On screen: "Dry air · soap · nickel in coins"

**Scene 5 · 1:00–1:15 · So why did people believe it?**
- Visual: Dadi reading an old palmistry chart with a smile. Montage: hands in different cultures, holding coins.
- Voice: DADI: "Hands give and take money, so people linked hands with fortune. Palm reading exists in many countries." KAALU: "And when money did come after an itch, people remembered. When it didn't, they forgot. By this science, Pappu should be a billionaire. He scratches every ten minutes."
- On screen: —

**Scene 6 · 1:15–1:35 · Punchline + Rule**
- Visual: Lottery results on the TV. Pappu checks his ticket. Not even close. Dadi hands him a tub of moisturiser. Pappu rubs it in, the itch stops.
- Voice: DADI: "Rub this in. Save a hundred rupees a week." KAALU: "Kaalu's Rule number five. Your skin is talking about weather, not wealth."
- On screen: "KAALU'S RULE #5 · Your skin is talking about weather, not wealth."

---

## Episode 6 · Don't Sleep Facing North

- **id:** wos-s1e06 · **target length:** 1:45
- **Superstition:** Never sleep with your head to the north; Earth's magnetism will pull the iron in your blood to your brain.
- **Blurb:** A WhatsApp forward makes Pappu drag his bed around at 2 a.m. Kaalu brings out a compass, a fridge magnet and some very big numbers.
- **Nugget (Kaalu's Rule #6):** Science-y words don't make a claim science. Ask for the measurement.
- **Source:** Earth's magnetic field strength (about 25–65 microtesla); hospital MRI scanners (1.5–3 tesla); the iron in haemoglobin is bound inside molecules and is not attracted like an iron nail.

**Scene 1 · 0:00–0:12 · Cold open**
- Visual: 2 a.m. Loud scraping noise. Pappu dragging a heavy wooden bed across the room in his vest, phone glowing in his teeth. Kaalu opens one eye.
- Voice: KAALU: "2 a.m. The sound of science... being ignored."
- On screen: "2:07 AM"

**Scene 2 · 0:12–0:25 · The belief**
- Visual: Close-up of the phone: a forward with lots of emojis and the words "NASA CONFIRMED". Pappu reading aloud.
- Voice: PAPPU: "Earth's magnetic field pulls the iron in your blood to your brain! Headache! Stroke! Even NASA says!" TARA *(sleepy at the door)*: "Chacha... how do we know?"
- On screen: "⚠️ NASA CONFIRMED ⚠️ (it did not)"

**Scene 3 · 0:25–1:05 · Kaalu's Lab**
- Visual: *Ting.* Rooftop chalkboard. A compass needle twitching. Then three bars on a chart: "Earth: tiny", "Fridge magnet: 100× bigger", "Hospital MRI: 50,000× bigger". A patient lying calmly inside an MRI machine, giving a thumbs up.
- Voice: KAALU: "Earth's magnetic field is real. It moves a compass needle. But it's weak. A fridge magnet is about a hundred times stronger. A hospital MRI machine is tens of thousands of times stronger, and millions of people lie inside one every year, in every direction. Their blood doesn't rush anywhere. The iron in your blood sits locked inside a molecule called haemoglobin. It doesn't behave like an iron nail."
- On screen: "Earth's field ≈ 0.00005 tesla · MRI ≈ 1.5–3 tesla"

**Scene 4 · 1:05–1:15 · The extra fact**
- Visual: Animation of magnetic field lines passing through a sleeping cartoon body in every orientation, like invisible spaghetti.
- Voice: KAALU: "And the field passes through you whichever way you lie. Turning the bed doesn't switch it off."
- On screen: —

**Scene 5 · 1:15–1:30 · So why did people believe it?**
- Visual: Dadi in the morning, oiling her hair. Shows an old house with a window on one wall.
- Voice: DADI: "Different families give different reasons. Vastu, customs about the dead, or simply which wall had the window." KAALU: "The magnet part came much later. Someone glued science-sounding words onto an old custom to make it sound modern. Watch out for that trick."
- On screen: "Red flag: old belief + new science words"

**Scene 6 · 1:30–1:45 · Punchline + Rule**
- Visual: Next morning. Pappu wakes up with his head facing north, perfectly fine, then winces and holds his back.
- Voice: PAPPU: "My head is fine. But my back..." KAALU: "The only injury: from moving a wooden bed at 2 a.m. Kaalu's Rule number six. Science-y words don't make a claim science. Ask for the measurement."
- On screen: "KAALU'S RULE #6 · Science-y words don't make a claim science. Ask for the measurement."

---

## Episode 7 · The Crow Who Ordered Samosas

- **id:** wos-s1e07 · **target length:** 1:40
- **Superstition:** A crow cawing on the parapet means a guest is coming.
- **Blurb:** A crow caws and Pappu orders twenty samosas for the guest who is surely on the way. Nobody comes, except the crow. Then the phone rings.
- **Nugget (Kaalu's Rule #7):** With enough chances, coincidences are guaranteed.
- **Source:** Crow behaviour and intelligence; University of Washington research (Marzluff) showing crows remember human faces for years; the law of truly large numbers.

**Scene 1 · 0:00–0:10 · Cold open**
- Visual: A crow lands on the parapet. "KAA! KAA!" Pappu leaps up, phones the sweet shop.
- Voice: PAPPU: "Crow on the wall! Guest is coming! Twenty samosas, jaldi!"
- On screen: —

**Scene 2 · 0:10–0:25 · The belief, and the wait**
- Visual: Time-lapse: samosas on the table, steam fading. Pappu at the door, then on the sofa, then asleep. The only visitor: the crow, stealing a samosa off the plate.
- Voice: KAALU: "The guest did arrive. It had wings. It ate four samosas." TARA: "Chacha, how do we know the crow knows?"
- On screen: "Guests arrived: 1 crow"

**Scene 3 · 0:25–1:00 · Kaalu's Lab**
- Visual: *Ting.* Chalkboard. Crow icons with labels: "This is MY roof", "Food here, family!", "DANGER: cat" (pointing at Kaalu). Then a scientist in a rubber mask walking past crows that scold him, years later.
- Voice: KAALU: "Crows caw to guard territory, to call family to food, and to warn about danger. Usually that danger is me. Crows are geniuses. Scientists in America wore a scary mask and caught a few crows. Years later, the crows still remembered that face and screamed at it. But they don't read your relatives' travel plans."
- On screen: "Crows remember faces for years"

**Scene 4 · 1:00–1:15 · So why did people believe it?**
- Visual: Dadi on the courtyard swing. Flashback of an old village where a guest arrives on a bicycle, unannounced, while a crow sits on the roof.
- Voice: DADI: "No phones in those days. Guests just turned up. And crows were always near our homes. So sometimes a crow cawed and a guest came the same day." KAALU: "Lots of crows, lots of guests. Coincidences become guaranteed. And people only remember the times it worked."
- On screen: —

**Scene 5 · 1:15–1:28 · The twist**
- Visual: Phone rings. Pappu answers. Eyes wide.
- Voice: PAPPU: "Bua is coming! Tonight!" TARA: "Did the crow know?!" KAALU: "No. Bua sent a WhatsApp an hour ago. Chacha didn't see it. He was busy forwarding things."
- On screen: "1 unread message · 1 hour ago"

**Scene 6 · 1:28–1:40 · Punchline + Rule**
- Visual: Bua arrives at night to an empty samosa plate. The crow on the parapet burps.
- Voice: KAALU: "Kaalu's Rule number seven. With enough chances, coincidences are guaranteed. And always check your messages."
- On screen: "KAALU'S RULE #7 · With enough chances, coincidences are guaranteed."

---

## Episode 8 · The Great Eclipse Lockdown

- **id:** wos-s1e08 · **target length:** 1:50
- **Superstition:** Don't eat, cook or go outside during a solar eclipse; food becomes impure.
- **Blurb:** Pappu shuts the windows and covers the pickles. Tara and Kaalu head to the roof with eclipse glasses and a kitchen colander. Dadi drops a fact from the year 499.
- **Nugget (Kaalu's Rule #8):** Fear the real risk, not the imaginary one.
- **Source:** Eclipse geometry; safe solar viewing with certified ISO 12312-2 filters or pinhole projection; Aryabhata's Aryabhatiya (499 CE) explaining eclipses as shadows; Rahu and Ketu as the lunar nodes in Indian astronomy.

**Scene 1 · 0:00–0:10 · Cold open**
- Visual: Pappu slamming windows shut, draping cloth over every pickle jar, sticking tulsi leaves on the milk. Lights off. Total drama.
- Voice: PAPPU: "Eclipse! Nobody eats! Nobody cooks! Nobody breathes too much!"
- On screen: "Solar eclipse · Lockdown mode"

**Scene 2 · 0:10–0:22 · The belief**
- Visual: Tara sneaking past with eclipse glasses and a steel colander. Kaalu following.
- Voice: PAPPU: "During an eclipse, food becomes impure! Tested over generations!" TARA: "How do we know?" *(already on the stairs)*
- On screen: —

**Scene 3 · 0:22–0:55 · Kaalu's Lab**
- Visual: *Ting.* Rooftop. A space diagram: Sun, Moon, Earth lining up; the Moon's shadow sliding across India. Then a samosa under a magnifying glass: no change.
- Voice: KAALU: "A solar eclipse is just the Moon walking in front of the Sun and dropping its shadow on us. That's it. Shadow. Your food gets shadow every night and every cloudy day. Nothing happens to it. You can eat. You can cook. Many planetariums in India hold eclipse picnics."
- On screen: "Eclipse = Moon's shadow"

**Scene 4 · 0:55–1:15 · The REAL danger**
- Visual: Close-up of an eye with a red warning sign. Then Tara putting on certified eclipse glasses. Then the colander held up: the ground below covered in dozens of tiny crescent suns.
- Voice: KAALU: "There is one real danger. Looking straight at the Sun, eclipse or not, can burn your retina. Sunglasses are not enough. Use proper eclipse glasses, or do this: hold a colander and look at the ground. Every hole is a tiny camera. Hundreds of little crescent Suns."
- On screen: "Never look at the Sun directly · Use certified eclipse glasses · Or a colander!"

**Scene 5 · 1:15–1:35 · So why did people believe it? (with a twist)**
- Visual: Dadi climbs onto the roof with her own pair of eclipse glasses. Painted-scroll style flashback: Rahu swallowing the Sun, villagers scared at sudden noon darkness. Then a scholar writing on palm leaves by lamp: "Aryabhata, 499 CE".
- Voice: DADI: "When the Sun vanishes at noon, of course people got scared. So came the story of Rahu swallowing the Sun. But fifteen hundred years ago, Aryabhata wrote that eclipses are just the shadows of the Earth and Moon. And our astronomers used Rahu and Ketu as names for the points where the Moon's path crosses the Sun's."
- On screen: "Aryabhata, 499 CE: eclipses are shadows"

**Scene 6 · 1:35–1:50 · Punchline + Rule**
- Visual: Pappu peeks out onto the roof, sees the crescent suns on the floor, gasps with delight. Absent-mindedly eats a samosa during the eclipse. Everyone stares. He looks down at it. Shrugs. Takes another bite.
- Voice: KAALU: "Our ancestors had the story and the science. We get to choose. Kaalu's Rule number eight. Fear the real risk, not the imaginary one. Protect your eyes. Your lunch is fine."
- On screen: "KAALU'S RULE #8 · Fear the real risk, not the imaginary one."

---

## Episode 9 · Don't Call Him Ullu

- **id:** wos-s1e09 · **target length:** 1:50
- **Superstition:** Owls are fools and bad omens; and the harmful version, catching owls for "luck" rituals around Diwali.
- **Blurb:** An owl lands on the water tank and Pappu panics. A neighbour wants to catch it before Diwali. Kaalu introduces his night-shift friend Ustad, a barn owl with superpowers.
- **Nugget (Kaalu's Rule #9):** A superstition isn't harmless if someone else pays the price.
- **Source:** Barn owl hearing (asymmetric ears) and silent flight feathers; rodent control by owls on farms; all Indian owl species are protected under the Wildlife (Protection) Act, 1972; TRAFFIC India reporting on illegal owl trade around Diwali.

**Scene 1 · 0:00–0:12 · Cold open**
- Visual: Night. A pale barn owl lands on the blue water tank, head turning slowly toward Pappu. Pappu screams and hides behind Dadi.
- Voice: PAPPU: "Ullu! On our roof! Bad omen!" KAALU: "Relax. That's Ustad. My night-shift colleague."
- On screen: "USTAD · Barn owl · Night shift"

**Scene 2 · 0:12–0:25 · The belief, and the danger**
- Visual: A shady neighbour (Lallan) peeking over the wall with a sack and a net, whispering.
- Voice: PAPPU: "Owls are unlucky! And 'ullu' means fool!" LALLAN: "Pappu-ji, Diwali is coming. Catch it. Some babas say owls bring wealth." TARA: "How do we know any of that?"
- On screen: —

**Scene 3 · 0:25–1:00 · Kaalu's Lab**
- Visual: *Ting.* Chalkboard X-ray of Ustad: one ear higher than the other, glowing sound waves; a feather close-up with comb-like edges; head swivelling far around; a pile of tally marks for rats.
- Voice: KAALU: "Ustad's ears are at different heights, so he can find a mouse in total darkness just by sound. His feathers have soft comb-like edges, so he flies almost silently. He can turn his head way further than you. And one barn owl can eat around a thousand rats and mice a year. Free pest control for farmers. 'Fool'? He's the smartest one on this roof. Present company included."
- On screen: "Ears at different heights · silent feathers · ~1,000 rodents a year"

**Scene 4 · 1:00–1:15 · So why did people believe it?**
- Visual: Dadi with a small Lakshmi idol showing her owl vahana. Then a spooky moonlit tree with glowing owl eyes.
- Voice: DADI: "Owls come out at night, they screech, they stare. People feared the dark, so they feared the owl. But look, the owl is Goddess Lakshmi's vahana!" KAALU: "Exactly. Calling a genius 'ullu' is the most ullu thing you can do."
- On screen: —

**Scene 5 · 1:15–1:35 · The serious part**
- Visual: Tone shifts, softer colours. A small owl in a cramped cage at a market, then a hand opening the cage, the owl flying free. A phone screen showing a wildlife helpline.
- Voice: KAALU: "Here's where a superstition stops being funny. Every year around Diwali, owls are caught and sold for so-called luck rituals. In India, every owl species is protected by law. Catching or selling one is a crime. If you see it, report it to the forest department."
- On screen: "All Indian owls are protected · Wildlife (Protection) Act, 1972"

**Scene 6 · 1:35–1:50 · Punchline + Rule**
- Visual: Pappu shoos Lallan away with a broom. Tara and Pappu nail a wooden owl box to the tank. Ustad moves in and blinks at the camera. Pappu waves, a little nervously.
- Voice: PAPPU: "Goodnight, Ustad-ji..." KAALU: "Kaalu's Rule number nine. A superstition isn't harmless if someone else pays the price."
- On screen: "KAALU'S RULE #9 · A superstition isn't harmless if someone else pays the price."

---

## Episode 10 · The Miracle Baba of Gully No. 7 (season finale)

- **id:** wos-s1e10 · **target length:** 2:00
- **Superstition:** "Miracle" godmen who make lemons bleed and walk on fire, and charge to remove bad luck.
- **Blurb:** Chamatkari Baba sets up a tent in the gully, turns lemons blood-red and walks on hot coals. For ₹5,100 he'll remove all bad luck, including Kaalu. Tara, Dadi and Kaalu hold a Science Mela.
- **Nugget (Kaalu's Rule #10):** Ask "How do we know?" It's your superpower.
- **Source:** Curcumin (turmeric) as a natural pH indicator, turning red in alkaline lime (chuna); physics of fire walking (embers and ash are poor heat conductors, brief contact); "scientific temper" coined by Jawaharlal Nehru in *The Discovery of India* (1946); Article 51A(h) of the Constitution of India.

**Scene 1 · 0:00–0:12 · Cold open**
- Visual: A flashy tent with marigolds and a loudspeaker. A fictional "Chamatkari Baba" in sparkly saffron sunglasses cuts a lemon: it bleeds red. Crowd gasps. Pappu clutches his savings tin.
- Voice: BABA: "Bad luck? Black cat? Itchy palm? Give ₹5,100 and Baba removes it all!" KAALU: "He put me on the list. By name."
- On screen: "₹5,100 · Bad luck removal (cat included)"

**Scene 2 · 0:12–0:25 · The belief**
- Visual: Baba walks barefoot across a bed of glowing coals. The crowd bows. Pappu starts opening the tin.
- Voice: PAPPU: "He walked on fire! Lemon bleeding! This is real power!" TARA *(grabbing the tin)*: "Chacha. How do we know?"
- On screen: —

**Scene 3 · 0:25–0:55 · Kaalu's Lab: the Science Mela**
- Visual: *Ting.* Next evening, Tara's own stall in the gully: "SCIENCE MELA · Free Miracles". Tara rubs turmeric on a lemon and cuts it with a knife dipped in chuna (lime paste). It turns blood-red. Crowd gasps, then laughs. Chalk diagram: "Turmeric + acid = yellow · Turmeric + base (chuna) = RED".
- Voice: KAALU: "Miracle number one. Turmeric contains curcumin, a natural colour-changer. With acid, it's yellow. With something alkaline, like the chuna in paan, it turns red. That 'blood' is just chemistry from Dadi's kitchen."
- On screen: "Curcumin: yellow in acid → red in base"

**Scene 4 · 0:55–1:15 · Fire walking physics**
- Visual: Chalkboard: a foot, a thin grey layer of ash, glowing coal. A hot iron pan next to it with a red X. Footsteps with a stopwatch: under a second each.
- Voice: KAALU: "Miracle number two. Glowing coals look terrifying, but wood embers covered in ash pass heat slowly, and quick steps mean very short contact. A metal pan at the same temperature would burn you instantly. It's physics, not power. And still dangerous. Please don't try it."
- On screen: "Embers + ash = slow heat · ⚠️ Don't try this"

**Scene 5 · 1:15–1:32 · So why do people believe it?**
- Visual: Dadi sits beside Pappu, who looks embarrassed. Gentle montage: a worried mother, a farmer looking at the sky, a student before exams.
- Voice: DADI: "When life feels out of control, people want someone who promises control. That's not foolishness, Pappu. That's being human." KAALU: "And a trick looks like magic if you've never seen the chemistry. Scientific temper doesn't mean laughing at people's faith. It means asking how do we know, before you hand over your savings."
- On screen: —

**Scene 6 · 1:32–1:45 · The big idea**
- Visual: A dusty old book: *The Discovery of India* with the words "scientific temper" glowing. Then the Constitution of India with Article 51A(h) highlighted.
- Voice: KAALU: "Jawaharlal Nehru called it 'scientific temper'. And our Constitution lists it as a fundamental duty of every citizen: to develop the scientific temper, humanism, and the spirit of inquiry."
- On screen: "Article 51A(h): a duty to develop scientific temper"

**Scene 7 · 1:45–2:00 · Season finale + Rule**
- Visual: The Baba's tent is packed up and gone. Quick recap montage of all nine Rules in chalk on the water tank. Pappu, phone in hand, types his first-ever fact-check message to the family WhatsApp group. Kaalu, Tara, Dadi, Pappu and Ustad the owl on the rooftop at sunset.
- Voice: PAPPU *(typing)*: "Family, before you forward... ask: how do we know?" KAALU: "Kaalu's Rule number ten. Ask 'How do we know?' It's your superpower. Don't just believe. Don't just disbelieve. Test. This was The Ways of Science. See you in season two."
- On screen: "KAALU'S RULE #10 · Ask 'How do we know?' It's your superpower." → "THE WAYS OF SCIENCE · Season 2 coming soon"

---

## Season 1 at a glance

| # | Title | Superstition | Kaalu's Rule |
| --- | --- | --- | --- |
| 1 | The Cat Who Ruined Everything | Black cat crossing your path | Coincidence is not cause. Count before you conclude. |
| 2 | Achoo! Journey Cancelled | Sneezing before leaving | Your nose is cleaning house, not reading the future. |
| 3 | The Lemon Security Guard | Nimbu-mirchi against nazar | Feeling safe and being safe are two different experiments. |
| 4 | Nails After Dark | No nail-cutting after sunset | Ask why a rule began. If the reason is gone, the rule can retire. |
| 5 | The Itchy Palm Lottery | Itchy palm means money | Your skin is talking about weather, not wealth. |
| 6 | Don't Sleep Facing North | Head-north sleeping and magnetism | Science-y words don't make a claim science. Ask for the measurement. |
| 7 | The Crow Who Ordered Samosas | Cawing crow means a guest | With enough chances, coincidences are guaranteed. |
| 8 | The Great Eclipse Lockdown | No food during an eclipse | Fear the real risk, not the imaginary one. |
| 9 | Don't Call Him Ullu | Owls are unlucky / owl rituals | A superstition isn't harmless if someone else pays the price. |
| 10 | The Miracle Baba of Gully No. 7 | "Miracle" godmen | Ask "How do we know?" It's your superpower. |
