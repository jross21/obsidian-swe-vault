---
title: "Weakest Areas"
tags: [dashboard]
---

# 🩹 Weakest Areas

> Where you have the most still-unlearned concepts — good places to focus. *(Requires **Dataview** with JS queries.)*

```dataviewjs
const pages = dv.pages().where(p => p.status && p.category);
const cats = {};
for (const p of pages) {
  const c = p.category;
  cats[c] = cats[c] || { n: 0, t: 0 };
  cats[c].t++;
  if (p.status != "learned") cats[c].n++;
}
const rows = Object.entries(cats)
  .map(([c, v]) => [c, v.n, `${Math.round((100 * v.n) / v.t)}% remaining`])
  .sort((a, b) => b[1] - a[1]);
dv.table(["Category", "Not yet learned", "Remaining"], rows);
```

By difficulty still to do:
```dataviewjs
const pages = dv.pages().where(p => p.status && p.level && p.status != "learned");
const lv = {};
for (const p of pages) lv[p.level] = (lv[p.level] || 0) + 1;
dv.table(["Level", "Remaining"], ["beginner","intermediate","advanced"].filter(l=>lv[l]).map(l => [l, lv[l]]));
```

Back to [[Home]].
