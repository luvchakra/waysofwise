# The Ways of English: render kit

Same pycairo kit as the other Ways of Wise series (copied from the Science kit), with the English cast and set in
`eng/shabd.py`: Rumi, Bittu, Nanu the station master, Suitcase Aunty, Myna Ma'am the hill myna, Chompu the goat,
Flippy the split-flap arrivals board, the toy train and Shabdpur Junction station.

    ./setup.sh                                   # voices and fonts
    python3 make.py stories/eng01.py sheet       # one frame per shot -> out/eng01/sheet.jpg
    python3 make.py stories/eng01.py part 0,1,2,3 4 && python3 make.py stories/eng01.py join 4
                                                 # out/eng01/eng01.mp4 (captions) and out/eng01-clean/eng01.mp4

Scripts live in the waysofwise-english project files; `stories/engNN.py` turns one into shots.
`edge_cache/` keeps the voiced lines so a re-render sounds the same.
Upload: put the two files in R2 at `rerender/eng/engNN.mp4` and `rerender/clean/eng/engNN.mp4` ("R2 links"), then list
`eng/engNN.mp4` in `upload/keys.txt` on a `media/engNN` branch.
Replacing a live episode: the upload refuses to overwrite, so put the files in `rerender/` the same way, list the id in `rerender/episodes.txt`, then push a `publish/eng-<anything>`
branch ("English publish" workflow; it keeps the old files at `orig/`).

Voice filters must stay below half the voice's sample rate (edge voices are 24 kHz, so under 12 kHz). Myna Ma'am's
`lowpass=f=12000` rang as a loud 12 kHz whistle in the first eng01 (fixed 2026-12-15); `voices._safe_eq` now caps it.
