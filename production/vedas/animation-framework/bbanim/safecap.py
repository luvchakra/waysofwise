"""Safe-zone captions for Vedas (the founder, 2026-12-13): every caption sits in one of the shared Instagram Reels
caption slots (production/safe-zones.json, rules in production/CAPTIONS.md), off the shot's main content.

- Per shot, the slot is chosen once: the first slot (top, upper_mid, lower_mid, low) whose caption box covers
  less than 5% main content, else the slot with the least. Main content = the characters' pixels plus busy
  background art (charts, cards, labels, windows), measured on a caption-free frame from the middle of the shot.
- At most 2 lines per card. A longer line is split into pages shown one after another within its beat, timed
  by their length.
- A translucent black plate (45%, 24 px radius) sits behind the speaker tag and the text."""
import json, os, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

FW, FH = 720, 1280
_HERE = os.path.dirname(os.path.abspath(__file__))

def _zones():
    for p in (os.path.join(_HERE, "..", "safe-zones.json"), os.path.join(_HERE, "..", "..", "..", "safe-zones.json")):
        if os.path.exists(p): return json.load(open(p))
    return {"text_area": {"x0": 0.06, "x1": 0.87, "y0": 0.14, "y1": 0.78},
            "caption_slots": [{"name": "top", "y0": 0.14, "y1": 0.27}, {"name": "upper_mid", "y0": 0.27, "y1": 0.40},
                              {"name": "lower_mid", "y0": 0.52, "y1": 0.65}, {"name": "low", "y0": 0.65, "y1": 0.78}],
            "rules": {"max_lines": 2, "backing_plate": {"opacity": 0.45, "radius_px": 24, "pad_px": [14, 26]}}}
Z = _zones()
TA = Z["text_area"]
X0, X1 = int(TA["x0"] * FW), int(min(TA["x1"], TA.get("captions_x1", 1)) * FW)   # right edge clear of the web player's rail
TEXT_W = X1 - X0
CX = (X0 + X1) // 2
SLOTS = [(s["name"], int(s["y0"] * FH), int(s["y1"] * FH)) for s in Z["caption_slots"]]
TA_Y1 = int(TA.get("captions_y1", TA["y1"]) * FH)   # captions end above the web player's title block
MAX_LINES = int(Z["rules"].get("max_lines", 2))
PLATE = Z["rules"].get("backing_plate", {})
PLATE_A = int(255 * float(PLATE.get("opacity", 0.45)))
PLATE_R = int(int(PLATE.get("radius_px", 24)) * FW / 1080) or 16
PAD_Y, PAD_X = [int(v * FW / 1080) for v in PLATE.get("pad_px", [14, 26])]

def pages(text, d, font, maxw):
    """Split a caption into pages of at most MAX_LINES wrapped lines."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if cur and d.textlength(t, font=font) > maxw: lines.append(cur); cur = w
        else: cur = t
    if cur: lines.append(cur)
    if len(lines) <= MAX_LINES: return [lines]
    # balance: as few pages as possible, lines spread evenly
    n = -(-len(lines) // MAX_LINES)
    out, i = [], 0
    for k in range(n):
        take = -(-(len(lines) - i) // (n - k))
        out.append(lines[i:i + take]); i += take
    return out

def content_mask(frame_nocap, frame_nochar):
    """Main content of a shot: characters (frame vs. frame without them) plus busy background art."""
    a = np.asarray(frame_nocap.convert("RGB"), np.int16); b = np.asarray(frame_nochar.convert("RGB"), np.int16)
    chars = np.abs(a - b).max(2) > 18
    g = Image.fromarray(np.asarray(frame_nochar.convert("L")))
    e = np.asarray(g.filter(ImageFilter.FIND_EDGES), np.uint8) > 40
    # density of edges in a 31 px window: plain sky / walls / gradients score low, charts and labels high
    k = 31; ii = np.pad(e.astype(np.int32), ((1, 0), (1, 0))).cumsum(0).cumsum(1)
    h, w = e.shape; r = k // 2
    y0 = np.clip(np.arange(h) - r, 0, h); y1 = np.clip(np.arange(h) + r + 1, 0, h)
    x0 = np.clip(np.arange(w) - r, 0, w); x1 = np.clip(np.arange(w) + r + 1, 0, w)
    dens = (ii[y1][:, x1] - ii[y0][:, x1] - ii[y1][:, x0] + ii[y0][:, x0]) / ((y1 - y0)[:, None] * (x1 - x0)[None])
    busy = dens > 0.06
    return chars | busy

def choose_slot(mask, box_h):
    """First slot (in order) whose caption box overlaps main content by < 5%, else the least-overlap slot."""
    best = None
    for name, y0, y1 in SLOTS:
        top = y0 + 4
        if top + box_h > TA_Y1: top = TA_Y1 - box_h
        ov = float(mask[top:top + box_h, X0:X1].mean())
        if ov < 0.05: return name, top, ov
        if best is None or ov < best[2]: best = (name, top, ov)
    return best
