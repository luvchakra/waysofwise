"""Story kit for The Ways of English, episode 11 on (Intermediate and Advanced).

A story file is a list of scenes; the kit places the cast, picks faces and gestures from the lines, and keeps words off
faces and off the board. See stories/eng11.py for a full example.

    from eng.kit import *
    EP = story('eng11', "Knock Knock, Who's Silent?", nugget='...', sub='...', quotes=[...], tod='night')
    scene(EP, 'cold', [('narrator', '...'), ('bittu', '{worried_shrug} ...')], cast='rumi bittu', music='twist')
    scene(EP, 'cliffhanger', [...], ...)
    series_intro(EP)
    scene(EP, 'board1', [...], cast='rumi myna', view='board', panel=[(0, flip('KNEE')), (2, flip('KNEE', 'KNOT'))])
    ending(EP)

Views: 'say' = the whole platform, cast standing in front, captions in the top slot; 'board' = close on the big panel
(Flippy, a paper, or a picture from eng/pics.py) with the cast small below it, captions in the low slot between them.
{mood} or {mood_arms} in a line is the acting: a face from people.EXPR and arms from people.ARMS. [tag] goes to the
voice (it costs characters: use few). Panels: flip(...), paper(...), pic('name', ...); each (i, panel) appears at line i.
Length (the founder, 2026-12-23: "don't shrink the episodes"): the website video is full length, about 5 to 5½ minutes. Scenes
made with more(...) are only in that version; ENG_REEL=1 leaves them out, which gives the download copy of at most 2:59.
So the scenes made with scene(...) must tell a whole story by themselves.
"""
import math
import cairo
from . import engine
from .engine import Episode, Actor, fixed, move, ease, CAST
from .sets import smooth, lerp, PROPS
from . import shabd, scisets, extras, pics, people
from .art import setc, fill_stroke, ellipse, lin_grad, rad_grad, LINE
from .intro import series_intro

BOX = shabd.SPOT['flippy']            # every panel fills Flippy's place on the platform (and the same place in the other sets)
ORDER = ['rumi', 'bittu', 'aunty', 'nanu', 'chompu', 'myna']   # left to right, the same in every shot, so nobody jumps
CAM_BOARD = (817, 903, 1.75)
_ACT = __import__('re').compile(r'\{(\w+)\}')
# feet y and size in each view; heads end up under the captions and faces above the player's text
SAY = dict(rumi=(1760, 1.05), bittu=(1750, 1.12), aunty=(1770, 1.03), nanu=(1775, 1.03), chompu=(1690, 1.25), myna=(1330, 1.25))
BOARD = dict(rumi=(1435, 0.56), bittu=(1392, 0.60), aunty=(1470, 0.55), nanu=(1478, 0.54), chompu=(1337, 0.70), myna=(1211, 0.62))
SAY_X = {1: (470,), 2: (320, 700), 3: (225, 500, 770), 4: (180, 400, 625, 835), 5: (165, 345, 520, 690, 850)}
SPEAK_ARMS = {'rumi': ('relax', 'point_up', 'give'), 'bittu': ('fist', 'hips', 'relax'), 'nanu': ('give', 'relax', 'hips'),
              'aunty': ('hips', 'give', 'shrug')}


# ---------------------------------------------------------------- panels
def flip(*rows, mood='on_time', head='ARRIVALS', chars=16, wobble=0.0):
    """Flippy, the split-flap board: up to 4 rows of at most `chars` letters."""
    assert len(rows) <= 4 and all(len(r) <= chars for r in rows), f'Flippy row too long: {rows}'
    return dict(kind='flip', rows=rows, mood=mood, head=head, chars=chars, wobble=wobble)


def paper(*lines, title='', hi=None, size=None, col='#fbf6e6'):
    """A notice, letter or page. '[word]' is written in red, '[]' is a goat bite; hi highlights a line."""
    return dict(kind='paper', lines=lines, title=title, hi=hi, size=size or _paper_size(lines, title), col=col)


