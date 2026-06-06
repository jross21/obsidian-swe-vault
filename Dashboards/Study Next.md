---
title: "Study Next"
tags: [dashboard]
---

# 🎯 Study Next

> Concepts whose prerequisites you've already **learned** — your ideal next steps.
> Mark notes `status: learning` / `learned` and this updates. *(Requires **Dataview** with JS queries enabled.)*

```dataviewjs
const pages = dv.pages().where(p => p.status && p.level && p.category);
const learned = new Set(pages.where(p => p.status == "learned").map(p => p.file.name));
const linkName = l => (l && l.path ? l.path : String(l)).split("/").pop().replace(/\.md$/, "");
const prereqs = p => { let r = p.prerequisite; if (r == null) return []; return Array.isArray(r) ? r : [r]; };
const order = { beginner: 0, intermediate: 1, advanced: 2 };
const ready = pages
  .where(p => p.status == "new")
  .where(p => prereqs(p).every(l => learned.has(linkName(l))))
  .sort(p => order[p.level] ?? 1);
dv.header(3, `${ready.length} concepts ready to learn`);
dv.table(["Concept", "Level", "Category"],
  ready.limit(50).map(p => [p.file.link, p.level, p.category]));
```

Back to [[Home]].
