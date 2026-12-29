"""Baba & Baby episode renderer. Usage: python -m bbanim.compose episodes/ep01.json out.mp4
Reads an episode JSON (shots -> beats), builds a timeline, renders frames with PIL in parallel,
synthesises music/SFX, and muxes an MP4 (720x1280, 9:16, 24 fps)."""
import json, math, os, random, subprocess, sys, io, functools, textwrap
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import cairosvg
from . import characters as C, backgrounds as B, audio as A, voice as V, safecap as SC
VOICE_ON = True
VDELAY = 0.2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "assets", "fonts")
FW, FH, FPS = 720, 1280, 24
COL = {"baby": (199, 184, 255), "baba": (255, 196, 107), "ma": (255, 143, 160), "narr": (255, 242, 214), "rohan": (126, 214, 160), "rhea": (120, 220, 200), "tublu": (130, 170, 255), "mishti": (240, 200, 160), "bonny": (255, 215, 90), "mrssen": (190, 230, 200), "clerk": (230, 210, 160)}
NAME = {"baby": "BABY", "baba": "BABA", "ma": "MA", "rohan": "ROHAN", "rhea": "RHEA", "tublu": "TUBLU", "mishti": "MISHTI", "bonny": "BONNY"}
# Instagram Reels safe zone (the founder, 2026-12-11): all on-screen words stay clear of the top bar, the bottom caption/buttons
# area and the right-hand button column. Scaled from the 1080x1920 guide (top 250, bottom 420, sides 60 / 150).
SAFE_T, SAFE_B, SAFE_L, SAFE_R = 170, 1000, 44, 616
# Captions start no higher than CAP_T (the founder, 2026-12-12): the gallery and Instagram overlay the episode title over the
# top ~230 px in full screen, which hid the speaker tag. Still inside the Instagram safe zone.
# Season 3 + 4 speakers (2026-12-12): name tags so viewers know who is talking
COL.update({"twins": (150, 220, 130), "arjun": (170, 170, 200), "maitra": (120, 200, 180), "shuktara": (160, 190, 240),
            "banerjee": (240, 170, 120), "priest": (250, 210, 140), "dutta": (220, 210, 200)})
NAME.update({"twins": "GHOSH TWINS", "arjun": "ARJUN", "maitra": "MAITRA BOY", "shuktara": "SHUKTARA-DI",
             "banerjee": "MRS BANERJEE", "priest": "PRIEST", "dutta": "MR DUTTA"})
CAP_T, CAP_DEFAULT = 300, 320
SAFE_W, SAFE_CX = SAFE_R - SAFE_L, (SAFE_L + SAFE_R) // 2

def wrap_px(d, text, f, maxw=SAFE_W - 20):
    """Wrap text by pixel width so no line leaves the safe zone."""
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if cur and d.textlength(t, font=f) > maxw: lines.append(cur); cur = w
        else: cur = t
    if cur: lines.append(cur)
    return lines

def font(name, size): return ImageFont.truetype(os.path.join(FONTS, name), size, layout_engine=ImageFont.Layout.RAQM)

# ---------------- timing ----------------
def beat_len(b):
    if "_dur" in b: return float(b["_dur"])   # timing pinned to an already-published render (episodes/timing/<id>.json)
    if "hold" in b and not b.get("say"): return float(b["hold"])
    words = len(b.get("say", "").split())
    base = max(2.0, 0.3 * words + 1.0)   # slow, child-friendly reading pace
    if VOICE_ON and b.get("say") and not b.get("silent"):
        base = max(base, vlen(b) + VDELAY + 0.6)
    return base + float(b.get("pause", 0.5)) + float(b.get("extra", 0))

def vlen(b):
    if "_vlen" not in b: b["_vlen"] = len(V.line(b.get("who", "narr"), V.spoken(b))) / A.SR
    return b["_vlen"]