def _paper_size(lines, title):
    """The biggest writing that fits the paper, across and down."""
    w, h = BOX[2] - 32, BOX[3] - 12
    ctx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_A8, 8, 8))
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(100)
    wide = [ctx.text_extents(ln.replace('[]', 'mmm').replace('[', '').replace(']', '')).x_advance for ln in lines]
    wide.append(ctx.text_extents(title).x_advance * 1.15 if title else 0)
    return min(100 * (w - 50) / max(wide + [1]), (h - 34) / ((len(lines) + (1 if title else 0)) * 1.5), 46)


def pic(name, **kw):
    assert name in pics.PICS, name
    return dict(kind='pic', name=name, kw=kw)


def _draw_panel(ctx, spec, k, t):
    x, y, w, h = BOX
    if spec['kind'] == 'flip':
        shabd.flippy(ctx, x, y, w, h, t, rows=spec['rows'], k=k, mood=spec['mood'], head=spec['head'],
                     chars=spec['chars'], wobble=spec['wobble'])
        return
    if spec['kind'] == 'paper':
        a = smooth(k * 3)
        extras.poster(ctx, x + 16, y + 6 + 14 * (1 - a), 1.0, t, lines=spec['lines'], title=spec['title'], hi=spec['hi'],
                      w=w - 32, h=h - 12, size=spec['size'], paper=spec['col'], a=max(a, 0.02))
        return
    shabd._rounded(ctx, x - 6, y - 10, w + 12, h + 20, 20)
    fill_stroke(ctx, '#7a4a2a', 5, LINE)
    ctx.save()
    shabd._rounded(ctx, x + 6, y + 2, w - 12, h - 4, 12)
    ctx.clip()
    ctx.translate(x + 6, y + 2)
    pics.PICS[spec['name']](ctx, w - 12, h - 4, t, k, **spec['kw'])
    ctx.restore()


def _panel_prop(ctx, x, y, sc, t=0.0, state=None):
    if state and state[0]:
        _draw_panel(ctx, state[0], state[1], t)


def _perch(ctx, x, y, sc, t=0.0, floor=1760):
    """Myna Ma'am's reading stand: a wooden T-perch with a tiny brass plate."""
    ctx.rectangle(x - 8 * sc, y, 16 * sc, floor - y)
    fill_stroke(ctx, '#7a4a2a', 4 * sc, LINE)
    ctx.rectangle(x - 92 * sc, y - 4 * sc, 184 * sc, 20 * sc)
    fill_stroke(ctx, '#a8703c', 4 * sc, LINE)
    ctx.rectangle(x - 46 * sc, floor - 14 * sc, 92 * sc, 18 * sc)
    fill_stroke(ctx, '#7a4a2a', 4 * sc, LINE)


def _kitten(ctx, x, y, sc, t=0.0):
    from .art import cat_sit, TIGER
    cat_sit(ctx, TIGER, x, y, sc, t, look=(-0.3, -0.2))


def _worncap(ctx, x, y, sc, t=0.0):
    pics._cap(ctx, x, y, sc, 0.12 + math.sin(t * 2) * 0.04)


def _laddoos(ctx, x, y, sc, t=0.0, n=10):
    """A plate of laddoos; bottom centre at x, y."""
    i = 0
    for row in range(4):
        for j in range(4 - row):
            if i >= n:
                break
            ellipse(ctx, x + (j - (3 - row) / 2) * 46 * sc, y - (34 + row * 38) * sc, 25 * sc, 25 * sc)
            fill_stroke(ctx, '#f2a93b', 3 * sc, LINE)
            i += 1
    ellipse(ctx, x, y - 8 * sc, 120 * sc, 18 * sc)
    fill_stroke(ctx, '#dfe6ee', 4 * sc, LINE)


PROPS.update(panel=_panel_prop, perch=_perch, kitten=_kitten, worncap=_worncap, laddoos=_laddoos)


