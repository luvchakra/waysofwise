"""OCR the caption band of a published Whisker episode at N fps -> json [(t, text)]."""
import sys, os, glob, json, subprocess, tempfile
from rapidocr_onnxruntime import RapidOCR
src, out, fps = sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 8
ocr = RapidOCR(); res = []
with tempfile.TemporaryDirectory() as d:
    subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'fps={fps},crop=1080:420:0:250,scale=720:-1', f'{d}/%05d.png'], check=True)
    for f in sorted(glob.glob(d + '/*.png')):
        t = (int(os.path.basename(f)[:5]) - 1) / fps
        r, _ = ocr(f)
        res.append((t, ' '.join(x[1] for x in (r or []) if float(x[2]) > 0.5)))
json.dump(res, open(out, 'w'))
