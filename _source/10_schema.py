#!/usr/bin/env python3
"""Phase A: add level/status + topic tags to every concept & stub note,
and build the Dataview dashboards, the concept template, and the updated
plugins guide.

Rewrites only the YAML frontmatter of existing note files (body untouched)
and keeps concepts.json in sync as the source of truth.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(HERE)
CJSON = os.path.join(HERE, "concepts.json")
data = json.load(open(CJSON))
CATS = data["categories"]
DASH = "Dashboards"
MAPS = "00 Maps of Content"

# concept-note type tags used in Dataview FROM clauses
TYPE_FROM = "#type/concept OR #type/language OR #type/tool OR #type/practice"

# ---- level inference --------------------------------------------------------
ADVANCED = [
    "concurrency", "parallel", "thread", "process", "memory management",
    "garbage collection", "pointer", "microservice", "kubernetes", "distributed",
    "sharding", "replication", "event loop", "closure", "bytecode", "jit",
    "virtual machine", "cap theorem", "idempoten", "message queue", "orchestrat",
    "dependency injection", "consensus", "eventual consistency", "race condition",
    "deadlock", "load balanc", "recursion", "monad", "immutab",
]
BEGINNER_EXTRA = [
    "variable", "function", "data type", "loop", "conditional", "boolean",
    "string", "comment", "syntax", "source code", "operator", "array",
    "file", "folder", "integer", "algorithm",
]


def level_for(filename, subcat, cat_slug, aliases):
    hay = " ".join([filename] + list(aliases) + [subcat]).lower()
    if any(k in hay for k in ADVANCED):
        return "advanced"
    if cat_slug == "core-concepts" and subcat.lower() == "fundamentals":
        return "beginner"
    if any(filename.lower() == b or b in hay for b in BEGINNER_EXTRA):
        return "beginner"
    return "intermediate"


# ---- topic tags -------------------------------------------------------------
TOPICS = {
    "web": ["html", "css", "javascript", "typescript", "react", "vue", "angular",
            "dom", "browser", "frontend", "http", "rest", "api", "spa", "ssr",
            "url", "web", "tailwind", "jsx", "node"],
    "security": ["security", "auth", "encrypt", "tls", "ssl", "oauth", "jwt",
                 "xss", "csrf", "injection", "firewall", "vulnerab", "token",
                 "secret", "hash", "password", "permission", "privilege"],
    "data": ["database", "sql", "nosql", "data ", "query", "index", "schema",
             "etl", "warehouse", "table", "relational", "mongodb", "postgres",
             "redis", "cache", "orm", "transaction", "migration"],
    "performance": ["performance", "caching", "latency", "optimiz", "scal",
                    "throughput", "bandwidth", "load"],
    "devops": ["docker", "container", "kubernetes", "ci/cd", "ci ", "cd ",
               "deploy", "pipeline", "cloud", "infrastructure", "terraform",
               "serverless", "observability", "monitoring", "logging", "devops"],
    "testing": ["test", "tdd", "unit", "integration", "debug", "mock", "qa"],
    "ai": ["machine learning", "neural", "model", "llm", "embedding", "dataset",
           "inference", "training", "ai ", "prompt", "data science", "spark"],
    "architecture": ["architecture", "microservice", "monolith", "event-driven",
                     "message queue", "distributed", "design pattern", "mvc"],
}


def topics_for(filename, subcat, aliases):
    hay = (" " + " ".join([filename] + list(aliases) + [subcat]).lower() + " ")
    out = []
    for topic, kws in TOPICS.items():
        if any(k in hay for k in kws):
            out.append(f"topic/{topic}")
    return out


def yaml_list(items):
    return "[" + ", ".join('"' + i.replace('"', "'") + '"' for i in items) + "]"


def build_fm(rec, is_stub):
    base_tags = [t for t in rec["tags"] if not t.startswith("topic/")]
    topics = topics_for(rec["filename"], rec.get("subcategory", ""), rec.get("aliases", []))
    tags = base_tags + topics
    lvl = level_for(rec["filename"], rec.get("subcategory", ""), rec.get("category_slug", ""), rec.get("aliases", []))
    lines = ["---", f'title: "{rec["title"].replace(chr(34), chr(39))}"',
             f"aliases: {yaml_list(rec['aliases'])}", f"tags: {yaml_list(tags)}"]
    if is_stub:
        lines.append('status: stub')
    else:
        lines.append(f'category: "{rec["category"]}"')
        lines.append(f'sub-category: "{rec.get("subcategory","")}"')
        lines.append("status: new")
    lines.append(f"level: {lvl}")
    lines.append("---")
    return "\n".join(lines), tags, lvl, topics


def rewrite_frontmatter(path, new_fm):
    with open(path) as f:
        text = f.read()
    lines = text.split("\n")
    if lines[0].strip() != "---":
        # no frontmatter -> prepend
        with open(path, "w") as f:
            f.write(new_fm + "\n\n" + text)
        return
    # find closing ---
    end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    new_text = new_fm + "\n" + "\n".join(lines[end + 1:])
    with open(path, "w") as f:
        f.write(new_text)


# ---- apply to concepts + stubs ----------------------------------------------
updated = 0
for rec in data["concepts"]:
    fm, tags, lvl, topics = build_fm(rec, is_stub=False)
    rec["frontmatter_block"] = fm
    rec["tags"] = tags
    rec["level"] = lvl
    rec["status"] = "new"
    rec["topics"] = topics
    path = os.path.join(VAULT, rec["folder"], rec["filename"] + ".md")
    if os.path.exists(path):
        rewrite_frontmatter(path, fm)
        updated += 1

for rec in data["stubs"]:
    rec.setdefault("subcategory", "")
    rec.setdefault("category_slug", "")
    fm, tags, lvl, topics = build_fm(rec, is_stub=True)
    rec["frontmatter_block"] = fm
    rec["tags"] = tags
    rec["level"] = lvl
    rec["topics"] = topics
    path = os.path.join(VAULT, data["stub_folder"], rec["filename"] + ".md")
    if os.path.exists(path):
        rewrite_frontmatter(path, fm)
        updated += 1

json.dump(data, open(CJSON, "w"), indent=2, ensure_ascii=False)


# ---- dashboards -------------------------------------------------------------
def write(relpath, content):
    p = os.path.join(VAULT, relpath)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write(content.rstrip() + "\n")


os.makedirs(os.path.join(VAULT, DASH), exist_ok=True)

write(os.path.join(DASH, "Progress.md"), f"""---
title: "Progress"
tags: [dashboard]
---

