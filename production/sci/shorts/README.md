# "Oops! Let's Build a..." shorts (The Ways of Science)

About two minutes, one narrator, one animal built problem by problem. First one: the gecko (for review, not published).

- Voice: Kokoro `bf_emma` (free), matched to the WonderWorks courses at Kunal's request (2026-12-23), in place of ElevenLabs.
- Needs: `pip install kokoro-onnx soundfile pycairo opencv-python-headless`, the Kokoro model files in `~/models/`, the Baloo 2 font.
- Build: `python3 narrate.py OUT`, then `python3 movie.py OUT video` (about 3 minutes on 4 cores) writes `OUT/gecko.mp4`.
- Look at frames first: `python3 movie.py OUT still 10 25.5 40`.
- `script_gecko.py` words and pauses, `gecko_cast.py` characters, `clay.py` the clay look, `movie.py` scenes and sound.
