"""Delete finished renders from R2 once they are live, so nothing is stored twice (the founder, 2026-12-25).

  python3 production/tools/tidy_rerender.py <live key> [...]      sci/sci05.mp4, reel/num/num12.mp4, ep01.mp4, hi/ep01.mp4 ...

The last step of every publish workflow. For each live key it deletes the render it was copied from, only when that render
is there and exactly as big as the live file. A render that differs (a newer one, not published yet) stays.
Needs the aws CLI and the R2 env variables."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r2_aws import aws


def render_of(live):
    """Where the render workflows leave the file that goes live at this key."""
    m = re.fullmatch(r'(reel/)?(hi/)?(ep\d{2,3})\.mp4', live)   # Whisker: rerender/whisker/[hi-]ep01[-reel].mp4
    return f"rerender/whisker/{'hi-' if m[2] else ''}{m[3]}{'-reel' if m[1] else ''}.mp4" if m else f'rerender/{live}'


def size(key):
    r = aws('s3api', 'head-object', '--bucket', os.environ['R2_BUCKET'], '--key', key, check=False)
    if r.returncode and '404' not in r.stderr: raise RuntimeError(r.stderr)
    return 0 if r.returncode else json.loads(r.stdout)['ContentLength']


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    for live in sys.argv[1:]:
        k = render_of(live); n = size(k)
        if not n: continue
        if n != size(live): print(f'::warning::{k} is not the same as {live}, so it stays'); continue
        aws('s3api', 'delete-object', '--bucket', os.environ['R2_BUCKET'], '--key', k); print('deleted', k)