# ---------------------------------------------------------------- two more places: the Reading Room and the train
def room(ctx, t, tod='morning', **kw):
    """The station's Reading Room: green walls, book shelves, a lamp, and the same big panel place on the wall."""
    ctx.rectangle(-300, -300, 1700, 1700)
    ctx.set_source(lin_grad(0, 200, 0, 1330, [(0, '#5f8f7c'), (1, '#8fb89c')]))
    ctx.fill()
    ctx.rectangle(-300, 1130, 1700, 210)   # wood panelling
    fill_stroke(ctx, '#8a5a32', 4, LINE)
    for k in range(-3, 14):
        ctx.rectangle(k * 110, 1130, 5, 210)
        setc(ctx, (0, 0, 0, 0.22))
        ctx.fill()
    # floor and rug
    ctx.rectangle(-300, 1330, 1700, 1400)
    ctx.set_source(lin_grad(0, 1330, 0, 2300, [(0, '#b9824c'), (1, '#8a5a32')]))
    ctx.fill()
    for yy in (1400, 1500, 1630, 1800):
        ctx.rectangle(-300, yy, 1700, 4)
        setc(ctx, (0, 0, 0, 0.16))
        ctx.fill()
    ellipse(ctx, 540, 1750, 560, 130)
    fill_stroke(ctx, '#b8404a', 5, LINE)
    ellipse(ctx, 540, 1750, 470, 100)
    setc(ctx, '#f2c14e')
    ctx.set_line_width(8)
    ctx.stroke()
    # book shelves on the left
    cols = ('#d23a32', '#2f8fd0', '#f2c14e', '#3fa55a', '#8a5cc2', '#e0548a', '#f4e8cc')
    ctx.rectangle(-60, 520, 500, 610)
    fill_stroke(ctx, '#6a4224', 6, LINE)
    for r in range(4):
        y1 = 660 + r * 148
        ctx.rectangle(-44, y1 - 124, 468, 124)
        setc(ctx, '#3f2816')
        ctx.fill()
        x, k = -36, r * 5
        while x < 400:
            bw, bh = 22 + (k * 7) % 17, 86 + (k * 13) % 30
            ctx.rectangle(x, y1 - bh, bw, bh)
            fill_stroke(ctx, cols[(k * 3 + r) % 7], 2.5, LINE)
            x += bw + 3
            k += 1
    # the round window over the shelves
    ellipse(ctx, 190, 390, 104, 104)
    fill_stroke(ctx, '#6a4224', 5, LINE)
    ellipse(ctx, 190, 390, 88, 88)
    ctx.set_source(lin_grad(0, 300, 0, 480, [(0, '#1c2748'), (1, '#4a5686')] if tod == 'night' else [(0, '#8fc7e8'), (1, '#fdf0d0')]))
    ctx.fill()
    ctx.rectangle(186, 302, 8, 176)
    ctx.rectangle(102, 386, 176, 8)
    setc(ctx, '#6a4224')
    ctx.fill()
    # hanging lamp
    ctx.rectangle(478, 200, 5, 160)
    setc(ctx, '#2a2a30')
    ctx.fill()
    ctx.move_to(440, 400)
    ctx.line_to(462, 356)
    ctx.line_to(500, 356)
    ctx.line_to(522, 400)
    ctx.close_path()
    fill_stroke(ctx, '#e0a91c', 4, LINE)
    ctx.set_source(rad_grad(481, 410, 5, 420, [(0, (1, 0.92, 0.6, 0.45)), (1, (1, 0.9, 0.5, 0))]))
    ellipse(ctx, 481, 410, 420, 420)
    ctx.fill()
    # the panel's empty slate
    x, y, w, h = BOX
    shabd._rounded(ctx, x - 6, y - 10, w + 12, h + 20, 16)
    fill_stroke(ctx, '#7a4a2a', 5, LINE)
    ctx.rectangle(x + 8, y + 4, w - 16, h - 8)
    setc(ctx, '#24443a')
    ctx.fill()


