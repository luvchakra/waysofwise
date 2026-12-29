"""Episode builder for the older levels (Intermediate and Advanced, num11 on).

A story file lists its lines with a mood for each, then its shots; who looks at whom, faces and arms follow from the
moods by themselves (act()), so a new episode is mostly story. Same shape as every Numbers episode: cold open,
cliffhanger, series_intro, three sums (teach -> quiz -> teach), the ending, a heart-to-heart, the end card.

    EP = episode('num11', 'Can You Have Less Than Zero?', nugget=..., nugget_sub=..., books=[...])
    lines(EP, [('a1', 'narrator', 'kind', 'Dadi bought a freezer.'), ('a2', 'babloo', '!excited', 'Look!')])
    scene(EP, 'open', ['a1', 'a2'], who='babloo noor dadi', where='shop', music='playful')
    cliffhanger(EP, ['a3'], who='noor shunya')            # adds the series intro after it
    teach(EP, 't1', ['b1'], [('b1', 0.1, ('numline', dict(lo=-5, hi=5)), '2 - 5')])
    sum_(EP, 1, 'q1', 'question on the card', ['A', 'B', 'C'], 0, pic=[...])
    finish(EP, ['e1', 'e2'], heart='h1', last='z1', who='noor babloo dadi')

Credits (the founder, 2026-12-23: "try and optimize 11 labs credit consumption"): a mood is sent to ElevenLabs only when it
starts with '!' (the tag is charged by the letter); the choices are never read out, one shared line ("Is it A, B, or
C?") is used by every sum of every episode; the Reel copy uses the same lines, no shorter second readings."""
import math
from .engine import Episode, Actor, move, fixed, lerp, smooth, CAST, V, REEL
from .staging import timers, TIN
from .intro import series_intro
from . import figs, quiz as _quiz   # figs registers the 'maths' set and the pictures

PICK = 'Is it A, B, or C?'      # one ElevenLabs line for every sum
EXPR = dict(kind='kind', happy='happy', joy='joy', excited='joy', worried='worried', scared='shock', shock='shock',
            smug='smug', curious='curious', question='curious', thinking='thinking', sure='happy', proud='proud',
            sad='worried', small='worried', angry='angry', surprised='curious', upset='angry', tense='tense', wonder='curious')
ARMS = dict(kind='give', happy='down', joy='cheer', excited='up', worried='shrug', scared='up', shock='up', smug='hips',
            curious='chin', question='shrug', thinking='chin', sure='point_up', proud='hips', sad='down', small='down',
            angry='hips', surprised='up', upset='hips', tense='down', wonder='down')
HEARD = dict(worried='worried', scared='worried', shock='worried', sad='worried', small='kind', tense='worried', angry='worried',
             upset='worried', surprised='curious')   # how the others look while a line in this mood is said
Z_ARMS = dict(joy='up', excited='up', smug='hips', worried='cover', scared='cover', sad='down', small='down', curious='chin',
              thinking='chin', sure='point_up', kind='present', proud='hips', shock='up', surprised='up', angry='hips')
SMILE = dict(joy=1.0, happy=0.9, excited=1.0, proud=0.9, kind=0.7, sure=0.7, smug=0.6, curious=0.3, question=0.3, thinking=0.2,
             wonder=0.5, worried=-0.4, scared=-0.6, sad=-0.6, small=-0.2, shock=-0.4, surprised=0.5, angry=-0.5, tense=-0.3, upset=-0.5)


def episode(id, title, nugget, nugget_sub, books, tod='morning', seed=None, **kw):
    EP = Episode(id=id, title=title, subtitle='The Ways of Numbers', nugget=nugget, nugget_sub=nugget_sub, source='',
                 tod=tod, rain=False, seed=seed or int(id[3:]) + 20, tts='eleven', quotes=books, **kw)
    EP.source_head = 'Find this in your school books'
    EP.syllabus = True
    EP.T, EP.F, *_ = timers(EP)
    return EP


def lines(EP, items):
    """items: (id, speaker, mood, text); '!mood' also sends the mood to the voice."""
    EP.lines([(i, who, (f'[{m[1:]}]' if m.startswith('!') else '') + txt) for i, who, m, txt in items])
    for i, who, m, txt in items:
        EP.L[i]['mood'] = m.lstrip('!')


