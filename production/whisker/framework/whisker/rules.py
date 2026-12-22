"""Series rules copied from The Ways of Science (Kunal, 2026-12-19: "copying the rules defined for science series,
update the episode 1 of season 4 in whisker series"). Episodes opt in with Episode(..., rules=True); the other
Whisker episodes render exactly as before.

What an opted-in episode gets (see SERIES-RULES.md next to make.py):
- Cold open -> cliffhanger -> intro: a shot named 'intro_slot' (series_intro()) must come right after a shot named
  'cliffhanger' that has lines. make.py reel splices series/intro.mp4 into the slot (splice_intro.py).
- Storyteller narration: ordinary 'narrator' lines (scripts in production/whisker/narration/).
- Recorded music cues (series/music/<cue>.mp3): a shot's music= starts its cue, which plays ONCE and then leaves
  silence; music='none' is silence. Old mood names map over (MOOD_CUE). Ducked under speech.
- Fun stings as sfx names: slide_up, slide_down, wahwah, sparkle, tada, tiptoe.
- Big on-screen lists: EP.board(shots, title, [(line_id, keyword, text)]); rows pop in as each keyword is said and stay
  up for those shots; captions move below the board.
- Captions: at most 2 lines at a time (production/CAPTIONS.md); a longer line is paged 2 lines at a time.
- Length: MAX_TOTAL 330 s (5:30) on the site; the admin-download Reel copy (WHISKER_REEL=1) fits 2:59.
- Voices: unchanged. Kunal 2026-12-19: "you don't need to redo the voiceover for whisker episodes", so the cast keeps
  its own voices (whisker/voices.py) and new narrator lines use the series narrator voice.
- Safe zones and props: make.py already runs production/tools/scene_check.py before every render.
"""
import os, re, math
import cairo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SERIES = os.path.join(ROOT, 'series')
MUSIC_DIR = os.path.join(SERIES, 'music')
INTRO = os.path.join(SERIES, 'intro.mp4')
MAX_TOTAL = 330.0
# Kunal 2026-12-19 (ep37 at 3:39): "keep it like that, when i download from admin portal make it 2 min 59 second".
# WHISKER_REEL=1 renders the admin-download Reel copy: no closing source card and tighter pauses until it fits 2:59.
# It goes to R2 reel/<key> (+ reel/text/<key>); /api/video serves it for admin downloads when it exists.
REEL_MAX = 179.0
INTRO_DUR = 5.5

# Whisker mood names -> the recorded cue that fits them (cues are the Science palette: bansuri, santoor, tabla).
MOOD_CUE = {'intro': 'morning', 'sad': 'calm', 'tension': 'twist', 'finale': 'home'}
FUN = ('slide_up', 'slide_down', 'wahwah', 'sparkle', 'tada', 'tiptoe')


def reel_cut(ep, shots=(), lines=(), hold=None):
    """Call at the end of a story file: in the 2:59 Reel copy these shots and lines are left out, so the story still
    makes sense and fits. hold = {shot: seconds} shortens a shot's closing pause. The site copy is not touched."""
    if os.environ.get('WHISKER_REEL') != '1':
        return
    known = {s.name for s in ep.shots}
    assert set(shots) <= known and set(lines) <= set(ep.L), 'reel_cut names a shot or line that does not exist'
    ep.shots = [s for s in ep.shots if s.name not in shots]
    for s in ep.shots:
        s.line_ids = [i for i in s.line_ids if i not in lines]
        if hold and s.name in hold:
            s.post = hold[s.name]
    ep.title_hold = 3.0


def cue_file(name):
    f = os.path.join(MUSIC_DIR, MOOD_CUE.get(name, name) + '.mp3')
    return f if os.path.exists(f) else None


def check(ep):
    """The cold-open rule. Raises if the intro slot is not right after a 'cliffhanger' shot with lines."""
    names = [s.name for s in ep.shots]
    if 'intro_slot' not in names:
        raise ValueError(f"{ep.id}: series rules need a cold open: ... -> 'cliffhanger' shot -> 'intro_slot' -> title")
    k = names.index('intro_slot')
    if k == 0 or names[k - 1] != 'cliffhanger' or not ep.shots[k - 1].line_ids:
        raise ValueError(f"{ep.id}: the shot before the series intro must be the 'cliffhanger' shot, with lines")


# ---------------------------------------------------------------- captions: max 2 lines, paged
CAP_LINES = 2
CAP_SIZES = range(48, 41, -2)
_PAGES = {}


def _fits(ctx, wrap, text, maxw):
    return len(wrap(ctx, text, maxw)) <= CAP_LINES


