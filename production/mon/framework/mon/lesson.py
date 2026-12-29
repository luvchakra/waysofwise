"""Episode builder for Intermediate and Advanced (mon11 on), from the Numbers kit's num/lesson.py.

A story file lists its lines with a mood for each, then its shots; who looks at whom, faces and arms follow from the
moods by themselves, so a new episode is mostly story. Same shape as every Money episode: cold open, cliffhanger,
series_intro, Paise ki Paheli, the gullak wakes, Chavanni's boards, the twist, heart to heart, Money Words, Try it at
home, the end card.

    EP = episode('mon11', 'title', nugget=..., nugget_sub=..., books=[...])
    lines(EP, [('a1', 'narrator', 'kind', 'Nani had a trunk.'), ('a2', 'monty', '!excited', 'Look!')])
    scene(EP, 'open', ['a1', 'a2'], who='ira monty', where='room', music='playful')
    cliffhanger(EP, ['a3'], who='monty ira')                 # adds the series intro after it
    paheli(EP, 'i1', ['four', 'short', 'lines', 'here'])
    wakes(EP, 'c1')                                          # the gullak rattles, Chavanni rolls out, sikka uchhalo
    teach(EP, 't1', ['c2'], [('c2', 0.1, ('row', dict(items=[...])), '2 + 3 = 5')])
    finish(EP, heart='h1', words=('w1', [('WORD', 'meaning')] * 3), tryit='t1', last='z1')

Credits (the founder, 2026-12-23: "try and optimize 11 labs credit consumption"): a mood is sent to ElevenLabs only when it
starts with '!' (the tag is charged by the letter); the rattle, "sikka uchhalo" and the sign-off are the recordings
every episode shares."""
import math
from .engine import Episode, Actor, move, fixed, smooth, CAST, REEL
from . import staging as S
from .intro import series_intro
from . import figs, town   # they register the 'board', road, toyshop, park and shopfront sets, icons and props

RATTLE = "[curious]Up on the shelf, Nani's old clay gullak began to rattle. Ting. Ting. Ting."
UCHHALO = "[proud]Ab main chalti nahi... par sab jaanti hoon! Chalo, sikka uchhalo!"
SIGNOFF = "[kind]Count it, save it, grow it. This was The Ways of Money."
EXPR = dict(kind='kind', happy='happy', joy='joy', excited='joy', worried='worried', scared='shock', shock='shock',
            smug='smug', curious='curious', question='curious', thinking='thinking', sure='happy', proud='proud',
            sad='worried', small='worried', angry='angry', surprised='curious', upset='angry', tense='tense', wonder='curious')
ARMS = dict(kind='give', happy='down', joy='cheer', excited='both_up', worried='shrug', scared='both_up', shock='both_up',
            smug='hips', curious='chin', question='shrug', thinking='chin', sure='point_up', proud='hips', sad='down',
            small='down', angry='hips', surprised='both_up', upset='hips', tense='down', wonder='down')
HEARD = dict(worried='worried', scared='worried', shock='worried', sad='worried', small='kind', tense='worried',
             angry='worried', upset='worried', surprised='curious')   # how the others look while such a line is said
Z_ARMS = dict(joy='up', excited='up', smug='hips', worried='cover', scared='cover', sad='down', small='down', curious='chin',
              thinking='chin', sure='point_up', kind='present', proud='hips', shock='up', surprised='up', angry='hips',
              happy='present', question='shrug', wonder='present')
SMILE = dict(joy=1.0, happy=0.9, excited=1.0, proud=0.9, kind=0.7, sure=0.7, smug=0.6, curious=0.3, question=0.3, thinking=0.2,
             wonder=0.5, worried=-0.4, scared=-0.6, sad=-0.6, small=-0.2, shock=-0.4, surprised=0.5, angry=-0.5, tense=-0.3, upset=-0.5)


def episode(id, title, nugget, nugget_sub, books, tod='morning', **kw):
    EP = Episode(id=id, title=title, subtitle='The Ways of Money', nugget=nugget, nugget_sub=nugget_sub, source='',
                 tod=tod, rain=False, seed=int(id[3:]) + 30, tts='eleven', quotes=books, **kw)
    EP.source_head = 'Find this in your school books'
    EP.syllabus = True
    EP.sub_y = 850   # above Ira's head on the end card, three lines too
    EP.T, EP.F, _, _, EP.when = S.timers(EP)
    return EP


