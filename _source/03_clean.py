#!/usr/bin/env python3
"""Stage 3.5 / link repair: fix inline links the agents wrote.

Agents over-link domain terms; this pass guarantees integrity:
  - a link that resolves to a real note/alias is kept as-is,
  - a near-miss (differs only by case/spacing/hyphen/punctuation) is rewritten
    to the canonical note, preserving the displayed text,
  - anything still unresolved is unwrapped to plain text (no dead ends),
  - links inside fenced code blocks are never touched.

Prints kept / rescued / stripped counts.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(HERE)
data = json.load(open(os.path.join(HERE, "concepts.json")))

# ---- valid targets + normalized rescue index --------------------------------
valid = set()           # lowercased exact targets
norm_map = {}           # normalized form -> set(canonical filenames)
records = data["concepts"] + data.get("stubs", [])
SCAFFOLD = ["Home", "Start Here — Learning Path", "Recommended Plugins",
            "Acronym Glossary", "Progress", "By Difficulty", "Browse by Topic",
            "All Concepts"]
for cat in data["categories"]:
    SCAFFOLD += [cat["moc"], cat["short"]]


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def add_target(name, canonical):
    valid.add(name.lower())
    norm_map.setdefault(norm(name), set()).add(canonical)


# every real note in the vault is a valid link target
for root, dirs, fnames in os.walk(VAULT):
    dirs[:] = [d for d in dirs if d not in ("_source", ".obsidian", ".git", "_templates")]
    for fn in fnames:
        if fn.endswith(".md"):
            add_target(fn[:-3], fn[:-3])
        elif fn.endswith(".canvas"):
            rel = os.path.relpath(os.path.join(root, fn), VAULT)
            for form in (fn, fn[:-7], rel):  # "X.canvas", "X", "Roadmaps/X.canvas"
                valid.add(form.lower())

for c in records:
    add_target(c["filename"], c["filename"])
    for a in c["aliases"]:
        add_target(a, c["filename"])
for k, v in data["alias_map"].items():
    add_target(k, v)
for s in SCAFFOLD:
    add_target(s, s)

LINK = re.compile(r"\[\[([^\]\[]+?)\]\]")
EXCLUDE_DIRS = {"_source", ".obsidian", ".git", "_templates"}


def target_and_display(inside):
    left = inside.split("|")
    tgt = left[0].split("#")[0].strip()
    disp = left[1].strip() if len(left) > 1 else left[0].strip()
    return tgt, disp


def process(text):
    out, in_fence = [], False
    kept = rescued = stripped = 0
    stripped_names = []
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            out.append(line); continue
        if in_fence:
            out.append(line); continue

        def repl(m):
            nonlocal kept, rescued, stripped
            inside = m.group(1)
            tgt, disp = target_and_display(inside)
            if tgt.lower() in valid:
                kept += 1
                return m.group(0)
            n = norm(tgt)
            cands = norm_map.get(n) or norm_map.get(n.rstrip("s")) or norm_map.get(n + "s")
            if cands and len(cands) == 1:
                canon = next(iter(cands))
                rescued += 1
                return f"[[{canon}|{disp}]]" if disp != canon else f"[[{canon}]]"
            stripped += 1
            stripped_names.append(tgt)
            return disp

        out.append(LINK.sub(repl, line))
    return "\n".join(out), kept, rescued, stripped, stripped_names


tot_kept = tot_rescued = tot_stripped = files = 0
all_stripped = []
for root, dirs, fnames in os.walk(VAULT):
    dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
    for fn in fnames:
        if not fn.endswith(".md"):
            continue
        path = os.path.join(root, fn)
        text = open(path).read()
        new, kept, rescued, stripped, names = process(text)
        tot_kept += kept; tot_rescued += rescued; tot_stripped += stripped; files += 1
        if new != text:
            open(path, "w").write(new)
        all_stripped += [(fn, n) for n in names]

print(f"scanned files : {files}")
print(f"links kept    : {tot_kept}")
print(f"links rescued : {tot_rescued}")
print(f"links stripped: {tot_stripped}")
if all_stripped:
    from collections import Counter
    for name, n in Counter(n for _, n in all_stripped).most_common(25):
        print(f"  {n:3d}x  {name}")
