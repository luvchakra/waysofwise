# The Ways of Science: production kit

Everything used to make the 30 episodes of *The Ways of Science* (Seasons 1-3), copied from the Claude project's shared folder `ways-of-science/` on 2026-12-13. Folder structure is preserved as-is.

## What's here

- `framework/`: the 2D animation engine (`wos/` package: engine, art, people, sets, scisets, score, voices, hindi), `make.py.txt` (the render entry point `make.py`, stored with a .txt extension in the project files; rename to `make.py` to use), `stories/`, setup script, notes, and the shared Tara edge-tts clip cache.
- `ep01/` ... `ep30/`: per-episode story files (`epNN_*.py`, some with extra sets/lines modules), posters, and Tara/Meher edge-tts voice clips.
- `caption-fix/`: the caption-safe re-render scripts (`fix_ep.py`, `run.sh`), `fw.tgz` (framework snapshot used for the fix) and all Tara clips in `edge_all/`.
- `edge-fetch/`, `tmp/`: helper scripts and needed-clip lists for fetching edge-tts voices on the PC.
- `season1-scripts.md`, `seasons2-3-scripts.md`: the approved scripts.
- `rnd-3d/`, `p3d/`, `look-3d-*.jpg`: paused 3D look R&D (code and stills).

Render: `python3 make.py stories/epNN_xxx.py reel 4` (see `framework/NOTES.md` and `SCIENCE.md`).

## Left out

No single file was over 90 MB, so nothing was skipped for size.

All rendered `.mp4` videos were excluded (90 files). The final episodes live in Cloudflare R2 (`science/wosNN.mp4`) and in the project files. Excluded files:

- `caption-fix/orig/wos01.mp4`
- `caption-fix/orig/wos02.mp4`
- `caption-fix/orig/wos03.mp4`
- `caption-fix/orig/wos04.mp4`
- `caption-fix/orig/wos05.mp4`
- `caption-fix/orig/wos06.mp4`
- `caption-fix/orig/wos07.mp4`
- `caption-fix/orig/wos08.mp4`
- `caption-fix/orig/wos09.mp4`
- `caption-fix/orig/wos10.mp4`
- `caption-fix/orig/wos11.mp4`
- `caption-fix/orig/wos12.mp4`
- `caption-fix/orig/wos13.mp4`
- `caption-fix/orig/wos14.mp4`
- `caption-fix/orig/wos15.mp4`
- `caption-fix/orig/wos16.mp4`
- `caption-fix/orig/wos18.mp4`
- `caption-fix/orig/wos19.mp4`
- `caption-fix/orig/wos20.mp4`
- `caption-fix/orig/wos21.mp4`
- `caption-fix/orig/wos22.mp4`
- `caption-fix/orig/wos23.mp4`
- `caption-fix/orig/wos24.mp4`
- `caption-fix/orig/wos25.mp4`
- `caption-fix/orig/wos26.mp4`
- `caption-fix/orig/wos27.mp4`
- `caption-fix/orig/wos28.mp4`
- `caption-fix/orig/wos29.mp4`
- `caption-fix/orig/wos30.mp4`
- `caption-fix/out/wos01.mp4`
- `caption-fix/out/wos02.mp4`
- `caption-fix/out/wos03.mp4`
- `caption-fix/out/wos04.mp4`
- `caption-fix/out/wos05.mp4`
- `caption-fix/out/wos06.mp4`
- `caption-fix/out/wos07.mp4`
- `caption-fix/out/wos08.mp4`
- `caption-fix/out/wos09.mp4`
- `caption-fix/out/wos10.mp4`
- `caption-fix/out/wos11.mp4`
- `caption-fix/out/wos12.mp4`
- `caption-fix/out/wos13.mp4`
- `caption-fix/out/wos14.mp4`
- `caption-fix/out/wos15.mp4`
- `caption-fix/out/wos16.mp4`
- `caption-fix/out/wos17.mp4`
- `caption-fix/out/wos18.mp4`
- `caption-fix/out/wos19.mp4`
- `caption-fix/out/wos20.mp4`
- `caption-fix/out/wos21.mp4`
- `caption-fix/out/wos22.mp4`
- `caption-fix/out/wos23.mp4`
- `caption-fix/out/wos24.mp4`
- `caption-fix/out/wos25.mp4`
- `caption-fix/out/wos26.mp4`
- `caption-fix/out/wos27.mp4`
- `caption-fix/out/wos28.mp4`
- `caption-fix/out/wos29.mp4`
- `caption-fix/out/wos30.mp4`
- `ep01/wos01.mp4`
- `ep02/wos02.mp4`
- `ep03/wos03.mp4`
- `ep04/wos04.mp4`
- `ep05/wos05.mp4`
- `ep06/wos06.mp4`
- `ep07/wos07.mp4`
- `ep08/wos08.mp4`
- `ep09/wos09.mp4`
- `ep10/wos10.mp4`
- `ep11/wos11.mp4`
- `ep12/wos12.mp4`
- `ep13/wos13.mp4`
- `ep14/wos14.mp4`
- `ep15/wos15.mp4`
- `ep16/wos16.mp4`
- `ep17/wos17.mp4`
- `ep18/wos18.mp4`
- `ep19/wos19.mp4`
- `ep20/wos20.mp4`
- `ep21/wos21.mp4`
- `ep22/wos22.mp4`
- `ep23/wos23.mp4`
- `ep24/wos24.mp4`
- `ep25/wos25.mp4`
- `ep26/wos26.mp4`
- `ep27/wos27.mp4`
- `ep28/wos28.mp4`
- `ep29/wos29.mp4`
- `ep30/wos30.mp4`
- `rnd-3d/kaalu3d_test.mp4`
