# Decide which rerender/ and orig/ objects can go. Reads a list-objects-v2 JSON dump.
# rerender/<key>: delete only if the live <key> exists with the SAME size (already published copy).
# orig/<key>:     delete (old pre-rerender backups), except Whisker orig/epNN.mp4, which the
#                 Whisker redraw tool uses as its "already redrawn" marker.
import json, re, sys
d = json.load(open(sys.argv[1]))
objs = {o["Key"]: o["Size"] for o in d.get("Contents", []) or []}
delete, keep = [], []
for k, s in sorted(objs.items()):
    if k.startswith("rerender/"):
        live = k[len("rerender/"):]
        if objs.get(live) == s:
            delete.append((k, s, "same as live " + live))
        else:
            keep.append((k, s, "live differs or missing (pending?)" if live in objs else "no live copy"))
    elif k.startswith("orig/"):
        if re.fullmatch(r"orig/ep\d+\.mp4", k):
            keep.append((k, s, "Whisker redraw marker"))
        else:
            delete.append((k, s, "old backup"))
open(sys.argv[2], "w").write("".join(k + "\n" for k, _, _ in delete))
with open(sys.argv[3], "w") as f:
    f.write(f"DELETE {len(delete)} objects, {sum(s for _, s, _ in delete)/1e9:.3f} GB\n")
    for k, s, r in delete: f.write(f"  del  {k}  {s/1e6:.1f} MB  {r}\n")
    f.write(f"KEEP {len(keep)} objects, {sum(s for _, s, _ in keep)/1e9:.3f} GB\n")
    for k, s, r in keep: f.write(f"  keep {k}  {s/1e6:.1f} MB  {r}\n")
print(open(sys.argv[3]).read())
