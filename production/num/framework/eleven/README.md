# ElevenLabs voices for The Ways of Numbers (episode 2 on)

- `voices.json`: one ElevenLabs voice per role. Swap a voice by changing its id here; every line of that role is then
  missing and must be made again (costs credits).
- `mp3/<role>_<hash>.mp3`: one file per line, hash of the voice id + the text sent (Hindi words in Devanagari,
  mood tags like `[warmly]`) + model `eleven_v3` + stability 0.5. Commit them: the GitHub render reads them.
- `python3 eleven_manifest.py num02 num03` lists the lines still missing in `lines-<ids>.json`.
- Make them with the ElevenLabs connector: `creative_generate_speech`, model `eleven_v3`,
  `model_parameters {"voice_settings": {"stability": 0.5}}`, `generations_count 1`, never retry a call (it charges
  again). Download each result's `fallback_download_url` to the line's `file`.
- Music: the Science kit's ElevenLabs cues (`production/sci/framework/eleven/music/`), mapped in `num/score.py`.
- `music/num_intro.mp3`: the Numbers series intro jingle (`num/intro.py`, every episode), eleven_music_v2_5,
  7 s, instrumental, one take (~52 credits). Prompt: "A bright, bouncy 7-second children's cartoon theme jingle for an
  Indian maths show set in a village shop. Playful tabla and dholak groove, plucky sitar or santoor melody, hand claps,
  a cheerful xylophone counting motif going up (one, two, three), building to a happy final flourish and a clean
  button ending on the last beat. Warm, joyful, clean mix, no vocals." `num/score.py` looks in `music/` first.
