# Whisker and Tiger: storybook narration (scripts only)

Asked by the founder on 2026-12-19: narration scripts for every episode, with a child-story, heart-to-heart feel.
Nothing here is voiced or rendered yet. The story files in `framework/stories/` are untouched.

- `scripts.txt`: the source. Per episode, a cold open (new narrator lines plus one re-used story line, `=id`) that ends on a
  small cliffhanger, and new narrator lines placed `after <id>` an existing story line. The last one in each episode speaks
  straight to the child. Mood tags are the ones `whisker/voices.py` knows.
- `epNN.json`: built from it, one per episode, with anchors checked against the story file.
- `whisker-narration.html`: the whole series on one phone-friendly page, new lines highlighted.
- `INTRO-IDEAS.md`: four ideas for a 5-second series intro (not made).

Rebuild after editing: `python3 production/whisker/narration/build.py` (from the repo root).

To use them in a render later: put the cold open shots before `title` (with an intro slot, as Science ep 2 does), and add
each `sn` line to the shot holding its `after` line, right after it, as narrator lines. Shots grow by the line's length.