def timeline(ep):
    """Flatten to list of segments: (kind, start, dur, payload)."""
    segs, t = [], 0.0
    for si, sh in enumerate(ep["shots"]):
        start = t; beats = []
        lead = float(sh.get("lead", 0.6))
        bt = t + lead
        for b in sh.get("beats", []):
            d = beat_len(b); beats.append((bt, d, b)); bt += d
        dur = bt - t + float(sh.get("tail", 0.4))
        segs.append(("shot", start, dur, {"shot": sh, "beats": beats, "index": si})); t += dur
    for card in ep.get("cards", []):
        d = float(card.get("dur", 10)); segs.append(("card", t, d, card)); t += d
    return segs, t

# ---------------- assets ----------------
@functools.lru_cache(maxsize=None)
def bg_image(name):
    png = cairosvg.svg2png(bytestring=B.SCENES[name]().encode())
    return Image.open(io.BytesIO(png)).convert("RGB")

ART_TOP, ART_W, ART_H = 0.285, 0.86, 0.68     # card: top, widest, tallest (parts of the frame)
@functools.lru_cache(maxsize=None)
def art_image(name, part=(0, 0, 1, 1)):
    """"art": true on a shot (2026-12-29): a chart, phone or sign with words of its own. The whole drawing is shown as a
    card BELOW the caption band, so captions never cover its heading and nothing is cut off at the sides.
    "art": [x0, y0, x1, y1] shows only that part of the drawing, larger (for a small picture on an empty background)."""
    im = bg_image(name); W, H = im.size
    vw, vh = W / 1.125, H / 1.125; ox, oy = (W - vw) / 2, (H - vh) / 2          # what the camera shows at zoom 1
    back = ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(W * 0.05))).enhance(0.55)
    px = [int(part[0] * W), int(part[1] * H), int(part[2] * W), int(part[3] * H)]; im = im.crop(px)
    k = min(vw * ART_W / im.width, vh * ART_H / im.height); w, h = int(im.width * k), int(im.height * k); x, y = int(ox + (vw - w) / 2), int(oy + vh * ART_TOP)
    r, b = int(W * 0.03), max(3, int(W * 0.007))
    d = ImageDraw.Draw(back); d.rounded_rectangle([x - b, y - b, x + w + b, y + h + b], r + b, fill=(246, 238, 224))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255)
    back.paste(im.resize((w, h), Image.LANCZOS), (x, y), m)
    return back
def shot_bg(sh, name):
    a = sh.get("art")
    return bg_image(name) if not a else art_image(name) if a is True else art_image(name, tuple(a))

@functools.lru_cache(maxsize=512)
def sprite(who, expr, talk, blink, prop, scale):
    svg = C.CHARS[who](expr, talk=talk, blink=blink, prop=prop)
    png = cairosvg.svg2png(bytestring=svg.encode(), output_width=int(440 * scale), output_height=int(620 * scale))
    return Image.open(io.BytesIO(png)).convert("RGBA")

STARS = None
def stars():
    global STARS
    if STARS is None:
        r = random.Random(5)
        STARS = [(r.uniform(0, B.W), r.uniform(0, 880) ** 1.0, r.uniform(0.8, 2.6), r.uniform(0, 6.28), r.uniform(0.6, 2.2), r.random()) for _ in range(260)]
    return STARS

# ---------------- captions ----------------
@functools.lru_cache(maxsize=256)
def caption_img(who, text, box=False):
    f = font("Kalam-Bold.ttf", 48 if len(text) < 60 else 42)
    lines = wrap_px(ImageDraw.Draw(Image.new("L", (1, 1))), text, f)
    lh = int(f.size * 1.18); w = SAFE_W; h = lh * len(lines) + (54 if who in NAME else 10) + 20
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if box: d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=(30, 22, 40, 175))   # cap_box: dark panel for light scenes
    y = 6
    if who in NAME:
        tag = font("Baloo2-800.ttf", 28); tw = d.textlength(NAME[who], font=tag)
        d.rounded_rectangle([w / 2 - tw / 2 - 16, y, w / 2 + tw / 2 + 16, y + 40], 20, fill=COL[who] + (235,))
        d.text((w / 2, y + 21), NAME[who], font=tag, fill=(43, 31, 36), anchor="mm"); y += 52
    col = (255, 255, 255) if who != "narr" else COL["narr"]
    for ln in lines:
        d.text((w / 2 + 3, y + 4), ln, font=f, fill=(0, 0, 0, 120), anchor="ma")
        d.text((w / 2, y), ln, font=f, fill=col, anchor="ma", stroke_width=5, stroke_fill=(35, 22, 34))
        y += lh
    return im

