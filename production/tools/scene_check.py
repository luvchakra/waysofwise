#!/usr/bin/env python3
"""Scene check for the cairo series (eng, mon, num, sci, science/wos, whisker): characters inside the safe zones,
and nobody hiding a prop that the dialogue is talking about. Rules: production/safe-zones.json "key_content",
checked by scene_guard.py (the same check the Computers / Blockpur renderer runs).

The founder 2026-12-19: "ensure [the Instagram safe zones] rule is followed for every new video on the website" and
"the characters are sometimes covering the key props being mentioned in dialogues".

How it looks at a frame: every sampled moment (each 0.75 s of each shot), each character and each prop of the shot
(props_back / props_front) is drawn on its own empty layer through the shot's camera, so it has a full mask even
where something stands in front of it. Items are listed in the order the set draws them (props_back, characters,
front=True characters, props_front) and handed to scene_guard.check. A prop is a key prop in a shot when a word of
its name is said in that shot (a 'jar' prop while someone says "the jar"). Characters walking (to=, during move=)
are skipped while they move, and so are sets that don't draw the shot's characters (close-ups, title cards).

Usage (from anywhere):
  python3 production/tools/scene_check.py <series> <story.py> [...]     # real voice timings (run after voicing)
  python3 production/tools/scene_check.py --estimate <series> [story.py ...]   # no voices: timings guessed from text
  python3 production/tools/scene_check.py --estimate all       # every story of every series
  git diff --name-only A B | python3 production/tools/scene_check.py --estimate changed   # (the pull request check) every
                                                               # story of the series those files can change
  python3 make.py <story> scene                                 # in a series framework; reel/video/part run it first
Exit 1 when an episode has a problem and its id is not in scene_baseline.json (episodes that were already made
before this check; they are reported but don't fail, so a re-render of an old episode is not blocked).
"""
import contextlib, glob, importlib, importlib.util, io, json, multiprocessing, os, re, sys

PROD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PROD, 'tools'))
import scene_guard  # noqa: E402

SERIES = {
    'eng': ('eng/framework', 'eng'),
    'mon': ('mon/framework', 'mon'),
    'num': ('num/framework', 'num'),
    'sci': ('sci/framework', 'sci'),
    'science': ('science/framework', 'wos'),
    'whisker': ('whisker/framework', 'whisker'),
}
STEP = 0.75
DS = scene_guard.DS
BASELINE = os.path.join(PROD, 'tools', 'scene_baseline.json')
STOP = {'the', 'and', 'big', 'small', 'top', 'side', 'back', 'front', 'left', 'right', 'open', 'old', 'new'}


def _words(text):
    return {w.rstrip('s') for w in re.findall(r'[a-z]+', text.lower()) if len(w) >= 3}


def _fake_voices(E):
    """--estimate: no TTS. Each line lasts about as long as it takes to say (0.065 s a letter, at least 0.8 s)."""
    import numpy as np
    v = E.voices

    def synth(text, voice, *a, **k):
        return None, max(0.8, 0.065 * len(v.strip_moods(text)) if hasattr(v, 'strip_moods') else 0.065 * len(text))
    v.synth = synth
    v.envelope = lambda path, fps, *a, **k: np.zeros(1)
    for name in ('synth',):
        if hasattr(E, name):
            setattr(E, name, synth)


def _layer(E, s, tl, draw):
    """Draws one thing through the shot's camera on an empty 1/DS-size layer; returns its alpha as a PIL 'L' image."""
    import cairo
    from PIL import Image
    import numpy as np
    w, h = E.W // DS, E.H // DS
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    ctx = cairo.Context(surf)
    ctx.scale(1 / DS, 1 / DS)
    cx, cy, z = s.cam.at(tl, s.dur)
    ctx.translate(E.W / 2, E.H / 2)
    ctx.scale(z, z)
    ctx.translate(-cx, -cy)
    draw(ctx)
    surf.flush()
    a = np.ndarray((h, w, 4), np.uint8, surf.get_data())[..., 3].copy()
    return Image.fromarray(a, 'L') if a.any() else None


def _draws_actors(E, ep, s):
    """Whether the shot's set draws its characters at all (a close-up or a card may ignore them)."""
    import cairo
    import numpy as np
    tl = s.dur * 0.5

    def scene(actors):
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, E.W // DS, E.H // DS)
        ctx = cairo.Context(surf)
        ctx.scale(1 / DS, 1 / DS)
        cx, cy, z = s.cam.at(tl, s.dur)
        ctx.translate(E.W / 2, E.H / 2)
        ctx.scale(z, z)
        ctx.translate(-cx, -cy)
        keep = s.actors
        if not actors:
            s.actors = []
        try:
            E.draw_set(ctx, ep, s, tl, s.start + tl)
        finally:
            s.actors = keep
        surf.flush()
        return np.ndarray((surf.get_height(), surf.get_width(), 4), np.uint8, surf.get_data()).astype(np.int16)
    try:
        return bool((np.abs(scene(True) - scene(False)).max(axis=2) > 24).any())
    except Exception:
        return True