def coach(ctx, t, tod='morning', moving=1.0, **kw):
    """Inside the little blue train: wood walls, a big window with the hills going by, seats, the luggage rack."""
    x, y, w, h = BOX
    ctx.rectangle(-300, -300, 1700, 2700)
    ctx.set_source(lin_grad(0, 200, 0, 1330, [(0, '#e9cf9a'), (1, '#c99a5c')]))
    ctx.fill()
    for k in range(-3, 14):
        ctx.rectangle(k * 100, -300, 4, 1640)
        setc(ctx, (0.3, 0.15, 0.05, 0.25))
        ctx.fill()
    # ceiling lamp and rack
    ctx.rectangle(-300, 330, 1700, 16)
    fill_stroke(ctx, '#8a5a32', 3, LINE)
    for bx, c, bw in ((60, '#d23a32', 150), (230, '#2f8fd0', 110), (900, '#3fa55a', 130)):
        shabd._rounded(ctx, bx, 236, bw, 94, 14)
        fill_stroke(ctx, c, 4, LINE)
    shabd.suitcase(ctx, 660, 330, 0.42, t)
    # two windows
    dark = tod == 'night'
    for wx, ww in ((40, 420), (x - 8, w + 16)):
        shabd._rounded(ctx, wx - 12, y - 22, ww + 24, h + 44, 26)
        fill_stroke(ctx, '#7a4a2a', 5, LINE)
        ctx.save()
        shabd._rounded(ctx, wx, y - 10, ww, h + 20, 18)
        ctx.clip()
        ctx.rectangle(wx, y - 10, ww, h + 20)
        ctx.set_source(lin_grad(0, y, 0, y + h, [(0, '#18224a'), (1, '#4a5686')] if dark else [(0, '#8fc7e8'), (1, '#fdf0d0')]))
        ctx.fill()
        for base, amp, col, v in ((y + 190, 34, '#33466a' if dark else '#9fc3b0', 50), (y + 250, 22, '#22344a' if dark else '#6a9a74', 130)):
            ctx.move_to(wx, y + h + 20)
            for xx in range(int(wx), int(wx + ww) + 14, 14):
                q = xx + t * v * moving
                ctx.line_to(xx, base - amp * math.sin(q / 90) - amp * 0.4 * math.sin(q / 37))
            ctx.line_to(wx + ww, y + h + 20)
            ctx.close_path()
            setc(ctx, col)
            ctx.fill()
        for i in range(4):   # telegraph poles sweeping past
            px = (i * 460 - t * 420 * moving) % 1840 - 300
            ctx.rectangle(px, y + 10, 12, h)
            setc(ctx, '#3f2816')
            ctx.fill()
        ctx.restore()
    # seats behind the cast
    for sx in (-120, 300, 720):
        shabd._rounded(ctx, sx, 1010, 390, 420, 40)
        fill_stroke(ctx, '#2f6fb8', 5, LINE)
        ctx.rectangle(sx + 30, 1060, 330, 8)
        setc(ctx, (1, 1, 1, 0.25))
        ctx.fill()
    ctx.rectangle(-300, 1400, 1700, 1300)
    ctx.set_source(lin_grad(0, 1400, 0, 2300, [(0, '#8a6a4a'), (1, '#5a4030')]))
    ctx.fill()
    for yy in (1470, 1570, 1700):
        ctx.rectangle(-300, yy, 1700, 4)
        setc(ctx, (0, 0, 0, 0.2))
        ctx.fill()


scisets.SETS['room'] = (room, None)
scisets.SETS['coach'] = (coach, None)


# ---------------------------------------------------------------- the episode and its scenes
def story(eid, title, nugget, sub, quotes, tod='morning', rain=False):
    ep = Episode(id=eid, title=title, subtitle='a Shabdpur Junction story', nugget=nugget, nugget_sub=sub, quotes=quotes,
                 tod=tod, rain=rain, seed=int(eid[3:]), tts='eleven')
    ep.source_head = 'Find this in your school books'
    ep.syllabus = True
    ep.now = None    # the panel showing now, kept from scene to scene
    return ep


def _speaker(ep, s, tl):
    """(index, name, seconds into the line) of the line heard at tl, or the last one before it."""
    cur = (None, None, 0.0)
    for i, (lid, at) in enumerate(getattr(s, 'line_at', ())):
        if tl >= at - 0.15:
            cur = (i, ep.L[lid]['spk'], tl - at)
    return cur


def _state(ep, ref, plan):
    def f(tl, d):
        s, best, t0 = ref[0], plan[0][1], None
        for i, spec in plan:
            at = -9.0 if i is None else s.line_at[i][1] - 0.1
            if tl >= at:
                best, t0 = spec, at
        if best is None:
            return None
        n = sum(len(r) for r in best['rows']) if best['kind'] == 'flip' else 0
        span = 0.5 + n * 0.03 if best['kind'] == 'flip' else 1.6
        return best, min(1.0, max(0.0, (tl - t0) / span)) if t0 is not None else 1.0
    return f


