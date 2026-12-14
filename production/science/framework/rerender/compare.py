"""Compare a re-rendered Superstitions episode with the live one, by reading the words on screen (OCR).

usage: python3 compare.py live.mp4 new.mp4
Prints the words on the title card (first 8 s), the last captions, and how many caption boxes sit in a
different place from the live video at the same second. Uses production/safe_zones.py's reader."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
from safe_zones import boxes

live, new = boxes(sys.argv[1], 1.0), boxes(sys.argv[2], 1.0)
for name, bx in (('LIVE', live), ('NEW ', new)):
    last_t = max(b['t'] for b in bx)
    title = dict.fromkeys(b['text'] for b in bx if b['t'] < 8)
    end = dict.fromkeys(b['text'] for b in sorted(bx, key=lambda b: b['t']) if b['t'] > last_t - 40)
    print(f'{name} {len(bx)} text boxes')
    print(f'   title card: {" | ".join(title)}')
    print(f'   last 40 s:  {" | ".join(end)}')
ly = {}
for b in live: ly.setdefault(int(b['t']), []).append(b['y0'])
moved = [b for b in new if int(b['t']) in ly and min(abs(b['y0'] - y) for y in ly[int(b['t'])]) > 0.05]
print(f'Placement: {len(moved)} of {len(new)} new text boxes are more than 5% of the height away from every live box at the same second')
for b in moved[:12]:
    print(f"   {int(b['t'] // 60)}:{int(b['t'] % 60):02d}  y {b['y0']:.2f}  {b['text']}  (live y: {', '.join(f'{y:.2f}' for y in ly[int(b['t'])])})")
