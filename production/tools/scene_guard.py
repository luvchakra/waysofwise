"""Scene guard: keeps characters and key props inside the Instagram / web-player safe area and unblocked.

The founder 2026-12-19: "ensure [the Instagram safe zones] rule is followed for every new video on the website" and
"characters are sometimes covering the key props being mentioned in dialogues".

A renderer records, for sampled frames, what it drew (after its camera):
    items = [dict(kind='actor'|'prop', name=str, box=(x0, y0, x1, y1), mask=PIL 'L' image or None, alpha=float), ...]
in drawing order (back to front), and calls check(items). Rules come from production/safe-zones.json "key_content":
  - every actor's visible pixels lie inside x0..x1 (clear of the left edge and the Reels / player button rail),
    its top is below y0, and its face (top face_frac of its height) is above face_y1 (clear of the Reels caption);
  - an actor is covered by actors in front of it for at most max_cover_actor of its pixels;
  - a key prop is covered by actors for at most max_cover_prop of its area.
Actors that are fading, or mostly off-frame (walking in or out), are skipped.
"""
import json, os
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SAFE = json.load(open(os.path.join(HERE, '..', 'safe-zones.json')))
RULES = SAFE['key_content']
DS = 4  # masks are compared at 1/4 size


def _canvas(it, W, H):
    m = np.zeros((H // DS, W // DS), bool)
    x0, y0, x1, y1 = it['box']
    if it.get('mask') is None:
        xa, ya, xb, yb = [int(round(v / DS)) for v in (x0, y0, x1, y1)]
        m[max(ya, 0):max(yb, 0), max(xa, 0):max(xb, 0)] = True
        return m
    w, h = max(1, int(round((x1 - x0) / DS))), max(1, int(round((y1 - y0) / DS)))
    a = np.asarray(it['mask'].resize((w, h), Image.NEAREST)) > 96
    xa, ya = int(round(x0 / DS)), int(round(y0 / DS))
    sx0, sy0 = max(0, -xa), max(0, -ya)
    dx0, dy0 = max(0, xa), max(0, ya)
    cw = min(w - sx0, m.shape[1] - dx0)
    ch = min(h - sy0, m.shape[0] - dy0)
    if cw > 0 and ch > 0:
        m[dy0:dy0 + ch, dx0:dx0 + cw] = a[sy0:sy0 + ch, sx0:sx0 + cw]
    return m


def _visible_box(it):
    x0, y0, x1, y1 = it['box']
    if it.get('mask') is None:
        return x0, y0, x1, y1
    bb = it['mask'].point(lambda q: 255 if q > 96 else 0).getbbox()
    if not bb:
        return None
    sx, sy = (x1 - x0) / it['mask'].width, (y1 - y0) / it['mask'].height
    return x0 + bb[0] * sx, y0 + bb[1] * sy, x0 + bb[2] * sx, y0 + bb[3] * sy


def check(items, W=1080, H=1920, skip=()):
    """Returns a list of (rule, name, detail) problems for one frame."""
    out = []
    X0, X1 = RULES['x0'] * W, RULES['x1'] * W
    Y0, FY1 = RULES['y0'] * H, RULES['face_y1'] * H
    tol = RULES.get('tolerance_px', 6)
    cans = [None] * len(items)
    for i, it in enumerate(items):
        if it['kind'] != 'actor' or it['name'] in skip or it.get('alpha', 1) < 0.99:
            continue
        vb = _visible_box(it)
        if vb is None:
            continue
        x0, y0, x1, y1 = vb
        w, h = x1 - x0, y1 - y0
        on = max(0, min(x1, W) - max(x0, 0)) * max(0, min(y1, H) - max(y0, 0))
        if on < 0.6 * w * h:
            continue  # walking in or out of the picture
        if x0 < X0 - tol:
            out.append(('left edge', it['name'], f'starts at x={x0:.0f}, safe from {X0:.0f}'))
        if x1 > X1 + tol:
            out.append(('right rail', it['name'], f'reaches x={x1:.0f}, safe to {X1:.0f}'))
        if y0 < Y0 - tol:
            out.append(('top bar', it['name'], f'top at y={y0:.0f}, safe from {Y0:.0f}'))
        face = y0 + RULES['face_frac'] * h
        if face > FY1 + tol:
            out.append(('bottom caption', it['name'], f'face reaches y={face:.0f}, safe to {FY1:.0f}'))
    for i, it in enumerate(items):
        if it['name'] in skip or it.get('alpha', 1) < 0.99:
            continue
        front = [j for j in range(i + 1, len(items)) if items[j]['kind'] == 'actor' and items[j].get('alpha', 1) > 0.5
                 and items[j]['name'] != it['name']]
        if not front:
            continue
        if cans[i] is None:
            cans[i] = _canvas(it, W, H)
        tm = cans[i]
        n = tm.sum()
        if n < 40:
            continue
        cover = np.zeros_like(tm)
        for j in front:
            if cans[j] is None:
                cans[j] = _canvas(items[j], W, H)
            cover |= cans[j]
        f = (tm & cover).sum() / n
        lim = RULES['max_cover_actor'] if it['kind'] == 'actor' else RULES['max_cover_prop']
        if f > lim:
            who = sorted({items[j]['name'] for j in front if (cans[j] & tm).any()})
            out.append(('blocked', it['name'], f'{f:.0%} hidden by {", ".join(who)}'))
    return out
