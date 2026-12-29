# Rewriting Seasons 4 to 6 (writing thread, 2026-12-14)

The founder (2026-12-14): "bring more humour and useful info in the stories" and "you can rewrite the script for season 4
onwards wherever required". Season 4 renders next, from these versions; Seasons 5 and 6 follow later.

## What changes in each story (stories/<id>-*.md)
- Keep the plot, the teaching, the references, the callbacks and the tease. Keep every verified verse in the Veda Drop
  unless it is wrong; if it is wrong, fix it from the source and say so in the Sources line.
- More humour: at least four real laughs of different kinds (a running gag, a physical-comedy moment, an ancient detail
  turned modern, and a payoff at the end that calls back a joke from the start). Cut jokes that fall flat. Jokes never
  at the expense of the scripture, a god or a real group of people.
- More useful info: one practical, true, kid-sized thing a child can use or check in real life (how-to, safety tip,
  science or history fact, money or study skill), woven into the story (Baby discovers, tests or needs it). Add the
  header line **Real-life useful bit:** (with its source) after **Sources:**, and one Explore with Baby activity for it.
  Verify it.
- Length 1,300-1,900 words. Same voice and format as before.

## What changes in each episode script (Seasons 4, 5 and 6; animation-framework/episodes/build/<id>.py)
- Rewrite the build script so the video tells the revised story: the new jokes and the useful bit must be in it.
- Keep the DSL, the shot structure and every background, prop and cast name that already exists (the per-episode
  scenes in bbanim/ext/<id>.py stay as they are; never edit bbanim/ or ext/ files). New scenes are not available.
- 550-700 spoken words, every line mood-tagged by hand, English only in speech, Book/Hymn/verse in speech (Mandala and
  Sukta only on cards). Prefer Indian words the voice already knows (bbanim/voice.py INDIC/SAY); list any new one.
- Cards: Veda Drop (one half-verse per card, IAST lines 40 characters or fewer), Nugget, Explore with Baby (with the
  useful bit), Sources, Next.
- Regenerate the JSON with `python3 /home/claude/tools/buildep.py <framework dir> episodes/build/<id>.py` (stubs the
  render stack); it must print "all checks passed".
