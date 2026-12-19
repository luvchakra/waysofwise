# ElevenLabs voices for The Ways of Science (trial)

`sci/eleven.py` speaks Mili, Gappu, Aai, Chipku and Dabba with ElevenLabs when `SCI_TTS=eleven`.
Every line is cached as `eleven/mp3/<role>_<hash>.mp3`; a render that finds the file spends no credits.

## Making lines outside the renderer (e.g. the ElevenLabs connector, half credits until 2026-12-31)

`lines-sci03-sci10.json` lists every line still to make for episodes 3 to 10: `voice_id`, exact `text`
(mood tags already turned into Eleven v3 audio tags such as `[warmly]`), and the `file` it must be saved as.
Generate each with model `eleven_v3`, stability 0.5 (other settings default), MP3 44.1 kHz 128 kbps, and commit it
to that exact path on this branch. Then add the episode ids to `eleven/episodes.txt` and push: the
"Science ElevenLabs trial" workflow renders them and uses the files as they are.
Do not change the text (the file name is a hash of voice id + text + model + settings).

Voices (`voices.json`): Mili = Gudiya (library), Gappu = Piku (library), Aai = option 3 (clone of audition/aai-3.mp3),
Dabba = audition dabba-b-3, Chipku = audition chipku-d-1. Picked by Kunal 2026-12-19.
