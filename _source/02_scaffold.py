#!/usr/bin/env python3
"""Stage 2: build the vault skeleton + all deterministic (non-prose) notes.

Creates folders, .obsidian config, 9 category MOCs, a stub index, Home,
the learning path, and the recommended-plugins note. Moves the source xlsx
into _source/. Concept/stub *bodies* are written later by the workflow.
"""
import json
import os
import shutil
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(HERE)
data = json.load(open(os.path.join(HERE, "concepts.json")))
CATS = data["categories"]
CONCEPTS = data["concepts"]
STUBS = data["stubs"]
MAPS = "00 Maps of Content"
STUB_FOLDER = data["stub_folder"]


def write(relpath, content):
    path = os.path.join(VAULT, relpath)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(content.rstrip() + "\n")


def first_sentence(text):
    import re
    if not text:
        return ""
    m = re.search(r"(.+?[.!?])(\s|$)", text.strip())
    return (m.group(1) if m else text.strip()).strip()


# ---- folders ----------------------------------------------------------------
for cat in CATS:
    os.makedirs(os.path.join(VAULT, cat["folder"]), exist_ok=True)
os.makedirs(os.path.join(VAULT, STUB_FOLDER), exist_ok=True)
os.makedirs(os.path.join(VAULT, MAPS), exist_ok=True)
os.makedirs(os.path.join(VAULT, ".obsidian"), exist_ok=True)

# ---- .obsidian config -------------------------------------------------------
app_json = {
    "useMarkdownLinks": False,
    "newLinkFormat": "shortest",
    "attachmentFolderPath": "_source",
    "alwaysUpdateLinks": True,
    "showInlineTitle": True,
    "showUnsupportedFiles": False,
    "promptDelete": False,
}
write(".obsidian/app.json", json.dumps(app_json, indent=2))

core_plugins = {
    "file-explorer": True, "global-search": True, "switcher": True,
    "graph": True, "backlink": True, "canvas": True, "outgoing-link": True,
    "tag-pane": True, "properties": True, "page-preview": True,
    "note-composer": True, "command-palette": True, "editor-status": True,
    "bookmarks": True, "outline": True, "word-count": True,
    "file-recovery": True,
}
write(".obsidian/core-plugins.json", json.dumps(core_plugins, indent=2))

color_groups = [
    {"query": "tag:#home", "color": {"a": 1, "rgb": 0xE45756}},
    {"query": "tag:#moc", "color": {"a": 1, "rgb": 0xF2CF5B}},
    {"query": "tag:#stub", "color": {"a": 1, "rgb": 0x8A8A8A}},
]
for cat in CATS:
    color_groups.append({"query": f"tag:#{cat['slug']}", "color": {"a": 1, "rgb": cat["color"]}})

graph_json = {
    "collapse-filter": False,
    "search": "",
    "showTags": False,
    "showAttachments": False,
    "hideUnresolved": False,
    "showOrphans": True,
    "collapse-color-groups": False,
    "colorGroups": color_groups,
    "collapse-display": False,
    "showArrow": False,
    "textFadeMultiplier": 0,
    "nodeSizeMultiplier": 1.15,
    "lineSizeMultiplier": 1,
    "collapse-forces": False,
    "centerStrength": 0.5,
    "repelStrength": 12,
    "linkStrength": 1,
    "linkDistance": 220,
    "scale": 1,
    "close": False,
}
write(".obsidian/graph.json", json.dumps(graph_json, indent=2))

# ---- category MOCs ----------------------------------------------------------
by_cat = OrderedDict((c["sheet"], []) for c in CATS)
for c in CONCEPTS:
    by_cat[c["category"]].append(c)

for cat in CATS:
    items = by_cat[cat["sheet"]]
    # group by sub-category, preserving first-seen order
    groups = OrderedDict()
    for c in items:
        groups.setdefault(c["subcategory"] or "General", []).append(c)
    lines = [
        "---",
        f'title: "{cat["short"]} (MOC)"',
        "tags: [moc]",
        f'category: "{cat["sheet"]}"',
        "---",
        "",
        f"# {cat['short']}",
        "",
        f"> Map of Content for the **{cat['sheet']}** category — {len(items)} concepts.",
        "",
        f"Back to [[Home]] · Browse the others from there.",
        "",
    ]
    for sub, cs in groups.items():
        lines.append(f"## {sub}")
        for c in sorted(cs, key=lambda x: x["filename"].lower()):
            gloss = first_sentence(c["seed"]["what"])
            lines.append(f"- [[{c['filename']}]]" + (f" — {gloss}" if gloss else ""))
        lines.append("")
    write(os.path.join(MAPS, f"{cat['moc']}.md"), "\n".join(lines))

# ---- stub index -------------------------------------------------------------
stub_lines = [
    "---",
    'title: "More Concepts (stubs)"',
    "tags: [moc]",
    "---",
    "",
    "# More Concepts (stubs)",
    "",
    "> Concepts referenced across the vault that have short starter notes. "
    "They're tagged `#stub` — good candidates to expand as you learn.",
    "",
    "Back to [[Home]]",
    "",
]
for s in sorted(STUBS, key=lambda x: x["filename"].lower()):
    stub_lines.append(f"- [[{s['filename']}]]")
write(os.path.join(MAPS, "More Concepts (stubs).md"), "\n".join(stub_lines))

