# Hindi names and words for every series

Kunal (2026-12-15): "the characters should pronounce the Hindi names properly, like they are actually pronounced
in Hindi conversations."

`lexicon.json` is the one list every series kit uses (English, Science, Computers, Numbers, and any kit copied from
them). Each kit's `hindi.py` ends with `_load_shared()`, which adds these words and makes the voices use them.

## Add a new name or word

Put it in `lexicon.json` under `words`, lower case, as the script spells it:

```json
"chutki": {"hi": "चुटकी", "say": "CHUT-kee", "edge": {"en-US-AnaNeural": "Chut-kee", "*": "Chutkee"}}
```

- `hi` (needed): the Devanagari. Kokoro voices say it with Hindi sounds (vowel length, soft and hard t/d,
  breathy ch/kh, no extra "a" at the end).
- `say`: how it sounds, for people reading the list.
- `edge`: only if a Microsoft voice (the children, Myna Ma'am) says it. One respelling, or one per voice with
  `*` as the default. Indian voices (`en-IN-...`) keep the script's spelling unless you add `"en-IN"`.
  Leave `edge` out when the plain spelling already comes out right (Diwali, chana, ji), or give a voice `null`
  to keep the plain spelling for that voice only.
- `ipa`: rarely, hand-made Kokoro sounds when espeak's are off (Chacha).
- A word that is also English (main, par, se, ka) goes in `only_next_to_hindi` too, so "the main road" stays
  English and "Main kuch nahi" is Hindi.

Then listen to the new lines before rendering. A quick check: run the line through a speech recogniser in English
mode. When it writes back the Hindi spelling ("Chulo", "Bit too", "Daadee") the sounds are right; when it writes an
English word that sounds different ("Bitchu", "Diddy", "Jabba"), try another respelling. Hyphens help some voices
and break others ("Bit-too" reads as "bit two" in some voices, fine; "chhip-kuh-lee" came out "Chip Kumi").

## What was wrong before (2026-12-15)

- The children are American and British Microsoft voices: they read "Bittu" as "Bitchu"/"Bitty" and "Didi" as "Diddy".
- Some respellings broke into English words, and the Indian voices were given them too.
- "Chacha's", "Nani's": the 's hid the word from the list, so it was said "Checha's", "Nanny's".
- American Kokoro voices turned the hard Hindi ḍ/ṭ into "j" ("Dabba" became "Jubba"); for them ḍ/ṭ are now plain d/t.
- The English kit had no Kokoro entries for its cast. Now every kit shares one list.

Changing `lexicon.json` changes the voice cache keys, so the next render re-voices the affected lines by itself
(Computers: `voices_make.py` re-voices only lines with Hindi words).
