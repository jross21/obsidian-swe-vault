#!/usr/bin/env python3
"""Rename the 'README' concept note -> 'Readme file' so it doesn't collide with
the vault's root README.md (the setup/landing doc). Keeps links resolving via
the 'Readme file' name; [[README]] then unambiguously points at the root doc.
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

rec = next((c for c in data["concepts"] if c["filename"] == "README"), None)
if rec is None:
    print("no 'README' concept note found — nothing to do")
    raise SystemExit(0)

NEW = "Readme file"
old_path = os.path.join(VAULT, rec["folder"], "README.md")
new_path = os.path.join(VAULT, rec["folder"], NEW + ".md")

def yaml_list(items):
    return "[" + ", ".join('"' + i.replace('"', "'") + '"' for i in items) + "]"
def variant_forms(term):
    v = set(); t = term.strip(); v.add(t.lower())
    np = re.sub(r"\s*\([^)]*\)", "", t).strip()
    if np: v.add(np.lower())
    for inside in re.findall(r"\(([^)]*)\)", t): v.add(inside.strip().lower())
    for base in (t, np):
        for part in re.split(r"\s*/\s*", base):
            if part.strip(): v.add(part.strip().lower())
    return {x for x in v if x}

new_aliases = ["Readme"]   # NOT 'README' (that's the root doc's name)
rec["filename"] = NEW
rec["title"] = "README file"
rec["aliases"] = new_aliases
fm = rec["frontmatter_block"]
fm = re.sub(r"(?m)^title:.*$", 'title: "README file"', fm, count=1)
fm = re.sub(r"(?m)^aliases:.*$", f"aliases: {yaml_list(new_aliases)}", fm, count=1)
rec["frontmatter_block"] = fm

if os.path.exists(old_path):
    text = open(old_path).read()
    lines = text.split("\n")
    end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    body = "\n".join(lines[end + 1:])
    body = re.sub(r"(?m)^#\s+.*$", f"# {NEW}", body, count=1)
    open(old_path, "w").write(fm + "\n" + body)
    os.rename(old_path, new_path)

# recompute alias map
alias_map = {}
for c in data["concepts"]:
    for v in variant_forms(c["filename"]) | {a.lower() for a in c["aliases"]}:
        alias_map.setdefault(v, c["filename"])
data["alias_map"] = alias_map
json.dump(data, open(CJSON, "w"), indent=2, ensure_ascii=False)

# regenerate MOCs
def first_sentence(t):
    if not t: return ""
    m = re.search(r"(.+?[.!?])(\s|$)", t.strip()); return (m.group(1) if m else t.strip()).strip()
by_cat = OrderedDict((c["sheet"], []) for c in CATS)
for c in data["concepts"]:
    by_cat[c["category"]].append(c)
for cat in CATS:
    items = by_cat[cat["sheet"]]
    groups = OrderedDict()
    for c in items:
        groups.setdefault(c["subcategory"] or "General", []).append(c)
    lines = ["---", f'title: "{cat["short"]} (MOC)"', "tags: [moc]", f'category: "{cat["sheet"]}"', "---", "",
             f"# {cat['short']}", "", f"> Map of Content for the **{cat['sheet']}** category — {len(items)} concepts.", "",
             "Back to [[Home]] · Browse the others from there.", ""]
    for sub, cs in groups.items():
        lines.append(f"## {sub}")
        for c in sorted(cs, key=lambda x: x["filename"].lower()):
            g = first_sentence(c["seed"]["what"])
            lines.append(f"- [[{c['filename']}]]" + (f" — {g}" if g else ""))
        lines.append("")
    open(os.path.join(VAULT, MAPS, f"{cat['moc']}.md"), "w").write("\n".join(lines) + "\n")

print(f"renamed README concept -> '{NEW}.md' in {rec['folder']}")
