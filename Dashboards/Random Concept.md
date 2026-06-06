---
title: "Random Concept"
tags: [dashboard]
---

# 🎲 Random Concept

> Surf the vault — reload this note (or re-run the query) for a new random concept to explore. *(Requires **Dataview** with JS queries.)*

```dataviewjs
const pages = dv.pages().where(p => p.status && p.level && p.category).values;
if (pages.length) {
  const p = pages[Math.floor(Math.random() * pages.length)];
  dv.header(2, p.file.link);
  dv.paragraph(`*${p.category} · ${p.level}*`);
}
```

Feeling lucky three times:
```dataviewjs
const pages = dv.pages().where(p => p.status && p.category).values;
const pick = [];
for (let i = 0; i < 3 && pages.length; i++) pick.push(pages[Math.floor(Math.random() * pages.length)]);
dv.list(pick.map(p => p.file.link));
```

Back to [[Home]].
