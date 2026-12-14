# Re-render a published Whisker episode (cloud, no PC)

Redraws an episode with the current engine (so caption and safe-zone fixes apply) while keeping its
published soundtrack byte for byte. The edge-tts child voices are not needed: each line's timing is read off
the burned captions of the published video, so the new picture lines up with the old audio.

```
cd production/whisker/framework && cp make.py.txt make.py && bash setup.sh
pip install rapidocr_onnxruntime
python3 rerender/measure.py published/ep01.mp4 ep01_ocr.json 8                       # ~7 min, caption band OCR
python3 rerender/retime.py . stories/ep01_mud.py ep01_ocr.json published/ep01.mp4     # check: lines matched, residual ~0
python3 rerender/render.py . stories/ep01_mud.py ep01_ocr.json published/ep01.mp4 out/ep01.mp4 4   # ~15 min on 4 cores
python3 ../../safe_zones.py out/ep01.mp4 --series whisker
```

- `retime.py` matches every story line to its caption, sets each line's length so the engine's schedule hits the
  measured caption onsets (residual 0 s on ep01), and sizes the closing cards (`From the source`, `End of Season`)
  and the total to the published video. Mouths follow the published audio.
- `render.py` writes the same number of frames as the published file and copies its audio track.
- Published files: R2 `epNN.mp4` (fetch a GET link with the worker endpoint, `/api/worker?op=presign`).

## Redraw from R2 with GitHub Actions (no container needed)

Actions tab > **Whisker redraw** > Run workflow. 16 runners each take every 16th episode, read R2 `epNN.mp4`,
redraw it as above, keep the old file at `orig/epNN.mp4` and upload the new `epNN.mp4` (about an hour for
all 48). Tick **review** to upload to `redraw/epNN.mp4` instead. Logs (retime, checker) are attached to the
run. Same script locally: `python3 rerender/batch_r2.py --only ep05` (needs the R2 env vars).
