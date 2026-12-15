"""Instagram Reels safe zones for burned-in text, shared by every series.

Reads production/safe-zones.json (searched upward from this file; built-in defaults if it isn't found).
Captions go in one of four slots inside the text area. Per shot, the engine picks the first slot whose caption box
overlaps the shot's people/animals (actors) by under 5%, so captions never sit on a face or body. The slot is kept
for the whole shot. A story can force one with EP.shot(..., sub='top'|'upper_mid'|'lower_mid'|'low').
"""
import json, os
import numpy as np

W, H = 1080, 1920
_DEFAULT = {
    'text_area': {'x0': 0.06, 'x1': 0.87, 'y0': 0.14, 'y1': 0.78, 'captions_y1': 0.58, 'captions_x1': 0.80},
    'caption_slots': [{'name': 'top', 'y0': 0.14, 'y1': 0.25}, {'name': 'upper_mid', 'y0': 0.25, 'y1': 0.36},
                      {'name': 'lower_mid', 'y0': 0.36, 'y1': 0.47}, {'name': 'low', 'y0': 0.47, 'y1': 0.58}],
    'rules': {'max_lines': 2, 'min_font_px': 44, 'max_font_px': 64,
              'backing_plate': {'color': '#000000', 'opacity': 0.45, 'radius_px': 24, 'pad_px': [14, 26]}},
}


def _find():
    d = os.path.dirname(os.path.abspath(__file__))
    for _ in range(8):
        for p in (os.path.join(d, 'safe-zones.json'), os.path.join(d, 'production', 'safe-zones.json')):
            if os.path.isfile(p):
                return p
        d = os.path.dirname(d)
    return None


PATH = _find()
SPEC = json.load(open(PATH, encoding='utf-8')) if PATH else _DEFAULT
TA = SPEC['text_area']
SAFE = dict(top=round(TA['y0'] * H), bottom=round(TA['y1'] * H), left=round(TA['x0'] * W), right=round(TA['x1'] * W))
CAP_BOTTOM = round(TA.get('captions_y1', TA['y1']) * H)   # captions end here: the web player's title block sits below
_TP = SPEC.get('tall_phone', {'x0': 0.148, 'x1': 0.852})   # 9:16 video filling a 20:9 phone loses ~12% per side
TEXT_X = dict(left=max(SAFE['left'], round(_TP['x0'] * W)),
              right=min(SAFE['right'], round(_TP['x1'] * W), round(TA.get('captions_x1', 1) * W)))   # clear of the player's rail
SLOTS = [(s['name'], round(s['y0'] * H), round(s['y1'] * H)) for s in SPEC['caption_slots']]
SLOT = {n: (a, b) for n, a, b in SLOTS}
RULES = SPEC.get('rules', _DEFAULT['rules'])
PLATE = RULES.get('backing_plate', _DEFAULT['rules']['backing_plate'])
OVERLAP_OK = 0.05
LEGACY = {'top': 'top', 'bottom': 'low'}   # old Episode(sub='top'|'bottom') values


def slot_y(name, block_h):
    """Top y of a caption block of height block_h in a slot: hugs the top of the 'top' slot, centred in the others."""
    a, b = SLOT[name]
    pad = PLATE['pad_px'][0]
    if name == 'top':
        return a + pad + 6
    return a + max(pad, (b - a - block_h) / 2)


ALIGNS = ('center', 'left', 'right')


def caption_cx(align, w):
    """Centre x of a caption block w px wide (plate included): centred across TEXT_X, or pushed to its left/right edge."""
    if align == 'left':
        return TEXT_X['left'] + w / 2
    if align == 'right':
        return TEXT_X['right'] - w / 2
    return (TEXT_X['left'] + TEXT_X['right']) / 2


def choose(masks, boxes_for, faces=(), prefer=None):
    """masks: HxW bool arrays of the characters on screen; faces: the same for their heads.
    boxes_for(slot, align) -> (x0, y0, x1, y1) caption box. Tries slots in order (a story's preferred slot first), each
    centred, then pushed left, then right; returns the first (slot, align) covering under 5% of characters and no face.
    If none is free, the one with the lowest score, where covering a face counts ten times as much as covering a body."""
    def union(ms):
        m = np.zeros((H, W), bool)
        for k in ms:
            m |= k
        return m
    m, f = union(masks), union(faces)
    best, scores = None, []
    order = sorted(SLOTS, key=lambda sl: sl[0] != prefer)   # stable: the preferred slot, then the rest in order
    for name, _, _ in order:
        for al in ALIGNS:
            x0, y0, x1, y1 = [int(round(v)) for v in boxes_for(name, al)]
            x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
            area = max(1, (x1 - x0) * (y1 - y0))
            ov, fo = m[y0:y1, x0:x1].sum() / area, f[y0:y1, x0:x1].sum() / area
            scores.append((ov + 9 * fo, len(scores), (name, al)))
            if ov < OVERLAP_OK and fo < 0.002 and best is None:
                best = (name, al)
    pick = best or min(scores)[2]
    return pick, {f'{n}/{a}': round(float(o), 3) for o, _, (n, a) in scores}


def outside(box, tol=1):
    """Why a caption box (x0, y0, x1, y1), backing plate included, is outside the area captions may use, or '' if it
    is inside. Below text_area.captions_y1 is where our web player draws the season line, title and nugget."""
    x0, y0, x1, y1 = box
    why = []
    if y0 < SAFE['top'] - tol:
        why.append(f'top {y0:.0f} < {SAFE["top"]}')
    if y1 > CAP_BOTTOM + tol:
        why.append(f'bottom {y1:.0f} > {CAP_BOTTOM} ({y1 / H:.0%} of the height, limit {CAP_BOTTOM / H:.0%})')
    if x0 < TEXT_X['left'] - tol:
        why.append(f'left {x0:.0f} < {TEXT_X["left"]}')
    if x1 > TEXT_X['right'] + tol:
        why.append(f'right {x1:.0f} > {TEXT_X["right"]}')
    return ', '.join(why)


def assert_inside(box, text=''):
    """Render-time guard: refuse to draw a caption outside the safe text area (production/tools/caption_guard.py
    runs the same test on every story before rendering)."""
    err = outside(box)
    if err:
        raise ValueError(f'caption outside the safe zone ({err}): "{text[:80]}"')
