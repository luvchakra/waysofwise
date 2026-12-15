#!/usr/bin/env python3
"""Caption guard: fails when a burned-in caption would leave the safe text area (production/safe-zones.json).

Checks every spoken line of every story in every cairo-based series framework, without voicing or rendering:
each line is split into caption pages the way the engine draws them, each page is laid out in every caption slot,
and the check fails if a page needs more than rules.max_lines lines, goes below rules.min_font_px, or its box
(backing plate included) leaves text_area / tall_phone. A caption that spills below text_area.y1 lands in the
bottom band where Reels/Shorts and our own web player put the title and description (the bug this guards against:
English S1E1, a 7-line caption over the player's episode title, 2026-12-15).

Usage:  python3 production/tools/caption_guard.py            # every framework, every story
        python3 production/tools/caption_guard.py eng sci    # some frameworks
        python3 production/tools/caption_guard.py --story production/eng/framework/stories/eng01.py
Exit 1 on any problem. Also run by .github/workflows/caption-guard.yml on every pull request that touches production/.
Each engine also refuses to draw a caption outside the area at render time (safezone.assert_inside).
"""
import glob, importlib, importlib.util, json, os, subprocess, sys

PROD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# name -> (framework root, engine package). Add every new cairo-based series here (the check fails on an unknown one).
FRAMEWORKS = {
    'eng': ('eng/framework', 'eng'),
    'num': ('num/framework', 'num'),
    'sci': ('sci/framework', 'sci'),
    'science': ('science/framework', 'wos'),
}


def check_framework(root, pkg, stories):
    """Runs inside a child process (each framework's package and stories import cleanly on their own)."""
    sys.path.insert(0, root)
    os.chdir(root)
    eng = importlib.import_module(pkg + '.engine')
    sz = eng.safezone
    import cairo
    ctx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8))
    pages_of = getattr(eng, 'caption_pages', None)
    if pages_of is None:
        print(f'{pkg}: engine has no caption_pages(): long lines are not split into pages')
        return 1
    ml, lo = sz.RULES.get('max_lines', 2), sz.RULES.get('min_font_px', 44)
    bad = 0
    for path in stories:
        spec = importlib.util.spec_from_file_location('story_' + os.path.basename(path)[:-3], path)
        mod = importlib.util.module_from_spec(spec)
        try:
            spec.loader.exec_module(mod)
        except Exception as e:
            if 'EP.lines(' in open(path, encoding='utf-8').read():   # an episode that can't be read is a failure
                print(f'  {os.path.relpath(path, PROD)}: could not load: {type(e).__name__}: {e}')
                bad += 1
            continue   # a helper module in stories/ rather than an episode
        ep = getattr(mod, 'EP', None)
        if ep is None or not getattr(ep, 'L', None):
            continue
        for lid, l in ep.L.items():
            for page in pages_of(l['text'], l['spk']):
                size, lines = eng.caption_fit(ctx, page, l['spk'])[:2]
                why = []
                if len(lines) > ml:
                    why.append(f'{len(lines)} lines (max {ml})')
                if size < lo:
                    why.append(f'{size}px font (min {lo})')
                for name, _, _ in sz.SLOTS:
                    for al in sz.ALIGNS:
                        box = eng.caption_box(ctx, page, l['spk'], name, al)[0]
                        err = sz.outside(box)
                        if err:
                            why.append(f'slot {name}/{al}: {err}')
                            break
                if why:
                    bad += 1
                    print(f'  {os.path.relpath(path, PROD)} line {lid}: ' + '; '.join(dict.fromkeys(why)) + f'\n      "{page[:90]}"')
    return 1 if bad else 0


def main(argv):
    if argv[:1] == ['--child']:
        root, pkg, *stories = argv[1:]
        sys.exit(check_framework(root, pkg, stories))
    only_story = None
    if argv[:1] == ['--story']:
        only_story = os.path.abspath(argv[1])
        argv = []
    names = argv or list(FRAMEWORKS)
    # every framework that has a caption engine must be listed above
    for d in sorted(glob.glob(os.path.join(PROD, '*', 'framework', '*', 'safezone.py'))):
        rel = os.path.relpath(os.path.dirname(os.path.dirname(d)), PROD)
        if rel not in [r for r, _ in FRAMEWORKS.values()]:
            print(f'FAIL: {rel} has a safezone.py but is not in caption_guard.FRAMEWORKS')
            return 1
    fails = 0
    # the web player keeps its title block in the bottom band that captions never use (season.html META_BAND)
    import re
    spec = json.load(open(os.path.join(PROD, 'safe-zones.json')))
    want = round(1 - spec['text_area']['y1'], 4)
    m = re.search(r'const META_BAND = ([0-9.]+);', open(os.path.join(PROD, '..', 'season.html'), encoding='utf-8').read())
    if not m or abs(float(m.group(1)) - want) > 1e-6:
        print(f'FAIL season.html META_BAND is {m and m.group(1)}, safe-zones.json leaves {want} below the captions')
        fails += 1
    for n in names:
        rel, pkg = FRAMEWORKS[n]
        root = os.path.join(PROD, rel)
        stories = sorted(glob.glob(os.path.join(root, 'stories', '*.py')))
        if only_story:
            if not only_story.startswith(root + os.sep):
                continue
            stories = [only_story]
        r = subprocess.run([sys.executable, os.path.abspath(__file__), '--child', root, pkg, *stories])
        print(f'{"ok  " if r.returncode == 0 else "FAIL"} {n}: {len(stories)} stories')
        fails += r.returncode != 0
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