@functools.lru_cache(maxsize=512)
def caption_pages(who, text):
    """Safe-zone caption (2026-12-13): pages of at most 2 lines, each an RGBA image with its plate."""
    f = font("Kalam-Bold.ttf", 46)
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    out = []
    for lines in SC.pages(text, d, f, SC.TEXT_W - 2 * SC.PAD_X):
        lh = int(f.size * 1.16)
        tag_h = 48 if who in NAME else 0
        w = max(int(max(d.textlength(l, font=f) for l in lines)) + 2 * SC.PAD_X + 12, 200 if who in NAME else 0)
        w = min(w, SC.TEXT_W)
        h = SC.PAD_Y + tag_h + lh * len(lines) + SC.PAD_Y + 6
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
        dd.rounded_rectangle([0, 0, w - 1, h - 1], SC.PLATE_R, fill=(0, 0, 0, SC.PLATE_A))
        y = SC.PAD_Y
        if who in NAME:
            tag = font("Baloo2-800.ttf", 26); tw = dd.textlength(NAME[who], font=tag)
            dd.rounded_rectangle([w / 2 - tw / 2 - 15, y, w / 2 + tw / 2 + 15, y + 38], 19, fill=COL[who] + (240,))
            dd.text((w / 2, y + 20), NAME[who], font=tag, fill=(43, 31, 36), anchor="mm"); y += tag_h
        col = (255, 255, 255) if who != "narr" else COL["narr"]
        for ln in lines:
            dd.text((w / 2, y), ln, font=f, fill=col, anchor="ma", stroke_width=4, stroke_fill=(35, 22, 34))
            y += lh
        out.append((im, sum(len(l) for l in lines)))
    tot = sum(n for _, n in out) or 1
    acc, res = 0, []
    for im, n in out:
        res.append((im, acc / tot, (acc + n) / tot)); acc += n
    return res

def shot_caption_top(seg, shot_dur):
    """Pick the shot's caption slot once, from a caption-free frame in the middle of the shot."""
    sh = seg["shot"]
    hs = [im.height for (bt, d, b) in seg["beats"] if b.get("say") for im, _, _ in caption_pages(b.get("who", "narr"), b["say"])]
    if not hs: return None
    box_h = max(hs)
    if sh.get("art"): seg["_slot"] = ("top", SC.SLOTS[0][1] + 4, 0.0); return SC.SLOTS[0][1] + 4
    if sh.get("cap"):       # "cap": a slot name from safe-zones.json, to keep something off limits (2026-12-29: never over the Indian flag)
        top = {n: y0 for n, y0, _ in SC.SLOTS}[sh["cap"]] + 4; seg["_slot"] = (sh["cap"], top, 0.0); return top
    t = shot_dur * 0.5
    full = render_shot_frame(seg, t, shot_dur, captions=False, edge_dip=False)
    bare = render_shot_frame(dict(seg, nochars=True), t, shot_dur, captions=False, edge_dip=False)
    name, top, ov = SC.choose_slot(SC.content_mask(full, bare), box_h)
    seg["_slot"] = (name, top, ov)
    return top

