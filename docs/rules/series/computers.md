# The Ways of Computers (Blockpur: Kabir, Chutki, Mausa-ji, Pixel, Jeebo)

Read [../episodes.md](../episodes.md) first. List: `comp.json`, ids `cmp01`..., R2 `comp/<id>.mp4`. Old kit:
`production/comp/framework/`. The Blockpur kit (`production/comp/blockpur/`) is on branch
`claude/project-thread-bxmao1` until it is merged.

## Rules (Kunal, 2026-12-19)
- **Blockpur** (a blocky world inside the Fix-It Point computer) is the look of the whole series.
- **No Mojang/Minecraft IP**: no Steve, Alex, Creeper, Enderman, villagers, golems, redstone, Nether, crafting table,
  name, logo, font or sounds. Original cast only: Kabir, Chutki, Mausa-ji, Pixel (glowing cube), Jeebo (builder-bot,
  "Jee!", does exactly what's said), Gadbads (fuzzy purple bug cubes), Rafiq Chacha, Oont.
- Kids are drawn round/human in the real shop; the scanner pulls them into blocks.
- Cliffhanger before the intro; music cues once at mood changes (gain 0.22) with silences; narrator audible and
  carrying the story; Hindi words to ElevenLabs in Devanagari (`hindi_say.py`), Roman captions.
- Safe zones + characters never cover props: `render.py safecheck <id>` must be 0 (runs in CI).
- Voices: `voices.json` in the Blockpur kit (ElevenLabs, chosen by Kunal). One take per line, cached.
- Render: workflow `comp-blockpur.yml` on push of story/lines files or `episodes.txt` (cancel-in-progress; `[skip ci]`
  skips a render). Publish after Kunal says go: `publish/comp-*` → "Computers publish" (old files at `orig/comp/`).
