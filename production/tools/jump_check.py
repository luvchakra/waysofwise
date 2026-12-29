#!/usr/bin/env python3
"""Lists continuity jumps in Whisker stories: two shots in a row, in the same place and time of day, where a character
is suddenly somewhere else or in another pose and nobody saw it move. (The founder, 2026-12-22, ep01 at 1:06: "the scene seems
to be abruptly cut ... few scenes seem to have been skipped".)

A jump is mended by drawing the movement: whisker/engine.py shot with Actor('tiger', 'run', at=..., to=..., then='sit').
Run from production/whisker/framework:  python3 ../../tools/jump_check.py stories/ep01_mud.py [more stories]
WHISKER_REEL=1 checks the 2:59 copy. Exit code 1 when there are jumps. Uses the real voices for the times when they are
in the repo, otherwise guessed lengths (--est).
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, '..', 'whisker', 'framework'), HERE]
FAR = 130            # px on the alley floor; less is a normal reframing
SKIP = ('intro_slot', 'title', 'end', 'source', 'season')
UPRIGHT = {'sit': 'sit', 'lick': 'sit', 'walk': 'walk', 'run': 'walk', 'eat': 'walk', 'curl': 'curl'}


def state(a, tl, dur):
    """(x, y, pose) of an actor tl seconds into its shot, as Actor.draw works it out."""
    if not a.to:
        return a.at[0], a.at[1], a.pose
    t0, t1 = a.move or a.kw.get('rise') or (0, dur)
    k = min(max((tl - t0) / max(t1 - t0, 1e-6), 0), 1)
    if a.kw.get('rise'):
        return (a.at[0] + (a.to[0] - a.at[0]) * k, a.at[1] + (a.to[1] - a.at[1]) * k, 'sit' if tl > a.kw['rise'][0] else a.pose)
    return (a.at[0] + (a.to[0] - a.at[0]) * k, a.at[1] + (a.to[1] - a.at[1]) * k, a.then if k >= 1 and a.then else a.pose)


def jumps(ep):
    out = []
    for p, q in zip(ep.shots, ep.shots[1:]):
        if p.name in SKIP or q.name in SKIP or p.set != q.set or q.fade:
            continue
        if p.setkw.get('tod', ep.tod) != q.setkw.get('tod', ep.tod) or p.tint != q.tint or q.card:
            continue      # another time of day, a memory (tint) or a time card ("Day two"): a jump is meant there
        before = {a.char: a for a in p.actors if hasattr(a, 'char') and hasattr(a, 'move')}
        for b in (a for a in q.actors if hasattr(a, 'char') and hasattr(a, 'move')):
            a = before.get(b.char)
            if a is None or (b.to and b.pose in ('walk', 'run') and (b.move or (0, 1))[0] < 0.5 and
                             ((b.to[0] - b.at[0]) ** 2 + (b.to[1] - b.at[1]) ** 2) ** 0.5 > FAR * 2):
                continue      # comes walking in from out of the picture
            x0, y0, p0 = state(a, p.dur, p.dur)
            x1, y1, p1 = state(b, 0, q.dur)
            far = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
            why = []
            if far > FAR:
                why.append('moves %d px' % far)
            if UPRIGHT.get(p0, p0) != UPRIGHT.get(p1, p1) and 'curl' in (p0, p1):
                why.append('%s -> %s' % (p0, p1))
            if why:
                out.append((q.start, p.name, q.name, b.char, ', '.join(why)))
    return out


def main(paths):
    import whisker.engine as E
    if '--est' in paths:
        import scene_check
        scene_check._fake_voices(E)
    n = 0
    for path in (p for p in paths if p != '--est'):
        spec = importlib.util.spec_from_file_location('story', path)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        ep = m.EP.build()
        found = jumps(ep)
        n += len(found)
        print('%s: %d jump(s)' % (ep.id, len(found)))
        for t, a, b, who, why in found:
            print('  %d:%04.1f  %s -> %s: %s %s' % (t // 60, t % 60, a, b, who, why))
    return 1 if n else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
