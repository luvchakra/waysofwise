# Hindi names and words for every series

Kunal (2026-12-15): "the characters should pronounce the Hindi names properly, like they are actually pronounced
in Hindi conversations."

`lexicon.json` is the one list every series uses. Since 2026-12-19 (Kunal: "every Hindi word in every new episode"
said right) that is every series:

| Series | Where it plugs in |
|---|---|
| English, Science, Computers, Numbers, Money | each kit's `hindi.py` ends with `_load_shared()` |
| Superstitions (`science/framework/wos`) | `wos/hindi.py` `_load_shared()`; `voices.py` passes the voice |
| Whisker | `whisker/hindi.py` (new) + `voices.py`; lines without Hindi words keep their old cache key |
| Vedas | `bbanim/voice.py` adds the shared words its own `INDIC` list lacks (tested `INDIC`/`ext` entries win; a few English look-alikes skipped) |
| ElevenLabs or any voice that reads Devanagari | `names.devanagari_text(line)` before sending; captions keep the Roman spelling |

## New episode checklist

1. Write the story as usual, Hindi words in Roman letters.
2. The **Hindi words guard** (`production/tools/hindi_guard.py`, runs on every pull request) lists any word that looks
   Hindi and is in no list. Add each to `lexicon.json` (Hindi) or `not_hindi.txt` (English, sound effects, code words).
3. Render. Lines with new words are voiced fresh; nothing else changes.

The guard only catches words that are rare in English. Hindi words that are also common English spellings (beta,
ram, main) are listed by hand; words that are English only next to Hindi go in `only_next_to_hindi`.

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