def _moving(a, tl, d):
    if not getattr(a, 'to', None):
        return False
    mv = tuple((m() if callable(m) else m) for m in a.move) if a.move else (0, d)
    return mv[0] - 0.1 <= tl <= mv[1] + 0.1


def _props(E, s, tl, key):
    V = E.V
    return V(s.setkw.get(key, ()), tl, s.dur) or ()


def check_episode(E, ep):
    """[(shot, t, rule, name, detail)] for one built episode."""
    out = []
    for s in ep.shots:
        if not s.actors or s.dur < 0.3 or not _draws_actors(E, ep, s):
            continue
        said = set()
        for lid, _ in getattr(s, 'line_at', ()):
            said |= _words(ep.L[lid]['text'])
        t, times = 0.2, []
        while t < s.dur - 0.1:
            times.append(t)
            t += STEP
        for tl in times:
            tg = s.start + tl
            items = []

            def add_props(key):
                for it in _props(E, s, tl, key):
                    name = it[0]
                    nw = {w.rstrip('s') for w in re.split(r'[_\W]+', name.lower()) if len(w) >= 3} - STOP
                    if not (nw & said):
                        continue   # only props the dialogue talks about are key props
                    m = _layer(E, s, tl, lambda c, it=it: E.draw_props(c, [it], tl, tg, s.dur))
                    if m is not None:
                        items.append(dict(kind='prop', name=name, box=(0, 0, E.W, E.H), mask=m))
            add_props('props_back')
            acts = ([a for a in s.actors if not getattr(a, 'kw', {}).get('front')] +
                    [a for a in s.actors if getattr(a, 'kw', {}).get('front')])   # story-made actors (Walker) have no kw
            for a in acts:
                m = _layer(E, s, tl, lambda c, a=a: a.draw(c, tl, tg, s.dur, ep))
                if m is None:
                    continue
                items.append(dict(kind='actor', name=getattr(a, 'char', type(a).__name__.lower()), box=(0, 0, E.W, E.H), mask=m,
                                  alpha=0.0 if _moving(a, tl, s.dur) else 1.0))
            add_props('props_front')
            for rule, name, detail in scene_guard.check(items, E.W, E.H):
                out.append((s.name, s.start + tl, rule, name, detail))
    return out


def summary(problems, limit=12):
    """One line per (shot, rule, name): first time and how many samples."""
    seen = {}
    for shot, t, rule, name, detail in problems:
        k = (shot, rule, name)
        if k not in seen:
            seen[k] = [t, 0, detail]
        seen[k][1] += 1
    lines = [f'    {shot}: {name} {rule} at {t:.1f}s ({n}x): {d}' for (shot, rule, name), (t, n, d) in seen.items()]
    return lines[:limit] + ([f'    ... and {len(lines) - limit} more'] if len(lines) > limit else [])


def guard(ep, label=''):
    """Called by every cairo series' make.py before it renders a video (reel / video / part) or for 'scene'.
    Prints the problems; exits 1 for an episode not in scene_baseline.json."""
    E = sys.modules[type(ep).__module__]
    base = set(json.load(open(BASELINE))) if os.path.exists(BASELINE) else set()
    try:
        probs = check_episode(E, ep)
    except Exception as e:   # an old episode's own story classes (Walker, Seq, When...) the check doesn't know
        if ep.id not in base:
            raise
        print(f'scene check {ep.id}: could not check ({type(e).__name__}: {e}); made before this check, not failing')
        return 0
    if not probs:
        print(f'scene check {ep.id}: ok (characters inside the safe zones, key props clear)')
        return 0
    print(f'scene check {ep.id}: {len(probs)} problem samples (production/tools/scene_check.py)')
    print('\n'.join(summary(probs, 40)))
    if ep.id in base:
        print(f'scene check {ep.id}: made before this check (scene_baseline.json), so not failing the render')
        return 0
    sys.exit(f'scene check {ep.id}: FAILED. Move characters inside the safe zones (x {scene_guard.RULES["x0"]:.0%}-'
             f'{scene_guard.RULES["x1"]:.0%}, faces above {scene_guard.RULES["face_y1"]:.0%}) and keep them off the props '
             f'the lines talk about. Rules: production/safe-zones.json key_content.')