def _now(EP, ids, tl):
    """The line being said (or said last) tl seconds into the shot that has these lines."""
    cur = None
    for i in ids:
        if i in EP.L and EP.T(i) - 0.15 <= tl:
            cur = i
    return cur or (ids[0] if ids else None)


def _act(EP, ids, me, x, xs, listen='curious', hold=None, hold_arms='hold_up'):
    """Face, arms and eyes of one character from the moods of the lines in the shot."""
    kind = CAST[me].get('kind')

    def cur(tl):
        i = _now(EP, ids, tl)
        l = EP.L.get(i, {})
        return l.get('spk'), l.get('mood', 'kind')

    def look(tl, d):
        who, m = cur(tl)
        if who == me or who == 'narrator' or who not in xs:
            others = [v for k, v in xs.items() if k != me]
            tx = sum(others) / len(others) if others and who == me else x
        else:
            tx = xs[who]
        dx = max(-0.8, min(0.8, (tx - x) / 300))
        dy = -0.35 if who == 'shunya' and me != 'shunya' and 'shunya' in xs else -0.05
        return (dx, dy)

    def expr(tl, d):
        who, m = cur(tl)
        return EXPR.get(m, 'kind') if who in (me, 'narrator') else HEARD.get(m, listen)

    def smile(tl, d):
        who, m = cur(tl)
        return SMILE.get(m, 0.5) if who in (me, 'narrator') else (0.1 if m in HEARD else 0.7)
    out = dict(look=look)
    if kind == 'human':
        out['expr'] = expr
        if hold:
            out['hold'], out['arms'] = hold, hold_arms
        else:
            out['arms'] = lambda tl, d: ARMS.get(cur(tl)[1], 'down') if cur(tl)[0] == me else 'down'
        tx = [v for k, v in xs.items() if k != me]
        mid = sum(tx) / len(tx) if tx else x
        out['turn'] = max(-0.35, min(0.35, (mid - x) / 700))
    elif kind == 'loop':
        out['smile'] = smile
    elif kind == 'zero':
        out['smile'] = smile
        out['arms'] = lambda tl, d: Z_ARMS.get(cur(tl)[1], 'present') if cur(tl)[0] == me else 'down'
    else:
        out['smile'] = smile
        out['brows'] = lambda tl, d: 1 if smile(tl, d) < 0 else 0
        out['tail'] = lambda tl, d: 1 if cur(tl)[0] == me and cur(tl)[1] in ('joy', 'excited', 'proud', 'happy') else 0
        out['paws'] = lambda tl, d: 'up' if cur(tl)[0] == me and cur(tl)[1] in ('joy', 'excited', 'scared') else 'chest'
    return out


SCALE = dict(noor=1.15, babloo=1.12, dadi_n=1.08, gilli=0.95, shunya=1.0, ananta=0.8)
WIDTH = dict(noor=230, babloo=230, dadi_n=260, gilli=190, shunya=200, ananta=330)
NAMES = dict(dadi='dadi_n')


def _cast(who):
    return [NAMES.get(w, w) for w in who.split()]


def places(names, x0=150, x1=880):
    """x of each character, left to right, with room for each one's width."""
    tot = sum(WIDTH[n] for n in names)
    gap = (x1 - x0 - tot) / max(1, len(names))
    x, out = x0 + gap / 2, {}
    for n in names:
        out[n] = x + WIDTH[n] / 2
        x += WIDTH[n] + gap
    return out


