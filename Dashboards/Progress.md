---
title: "Progress"
tags: [dashboard]
---

# 📊 Progress

> Track what you've learned. Edit a concept's `status:` (new → learning → learned) and these update.
> *(Requires the **Dataview** plugin — see [[Recommended Plugins]].)*

## By status
```dataview
TABLE WITHOUT ID key AS Status, length(rows) AS Count
FROM #type/concept OR #type/language OR #type/tool OR #type/practice
GROUP BY status AS key
SORT key ASC
```

## Currently learning
```dataview
LIST
FROM #type/concept OR #type/language OR #type/tool OR #type/practice
WHERE status = "learning"
SORT file.name ASC
```

## Not started yet
```dataview
TABLE WITHOUT ID rows.file.link AS "To learn"
FROM #type/concept OR #type/language OR #type/tool OR #type/practice
WHERE status = "new"
GROUP BY category
```

Back to [[Home]].