# 📊 Progress

> Track what you've learned. Edit a concept's `status:` (new → learning → learned) and these update.
> *(Requires the **Dataview** plugin — see [[Recommended Plugins]].)*

## By status
```dataview
TABLE WITHOUT ID key AS Status, length(rows) AS Count
FROM {TYPE_FROM}
GROUP BY status AS key
SORT key ASC
```

## Currently learning
```dataview
LIST
FROM {TYPE_FROM}
WHERE status = "learning"
SORT file.name ASC
```

## Not started yet
```dataview
TABLE WITHOUT ID rows.file.link AS "To learn"
FROM {TYPE_FROM}
WHERE status = "new"
GROUP BY category
```

Back to [[Home]].
""")

write(os.path.join(DASH, "By Difficulty.md"), f"""---
title: "By Difficulty"
tags: [dashboard]
---

# 🎚️ Browse by Difficulty

> *(Requires the **Dataview** plugin.)*

```dataview
TABLE WITHOUT ID rows.file.link AS Concepts, length(rows) AS Count
FROM {TYPE_FROM}
GROUP BY level
SORT level ASC
```

Back to [[Home]].
""")

write(os.path.join(DASH, "Browse by Topic.md"), f"""---
title: "Browse by Topic"
tags: [dashboard]
---

# 🏷️ Browse by Topic

> Cross-cutting themes that span categories. *(Requires **Dataview**.)*

```dataview
TABLE WITHOUT ID rows.file.link AS Concepts
FROM #topic/web OR #topic/security OR #topic/data OR #topic/performance OR #topic/devops OR #topic/testing OR #topic/ai OR #topic/architecture
FLATTEN file.etags AS tag
WHERE startswith(tag, "#topic/")
GROUP BY tag AS Topic
```

Back to [[Home]].
""")

write(os.path.join(DASH, "All Concepts.md"), f"""---
title: "All Concepts"
tags: [dashboard]
---

# 🗂️ All Concepts

> Sortable master table. *(Requires **Dataview**.)*

```dataview
TABLE category AS Category, level AS Level, status AS Status
FROM {TYPE_FROM}
SORT category ASC, file.name ASC
```

Back to [[Home]].
""")

# ---- concept template (Templater) -------------------------------------------
write(os.path.join("_templates", "Concept.md"), """---
title: "<% tp.file.title %>"
aliases: []
tags: ["", "type/concept"]
category: ""
sub-category: ""
status: new
level: intermediate
---

# <% tp.file.title %>

> One-sentence plain-English essence.

## What it is
Explain in plain English, with a relatable analogy.

## Why it matters
When you'd use it / why it's important.

## Example
```text
A concrete example.
```

## Diagram
```mermaid
flowchart LR
  A[Input] --> B[Process] --> C[Output]
```

## Common pitfalls
- A common mistake or misconception.

## Review
- What is <% tp.file.title %>?::Your answer here. #flashcard

## Related concepts
- [[ ]]

## Learn more
- [Title](https://example.com)

---
*Part of [[ ]]*
""")

# ---- updated plugins guide --------------------------------------------------
write(os.path.join(MAPS, "Recommended Plugins.md"), """---
title: "Recommended Plugins"
tags: [moc]
---

# 🔌 Recommended Plugins

> Core graph/backlink features work out of the box. Three **community plugins**
> unlock the interactive features in this vault. Install each via
> *Settings → Community plugins → Browse* (you may need to turn on Community
> plugins first). They can't be auto-installed.

## Required for the new features
- **Dataview** — powers every note in [[Progress|Dashboards]] (Progress, By Difficulty,
  Browse by Topic, All Concepts). Without it those code blocks show as plain text.
- **Spaced Repetition** — turns the `## Review` section of each note into flashcards.
  Default settings work; it already looks for the `#flashcard` tag and `Question::Answer`
  lines. Start a review from the command palette: *Spaced Repetition: Review flashcards*.
- **Templater** — use `_templates/Concept.md` to add new concepts consistently
  (point Templater's template folder at `_templates`).

## Nice to have
- **Excalidraw** — freehand diagrams alongside the Mermaid ones.
- **Recent Files**, **Smart Random Note**, **Tag Wrangler**.

## How studying works here
1. Browse or search to a concept and read it.
2. Set its `status:` to `learning`, then `learned` as you go — [[Progress]] tracks the rest.
3. Run a **Spaced Repetition** review session to drill the flashcards.
4. Use [[By Difficulty]] to start with `beginner` notes and work up.

---
Back to [[Home]].
""")

print(f"frontmatter updated on {updated} notes")
print("dashboards written: Progress, By Difficulty, Browse by Topic, All Concepts")
print("template + plugins guide written")
# quick level distribution
from collections import Counter
lc = Counter(c["level"] for c in data["concepts"])
print("concept level distribution:", dict(lc))
tc = Counter(t for c in data["concepts"] for t in c["topics"])
print("topic tag counts:", dict(tc))
