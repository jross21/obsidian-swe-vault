---
title: "By Difficulty"
tags: [dashboard]
---

# 🎚️ Browse by Difficulty

> *(Requires the **Dataview** plugin.)*

```dataview
TABLE WITHOUT ID rows.file.link AS Concepts, length(rows) AS Count
FROM #type/concept OR #type/language OR #type/tool OR #type/practice
GROUP BY level
SORT level ASC
```

Back to [[Home]].