def _human(ep, ref, who, acts, x, xs, listen, extra):
    others = {}

    def cur(tl):
        i, spk, dt = _speaker(ep, ref[0], tl)
        return i, spk, dt

    def expr(tl, d):
        i, spk, dt = cur(tl)
        if spk == who:
            return acts[i][0] or 'happy'
        if who in extra.get('expr', {}):
            return extra['expr'][who]
        mood = acts[i][0] if i is not None else None
        return {'shock': 'curious', 'worried': 'worried', 'sad': 'worried', 'angry': 'curious', 'joy': 'joy'}.get(mood, listen)

    def arms(tl, d):
        i, spk, dt = cur(tl)
        dur = ep.L[ref[0].line_at[i][0]]['dur'] if i is not None else 0
        if spk == who and dt < dur + 0.3:
            return acts[i][1] or SPEAK_ARMS[who][(i + len(ep.shots)) % 3]
        return extra.get('arms', {}).get(who, 'relax')

    def look(tl, d):
        i, spk, dt = cur(tl)
        if spk in xs and spk != who:
            return (0.75 if xs[spk] > x else -0.75, -0.1 if spk != 'chompu' else 0.4)
        if extra['view'] == 'board' and int(tl / 1.8) % 2 == 0:
            return (0.1 if x < 800 else -0.2, -0.8)
        return (0.0, 0.0)

    def turn(tl, d):
        lx = look(tl, d)[0]
        return 0.28 * (1 if lx > 0.3 else -1 if lx < -0.3 else 0)

    def jump(tl, d):
        i, spk, dt = cur(tl)
        if spk == who and acts[i][0] in ('joy', 'shock') and 0 <= dt < 0.5:
            return 0.22 * math.sin(dt / 0.5 * math.pi)
        return 0.0
    return dict(expr=expr, arms=arms, look=look, turn=turn, jump=jump)