def draw_caption_pages(frame, beat, lt, top):
    pg = caption_pages(beat.get("who", "narr"), beat["say"])
    L = beat_len(beat); fade = 0.25
    for im, f0, f1 in pg:
        a0, a1 = f0 * L, f1 * L
        if not (a0 <= lt < a1): continue
        a = min(1, (lt - a0) / fade, (a1 - lt) / fade)
        if a <= 0: return
        if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
        frame.alpha_composite(im, (SC.CX - im.width // 2, top))
        return

# ---------------- cards (Veda Drop etc.) ----------------
def draw_card(card, t):
    img = bg_image("card").resize((FW, FH))
    d = ImageDraw.Draw(img, "RGBA")
    gold, white = (240, 196, 102), (246, 238, 224)
    def fade(at): return max(0.0, min(1.0, (t - at) / 0.8))
    kind = card.get("kind", "shloka")
    if kind == "title":
        a = fade(0.2)
        d.text((SAFE_CX, 470), card.get("kicker", ""), font=font("Baloo2-800.ttf", 34), fill=gold + (int(255 * a),), anchor="mm")
        f = font("YatraOne.ttf", 62)
        tl = wrap_px(d, card["title"], f)
        for i, ln in enumerate(tl):
            d.text((SAFE_CX, 560 + i * 80), ln, font=f, fill=white + (int(255 * fade(0.6)),), anchor="mm")
        if card.get("sub"): d.text((SAFE_CX, 560 + len(tl) * 80 + 40), card["sub"], font=font("Kalam-Bold.ttf", 38), fill=gold + (int(255 * fade(1.2)),), anchor="mm")
        return img
    if kind == "text":
        d.text((SAFE_CX, 260), card.get("kicker", ""), font=font("YatraOne.ttf", 48), fill=gold + (int(255 * fade(0.2)),), anchor="mm")
        y = 360
        for i, item in enumerate(card["lines"]):
            f = font("Kalam-Bold.ttf", 42 if len(item) < 80 else 36)
            for ln in wrap_px(d, item, f):
                d.text((SAFE_CX, y), ln, font=f, fill=white + (int(255 * fade(0.8 + i * 1.2)),), anchor="ma"); y += 56
            y += 34
        return img
    # shloka card
    d.text((SAFE_CX, 200), "THE VEDA DROP", font=font("YatraOne.ttf", 42), fill=gold + (int(255 * fade(0.1)),), anchor="mm")
    d.rounded_rectangle([SAFE_CX - 170, 238, SAFE_CX + 170, 294], 28, fill=(240, 196, 102, int(235 * fade(0.3))))
    d.text((SAFE_CX, 267), card["ref"], font=font("Baloo2-800.ttf", 30), fill=(30, 20, 40, int(255 * fade(0.3))), anchor="mm")
    if card.get("refl"): d.text((SAFE_CX, 324), card["refl"], font=font("Baloo2-600.ttf", 23), fill=(200, 190, 220, int(255 * fade(0.4))), anchor="mm")
    y = 372
    def fit(lines, name, size, maxw=SAFE_W - 30):
        while size > 20:
            f = font(name, size)
            if all(d.textlength(l, font=f) <= maxw for l in lines): return f
            size -= 2
        return font(name, size)
    dl = card["deva"].split("\n"); fd = fit(dl, "TiroDevaSanskrit.ttf", 50)
    for w in dl:
        d.text((SAFE_CX, y), w, font=fd, fill=gold + (int(255 * fade(1.0)),), anchor="ma"); y += int(fd.size * 1.55)
    y += 16
    il = card["iast"].split("\n"); fi = fit(il, "TiroDevaSanskrit.ttf", 32)
    for w in il:
        d.text((SAFE_CX, y), w, font=fi, fill=(214, 204, 236, int(255 * fade(2.2))), anchor="ma"); y += int(fi.size * 1.45)
    y += 30
    d.line([(SAFE_CX - 120, y), (SAFE_CX + 120, y)], fill=gold + (int(160 * fade(3.0)),), width=2); y += 26
    fm = font("Baloo2-600.ttf", 34)
    d.text((SAFE_CX, y), "Meaning", font=font("Baloo2-800.ttf", 28), fill=gold + (int(255 * fade(3.2)),), anchor="ma"); y += 44
    for w in wrap_px(d, card["meaning"], fm):
        d.text((SAFE_CX, y), w, font=fm, fill=white + (int(255 * fade(3.4)),), anchor="ma"); y += 50
    return img

# ---------------- shot frames ----------------
def state_at(seg, t):
    """Return (cast dict, active beat, beat-local time) at shot-local time t."""
    sh = seg["shot"]; cast = {k: dict(v) for k, v in sh.get("cast", {}).items()}
    active, lt, fx = None, 0.0, {}
    for (bt, d, b) in seg["beats"]:
        bt -= seg["start"]
        if t >= bt:
            for who, ch in b.get("set", {}).items():
                if ch is None: cast.pop(who, None)
                else:
                    cast.setdefault(who, {}).update(ch)
                    if ch.get("enter") and "enter_t" not in ch: cast[who]["enter_t"] = bt
            for k, v in b.get("fx", {}).items(): fx[k] = (v, bt)
            if t < bt + d: active, lt = b, t - bt
    return cast, active, lt, fx

def render_shot_frame(seg, t, shot_dur, captions=True, edge_dip=True, both=False):
    sh = seg["shot"]; cast, beat, lt, fx = state_at(seg, t)
    if seg.get("nochars"): cast = {}
    p = t / max(shot_dur, 0.01)
    # background (+ cross-fade to lit variant if lights_on fx)
    bg = shot_bg(sh, sh["bg"]).copy()
    if "swap_bg" in fx:
        name, at = fx["swap_bg"]; a = max(0, min(1, (t - at) / 1.2))
        if a > 0: bg = Image.blend(bg, shot_bg(sh, name), a)
    dark = float(sh.get("dark", 0))
    if "dark" in fx:
        v, at = fx["dark"]; k = max(0, min(1, (t - at) / 0.25)); dark = dark + (v - dark) * k
        if 0 < t - at < 0.5 and int((t - at) * 20) % 3 == 0: dark = max(0, dark - 0.5)   # flicker
    if sh.get("stars"):
        d = ImageDraw.Draw(bg, "RGBA"); s_in = float(sh.get("stars_in", 0)); amt = 1.0 if s_in <= 0 else max(0, min(1, (t - s_in) / 4.0))
        if "stars" in fx: amt = max(0, min(1, (t - fx["stars"][1]) / 4.0))
        for i, (x, y, r, ph, sp, order) in enumerate(stars()):
            if order > amt: continue
            a = 0.55 + 0.45 * math.sin(ph + t * sp)
            rr = r * (0.8 + 0.3 * a)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 248, 225, int(255 * a)))
            if r > 2.3: d.line([(x - 6, y), (x + 6, y)], fill=(255, 248, 225, int(120 * a))); d.line([(x, y - 6), (x, y + 6)], fill=(255, 248, 225, int(120 * a)))
        if amt >= 1 and sh.get("shooting"):
            k = (t % 7.0) / 0.9
            if k < 1:
                x0, y0 = 650 - 500 * k, 80 + 260 * k
                d.line([(x0, y0), (x0 + 70, y0 - 36)], fill=(255, 255, 255, int(200 * (1 - k))), width=3)
    # camera (zoom, cx, cy) interpolated with ease
    c0, c1 = sh.get("cam", [[1, .5, .5], [1.04, .5, .5]])
    if sh.get("art"): c0, c1 = [1, .5, .5], [1.015, .5, .5]      # no big zoom: the card stays below the captions, whole
    e = 0.5 - 0.5 * math.cos(math.pi * p)
    z, cx, cy = [a + (b - a) * e for a, b in zip(c0, c1)]
    cw, ch = B.W / (z * 1.125), B.H / (z * 1.125)
    x0 = max(0, min(B.W - cw, cx * B.W - cw / 2)); y0 = max(0, min(B.H - ch, cy * B.H - ch / 2))
    frame = bg.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((FW, FH), Image.BILINEAR)
    if dark > 0:
        frame = Image.blend(frame, Image.new("RGB", frame.size, (8, 10, 30)), min(0.9, dark))
    frame = frame.convert("RGBA")
    # characters
    speaker = beat.get("who") if beat else None
    for who, c in sorted(cast.items(), key=lambda kv: kv[1].get("z", 0)):
        speaking = beat and beat.get("say") and (VDELAY < lt < VDELAY + vlen(beat) if VOICE_ON else lt < beat_len(beat) - 0.8)
        talking = (who == speaker) and speaking and (int(lt / 0.12) % 2 == 0)
        seed = hash(who) % 97
        blink = ((t + seed * 0.37) % 3.4) < 0.13
        sc = float(c.get("s", 1.0))
        sp = sprite(who, c.get("expr", "neutral"), bool(talking), bool(blink), c.get("prop"), round(sc, 3))
        if c.get("flip"): sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
        bob = (math.sin(t * 2.2 + seed) * 4) + (math.sin(lt * 9) * 5 if who == speaker and beat and beat.get("say") else 0)
        # entrance slide-up
        ent = c.get("enter_t")
        dy = 0
        if ent is not None and t - ent < 0.6: dy = (1 - (t - ent) / 0.6) ** 2 * 500
        if c.get("hop") and beat and who == speaker and lt < 0.4: dy -= math.sin(lt / 0.4 * math.pi) * 40
        x = int(c.get("x", 0.5) * FW - sp.width / 2); y = int(FH * c.get("y", 1.0) - sp.height + bob + dy)
        if dark > 0 and not c.get("lit"):
            sp = sp.copy(); a = sp.getchannel("A"); rgb = ImageEnhance.Brightness(sp.convert("RGB")).enhance(1 - min(.75, dark * .8)); sp = rgb.convert("RGBA"); sp.putalpha(a)
        frame.alpha_composite(sp, (x, y))
    clean = frame
    if captions and beat and beat.get("say"):
        frame = frame.copy()
        draw_caption_pages(frame, beat, lt, seg["_cap_top"])
    def fin(fr):
        out = fr.convert("RGB")
        edge = min(t / 0.35, (shot_dur - t) / 0.35, 1)   # dip at shot edges
        if edge_dip and edge < 1: out = Image.blend(Image.new("RGB", out.size, (0, 0, 0)), out, max(0, edge))
        return out
    if both: return fin(frame), fin(clean)
    return fin(frame)