def caption_pages(ctx, wrap, text, italic, maxw):
    """(size, [page, ...]): the biggest size (48 to 42 px) at which the line fits 2 lines, else pages of 2 lines at
    48 px, split at sentence ends, then commas, then evenly by words."""
    key = (text, italic, maxw)
    if key in _PAGES:
        return _PAGES[key]
    slant = cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL
    ctx.select_font_face('Inter', slant, cairo.FONT_WEIGHT_BOLD)
    for size in CAP_SIZES:
        ctx.set_font_size(size)
        if _fits(ctx, wrap, text, maxw):
            _PAGES[key] = (size, [text])
            return _PAGES[key]
    size = 48
    ctx.set_font_size(size)
    fits = lambda t: _fits(ctx, wrap, t, maxw)
    units = []
    for p in [p for p in re.split(r'(?<=[.!?…])\s+', text) if p]:
        if fits(p):
            units.append(p)
            continue
        bits = [b for b in re.split(r'(?<=[,:;])\s+', p) if b]
        if len(bits) > 1 and all(fits(b) for b in bits):
            units.extend(bits)
            continue
        ws = p.split()
        for k in range(2, len(ws) + 1):
            per = -(-len(ws) // k)
            chunks = [' '.join(ws[i:i + per]) for i in range(0, len(ws), per)]
            if all(fits(c) for c in chunks):
                units.extend(chunks)
                break
    pages, cur = [], ''
    for u in units:
        nxt = (cur + ' ' + u).strip()
        if cur and not fits(nxt):
            pages.append(cur)
            cur = u
        else:
            cur = nxt
    if cur:
        pages.append(cur)
    _PAGES[key] = (size, pages)
    return _PAGES[key]


def page_at(pages, t0, dur):
    if len(pages) == 1:
        return pages[0]
    n = [max(1, len(p)) for p in pages]
    tot, acc = float(sum(n)), 0.0
    for p, k in zip(pages, n):
        acc += k
        if t0 < dur * acc / tot:
            return p
    return pages[-1]


# ---------------------------------------------------------------- big on-screen lists
BOARD_Y0, BOARD_Y1 = 0.145, 0.40
BOARD_SIZE = 66
BOARD_COLORS = ('#ffd34d', '#8ee07a', '#ff9f80', '#8fd3ff', '#e0a8ff', '#ffc2d6')


def smooth(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def boards_of(ep, s):
    return [b for b in getattr(ep, 'boards', ()) if s.name in b['shots']]


def board_box(safe, H=1920):
    return safe['left'], BOARD_Y0 * H, safe['right'], BOARD_Y1 * H


def board_item_t(ep, lid, key):
    l = ep.L[lid]
    txt = l['text'].lower()
    i = txt.find(key.lower()) if key else 0
    return l['at'] + l['dur'] * max(0, i) / max(1, len(txt)) - 0.1


def draw_board(ctx, ep, b, tg, safe):
    shots = [x for x in ep.shots if x.name in b['shots']]
    t0, t1 = shots[0].start, shots[-1].start + shots[-1].dur
    a = smooth((tg - t0) / 0.5) * (1 - smooth((tg - (t1 - 0.5)) / 0.5))
    if a <= 0.01:
        return
    x0, y0, x1, y1 = board_box(safe)
    n = len(b['items'])
    title_sz = BOARD_SIZE * 0.95
    size = min(BOARD_SIZE, (y1 - y0 - 40 - title_sz * 1.3) / max(1, n) / 1.22)
    ctx.identity_matrix()
    ctx.save()
    r = 34
    ctx.new_sub_path()
    ctx.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); ctx.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    ctx.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); ctx.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()
    ctx.set_source_rgba(0.13, 0.09, 0.05, 0.78 * a)
    ctx.fill_preserve()
    ctx.set_source_rgba(1, 0.83, 0.3, 0.9 * a); ctx.set_line_width(5); ctx.stroke()
    ctx.select_font_face('Yatra One', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(title_sz)
    e = ctx.text_extents(b['title'])
    ctx.move_to((x0 + x1) / 2 - e.x_advance / 2, y0 + 22 + title_sz)
    ctx.set_source_rgba(1, 0.95, 0.85, a); ctx.show_text(b['title'])
    y = y0 + 22 + title_sz * 1.3
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for k, (lid, key, text) in enumerate(b['items']):
        ti = board_item_t(ep, lid, key)
        ai = a * smooth((tg - ti) / 0.35)
        y += size * 1.22
        if ai <= 0.01:
            continue
        sz = size
        ctx.set_font_size(sz)
        while ctx.text_extents(text).x_advance > (x1 - x0) - 110 and sz > 44:
            sz -= 2; ctx.set_font_size(sz)
        pop = 1 + 0.25 * (1 - smooth((tg - ti) / 0.3))
        col = BOARD_COLORS[k % len(BOARD_COLORS)]
        rr, gg, bb = (int(col[i:i + 2], 16) / 255 for i in (1, 3, 5))
        ctx.save()
        ctx.translate(x0 + 52, y - sz * 0.32); ctx.scale(pop, pop)
        ctx.arc(0, 0, sz * 0.2, 0, 2 * math.pi); ctx.set_source_rgba(rr, gg, bb, ai); ctx.fill()
        ctx.restore()
        ctx.move_to(x0 + 84, y)
        ctx.text_path(text)
        ctx.set_source_rgba(0, 0, 0, 0.6 * ai); ctx.set_line_width(6); ctx.stroke_preserve()
        ctx.set_source_rgba(rr, gg, bb, ai); ctx.fill()
    ctx.restore()
