# The Ways of Numbers (Noor, Babloo, Gilli the squirrel, Shunya the talking zero)

Read [../episodes.md](../episodes.md) first. Kit: `production/num/framework/` (`RENDER-NOTES.md`). List: `num.json`,
ids `num01`..., R2 `num/<id>.mp4`. School maths at Dadi's Ek Number Kirana Store.

## Rules
- Cold open → cliffhanger → intro → story. Narration script: `production/num/narration/num01.md` +
  `num01-narration.json` (intro idea "Shunya se shuru" suggested; awaiting Kunal).
- **Audio check** (`num/audiocheck.py`) stops any render with a whine, too much energy above 11 kHz, or clipping.
  Never turn it off for an upload. Voice filters run after resampling to 44.1 kHz (Gilli whine, 2026-12-15).
- Render: `render/num-*` → "Series re-render"; publish after OK via `publish/num-*` → "Numbers publish".
