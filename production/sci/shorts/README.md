# "How Nature Built It" (a season of short films in The Ways of Science)

About two minutes, one narrator, one animal built problem by problem. First one: the gecko (for review, not published).

- Voice: Kokoro `af_heart` (free, American), picked by Kunal from five samples (2026-12-23), in place of ElevenLabs. Narrator only, no character voices.
- Tone (Kunal, 2026-12-23): excited and curious, as if talking to the child who is watching. Each line starts with a mood (`[excited]`, `[curious]`, `[warm]`, `[hush]`); `voice.py` makes the tune of that line livelier. Ask the child questions and leave a pause to answer.
- Title card words: `TITLE` in `script_gecko.py`.
- Needs: `pip install kokoro-onnx onnx soundfile pycairo opencv-python-headless`, the Kokoro model files in `~/models/`, the Baloo 2 font.
- Build: `python3 narrate.py OUT`, then `python3 movie.py OUT video` (about 3 minutes on 4 cores) writes `OUT/gecko.mp4`.
- Look at frames first: `python3 movie.py OUT still 10 25.5 40`.
- `script_gecko.py` words and pauses, `gecko_cast.py` characters, `clay.py` the clay look, `movie.py` scenes and sound.
