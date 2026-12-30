import json, sys, collections
c, bad, out = collections.Counter(), [], collections.defaultdict(list)
for l in open(sys.argv[1]):
    try: e = json.loads(l)
    except ValueError: print("not json:", l[:200]); continue
    k = (e.get("Package", e.get("ImportPath")), e.get("Test"))
    if e["Action"] in ("pass", "fail", "skip"):
        c[("test " if e.get("Test") else "package ") + e["Action"]] += 1
        if e["Action"] == "fail": bad.append(k)
    elif "Output" in e: out[k].append(e["Output"])
print(dict(c))
for k in bad: print("FAIL", *k); print("".join(out[k])[-1500:])
