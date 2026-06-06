---
title: "Prerequisite Map"
tags: [dashboard]
---

# 🪜 Prerequisite Map

> What to learn first. Each concept lists its `prerequisite::` foundations (more
> beginner-friendly ideas it builds on). *(Requires the **Dataview** plugin.)*

## Concepts and their prerequisites
```dataview
TABLE prerequisite AS "Learn these first", level AS Level
FROM #type/concept OR #type/language OR #type/tool OR #type/practice
WHERE prerequisite
SORT level ASC, file.name ASC
```

## Foundations (things many concepts build on)
```dataview
TABLE length(rows) AS "Unlocks"
FROM #type/concept OR #type/language OR #type/tool OR #type/practice
FLATTEN prerequisite AS p
GROUP BY p AS "Foundation"
SORT length(rows) DESC
LIMIT 25
```

Back to [[Home]].
