# The Ways of Science: series intro

`intro.py` draws a 5.5 second opener (1080x1920, 24 fps) with the series cast: a "?" pops into science doodles,
Mili and Gappu jump in, Dabba rolls in, Chipku drops from the top, and "The Ways of SCIENCE" stamps in letter by
letter, landing on the jingle's final chord (`HIT` = 3.73 s). It ends on a white flash into the episode.

    python3 intro/intro.py intro/out --sheet   # 10-frame contact sheet
    python3 intro/intro.py intro/out           # intro/out/intro.mp4 (with music.mp3)

`music.mp3`: ElevenLabs Music (eleven_music_v2_5, instrumental, 2026-12-19), take A of two. Prompt: bright, catchy
kids' TV jingle, bansuri hook, santoor runs, ukulele strums, tabla, ~128 BPM, rising santoor opening, big final
chord. Beat times used in the animation: pop 0.91 s, Mili 1.27 s, Gappu 1.61 s, final chord 3.73 s.

Rendered on GitHub Actions by `.github/workflows/sci-intro.yml` (commits `intro/out/` back to the branch).
Not added to any episode yet: waiting for Kunal's OK.
