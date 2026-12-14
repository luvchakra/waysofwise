# The Ways of Science: render framework

Mili, Gappu, Chipku the gecko and Dabba the cardboard robot. Episodes are Python stories in `stories/`.

    bash ci_setup.sh                                   # packages, voice model, fonts (once)
    python3 tools/smoke.py stories/sci01_dabba.py      # quick check, no drawing
    python3 make.py stories/sci01_dabba.py voices      # record every line
    python3 make.py stories/sci01_dabba.py sheet       # one frame per shot -> out/sci01/sheet.jpg
    python3 make.py stories/sci01_dabba.py part 0,1,2,3 4   # render 4 pieces in parallel, with and without text
    python3 make.py stories/sci01_dabba.py join 4      # out/sci01/sci01.mp4, out/sci01-clean/sci01.mp4, poster

Upload with `.github/workflows/upload-media.yml` (upload/sci/<id>.mp4 and upload/clean/sci/<id>.mp4 on a media/<id> branch),
then list the episode in `sci.json` with its poster in `img/sci/`.