def scene(EP, name, ids, who='noor babloo', where='shop', music=None, hold=None, zoom=(1.0, 1.08), listen='curious',
          pre=0.3, post=0.4, sfx=(), jump=None, at=None, props=(), front=(), cam=None, lift=None, **kw):
    """A story shot. who: names left to right. hold: {'dadi': 'cup'}. props: set props behind everyone, front: before
    them. Shunya floats beside the others, Gilli sits on the ground.
    lift: {'gilli': (y, scale)} puts someone up high (a tree, the mela wheel)."""
    post += 0 if REEL else 0.4
    names = _cast(who)
    hold = {NAMES.get(k, k): v for k, v in (hold or {}).items()}
    xs = places(names)
    xs.update({NAMES.get(k, k): v for k, v in (at or {}).items()})
    acts = []
    for n in sorted(names, key=lambda n: n in ('gilli', 'shunya', 'ananta')):
        a = _act(EP, ids, n, xs[n], xs, listen, hold.get(n))
        if jump and NAMES.get(jump, jump) == n:
            a['jump'] = lambda tl, d: 0.18 * abs(math.sin(tl * 6))
        if n == 'shunya':
            acts.append(Actor(n, 'float', at=(xs[n], 1290), scale=1.0, **a))
        elif n == 'ananta':
            acts.append(Actor(n, 'float', at=(xs[n], 1050), scale=SCALE[n], **a))
        elif n == 'gilli':
            y, k = (lift or {}).get(n, (1890, SCALE[n]))
            acts.append(Actor(n, 'sit', at=(xs[n], y), scale=k, **a))
        else:
            acts.append(Actor(n, 'stand', at=(xs[n], 1880), scale=SCALE[n], **a))
    base = dict(shop=dict(set='shop', zeros=1.0, khata_open=1.0, khata_glow=0.4),
                lane=dict(set='lane_n', board_zeros=1.0)).get(where, dict(set=where))
    base = dict(base)
    if where != 'shop':
        base['tod'] = kw.pop('tod', EP.tod)
    if props:
        base['props_back'] = list(props)
    if front:
        base['props_front'] = list(front)
    z0, z1 = zoom
    return EP.shot(name, lines=ids, pre=pre, post=post, music=music, sfx=list(sfx), actors=acts,
                   cam=cam or move((540, 1230, z0), (540, 1290, z1)), **base, **kw)


def cliffhanger(EP, ids, who='noor babloo', where='shop', **kw):
    """The open question with stakes, right before the series intro (docs/rules/series/numbers.md)."""
    kw.setdefault('zoom', (1.04, 1.18))
    last = ids[-1]
    s = scene(EP, 'cliffhanger', ids, who, where, music='tension', post=1.0,
              sfx=[(0.3, 'whoosh'), (lambda: EP.T(last, 0.15, end=True), 'gulp')], **kw)
    series_intro(EP)
    return s


LOW = {1: ((540, 1360),), 2: ((330, 1360), (720, 1360)), 3: ((240, 1360), (510, 1360), (770, 1360))}


def _low(EP, ids, who):
    """The people under a maths picture: small, between the picture and the phone's buttons."""
    names = _cast(who)
    pts = LOW[len(names)]
    xs = {n: p[0] for n, p in zip(names, pts)}
    out = []
    for n in names:
        a = _act(EP, ids, n, xs[n], xs)
        up = lambda tl, d, f=a['look']: (f(tl, d)[0] * 0.5, -0.6)
        a['look'] = up
        if n == 'shunya':
            out.append(Actor(n, 'float', at=(xs[n], 1360), scale=0.85, **a))
        elif n == 'ananta':
            out.append(Actor(n, 'float', at=(xs[n], 1360), scale=0.62, **a))
        elif n == 'gilli':
            out.append(Actor(n, 'sit', at=(xs[n], 1500), scale=0.85, **a))
        else:
            a['arms'] = lambda tl, d, f=a['arms']: 'down' if (f(tl, d) if callable(f) else f) in ('up', 'cheer', 'point_up') else (f(tl, d) if callable(f) else f)
            out.append(Actor(n, 'stand', at=(xs[n], 1660), scale=0.66, **a))
    return out


