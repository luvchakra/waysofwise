# Reusable pieces inside the episode files

Every episode file in framework/stories/ can be imported as a library by a new episode (importlib), so props, sets and characters built once can be reused. The most useful ones:

- **ep13_rules.py:** Amma and her fish cart.
- **ep18_rich.py:** ginger stranger cat, big full moon with parting clouds, moonlit "moonwash", Sultan's lit window close-up.
- **ep24_root.py:** Tiger's kinked tail for every pose, old Whisker's frosted muzzle, neem tree set (autumn/spring, wind, leaves), soil cross-section, river-to-sea-to-cloud set, AUTUMN() helper, wind/rustle/chime/rumble sounds.
- **ep28_forgotten.py:** storm-drain grate with litter, thought bubbles ("tale"), `Walker` (side-view walking cat on keyframes) and `clear_job`, `L0()` to sync visuals to words.
- **ep34_goodday.py:** big blue drum two cats sit on, sunlight stripe with dust motes, thought bubbles with icons, neem branch + sparrow, `cutcam()` for hard cuts inside one line.
- **ep37_body.py:** side-on wall-top set from tea stall to temple, dawn and noon light, dizzy/heat effects, Kesar.
- **ep39_yield.py:** brick wall set with rising sun, stream set, `SideCat` + `route()` (side-view cat with hops and tumbles), washing line, fish market stall.
- **ep40_name.py:** Rani the mother cat and kittens, tailor's shop front, carton-drop "box" set, night railway walk.
- **ep41_softest.py:** upturned crate with eyes in the dark, `catx` (any cat as a prop), purr rings, storm with lightning.
- **ep43_mirror.py:** flattened ears and lashing tail, top-down mirror puddle, `at(line, fraction)` line-synced timing, custom longer source card.
- **ep45-ep48:** wall-top set with worn path and basket, yellow house with Sultan at a barred window, colour-drain effect, season-closing card (ep48).

## Lessons
- Keep reels under 3:00 (Instagram). A story of about 330-400 words fits at the default pacing; longer ones need narration trimmed. Trim words or pauses, don't speed voices up.
- Splitting narration into caption-sized lines adds about 1.5 s per split.
- If a render is cut off, rejoin by hand: ffmpeg concat of out/epNN/list.txt + mix.wav (same flags as make.py).
- In pycairo loops, call ctx.new_sub_path() before each ellipse or stray lines join them.