def affected(files):
    """The series whose result these changed files can alter. A series reads its own folder and the shared files under
    production/ (safe-zones.json, hindi/, tools/scene_*.py), so any change under production/ or fonts/ that isn't inside one
    series' folder means every series; so does a change of the workflow. Other folders are the website: no series."""
    own = {f'production/{rel.split("/")[0]}/': n for n, (rel, _) in SERIES.items()}
    out = set()
    for f in files:
        n = next((n for d, n in own.items() if f.startswith(d)), None)
        if n:
            out.add(n)
        elif f.startswith(('production/', 'fonts/')) or f == '.github/workflows/caption-guard.yml':
            return list(SERIES)
    return [n for n in SERIES if n in out]


def check_story(E, base, path):
    """(id or None, problem samples, failed) for one story; prints its result."""
    path = os.path.abspath(path)
    spec = importlib.util.spec_from_file_location('story_' + os.path.basename(path)[:-3], path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except Exception as e:
        if 'EP.lines(' in open(path, encoding='utf-8').read():
            print(f'  {os.path.basename(path)}: could not load: {type(e).__name__}: {e}')
        return None, 0, False
    ep = getattr(mod, 'EP', None)
    if ep is None or not getattr(ep, 'L', None):
        return None, 0, False
    try:
        ep = ep.build()
    except Exception as e:
        print(f'  {ep.id}: could not build: {type(e).__name__}: {e}')
        return None, 0, False
    probs = check_episode(E, ep)
    if not probs:
        print(f'  ok   {ep.id}')
        return ep.id, 0, False
    old = ep.id in base
    print(f'  {"old " if old else "FAIL"} {ep.id}: {len(probs)} problem samples' + (' (made before this check: not failing)' if old else ''))
    if not old:
        print('\n'.join(summary(probs, 40)))
    return ep.id, len(probs), not old


def _in_worker(path):
    """One story in a process of its own; what it printed comes back too, so the log keeps its order."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        result = check_story(*_SHARED, path)
    return result, out.getvalue()


def run_series(series, stories, estimate):
    global _SHARED
    rel, pkg = SERIES[series]
    root = os.path.join(PROD, rel)
    stories = [os.path.abspath(x) for x in stories]
    sys.path.insert(0, root)
    os.chdir(root)
    E = importlib.import_module(pkg + '.engine')
    if estimate:
        _fake_voices(E)
    _SHARED = E, set(json.load(open(BASELINE))) if os.path.exists(BASELINE) else set()
    report, fails = {}, 0
    # One story per core, each forked from this process, so the engine loads once and a story can't change the shared
    # characters for the ones after it (some Whisker stories do), as in a render.
    with multiprocessing.get_context('fork').Pool(min(os.cpu_count() or 1, max(1, len(stories))), maxtasksperchild=1) as pool:
        results = pool.imap(_in_worker, stories, chunksize=1)
        for _ in stories:
            # an exception in a story ends the check here, and so does a story whose process died (it never answers)
            (eid, n, failed), text = results.next(timeout=300)
            print(text, end='', flush=True)
            if eid is not None:
                report[eid] = n
                fails += failed
    return fails, report


def main(argv):
    estimate = '--estimate' in argv
    argv = [a for a in argv if a != '--estimate']
    out_json = None
    if '--json' in argv:
        i = argv.index('--json')
        out_json = argv[i + 1]
        del argv[i:i + 2]
    if not argv:
        print(__doc__)
        return 2
    series, stories = argv[0], argv[1:]
    if series in ('all', 'changed'):   # each series in its own process (their packages don't mix)
        import subprocess
        names = list(SERIES) if series == 'all' else affected(sys.stdin.read().split('\n'))
        print('series to check: ' + (', '.join(names) or 'none, no file changed that a story is drawn from'), flush=True)
        bad = 0
        for n in names:
            r = subprocess.run([sys.executable, os.path.abspath(__file__), *(['--estimate'] if estimate else []), n])
            print(f'{"ok  " if r.returncode == 0 else "FAIL"} {n}')
            bad += r.returncode != 0
        return 1 if bad else 0
    if series not in SERIES:
        print(f'unknown series {series}; known: {", ".join(SERIES)}')
        return 2
    if not stories:
        stories = sorted(glob.glob(os.path.join(PROD, SERIES[series][0], 'stories', '*.py')))
    if not stories:
        print(f'{series}: no stories found')
        return 1
    fails, report = run_series(series, stories, estimate)
    if out_json:
        json.dump(report, open(out_json, 'w'), indent=1)
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
