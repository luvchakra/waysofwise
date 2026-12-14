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
