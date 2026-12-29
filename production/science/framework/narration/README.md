# Storybook narration: The Ways of Superstitions (scripts only)

The founder, 2026-12-19: narration scripts for every episode, with "a child story feel, heart to heart talk with children".
Nothing here is voiced or rendered yet.

- `scripts.py`: the source. For each episode (wos01 to wos30): `cold_open` (shots that play before the intro), `c0`
  (the narrator's cliffhanger line that ends the cold open) and `lines` (id, shot, text), 6 to 10 per episode.
- `NARRATION.md`: a readable copy, made by `python3 narration/build_md.py`, showing the character line each narrator line leads into.

## Voice and style
- A separate storybook narrator, not Kaalu. Kaalu stays the funny cat host who explains the science; the narrator
  sets the scene, says how people feel, and talks straight to the child watching ("Have you ever...?", "Look at your hand").
- No new science claims in narration: facts stay in Kaalu's lines, which were already checked.
- Every episode ends with a heart-to-heart line that starts "Just between you and me..." in the `end` shot, just before Kaalu's Rule.
- Mood tags use the existing set (kind, curious, excited, joy, thinking, sad, scared, surprised, wonder), so they map to
  ElevenLabs v3 audio tags the same way as sci02.

## How to wire it into a story (when we voice it)
1. Add each `(id, 'narrator', text)` to `EP.lines([...])` and put its id first in that shot's `lines=[...]`.
   Every shot named in scripts.py already has dialogue, so durations follow the voice as usual.
2. Cold open: move the `cold_open` shots to the top, add `EP.shot('tease', lines=['c0'], ...)` and
   `EP.shot('intro_slot', dur=5.5, ...)`, then the existing `title` shot, as in sci02_plate.py.
3. Size: 242 lines plus 30 cliffhangers, about 26,000 characters (about 13,000 ElevenLabs credits at the v3 rate
   we measured, roughly half that through the connector before 31 Dec).

## Ideas for this series' own 5-second intro (ideas only, nothing made)
The Science intro is 5.5 s (1080x1920, 24 fps) with an ElevenLabs Music sting. Same length here so episodes can share the slot.
1. **Two eyes in the dark (recommended).** Black screen, two glowing eyes in a dark lane, a low spooky drone.
   Click: a torch beam swings on, and it is only Kaalu, who blinks, drops his lab glasses on (ting) and grins.
   The title writes itself in chalk under him. Music flips from spooky to a bright tabla and pizzicato pop on the click.
   It is the whole series in one beat: something looks scary, then you shine a light on it.
2. **Kaalu crosses the road.** Gully No. 7 at sunrise. Kaalu trots across the lane, stops mid-road, looks at the
   camera. A chalk question mark pops over his head, then turns into "How do we know?" and the title. Jingle: four
   bouncy tabla beats and a "ting".
3. **The nimbu-mirchi swing.** A lemon-chilli string swings into frame, a magnifying glass sweeps over it, and chalk
   lines turn it into a lab diagram before the title stamps down. Jingle: a mysterious harmonium phrase that resolves into a happy chord.
4. **Tara's lab book.** The book flips open and the pages fan past quick doodles from the season (black cat, broken
   mirror, crow, owl, eclipse). On the last page a child's voice says "How do we know?" and the title appears.
   Jingle: a three-note sung motif. Costs a few more credits because of the voice.
Music for any of these: one instrumental ElevenLabs Music take of about 6 s (about 40 credits a take).