def lines(EP, items):
    """items: (id, speaker, mood, text); '!mood' also sends the mood to the voice."""
    EP.lines([(i, who, (f'[{m[1:]}]' if m.startswith('!') else '') + txt) for i, who, m, txt in items])
    for i, who, m, txt in items:
        EP.L[i]['mood'] = m.lstrip('!')


def _now(EP, ids, tl):
    cur = None
    for i in ids:
        if i in EP.L and EP.T(i) - 0.15 <= tl:
            cur = i
    return cur or (ids[0] if ids else None)


def _act(EP, ids, me, x, xs, listen='curious', hold=None, hold_arms='hold_up'):
    """Face, arms and eyes of one character from the moods of the lines in the shot."""
    kind = CAST[me].get('kind')

    def cur(tl):
        l = EP.L.get(_now(EP, ids, tl), {})
        return l.get('spk'), l.get('mood', 'kind')

    def look(tl, d):
        who, m = cur(tl)
        if who == me or who == 'narrator' or who not in xs:
            others = [v for k, v in xs.items() if k != me]
            tx = sum(others) / len(others) if others and who == me else x
        else:
            tx = xs[who]
        dx = max(-0.8, min(0.8, (tx - x) / 300))
        dy = {'chavanni': -0.5, 'shunya': -0.4, 'dheeru': 0.35}.get(who, -0.05) if who != me and who in xs else 0.0
        return (dx, dy if me != 'chavanni' else 0.4)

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
            out['hold'], out['arms'] = hold, ('down' if hold in ('diary', 'bag') else hold_arms)
        else:
            out['arms'] = lambda tl, d: ARMS.get(cur(tl)[1], 'down') if cur(tl)[0] == me else 'down'
        tx = [v for k, v in xs.items() if k != me]
        mid = sum(tx) / len(tx) if tx else x
        out['turn'] = max(-0.35, min(0.35, (mid - x) / 700))
    elif kind in ('coin', 'zero'):
        out['smile'] = smile
        out['arms'] = lambda tl, d: Z_ARMS.get(cur(tl)[1], 'present') if cur(tl)[0] == me else 'hips'
    else:   # Dheeru
        out['smile'], out['out'], out['lids'] = smile, 1.0, 0.35
    return out


SCALE = dict(ira=1.12, monty=1.12, mumma=1.05, papa=1.0, kulfi=1.0, gopal=1.0, weaver=1.02, cobbler=1.0, potter=1.0, farmer=1.0,
             cowman=1.0, chavanni=0.8, shunya=0.85, dheeru=0.62)
WIDTH = dict(chavanni=210, shunya=200, dheeru=190, mumma=250, papa=250, kulfi=250, gopal=260, weaver=250, cobbler=250, potter=250,
             farmer=250, cowman=250)
for _n in ('weaver', 'cobbler', 'potter', 'farmer', 'cowman'):   # neighbours who never speak
    CAST.setdefault(_n, dict(pal=None, kind='human', voice='narrator', size=1.0, sub='#fff3dc'))


def places(names, x0=150, x1=880):
    """x of each character, left to right, with room for each one's width."""
    w = {n: WIDTH.get(n, 220) for n in names}
    gap = (x1 - x0 - sum(w.values())) / max(1, len(names))
    x, out = x0 + gap / 2, {}
    for n in names:
        out[n] = x + w[n] / 2
        x += w[n] + gap
    return out


WHERE = dict(room=dict(set='room'), haat=dict(set='haat'), kitchen=dict(set='kitchen', tiffins=0, slate_y=900), bank=dict(set='bharosa', sign_up=190),
             counter=dict(set='bharosa', inside=True, sign_up=190), road=dict(set='road'), toyshop=dict(set='toyshop'),
             park=dict(set='park'), shopfront=dict(set='shopfront'))