def scene(ep, name, lines, cast='', view='say', panel=None, place='platform', music=None, sfx=(), props=(), front=(),
          act=None, enter=None, mood='happy', post=0.35, pre=0.15, gap=0.1, cam=None, keep=True, dur=None, xs=None, **setkw):
    """One shot. lines: (who, text). panel: a panel, or [(line index or None, panel), ...]. sfx: (line index, seconds after
    that line starts, name), or (None, seconds, name). act: {who: {actor option: value}} on top of the automatic acting,
    'expr'/'arms' dicts set what a listener does. enter: {who: line index}: walks in from the right edge at that line."""
    ids, acts = [], []
    items = []
    for k, (who, text) in enumerate(lines):
        lid = f'{name}{k + 1}'
        m = _ACT.search(text)
        e, _, a = (m.group(1) if m else '').partition('_')
        assert not e or e in people.EXPR, f'{lid}: no face called {e}'
        assert not a or a in people.ARMS, f'{lid}: no gesture called {a}'
        acts.append((e, a))
        items.append((lid, who, text))
        ids.append(lid)
    ep.lines(items)
    who_all = [w for w in ORDER if w in cast.split()]
    spots = BOARD if view == 'board' else SAY
    n = len(who_all)
    if view == 'board':
        lo, hi = {2: (640, 930), 3: (604, 968)}.get(n, (584, 985))
        pos = [789] if n == 1 else [lo + (hi - lo) * i / (n - 1) for i in range(n)]
    else:
        pos = list(SAY_X[n]) if n else []
        if 'chompu' in who_all:   # the goat is long: he gets the room of one and a half
            pos = {2: [300, 720], 3: [185, 420, 735], 4: [165, 350, 610, 850]}.get(n, pos)
    if xs:
        pos = xs
    xpos = dict(zip(who_all, pos))
    act = act or {}
    extra = dict(act, view=view)
    ref, actors, back = [None], [], []
    plan = [(None, ep.now)] if ep.now else []
    if panel is not None:
        new = [(0 if lines else None, panel)] if isinstance(panel, dict) else list(panel)
        if new[0][0] == 0:   # the first panel settles as the shot opens
            new[0] = (None, new[0][1])
        plan += new
    if plan:
        st = _state(ep, ref, plan)
        if panel is not None and new[0][0] is None:
            first, base = new[0][1], st

            def st(tl, d):
                spec, k = base(tl, d)
                if spec is first:
                    nn = sum(len(r) for r in spec['rows']) if spec['kind'] == 'flip' else 0
                    k = min(1.0, max(0.0, (tl - 0.1) / (0.5 + nn * 0.03 if nn else 1.6)))
                return spec, k
        back.append(('panel', 0, 0, 1, dict(state=st)))
        ep.now = plan[-1][1] if keep else None
    for w in who_all:
        x = xpos[w]
        y, sc = spots[w]
        if n >= 4 and w != 'chompu':   # four or more: a little smaller, so nobody hides behind anybody
            sc *= 0.86
            if w != 'myna':
                y -= 70 if view == 'say' else 48
        kw = {}
        if w == 'myna':
            back.append(('perch', x, y, sc, dict(floor=(1500 if view == 'board' else 1770))))

            def mlook(tl, d, x=x):
                i, spk, dt = _speaker(ep, ref[0], tl)
                return (-0.5, 0.1) if spk != 'myna' else (-0.2, 0.0)

            def flap(tl, d):
                i, spk, dt = _speaker(ep, ref[0], tl)
                return 1.0 if spk == 'myna' and acts[i][0] in ('joy', 'shock', 'angry') and dt < 0.7 else 0.0

            def wing(tl, d):
                i, spk, dt = _speaker(ep, ref[0], tl)
                return 0.8 * smooth(dt / 0.3) * (1 - smooth((dt - 2.2) / 0.5)) if spk == 'myna' else 0.0
            kw = dict(look=mlook, flap=flap, wing_up=wing, specs=1.0, face=-1)
        elif w == 'chompu':
            kw = dict(face=-1, chew=0.0, look=(0, 0))
        else:
            kw = _human(ep, ref, w, acts, x, xpos, mood, extra)
        kw.update(act.get(w, {}))
        if enter and w in enter:
            i = enter[w]
            a = Actor(w, 'walk' if w != 'myna' else 'sit', at=(1640 if view == 'say' else 1300, y), to=(x, y), scale=sc,
                      move=(lambda i=i: ref[0].line_at[i][1] - 0.2, lambda i=i: ref[0].line_at[i][1] + 1.3), **kw)
        else:
            a = Actor(w, 'stand', at=(x, y), scale=sc, **kw)
        actors.append(a)
    if view == 'board':
        cam = cam or move((CAM_BOARD[0], CAM_BOARD[1], 1.72), CAM_BOARD)
    else:
        cam = cam or move((540, 960, 1.0), (540, 975, 1.035))
    if place == 'platform':
        setkw.setdefault('notice_on', False)
        setkw.setdefault('clock', (9, 12))
        setkw.setdefault('bench', False)
        setkw.setdefault('letterbox', view != 'board')
    snd = []
    for i, off, nm in sfx:
        snd.append((off, nm) if i is None else ((lambda i=i, off=off: max(0.0, ref[0].line_at[i][1] + off)), nm))
    for i, p in (new if panel is not None else []):   # Flippy clacks whenever his letters change
        if p['kind'] == 'flip':
            snd.append((0.1 if i is None else (lambda i=i: max(0.0, ref[0].line_at[i][1] - 0.1)), 'flap'))
    s = ep.shot(name, lines=ids, set=place, cam=cam, actors=actors, music=music, sfx=snd, props_back=list(props) + back,
                props_front=list(front), pre=pre, gap=gap, post=post, dur=dur, **setkw)
    s._slot = ('low', 'center') if view == 'board' else ('top', 'center')
    ref[0] = s
    return s


def more(ep, *a, **kw):
    """A scene for the full-length website version only: the 2:59 copy (ENG_REEL=1) leaves it out."""
    if not engine.REEL:
        return scene(ep, *a, **kw)


def ending(ep, place_tod=None, **kw):
    """The lesson card, then (added by the engine) the school-book card, and the level's closing card if it is the last."""
    return ep.shot('end', set='endcard', cam=fixed(540, 960, 1.0), music='home', sfx=[(0.4, 'ding')], notice_on=False,
                   bench=False, tod=place_tod or ep.tod, dur=None, **kw)
