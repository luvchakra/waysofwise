# Deletes each listed branch only while it is still at the recorded commit.
import json, subprocess
b = json.load(open('ops/delete/plan.json'))['branches']
fail = 0
for name, sha in b.items():
    assert name != 'main'
    r = subprocess.run(['git', 'push', '-q', f'--force-with-lease=refs/heads/{name}:{sha}', 'origin', f':refs/heads/{name}'], capture_output=True, text=True)
    if r.returncode: fail += 1; print('KEPT', name, r.stderr.strip()[-300:])
print('deleted', len(b) - fail, 'of', len(b))
raise SystemExit(1 if fail else 0)