def scene(EP, name, ids, who='ira monty', where='room', music=None, hold=None, zoom=(1.0, 1.06), listen='curious',
          pre=0.3, post=0.4, sfx=(), jump=None, at=None, props=(), front=(), cam=None, tod=None, arms=None, **kw):
    """A story shot. who: names left to right. hold: {'ira': 'phone'}. props: set props behind everyone, front: before
    them. In the room Chavanni sits on the shelf and Dheeru on his tulsi pot; anywhere else they float and sit with
    the others. A shot of only Chavanni or only Dheeru in the room is a close-up."""
    post += 0 if REEL else 0.35
    names, hold = who.split(), hold or {}
    room = where == 'room'
    fixed_ = [n for n in names if room and n in ('chavanni', 'dheeru')]
    walkers = [n for n in names if n not in fixed_]
    xs = places(walkers, 130, 700 if 'dheeru' in fixed_ else 880) if walkers else {}
    if 'chavanni' in fixed_:
        xs['chavanni'] = S.SHELF_C[0]
    if 'dheeru' in fixed_:
        xs['dheeru'] = S.DHEERU_AT[0]
    xs.update(at or {})
    acts = []
    for n in sorted(names, key=lambda n: n in ('chavanni', 'shunya', 'dheeru')):
        a = _act(EP, ids, n, xs[n], xs, listen, hold.get(n))
        if arms and n in arms:
            a['arms'] = arms[n]
        if jump == n:
            a['jump'] = lambda tl, d: 0.18 * abs(math.sin(tl * 6))
        if n == 'chavanni':
            acts.append(Actor(n, 'float', at=S.SHELF_C if room else (xs[n], 1300), scale=0.9 if room else SCALE[n], glow=0.0 if room else 0.35, **a))
        elif n == 'shunya':
            acts.append(Actor(n, 'float', at=(xs[n], 1260), scale=SCALE[n], **a))
        elif n == 'dheeru':
            acts.append(Actor(n, 'sit', at=S.DHEERU_AT if room else (xs[n], 1880), scale=0.6 if room else SCALE[n], face=-1, **a))
        else:
            acts.append(Actor(n, 'stand', at=(xs[n], 1880), scale=SCALE[n], **a))
    base = dict(WHERE.get(where) or dict(set=where))
    if tod:
        base.update(balcony_tod=tod) if room else base.update(sky_tod=tod)
    if props:
        base['props_back'] = list(props)
    if front:
        base['props_front'] = list(front)
    base.update(kw)
    if cam is None:
        if room and names == ['chavanni']:
            cam = move(S.ON_SHELF, (450, 1020, 1.75))
        elif room and names == ['dheeru']:
            cam = move(S.DHEERU_CAM, (820, 1400, 2.4))
        else:
            cam = move((540, 1230, zoom[0]), (540, 1280, zoom[1]))
    return EP.shot(name, lines=ids, pre=pre, post=post, music=music, sfx=list(sfx), actors=acts, cam=cam, **base)


def cliffhanger(EP, ids, who='monty ira', where='room', **kw):
    """The open question with stakes, right before the series intro."""
    kw.setdefault('zoom', (1.04, 1.18))
    last = ids[-1]
    s = scene(EP, 'cliffhanger', ids, who, where, music='tension', post=0.9,
              sfx=[(0.3, 'whoosh'), (lambda: EP.T(last, 0.1, end=True), 'gulp')], **kw)
    series_intro(EP)
    return s


def paheli(EP, lid, lines4, reel=True):
    """The riddle on the fridge board. reel=False: a long episode leaves it out of the Reel copy (its answer is in wakes)."""
    s = S.paheli_shot(EP, lid, lines4, EP.T)
    s.reel = reel
    return s


def wakes(EP, c_lid, reel=False):
    """The gullak rattles, Chavanni rolls out with her first line, then 'sikka uchhalo' (left out of the Reel copy)."""
    EP.lines([('rattle_', 'narrator', RATTLE), ('uchhalo_', 'chavanni', UCHHALO)])
    n = len(EP.shots)
    S.gullak_wakes(EP, 'rattle_', c_lid, EP.T, EP.F)
    S.uchhalo_shot(EP, 'uchhalo_', EP.T, EP.F, EP.when)
    for s in EP.shots[n:]:
        s.reel = reel


LOW = {1: (540,), 2: (330, 720), 3: (240, 510, 770)}


