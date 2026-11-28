#!/usr/bin/env python3
"""Record what was changed on a live page outside this repo as <name>.live-patch.json next to its build.py.

Usage: python3 live_patch.py <page dir> <name> <live content file>
Run the page's build.py first without a patch file (or with the current one); the patch is the difference between
the generated <name>.html and the live raw content (WordPress REST API, context=edit). gfb_common.write applies it,
so the next build gives exactly the live content plus whatever the build changes. Each replacement is anchored on
whole lines and grown with context until it is unique.
"""
import difflib
import json
import pathlib
import sys

d, name, live_file = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3]
gen = (d / f"{name}.html").read_text(encoding="utf-8")
live = pathlib.Path(live_file).read_text(encoding="utf-8")
patch_file = d / f"{name}.live-patch.json"
ops = json.loads(patch_file.read_text(encoding="utf-8")) if patch_file.exists() else []
a, b = gen.splitlines(keepends=True), live.splitlines(keepends=True)
new_ops = []
for tag, i1, i2, j1, j2 in reversed(difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()):
    if tag == "equal":
        continue
    lo, hi = i1, i2  # grow the anchor with neighbouring lines until it is unique
    while True:
        lo2, hi2 = (lo - 1, hi) if lo > 0 else (lo, hi + 1)
        old = "".join(a[lo:hi])
        if old and gen.count(old) == 1:
            break
        lo, hi = lo2, hi2
    new = "".join(a[lo:i1]) + "".join(b[j1:j2]) + "".join(a[i2:hi])
    new_ops.append({"old": old, "new": new})
ops += new_ops  # bottom-up, applied in this order
out = gen
for op in new_ops:  # check: the patch gives the live content
    out = out.replace(op["old"], op["new"])
assert out == live, "patch does not reproduce the live content"
patch_file.write_text(json.dumps(ops, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(patch_file.name, len(new_ops), "changes")
