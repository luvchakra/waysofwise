import json, sys, os, collections
src, out = sys.argv[1], sys.argv[2]
GB = 1e9
rep = {}
lines = []
for b in ("waysofwise-media", "waysofwise-media-apac"):
    d = json.load(open(os.path.join(src, b + ".json")))
    if d.get("error"):
        rep[b] = {"error": open(os.path.join(src, b + ".err")).read()[:500]}
        lines.append(f"{b}: LIST FAILED")
        continue
    objs = d.get("Contents", []) or []
    total = sum(o["Size"] for o in objs)
    pref = collections.defaultdict(lambda: [0, 0])
    day = collections.defaultdict(lambda: [0, 0])
    for o in objs:
        k = o["Key"]; p = k.split("/")[0] if "/" in k else "(root)"
        if p in ("clean", "hls", "text") and k.count("/") >= 2:
            p = "/".join(k.split("/")[:2])
        pref[p][0] += 1; pref[p][1] += o["Size"]
        dd = o["LastModified"][:10]
        day[dd][0] += 1; day[dd][1] += o["Size"]
    rep[b] = {"objects": len(objs), "bytes": total, "truncated": d.get("IsTruncated", False),
              "by_prefix": {k: {"objects": v[0], "bytes": v[1]} for k, v in sorted(pref.items())},
              "by_day": {k: {"objects": v[0], "bytes": v[1]} for k, v in sorted(day.items())}}
    lines.append(f"{b}: {len(objs)} objects, {total/GB:.3f} GB")
    for k, v in sorted(pref.items(), key=lambda x: -x[1][1]):
        lines.append(f"  {k}: {v[0]} objects, {v[1]/GB:.3f} GB")
    lines.append("  by upload day:")
    for k, v in sorted(day.items()):
        lines.append(f"    {k}: {v[0]} objects, {v[1]/GB:.3f} GB")
json.dump(rep, open(os.path.join(out, "report.json"), "w"), indent=1)
open(os.path.join(out, "report.txt"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