def _low(EP, ids, who):
    """The people under a money picture: small, between the picture and the phone's buttons."""
    names = who.split()
    xs = dict(zip(names, LOW[len(names)]))
    out = []
    for n in names:
        a = _act(EP, ids, n, xs[n], xs)
        a['look'] = lambda tl, d, f=a['look']: (f(tl, d)[0] * 0.5, -0.6)
        if n in ('chavanni', 'shunya'):
            out.append(Actor(n, 'float', at=(xs[n], 1330), scale=0.72, glow=0.3, **a) if n == 'chavanni' else
                       Actor(n, 'float', at=(xs[n], 1300), scale=0.72, **a))
        elif n == 'dheeru':
            out.append(Actor(n, 'sit', at=(xs[n], 1470), scale=0.6, face=-1 if xs[n] > 500 else 1, **a))
        else:
            f = a['arms']
            a['arms'] = lambda tl, d, f=f: {'both_up': 'shrug', 'cheer': 'hips', 'point_up': 'hips'}.get(f(tl, d), f(tl, d))
            out.append(Actor(n, 'stand', at=(xs[n], 1680), scale={'mumma': 0.6, 'papa': 0.57, 'gopal': 0.57, 'kulfi': 0.57}.get(n, 0.66), **a))
    return out


def teach(EP, name, ids, steps, who='chavanni monty', music=None, pre=0.3, post=0.4, **kw):
    """A money picture explained. steps: [(line id, share of the line 0..1 or a word in it, (figure, {params}) or None,
    'working' or None[, seconds to draw])]: at that moment the picture and/or the line of working change."""
    def at_(st):
        if isinstance(st[1], str):
            assert st[1].lower() in EP.L[st[0]]['text'].lower(), (EP.id, name, st[0], st[1])
            return S.said_at(EP, EP.T, st[0], st[1]) - 0.15
        return EP.F(st[0], st[1])

    def state(tl):
        f = n = prev = None
        tf = tn = 0.0
        sp = 1.3
        for st in steps:
            t = at_(st)
            if t > 1e8 or t > tl and f is not None:
                continue
            if t > tl:
                continue
            if st[2] is not None:
                prev, f, tf = f, st[2], t
                sp = st[4] if len(st) > 4 else 1.3
            if st[3] is not None:
                n, tn = st[3], t
        return f, tf, n, tn, prev, sp

    def fig_a(tl, d):
        f, tf, _, _, prev, _ = state(tl)
        return 1.0 if prev and f and prev[0] == f[0] else smooth((tl - tf) / 0.4)
    post += 0 if REEL else 0.9   # on the website a picture stays a moment longer, so it can be looked at (costs nothing)
    sfx = [((lambda st=st: at_(st)), 'ting' if st[3] and st is steps[-1] else 'pop') for st in steps]
    return EP.shot(name, lines=ids, pre=pre, post=post, music=music, set='board', sub='top', sfx=sfx,
                   fig=lambda tl, d: state(tl)[0], fig_k=lambda tl, d: (tl - state(tl)[1]) / state(tl)[5], fig_a=fig_a,
                   number=lambda tl, d: state(tl)[2] or '', number_k=lambda tl, d: smooth((tl - state(tl)[3]) / 0.4),
                   cam=fixed(540, 960, 1.0), actors=_low(EP, ids, who), **kw)


def finish(EP, heart, words, tryit, last, who='chavanni ira monty', where='room', hold=None, heart_hold=None, tod='sunset', reel_heart=False, props=(), **room):
    """Heart to heart, Money Words, Try it at home, the end card. room: extra settings for the room set."""
    EP.lines([('signoff_', 'chavanni', SIGNOFF)])
    EP.L['signoff_']['mood'] = 'kind'
    scene(EP, 'heart', [heart], who, where, music='wise', tod=tod, listen='kind', hold=heart_hold, post=0.6, reel=reel_heart,
          arms={n: 'down' for n in who.split() if n not in ('chavanni', 'dheeru', 'shunya')}, props=props, **room)
    w = S.words_shot(EP, words[0], words[1], EP.T, EP.when)
    w.reel = False
    scene(EP, 'try', [tryit], 'chavanni ira monty', 'room', fade=True, hold=hold or {'ira': 'marker'}, listen='joy', reel=False, post=0.6, **room)
    return S.end_shot(EP, [last, 'signoff_'])
