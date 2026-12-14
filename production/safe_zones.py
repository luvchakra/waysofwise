"""Check burned-in text in a vertical (9:16) episode against the Instagram Reels safe zones.

Usage:  python3 production/safe_zones.py episode.mp4 [more.mp4 ...] [--series whisker|vedas|science] [--fps 1] [--json out.json]
Needs:  ffmpeg, pip install rapidocr_onnxruntime pillow

Margins are read from production/safe-zones.json (all series), as fractions of the frame:
  top 14%, left 6%, right 13% (action rail), bottom 22%   -> error: Instagram's UI covers it
  bottom 22-35%                                           -> warning: allowed only when no other slot is free
  outside x 14.8-85.2% (tall_phone)                       -> warning: cut off when a 20:9 phone fills the screen
More lines on screen at once than rules.max_lines is reported (Whisker: --series whisker allows 4).
Scene text painted into the picture (shop signs, title cards) also shows up; check those by eye.
Exit code 1 when any text falls under Instagram's UI (errors only), so it can gate an upload script."""
import sys, os, json, glob, subprocess, tempfile

# Margins come from production/safe-zones.json (shared by every series) when it is there; these are the fallbacks.
Z = {'top': 0.14, 'bottom': 0.22, 'bottom_soft': 0.35, 'left': 0.06, 'right': 0.13}
MAX_LINES = 2
TALL = {'x0': 0.148, 'x1': 0.852}   # a 9:16 video filling a 20:9 phone (Instagram) loses ~15% on each side
SERIES = {'whisker': {'max_lines': 4, 'note': 'Whisker exception: top slot, up to 4 lines (production/whisker/SAFE-ZONES.md)'}}
_cfg = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'safe-zones.json')
if os.path.exists(_cfg):
    _j = json.load(open(_cfg))
    Z.update({k: v for k, v in _j.get('instagram_reels', {}).items() if not k.startswith('_')})
    MAX_LINES = _j.get('rules', {}).get('max_lines', MAX_LINES)
    TALL.update({k: v for k, v in _j.get('tall_phone', {}).items() if k in ('x0', 'x1')})

def zone(y0, y1, x0, x1):
    """(level, name): level 'error' for text under Instagram's UI, 'warn' for the soft bottom band, None if fine."""
    if y0 < Z['top']: return 'error', 'top'
    if y1 > 1 - Z['bottom']: return 'error', 'bottom'
    if x1 > 1 - Z['right']: return 'error', 'right'
    if x0 < Z['left']: return 'error', 'left'
    if y1 > 1 - Z['bottom_soft']: return 'warn', 'bottom_soft'
    if x0 < TALL['x0'] or x1 > TALL['x1']: return 'warn', 'tall_phone'
    return None, None

def rows(bs):
    """Number of text lines among boxes seen at one moment (OCR may split one line into several boxes)."""
    n, last = 0, -1.0
    for c in sorted((b['y0'] + b['y1']) / 2 for b in bs):
        if c - last > 0.012: n += 1
        last = c
    return n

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
    a = sys.argv[1:]; fps = 1.0; js = None; series = None
    for flag in ('--fps', '--json', '--series'):
        if flag in a:
            i = a.index(flag); v = a[i + 1]; del a[i:i + 2]
            if flag == '--fps': fps = float(v)
            elif flag == '--json': js = v
            else: series = v.lower()
    max_lines = SERIES.get(series, {}).get('max_lines', MAX_LINES)
    if series in SERIES: print(SERIES[series]['note'])
    errors, report = 0, {}
    for src in a:
        bx = boxes(src, fps); probs = []
        for b in bx:
            lvl, z = zone(b['y0'], b['y1'], b['x0'], b['x1'])
            if lvl: probs.append({**b, 'level': lvl, 'zone': z})
        per_t = {}
        for b in bx: per_t.setdefault(b['t'], []).append(b)
        long = sorted(t for t, v in per_t.items() if rows(v) > max_lines)
        errs = [p for p in probs if p['level'] == 'error']
        report[src] = {'text_boxes': len(bx), 'errors': errs, 'warnings': [p for p in probs if p['level'] == 'warn'], 'over_max_lines_at': long}
        print(f"{os.path.basename(src)}: {len(bx)} text boxes, {len(errs)} errors, {len(probs) - len(errs)} warnings, "
              f"{len(long)} moments with more than {max_lines} lines")
        for p in probs[:40]:
            print(f"   {int(p['t'] // 60)}:{p['t'] % 60:04.1f}  {p['level']:5s} {p['zone']:11s} y {p['y0']:.3f}-{p['y1']:.3f} x {p['x0']:.2f}-{p['x1']:.2f}  {p['text']}")
        if long: print('   more than %d lines at: %s' % (max_lines, ', '.join(f'{int(t // 60)}:{int(t % 60):02d}' for t in long[:20])))
        errors += len(errs)
    if js: json.dump(report, open(js, 'w'), ensure_ascii=False, indent=1)
    sys.exit(1 if errors else 0)

if __name__ == '__main__':
    main()
