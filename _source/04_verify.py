#!/usr/bin/env python3
"""Stage 4: verify the finished vault.

Checks: file counts per folder, link integrity (every [[link]] resolves),
frontmatter presence, required sections in concept notes, and orphans.
Exit code is non-zero if any hard check fails.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(HERE)
data = json.load(open(os.path.join(HERE, "concepts.json")))
EXCLUDE_DIRS = {"_source", ".obsidian", ".git", "_templates"}
LINK = re.compile(r"\[\[([^\]\[]+?)\]\]")

problems = []

# ---- gather all notes -------------------------------------------------------
notes = {}  # filename(no ext) -> path
for root, dirs, fnames in os.walk(VAULT):
    dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
    for fn in fnames:
        if fn.endswith(".md"):
            notes[fn[:-3]] = os.path.join(root, fn)

# ---- 1. counts --------------------------------------------------------------
print("== Counts ==")
expected_concepts = {}
for c in data["concepts"]:
    expected_concepts.setdefault(c["folder"], 0)
    expected_concepts[c["folder"]] += 1

ok_counts = True
for cat in data["categories"]:
    folder = cat["folder"]
    present = len([1 for f in os.listdir(os.path.join(VAULT, folder)) if f.endswith(".md")]) if os.path.isdir(os.path.join(VAULT, folder)) else 0
    exp = expected_concepts.get(folder, 0)
    flag = "" if present == exp else "  <-- MISMATCH"
    if present != exp:
        ok_counts = False
    print(f"  {folder:32s} {present:3d}/{exp:<3d}{flag}")

stub_dir = os.path.join(VAULT, data["stub_folder"])
stub_present = len([1 for f in os.listdir(stub_dir) if f.endswith(".md")]) if os.path.isdir(stub_dir) else 0
print(f"  {'Stubs':32s} {stub_present:3d}/{len(data['stubs']):<3d}" + ("" if stub_present == len(data["stubs"]) else "  <-- MISMATCH"))
if stub_present != len(data["stubs"]):
    ok_counts = False
if not ok_counts:
    problems.append("file counts do not match concepts.json")

# ---- 2. valid link targets --------------------------------------------------
valid = set(n.lower() for n in notes)
for c in data["concepts"] + data["stubs"]:
    for a in c["aliases"]:
        valid.add(a.lower())
for k in data["alias_map"]:
    valid.add(k.lower())
for cat in data["categories"]:
    valid.add(cat["short"].lower())
# canvas files are valid link targets too
for root, dirs, fnames in os.walk(VAULT):
    dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
    for fn in fnames:
        if fn.endswith(".canvas"):
            rel = os.path.relpath(os.path.join(root, fn), VAULT)
            for form in (fn, fn[:-7], rel):
                valid.add(form.lower())

def target_key(raw):
    return raw.split("|")[0].split("#")[0].strip().lower()

# ---- 3. link integrity + frontmatter + sections + graph ---------------------
print("\n== Link integrity & structure ==")
unresolved = []
no_fm = []
missing_sections = []
missing_meta = []      # concept notes lacking status/level
no_cards = []          # ## Review without a flashcard
bad_mermaid = []       # unbalanced ``` fences
out_links = {}  # note -> set(targets)
in_links = {}   # note -> count inbound
for n in notes:
    in_links.setdefault(n, 0)

# Why-it-matters / Common-pitfalls / Learn-more are now Obsidian callouts (not ## headings)
REQUIRED = ["## What it is", "## Example", "## Review", "## Related concepts"]
REQUIRED_CALLOUTS = ["[!tip] Why it matters", "[!warning] Common pitfalls", "[!info]- Learn more"]
concept_files = {c["filename"] for c in data["concepts"]}

for name, path in notes.items():
    text = open(path).read()
    if not text.lstrip().startswith("---") and name != "README":  # root README is a GitHub landing doc, no frontmatter
        no_fm.append(name)
    # links (skip fenced code)
    targets = set()
    in_fence = False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for m in LINK.findall(line):
            k = target_key(m)
            targets.add(k)
            if k not in valid:
                unresolved.append((name, m))
    out_links[name] = targets
    # resolve targets to canonical note names for inbound counting
    # required sections for concept notes
    if name in concept_files:
        for sec in REQUIRED:
            if sec not in text:
                missing_sections.append((name, sec))
        for co in REQUIRED_CALLOUTS:
            if co not in text:
                missing_sections.append((name, co))
        if "status:" not in text or "level:" not in text:
            missing_meta.append(name)
        if "## Review" in text:
            review = text.split("## Review", 1)[1].split("\n##", 1)[0]
            if "::" not in review:
                no_cards.append(name)
    if text.count("```") % 2 != 0:
        bad_mermaid.append(name)

# inbound counts (map alias->filename for accuracy)
alias_to_file = {}
for c in data["concepts"] + data["stubs"]:
    alias_to_file[c["filename"].lower()] = c["filename"]
    for a in c["aliases"]:
        alias_to_file.setdefault(a.lower(), c["filename"])
for cat in data["categories"]:
    alias_to_file[cat["moc"].lower()] = cat["moc"]
    alias_to_file[cat["short"].lower()] = cat["moc"]

for src, targets in out_links.items():
    for t in targets:
        canon = alias_to_file.get(t)
        if canon is None and t in notes:
            canon = t
        if canon in in_links:
            in_links[canon] += 1

print(f"  unresolved inline/related links : {len(unresolved)}")
for name, m in unresolved[:20]:
    print(f"      [{name}] -> [[{m}]]")
print(f"  notes missing frontmatter       : {len(no_fm)} {no_fm[:10]}")
print(f"  concept notes missing a section : {len(missing_sections)}")
for name, sec in missing_sections[:15]:
    print(f"      [{name}] missing '{sec}'")
print(f"  concept notes missing status/level: {len(missing_meta)} {missing_meta[:8]}")
print(f"  '## Review' without a flashcard  : {len(no_cards)} {no_cards[:8]}")
print(f"  unbalanced code/mermaid fences   : {len(bad_mermaid)} {bad_mermaid[:8]}")

# ---- 4. orphans -------------------------------------------------------------
orphans = [n for n in notes if not out_links.get(n) and in_links.get(n, 0) == 0]
print(f"\n== Orphans (no links in or out) : {len(orphans)} ==")
for o in orphans[:20]:
    print(f"   {o}")

if unresolved:
    problems.append(f"{len(unresolved)} unresolved links")
if no_fm:
    problems.append(f"{len(no_fm)} notes missing frontmatter")
if missing_sections:
    problems.append(f"{len(missing_sections)} missing sections")
if missing_meta:
    problems.append(f"{len(missing_meta)} notes missing status/level")
if no_cards:
    problems.append(f"{len(no_cards)} Review sections without flashcards")
if bad_mermaid:
    problems.append(f"{len(bad_mermaid)} notes with unbalanced fences")

# ---- 5. duplicate basenames on disk ----------------------------------------
from collections import Counter as _C
dup_basenames = [n for n, k in _C(notes.keys()).items() if k > 1]  # notes dict keyed by basename; dup folders would collide
# walk disk to catch true duplicate filenames across folders
all_md = []
for root, dirs, fnames in os.walk(VAULT):
    dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
    for fn in fnames:
        if fn.endswith(".md"):
            all_md.append(fn[:-3])
disk_dups = [n for n, k in _C(all_md).items() if k > 1]
print(f"\n== Extras ==")
print(f"  duplicate note basenames        : {len(disk_dups)} {disk_dups[:8]}")

# ---- 6. callout coverage on concept notes ----------------------------------
no_callout = []
for name in concept_files:
    p = notes.get(name)
    if p and "> [!" not in open(p).read():
        no_callout.append(name)
print(f"  concept notes without a callout  : {len(no_callout)} {no_callout[:8]}")

# ---- 7. canvas roadmaps valid ----------------------------------------------
canvas_bad = []
canvas_count = 0
roadmap_dir = os.path.join(VAULT, "Roadmaps")
if os.path.isdir(roadmap_dir):
    for fn in os.listdir(roadmap_dir):
        if not fn.endswith(".canvas"):
            continue
        canvas_count += 1
        try:
            cv = json.load(open(os.path.join(roadmap_dir, fn)))
            for nd in cv.get("nodes", []):
                if nd.get("type") == "file" and not os.path.exists(os.path.join(VAULT, nd["file"])):
                    canvas_bad.append((fn, nd["file"]))
        except Exception as e:
            canvas_bad.append((fn, f"PARSE ERROR {e}"))
print(f"  canvas files                     : {canvas_count}, broken nodes: {len(canvas_bad)}")
for fn, f in canvas_bad[:8]:
    print(f"      [{fn}] -> {f}")

if disk_dups:
    problems.append(f"{len(disk_dups)} duplicate basenames")
if canvas_bad:
    problems.append(f"{len(canvas_bad)} broken canvas nodes")

# ---- summary ----------------------------------------------------------------
print("\n== SUMMARY ==")
print(f"  total notes: {len(notes)}")
if problems:
    print("  STATUS: PROBLEMS FOUND")
    for p in problems:
        print(f"   - {p}")
    sys.exit(1)
else:
    print("  STATUS: ALL CHECKS PASSED")
