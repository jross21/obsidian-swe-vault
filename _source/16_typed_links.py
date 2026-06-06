#!/usr/bin/env python3
"""Phase F: add typed relationships (Dataview inline fields) to concept notes.

Deterministic — no LLM. For each concept note:
  - prerequisite:: the note's own *Related concepts* that are strictly more
    foundational (lower difficulty level). Capped at 3.
  - contrast:: the partner(s) from the comparison cheat-sheets (e.g. SQL <-> NoSQL).
Inserts a "## Connections" section before "## Related concepts".
Also writes a Prerequisite Map dashboard.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(HERE)
data = json.load(open(os.path.join(HERE, "concepts.json")))
try:
    comps = json.load(open(os.path.join(HERE, "comparisons_spec.json")))
except FileNotFoundError:
    comps = []

RANK = {"beginner": 0, "intermediate": 1, "advanced": 2}
LINK = re.compile(r"\[\[([^\]\[]+?)\]\]")

# ---- resolver + level map ---------------------------------------------------
by_fn = {c["filename"]: c for c in data["concepts"]}
level = {c["filename"]: c.get("level", "intermediate") for c in data["concepts"]}
resolve = {}
for c in data["concepts"]:
    resolve[c["filename"].lower()] = c["filename"]
    for a in c["aliases"]:
        resolve.setdefault(a.lower(), c["filename"])
for k, v in data["alias_map"].items():
    resolve.setdefault(k.lower(), v)


def canon(target):
    t = target.split("|")[0].split("#")[0].strip()
    return resolve.get(t.lower())


# ---- contrast pairs from comparisons ----------------------------------------
contrast = {}
for cmp in comps:
    l = canon(cmp["left"]) or cmp["left"]
    r = canon(cmp["right"]) or cmp["right"]
    if l in by_fn and r in by_fn:
        contrast.setdefault(l, set()).add(r)
        contrast.setdefault(r, set()).add(l)


def related_targets(path):
    """Parse the [[links]] under the note's '## Related concepts' section."""
    text = open(path).read()
    m = re.search(r"## Related concepts(.*?)(\n##\s|\n---|\Z)", text, re.S)
    if not m:
        return []
    out = []
    for link in LINK.findall(m.group(1)):
        c = canon(link)
        if c:
            out.append(c)
    return out, text


prereq_map = {}
inserted = 0
for c in data["concepts"]:
    path = os.path.join(VAULT, c["folder"], c["filename"] + ".md")
    if not os.path.exists(path):
        continue
    res = related_targets(path)
    if not res:
        continue
    rels, text = res
    if "## Connections" in text:
        continue
    my_rank = RANK.get(level.get(c["filename"], "intermediate"), 1)
    prereqs = []
    for r in rels:
        if r == c["filename"]:
            continue
        if RANK.get(level.get(r, "intermediate"), 1) < my_rank:
            prereqs.append(r)
    # dedupe, cap 3
    seen = set(); prereqs = [p for p in prereqs if not (p in seen or seen.add(p))][:3]
    contrasts = sorted(contrast.get(c["filename"], set()))
    if not prereqs and not contrasts:
        continue
    block_lines = ["## Connections"]
    if prereqs:
        block_lines.append("prerequisite:: " + ", ".join(f"[[{p}]]" for p in prereqs))
        prereq_map[c["filename"]] = prereqs
    if contrasts:
        block_lines.append("contrast:: " + ", ".join(f"[[{x}]]" for x in contrasts))
    block = "\n".join(block_lines) + "\n\n"
    new_text = text.replace("## Related concepts", block + "## Related concepts", 1)
    if new_text != text:
        open(path, "w").write(new_text)
        inserted += 1

# ---- Prerequisite Map dashboard ---------------------------------------------
TYPE_FROM = "#type/concept OR #type/language OR #type/tool OR #type/practice"
dash = f"""---
title: "Prerequisite Map"
tags: [dashboard]
---

# 🪜 Prerequisite Map

> What to learn first. Each concept lists its `prerequisite::` foundations (more
> beginner-friendly ideas it builds on). *(Requires the **Dataview** plugin.)*

## Concepts and their prerequisites
```dataview
TABLE prerequisite AS "Learn these first", level AS Level
FROM {TYPE_FROM}
WHERE prerequisite
SORT level ASC, file.name ASC
```

## Foundations (things many concepts build on)
```dataview
TABLE length(rows) AS "Unlocks"
FROM {TYPE_FROM}
FLATTEN prerequisite AS p
GROUP BY p AS "Foundation"
SORT length(rows) DESC
LIMIT 25
```

Back to [[Home]].
"""
open(os.path.join(VAULT, "Dashboards", "Prerequisite Map.md"), "w").write(dash)

print(f"Connections blocks inserted: {inserted}")
print(f"notes with prerequisites   : {len(prereq_map)}")
print(f"contrast pairs (from comparisons): {sum(len(v) for v in contrast.values())//2}")
