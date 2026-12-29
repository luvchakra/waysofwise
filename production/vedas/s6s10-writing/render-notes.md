# Notes for whoever renders Seasons 4 to 6 from the rewritten scripts (2026-12-14)

All 22 scripts (S4E1-S6E6) were rebuilt with `episodes/build/<id>.py` and pass `bbanim/check.py`. No shared `bbanim/`
or `ext/` file was changed; every background, prop and cast name already existed.

## Words the voice will say that are not in voice.py INDIC/SAY (listen-check or add an entry)
- S4: Rabindranath (E1, was already spoken before), Auld Lang Syne (E1), Guido, ut (E2), roti/rotis (E3, E4),
  Gandhi, Dandi (E6; "Dandi" may come out as "dandy"), paan (E5, as before). E7 has a mumbled "mm-hmm-mm" line.
- S5: Diwali (E2, E3), Gariahat (E4), Matri, Pitri, Acharya, Shraddhaya, Hriya (E4), roti, dal, paneer, Annamaya,
  Pranamaya, Manomaya, Anandamaya, Bhrigu, Brahman (E5), rasgulla (E8, about eight times).
- S6: pomodoro, Eden Gardens (E5); Sarnath, Varanasi, Madan Mohan Malaviya, jalebi (E6, as before).

## Things to watch at render
- S4E1-E3 use short silent caption beats with a sound effect ("BWAAAMP", "HOOONNNK", "Aroooo"), about 2.2 s each.
  If audiocheck objects, turn them into short narrator lines.
- S5E3, S5E4, S5E5 and S6E5 build scripts now load their ext files like the others (they didn't before), and S5E3/S5E4
  had bracketed tts text passed as a mood, which is fixed.

## Crossover cameos added to Seasons 7 to 10 (2026-12-14)
The founder (via the Ways of Wise channel): "feel free to sometimes bring characters from other series and let them interact
... do it sometimes only though, not too much", and "during crossover instances give some introduction of the character,
incase user has not seen the other series, it can be in voiceover, dialog, captions etc". Three episodes got one each;
every visitor is introduced by the narrator in a few lines.
- **S7E12 Ask Anything:** Tara (The Ways of Superstitions) calls in to the podcast on Ma's phone and answers "Why do cats
  purr?" from two sources; Kaalu is seen on the wall behind her and purrs into the mic. Tara is the episode's one new
  speaking character (about seven lines). Her look and voice: `production/science/framework/wos/people.py` (TARA: two
  braids, red ribbons, yellow top) and `wos/voices.py` (edge en-US-AnaNeural, +4%, -10 Hz). Keep her voice clearly
  different from Baby's. Seen on a phone screen, so a small inset of her rooftop is enough.
- **S8E9 Umbrella Mountain:** Kaalu shelters from the storm under the shoe rack, crosses Mr Dutta's path, and has his
  tiny round glasses drop in once (his trademark). No lines. Art: `wos/art.py` KAALU palette and `glasses=` option.
- **S10E5 Taming the Monkey Mind:** Whisker and Tiger (Whisker & Tiger) at Dakshineswar: Tiger chases everything,
  Whisker sits by a muddy puddle, Tiger comes back and sits. No lines. Art: `production/whisker/framework/whisker/art.py`
  (WHISKER grey, white paws, notched ear, long whiskers; TIGER ginger with stripes).
The Vedas framework has none of these characters yet; draw them in that episode's `bbanim/ext/<id>.py` from the palettes
above rather than changing shared files. Names to listen-check: Tara, Kaalu, Pappu Chacha, Whisker, Tiger, Tao Te Ching.