def teach(EP, name, ids, steps, who='shunya', music='playful', pre=0.3, post=0.5, **kw):
    """A maths picture explained. steps: [(line id, share of the line 0..1, (figure, {params}) or None, 'working' or
    None)]: at that moment the picture and/or the line of working change. A figure keeps drawing its newest part."""
    def at_(st):
        if isinstance(st[0], (int, float)):   # a picture show without a voice: plain seconds
            return float(st[0])
        return EP.F(st[0], st[1]) if st[0] else 0.0

    def state(tl):
        f = n = None
        tf = tn = 0.0
        prev = None
        for st in steps:
            t = at_(st)
            if t > 1e8 or (t > tl and f is not None):
                continue
            if t > tl:
                continue
            if st[2] is not None:
                prev, f, tf = f, st[2], t
            if st[3] is not None:
                n, tn = st[3], t
        return f, tf, n, tn, prev

    def fig(tl, d):
        return state(tl)[0]

    def fig_k(tl, d):
        f, tf = state(tl)[:2]
        return (tl - tf) / (1.3 * (f[1].get('slow', 1.0) if f else 1.0))

    def fig_a(tl, d):
        f, tf, _, _, prev = state(tl)
        return 1.0 if prev and f and prev[0] == f[0] else smooth((tl - tf) / 0.4)

    def number(tl, d):
        return state(tl)[2] or ''

    def number_k(tl, d):
        return smooth((tl - state(tl)[3]) / 0.4)
    post += 0 if REEL else 1.1   # on the website a picture stays a moment longer, so it can be looked at (costs nothing)
    sfx = [((lambda st=st: at_(st)), 'ding' if st[3] and st is steps[-1] else 'pop') for st in steps]
    kw.setdefault('tod', 'morning')   # no night tint over the picture
    return EP.shot(name, lines=ids, pre=pre, post=post, music=music, set='maths', sub='top', sfx=sfx, fig=fig, fig_k=fig_k,
                   fig_a=fig_a, number=number, number_k=number_k, cam=fixed(540, 960, 1.0), actors=_low(EP, ids, who), **kw)


def sum_(EP, n, line, q, opts, ans, pic=(), who='shunya', reel=True):
    """One sum for the children: the narrator reads it, "Is it A, B, or C?", 10 s to answer, the right choice.
    n is only for reading the story: the sums number themselves in order, also in the Reel copy, which leaves out the
    ones with reel=False."""
    if REEL and not reel:
        return None
    n = 1 + sum(1 for s in EP.shots if getattr(s, 'quiz', None))
    pid = f'pick{n}'
    if pid not in EP.L:
        lines(EP, [(pid, 'narrator', 'curious', PICK)])
    acts = [Actor('shunya', 'float', at=(540, 1330), scale=0.75, smile=0.7, arms='present', look=(0, -0.8)),
            Actor('gilli', 'sit', at=(790, 1420), scale=0.75, look=(-0.5, -0.8), smile=0.6)]
    return _quiz.quiz(EP, n, line, q, opts, ans, pic=pic, actors=acts, choices=pid)


def finish(EP, ids, heart, last, who='noor babloo dadi', where='shop', end_props=(), reel_end=True, heart_who=None, **kw):
    """The ending, the narrator's heart-to-heart and the end card."""
    if ids:
        scene(EP, 'ending', ids, who, where, music='finale', post=0.6, reel=reel_end, listen='happy', **kw)
    hw = _cast(heart_who or 'noor babloo')
    xs = places(hw, 180, 860)
    acts = []
    for i, n in enumerate(hw):
        c = dict(look=(0.0, 0.1), smile=0.9) if n in ('gilli', 'shunya', 'ananta') else \
            dict(expr='kind', look=(0.0, 0.15), turn=0.05, arms='wave' if i % 2 == 0 else 'down', wave=0.5)
        acts.append(Actor(n, {'gilli': 'sit', 'shunya': 'float', 'ananta': 'float'}.get(n, 'stand'),
                          at=(xs[n], {'shunya': 1290, 'ananta': 1050}.get(n, 1880)),
                          scale=SCALE[n], **c))
    EP.shot('heart', lines=[heart], pre=0.4, post=0.9, music='wise', set='lane_n', tod=kw.get('tod', EP.tod), board_zeros=1.0,
            cam=move((540, 1230, 1.0), (540, 1190, 1.05)), actors=acts)
    EP.shot('end', lines=[last], pre=0.8, post=3.0, set='lane_n', tod='sunset', board_zeros=1.0, slate='', music='wise',
            cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
            actors=[Actor('shunya', 'float', at=(540, 1420), scale=1.1, smile=0.9, arms='wave', wave=0.4, look=(0, 0.3)),
                    Actor('gilli', 'sit', at=(1000, 1150), scale=0.8, look=(-0.8, 0.3), smile=0.9)])
