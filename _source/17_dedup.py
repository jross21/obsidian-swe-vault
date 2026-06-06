#!/usr/bin/env python3
"""Phase H: fix duplicate / mislabeled notes from the earlier merges.

- Merge true duplicates: keep the better-named survivor, fold the duplicate's
  name in as an alias (so [[links]] still resolve), delete the dup file.
- Remove the bad lowercase alias 'database' that hijacked [[database]].
- Fix C/C#: the note named 'C' is actually C#; 'C (Programming)' is real C.
  Rename C -> 'C Sharp' (alias C#); C (Programming) -> 'C' (alias 'C (Programming)').
Then recompute the alias map and regenerate MOCs / Home.
"""
import json
import os
import re
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(HERE)
CJSON = os.path.join(HERE, "concepts.json")
data = json.load(open(CJSON))
CATS = data["categories"]
MAPS = "00 Maps of Content"
recs = {c["filename"]: c for c in data["concepts"]}


def yaml_list(items):
    return "[" + ", ".join('"' + i.replace('"', "'") + '"' for i in items) + "]"


def path_of(rec):
    return os.path.join(VAULT, rec["folder"], rec["filename"] + ".md")


def rewrite_frontmatter(path, new_fm):
    text = open(path).read()
    lines = text.split("\n")
    end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    open(path, "w").write(new_fm + "\n" + "\n".join(lines[end + 1:]))


def set_fm_field(block, field, value_line):
    """Replace a single `field: ...` line inside a frontmatter block string."""
    return re.sub(rf"(?m)^{field}:.*$", value_line, block, count=1)


def update_aliases(rec, add):
    merged = list(dict.fromkeys(rec["aliases"] + add))
    merged = [a for a in merged if a and a.lower() != rec["filename"].lower() and a.lower() != "database"]
    rec["aliases"] = merged
    rec["frontmatter_block"] = set_fm_field(rec["frontmatter_block"], "aliases", f"aliases: {yaml_list(merged)}")
    rewrite_frontmatter(path_of(rec), rec["frontmatter_block"])


# ---- merges ------------------------------------------------------------------
MERGES = [
    ("Big O notation", "Big-O notation"),
    ("Index", "Database index"),
    ("Idempotent", "Idempotency"),
    ("Architecture", "Software architecture"),
]
removed = []
for dup_fn, surv_fn in MERGES:
    dup, surv = recs.get(dup_fn), recs.get(surv_fn)
    if not dup or not surv:
        print(f"  skip merge {dup_fn}->{surv_fn} (missing)")
        continue
    add = [dup_fn] + [a for a in dup["aliases"] if a.lower() != "database"]
    update_aliases(surv, add)
    dp = path_of(dup)
    if os.path.exists(dp):
        os.remove(dp)
    removed.append(dup_fn)

data["concepts"] = [c for c in data["concepts"] if c["filename"] not in removed]
recs = {c["filename"]: c for c in data["concepts"]}

# also scrub any stray 'database' alias anywhere
for c in data["concepts"]:
    if "database" in [a.lower() for a in c["aliases"]]:
        update_aliases(c, [])  # update_aliases drops 'database'

# ---- C / C# fix --------------------------------------------------------------
def rename_note(rec, new_filename, new_title, new_aliases, new_h1):
    old_path = path_of(rec)
    rec_old_fn = rec["filename"]
    rec["filename"] = new_filename
    rec["title"] = new_title
    rec["aliases"] = [a for a in dict.fromkeys(new_aliases) if a.lower() != new_filename.lower()]
    fm = rec["frontmatter_block"]
    fm = set_fm_field(fm, "title", f'title: "{new_title}"')
    fm = set_fm_field(fm, "aliases", f"aliases: {yaml_list(rec['aliases'])}")
    rec["frontmatter_block"] = fm
    new_path = os.path.join(VAULT, rec["folder"], new_filename + ".md")
    text = open(old_path).read()
    # rewrite frontmatter
    lines = text.split("\n")
    end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    body = "\n".join(lines[end + 1:])
    body = re.sub(r"(?m)^#\s+.*$", f"# {new_h1}", body, count=1)
    open(old_path, "w").write(fm + "\n" + body)
    os.rename(old_path, new_path)

csharp = recs.get("C")            # currently C#
clang = recs.get("C (Programming)")
if csharp and clang:
    rename_note(csharp, "C Sharp", "C#", ["C#", "C-Sharp"], "C#")     # free up 'C'
    rename_note(clang, "C", "C", ["C (Programming)"], "C")
    recs = {c["filename"]: c for c in data["concepts"]}
    print("  C/C# fixed: 'C Sharp' (C#) + 'C' (C language)")

# ---- recompute alias map -----------------------------------------------------
def variant_forms(term):
    v = set(); t = term.strip(); v.add(t.lower())
    np = re.sub(r"\s*\([^)]*\)", "", t).strip()
    if np: v.add(np.lower())
    for inside in re.findall(r"\(([^)]*)\)", t): v.add(inside.strip().lower())
    for base in (t, np):
        for part in re.split(r"\s*/\s*", base):
            if part.strip(): v.add(part.strip().lower())
    return {x for x in v if x}

alias_map = {}
for c in data["concepts"]:
    for v in variant_forms(c["filename"]) | {a.lower() for a in c["aliases"]}:
        alias_map.setdefault(v, c["filename"])
data["alias_map"] = alias_map
for i, c in enumerate(data["concepts"]):
    c["index"] = i
json.dump(data, open(CJSON, "w"), indent=2, ensure_ascii=False)

# ---- regenerate MOCs + Home --------------------------------------------------
def first_sentence(t):
    if not t: return ""
    m = re.search(r"(.+?[.!?])(\s|$)", t.strip()); return (m.group(1) if m else t.strip()).strip()
def write(relpath, content):
    p = os.path.join(VAULT, relpath); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(content.rstrip() + "\n")

by_cat = OrderedDict((c["sheet"], []) for c in CATS)
for c in data["concepts"]:
    by_cat[c["category"]].append(c)
for cat in CATS:
    items = by_cat[cat["sheet"]]
    groups = OrderedDict()
    for c in items:
        groups.setdefault(c["subcategory"] or "General", []).append(c)
    lines = ["---", f'title: "{cat["short"]} (MOC)"', "tags: [moc]",
             f'category: "{cat["sheet"]}"', "---", "", f"# {cat['short']}", "",
             f"> Map of Content for the **{cat['sheet']}** category — {len(items)} concepts.", "",
             "Back to [[Home]] · Browse the others from there.", ""]
    for sub, cs in groups.items():
        lines.append(f"## {sub}")
        for c in sorted(cs, key=lambda x: x["filename"].lower()):
            gloss = first_sentence(c["seed"]["what"])
            lines.append(f"- [[{c['filename']}]]" + (f" — {gloss}" if gloss else ""))
        lines.append("")
    write(os.path.join(MAPS, f"{cat['moc']}.md"), "\n".join(lines))

print(f"merged/removed: {removed}")
print(f"TOTAL concepts now: {len(data['concepts'])}")
print(f"dup filenames: {[fn for fn in {} ]}")