# ---- Home -------------------------------------------------------------------
home = [
    "---",
    'title: "Home"',
    "tags: [home]",
    "---",
    "",
    "# 🧭 Software & Engineering — Knowledge Vault",
    "",
    f"> A plain-English, interlinked map of **{len(CONCEPTS)} core concepts** "
    f"(plus {len(STUBS)} supporting notes) across coding, building, and the SDLC. "
    "Follow the `[[links]]`, or open **Graph view** to see how it all connects.",
    "",
    "## Start here",
    "- [[Start Here — Learning Path]] — a guided order if you're new.",
    "- [[Recommended Plugins]] — get the most out of this vault.",
    "",
    "## The map",
]
for cat in CATS:
    n = len(by_cat[cat["sheet"]])
    home.append(f"- [[{cat['moc']}|{cat['short']}]] · {n} concepts")
home += [
    "- [[More Concepts (stubs)]] — supporting terms.",
    "",
    "## How to use this vault",
    "- **Browse** a Map of Content above, then dive into any concept.",
    "- **Follow** the *Related concepts* at the bottom of every note to wander the web.",
    "- **Search** with `Ctrl/Cmd+O` (quick switch) or `Ctrl/Cmd+Shift+F` (full text).",
    "- **Visualize** with Graph view — each category has its own color.",
    "",
    "---",
    "*Generated from `Software_Engineering_Reference.xlsx` (in `_source/`).*",
]
write("Home.md", "\n".join(home))

# ---- Learning Path ----------------------------------------------------------
def pick(cat_sheet, *names):
    """Return [[link]]s for the named concepts that exist in a category."""
    pool = {c["filename"].lower(): c["filename"] for c in by_cat[cat_sheet]}
    pool.update({a.lower(): c["filename"] for c in by_cat[cat_sheet] for a in c["aliases"]})
    out = []
    for n in names:
        if n.lower() in pool:
            out.append(f"[[{pool[n.lower()]}]]")
    return out

lp = [
    "---",
    'title: "Start Here — Learning Path"',
    "tags: [moc]",
    "---",
    "",
    "# 🚦 Start Here — A Learning Path",
    "",
    "> Brand new? Follow this order. Each step links to a Map of Content; "
    "read top-to-bottom, then come back.",
    "",
    "## 1. The universal fundamentals",
    "Read **[[Core Concepts (MOC)|Core Concepts]]** top to bottom. These ideas show up everywhere.",
    "Good first stops: " + ", ".join(pick("Core Concepts & Terms", "Source code", "Programming language", "Function", "Variable", "Data type")) + ".",
    "",
    "## 2. Your toolbox",
    "Skim **[[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]** — the terminal, editors, Git, and containers you'll touch daily.",
    "",
    "## 3. The big picture",
    "Read **[[SDLC & Practices (MOC)|SDLC & Practices]]** to see how software is actually planned, built, tested, and shipped.",
    "",
    "## 4. How code runs",
    "Dip into **[[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]** and **[[Programming Languages (MOC)|Programming Languages]]** to understand what executes your code.",
    "",
    "## 5. Build something end-to-end",
    "Now explore the three layers of a real app as your projects demand:",
    "- **[[Frontend & UX (MOC)|Frontend & UX]]** — what users see.",
    "- **[[Backend & APIs (MOC)|Backend & APIs]]** — the engine room.",
    "- **[[Databases & Data (MOC)|Databases & Data]]** — where information lives.",
    "",
    "## 6. Think in systems",
    "Finally, **[[Architecture & Systems (MOC)|Architecture & Systems]]** ties it together: how big systems are structured.",
    "",
    "---",
    "Back to [[Home]].",
]
write(os.path.join(MAPS, "Start Here — Learning Path.md"), "\n".join(lp))

# ---- Recommended Plugins ----------------------------------------------------
plugins = """---
title: "Recommended Plugins"
tags: [moc]
---

# 🔌 Recommended Plugins

> Core graph/backlink features are already enabled. These **community plugins**
> make the vault even better — install them in Obsidian via
> *Settings → Community plugins → Browse*. (They can't be auto-installed.)

## Highly recommended
- **Dataview** — query your notes like a database. Try a code block:
  ````
  ```dataview
  TABLE sub-category AS "Sub-category"
  FROM #core-concepts
  SORT file.name ASC
  ```
  ````
- **Excalidraw** — sketch architecture diagrams and link them to notes.
- **Style Settings** — fine-tune the graph and theme appearance.

## Nice to have
- **Recent Files** — jump back to what you were reading.
- **Smart Random Note** — surf the vault to discover concepts.
- **Tag Wrangler** — rename/merge tags safely as the vault grows.
- **Mind Map** — turn any note's headings into a mind map.

## Graph view tips
- Each category has its own color (see *Settings → Graph → Groups*).
- Drag the **Home** and **(MOC)** nodes apart — they're your hubs.
- Toggle **orphans** off to focus on the connected web.

---
Back to [[Home]].
"""
write(os.path.join(MAPS, "Recommended Plugins.md"), plugins)

# ---- move the source xlsx into _source/ -------------------------------------
src_root = os.path.join(VAULT, "Software_Engineering_Reference.xlsx")
src_dest = os.path.join(HERE, "Software_Engineering_Reference.xlsx")
if os.path.exists(src_root) and not os.path.exists(src_dest):
    shutil.move(src_root, src_dest)
    moved = "moved to _source/"
elif os.path.exists(src_dest):
    moved = "already in _source/"
else:
    moved = "not found (left as-is)"

print("folders + .obsidian config written")
print(f"MOCs written      : {len(CATS)} + stub index")
print("Home, Learning Path, Recommended Plugins written")
print(f"source xlsx       : {moved}")
