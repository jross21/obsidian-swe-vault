---
title: "Progress Bars"
tags: [dashboard]
---

# 📈 Progress by Category

> Visual progress per category as you mark concepts `learned`. *(Requires **Dataview** with JS queries.)*

```dataviewjs
const pages = dv.pages().where(p => p.status && p.category);
const cats = {};
for (const p of pages) {
  const c = p.category;
  cats[c] = cats[c] || { t: 0, l: 0, ing: 0 };
  cats[c].t++;
  if (p.status == "learned") cats[c].l++;
  else if (p.status == "learning") cats[c].ing++;
}
const rows = Object.entries(cats).sort().map(([c, v]) => {
  const pct = v.t ? Math.round((100 * v.l) / v.t) : 0;
  const filled = Math.round(pct / 5);
  const bar = "█".repeat(filled) + "░".repeat(20 - filled);
  return [c, `${bar} ${pct}%`, `${v.l} ✓ · ${v.ing} ◐ · ${v.t} total`];
});
const totalT = Object.values(cats).reduce((s, v) => s + v.t, 0);
const totalL = Object.values(cats).reduce((s, v) => s + v.l, 0);
dv.header(3, `Overall: ${totalL}/${totalT} learned (${Math.round(100*totalL/totalT)}%)`);
dv.table(["Category", "Progress", "Counts"], rows);
```

Back to [[Home]].
