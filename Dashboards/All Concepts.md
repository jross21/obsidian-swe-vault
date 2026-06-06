---
title: "All Concepts"
tags: [dashboard]
---

# 🗂️ All Concepts

> Sortable master table. *(Requires **Dataview**.)*

```dataview
TABLE category AS Category, level AS Level, status AS Status
FROM #type/concept OR #type/language OR #type/tool OR #type/practice
SORT Category ASC, file.name ASC
```

Back to [[Home]].
