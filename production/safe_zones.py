"""Check burned-in text in a vertical (9:16) episode against the Instagram Reels safe zones.

Usage:  python3 production/safe_zones.py episode.mp4 [more.mp4 ...] [--fps 1] [--json out.json]
Needs:  ffmpeg, pip install rapidocr_onnxruntime pillow

Zones, as fractions of the frame (Meta's Reels guidance for 1080x1920):
  top    0-14%       profile name, follow button, reel title         -> no text
  bottom 65-100%     caption, audio line, like/comment/share labels  -> no text
  right  87-100% of the width, 40-65% of the height (the action rail) -> no text
  sides  keep 6% from the left and right edges
Captions belong in the CAPTION BAND (14-31% of the height, 6-94% of the width) unless the series spec
says otherwise. Text found elsewhere is reported with its time so it can be fixed before upload.
Scene text that is part of the picture (shop signs, the title card) also shows up; the report marks
boxes outside the band so a person can tell the two apart.
Exit code 1 when any text falls in a no-text zone, so it can gate an upload script."""
import sys, os, json, glob, subprocess, tempfile

TOP, BOTTOM, SIDE = 0.14, 0.65, 0.06
RAIL_X, RAIL_Y0, RAIL_Y1 = 0.87, 0.40, 0.65
BAND = (0.14, 0.315)

def zone(y0, y1, x0, x1):
    if y0 < TOP: return 'top'
    if y1 > BOTTOM: return 'bottom'
    if x1 > RAIL_X and y1 > RAIL_Y0: return 'rail'
    if x0 < SIDE or x1 > 1 - SIDE: return 'edge'
    return None

def boxes(src, fps):
    from rapidocr_onnxruntime import RapidOCR
    ocr, out = RapidOCR(), []
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'fps={fps},scale=540:960', f'{d}/%05d.png'], check=True)
        for f in sorted(glob.glob(d + '/*.png')):
            t = (int(os.path.basename(f)[:5]) - 1) / fps
            for b, txt, score in (ocr(f)[0] or []):
                if float(score) < 0.6: continue
                ys, xs = [p[1] / 960 for p in b], [p[0] / 540 for p in b]
                out.append({'t': t, 'y0': min(ys), 'y1': max(ys), 'x0': min(xs), 'x1': max(xs), 'text': txt})
    return out

def main():
    a = sys.argv[1:]; fps = 1.0; js = None
    if '--fps' in a: i = a.index('--fps'); fps = float(a[i + 1]); del a[i:i + 2]
    if '--json' in a: i = a.index('--json'); js = a[i + 1]; del a[i:i + 2]
    bad, report = 0, {}
    for src in a:
        bx = boxes(src, fps); probs = []
        for b in bx:
            z = zone(b['y0'], b['y1'], b['x0'], b['x1'])
            if z: probs.append({**b, 'zone': z})
        inband = [b for b in bx if b['y0'] >= BAND[0] - .01 and b['y1'] <= BAND[1] + .01]
        report[src] = {'text_boxes': len(bx), 'in_caption_band': len(inband), 'problems': probs}
        print(f"{os.path.basename(src)}: {len(bx)} text boxes, {len(inband)} in the caption band, {len(probs)} in no-text zones")
        for p in probs[:40]:
            print(f"   {int(p['t'] // 60)}:{p['t'] % 60:04.1f}  {p['zone']:6s} y {p['y0']:.3f}-{p['y1']:.3f} x {p['x0']:.2f}-{p['x1']:.2f}  {p['text']}")
        bad += len(probs)
    if js: json.dump(report, open(js, 'w'), ensure_ascii=False, indent=1)
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()