def render_segment(args):
    kind, start, dur, payload, path = args
    n = int(round(dur * FPS))
    enc = lambda out: subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{FW}x{FH}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    p = enc(path); q = enc(path[:-4] + ".clean.mp4")      # a caption-free copy of every segment (clean download)
    seg = dict(payload, start=start) if kind == "shot" else None
    if seg is not None: seg["_cap_top"] = shot_caption_top(seg, dur)
    for i in range(n):
        t = i / FPS
        if kind == "shot": im, cl = render_shot_frame(seg, t, dur, both=True)
        else:
            im = draw_card(payload, t)
            edge = min(t / 0.4, (dur - t) / 0.4, 1)
            if edge < 1: im = Image.blend(Image.new("RGB", im.size), im, max(0, edge))
            cl = im
        p.stdin.write(im.tobytes()); q.stdin.write(cl.tobytes())
    p.stdin.close(); q.stdin.close(); p.wait(); q.wait()
    if seg is not None and seg.get("_slot"): print(f"  shot {payload['index']}: caption slot {seg['_slot'][0]} (content overlap {seg['_slot'][2]:.0%})", flush=True)
    return path

# ---------------- audio ----------------
DUCK = 10 ** (-14 / 20)          # music level while someone speaks (S1 level between lines)
def duck_gain(voc):
    w = int(0.05 * A.SR); n = len(voc)
    rms = np.sqrt(np.convolve(voc ** 2, np.ones(w) / w, "same"))
    talk = (rms > 0.01).astype(float)
    hold = int(0.35 * A.SR)                                   # bridge pauses between words/phrases
    talk = np.convolve(talk, np.ones(hold), "same") > 0
    pre = int(0.15 * A.SR); talk = np.maximum(talk, np.concatenate([talk[pre:], np.zeros(pre, bool)]))
    g = np.where(talk, DUCK, 1.0); out = np.empty(n); cur = 1.0
    a, r = np.exp(-1 / (0.06 * A.SR)), np.exp(-1 / (0.5 * A.SR))   # attack 60 ms, release 500 ms
    for i in range(0, n, 64):                                  # block-wise envelope follower (fast enough)
        t = g[i]; c = a if t < cur else r
        cur = t + (cur - t) * c ** 64; out[i:i + 64] = cur
    return out

