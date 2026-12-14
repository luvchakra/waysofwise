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
Upload: copy the two files to `upload/eng/engNN.mp4` and `upload/clean/eng/engNN.mp4` on a `media/engNN` branch.