def limit(x, ceil=0.84, look=0.005, rel=0.08):
    """Look-ahead peak limiter: gain follows the peak envelope (instant attack over the look-ahead, smooth release)."""
    n = int(look * A.SR); a = np.abs(x)
    from numpy.lib.stride_tricks import sliding_window_view
    pk = np.concatenate([sliding_window_view(np.concatenate([a, np.zeros(n)]), n + 1).max(1)])[:len(x)]
    need = np.minimum(1.0, ceil / np.maximum(pk, 1e-9))
    g = np.empty_like(need); cur = 1.0; r = np.exp(-1 / (rel * A.SR))
    for i in range(0, len(need), 32):                       # block-wise release, instant attack
        t = need[i:i + 32].min(); cur = t if t < cur else t + (cur - t) * r ** 32; g[i:i + 32] = cur
    k = np.ones(n) / n; g = np.convolve(g, k, "same")          # smooth the gain so it never clicks
    return x * np.minimum(g, need)

def build_audio(ep, segs, total):
    n = int(total * A.SR) + A.SR
    mus = np.zeros(n); sfx = np.zeros(n); voc = np.zeros(n)
    # music per shot with crossfades
    for kind, start, dur, pl in segs:
        mood = pl["shot"].get("music", "mystic") if kind == "shot" else pl.get("music", "mystic")
        # FIX 2026-12-12 (S3E4 silent stretch): "music": "none" used to `continue` here and skipped the shot's voices and
        # SFX too. Now only the music is skipped.
        if mood != "none":
            gen = A.mystic if mood == "mystic" else A.fun
            x = gen(dur + 1.0, seed=int(start))
            x = x / (np.abs(x).max() + 1e-9) * (0.42 if mood == "mystic" else 0.34)
            fi = int(0.5 * A.SR); x[:fi] *= np.linspace(0, 1, fi); x[-int(1.0 * A.SR):] *= np.linspace(1, 0, int(1.0 * A.SR))
            A.add(mus, x, max(0, start - 0.2))
        if kind == "shot":
            if pl["shot"].get("ambience") == "crickets":
                tt = start
                while tt < start + dur: A.add(sfx, A.sfx("crickets") * 0.8, tt); tt += 6
            for (bt, d, b) in pl["beats"]:
                if b.get("sfx"): A.add(sfx, A.sfx(b["sfx"]), bt + float(b.get("sfx_at", 0)))
                if VOICE_ON and b.get("say") and not b.get("silent"):
                    A.add(voc, V.line(b.get("who", "narr"), V.spoken(b)), bt + VDELAY)
        if kind == "card" and pl.get("sfx"): A.add(sfx, A.sfx(pl["sfx"]), start + 0.2)
    # Duck music under dialogue (the founder, 2026-12-11: S2 music drowned the voices in places; keep it clearly UNDER the voice).
    # Sidechain-style: wherever anyone is speaking (incl. short gaps between words), music drops to DUCK (-14 dB),
    # with a fast attack (starts ~0.15 s before the line) and a slow release; between lines it returns to the S1 level.
    mix = mus * duck_gain(voc) + sfx * 0.8 + voc * 1.0
    # Clean master (the founder, 2026-12-12: "cracking noise"): the old tanh soft-clip distorted every loud syllable once the
    # emotional moods made lines louder. Now a look-ahead peak limiter (no waveshaping) keeps peaks at -1.5 dBFS so the
    # AAC encode doesn't clip either.
    mix = limit(mix, 0.84)
    return mix[:int(total * A.SR)]

def main(ep_path, out, workers=4, only=None):
    ep = json.load(open(ep_path, encoding="utf-8"))
    ep_id = ep.get("id") or os.path.splitext(os.path.basename(ep_path))[0]
    os.environ["BB_EXT"] = ep_id
    global _EXT_LOADED
    if ep_id not in _EXT_LOADED: _EXT_LOADED = _ext.load(ep_id)
    print("extensions:", _EXT_LOADED or "none")
    from .check import check
    for w in check(ep): print("WARNING:", w)      # house rules (English only, Ma's knowledge, slang, card length)
    tpath = os.environ.get("BB_TIMING") or os.path.join(ROOT, "episodes", "timing", ep_id + ".json")
    if os.path.exists(tpath):          # pin beat lengths to the published render, so its audio still lines up
        T = json.load(open(tpath))
        for key, d in T.get("beats", {}).items():
            si, bi = map(int, key.split("."))
            b = ep["shots"][si]["beats"][bi]; b["_dur"] = d
            if b.get("say") and not b.get("silent"): b.setdefault("_vlen", max(0.5, d - float(b.get("pause", 0.5)) - VDELAY - 0.6))
        for si, tl in T.get("tails", {}).items(): ep["shots"][int(si)]["tail"] = tl
        for ci, d in T.get("cards", {}).items(): ep["cards"][int(ci)]["dur"] = d
        print("timing pinned from", tpath)
    segs, total = timeline(ep)
    print(f"{len(segs)} segments, {total:.1f}s")
    tmp = out + ".parts"; os.makedirs(tmp, exist_ok=True)
    jobs = [(k, s, d, p, os.path.join(tmp, f"{i:03d}.mp4")) for i, (k, s, d, p) in enumerate(segs) if only is None or i in only]
    with ProcessPoolExecutor(workers) as ex: paths = list(ex.map(render_segment, jobs))
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in paths))
    lstc = os.path.join(tmp, "list_clean.txt")
    open(lstc, "w").write("".join(f"file '{os.path.abspath(p[:-4] + '.clean.mp4')}'\n" for p in paths))
    ext_audio = os.environ.get("BB_AUDIO")    # e.g. the audio of the published episode, or a re-voiced track
    if ext_audio:
        ain, amap = ["-i", ext_audio], ["-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k"]
    else:
        A.write_wav(os.path.join(tmp, "audio.wav"), build_audio(ep, segs, total))
        ain, amap = ["-i", os.path.join(tmp, "audio.wav")], ["-c:v", "copy", "-c:a", "aac", "-b:a", "160k"]
    clean_out = os.environ.get("BB_CLEAN_OUT") or out[:-4] + "-clean.mp4"
    for L_, o_ in ((lst, out), (lstc, clean_out)):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", L_] + ain + amap +
                       ["-shortest", "-movflags", "+faststart", o_], check=True)
    # A rare AAC spike can pop up above full scale although the mix is limited (S5E4, 2026-12-29: +3.6 dB). Measure the
    # finished file and, if it does, encode the sound again a little differently (picture untouched).
    def peak(f):
        e = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
        return float(e.rsplit("Peak:", 1)[1].split()[0])
    if not ext_audio:
        for vol, rate in (("0.97", "192k"), ("0.9", "192k"), ("0.8", "224k")):
            pk = peak(out)
            if pk <= -0.2: break
            print(f"true peak {pk} dB: sound encoded again at volume {vol}")
            for o_ in (out, clean_out):
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", o_, "-i", ain[1], "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                                "-af", f"volume={vol}", "-c:a", "aac", "-b:a", rate, "-shortest", "-movflags", "+faststart", o_ + ".tmp.mp4"], check=True)
                os.replace(o_ + ".tmp.mp4", o_)
        print("true peak", peak(out), "dB")
    print("wrote", out, "and", clean_out)
    from .audiocheck import audiocheck      # 2026-12-12: catch silent stretches (S3E4 bug) before anything is published
    bad = audiocheck(out)
    for p in bad: print("AUDIO FAIL:", p)
    print("AUDIO OK" if not bad else "AUDIO CHECK FAILED: do not publish this video")

# Per-episode extensions (bbanim/ext/<id>.py + shared_*.py). main() sets BB_EXT before the worker pool starts, so the
# workers (fork or forkserver) load the same scenes/cast.
from . import ext as _ext
_EXT_LOADED = _ext.load(os.environ.get("BB_EXT"))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
