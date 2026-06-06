---
title: "Relational vs NoSQL databases"
tags: ["comparison", "type/comparison", "topic/data"]
status: new
level: intermediate
---

# Relational vs NoSQL databases

> A [[Relational database]] stores data in structured tables with a fixed [[Schema]] and joins, while a [[NoSQL database]] trades rigid structure for flexible models that scale out more easily.

## TL;DR
Reach for a [[Relational database]] when your data is structured and relationships and consistency matter; reach for a [[NoSQL database]] when you need flexible schemas, huge scale, or specialized data shapes.

## Side by side
| Aspect | [[Relational database]] | [[NoSQL database]] |
| --- | --- | --- |
| Data model | Tables of rows and columns | Documents, key-value, graph, wide-column |
| Schema | Fixed and enforced | Flexible or schema-less |
| Relationships | Joins across tables | Often denormalized or embedded |
| Query language | [[SQL]] | Varies per engine |
| Consistency | Strong via [[ACID]] | Often eventual via BASE |
| Scaling | Usually scale up | Designed to scale out |
| Best fit | Structured, related data | Large, varied, fast-changing data |

## When to use which
- **Choose [[Relational database]] when** … data is highly structured, you rely on complex joins, or you need strong transactional guarantees like [[ACID]].
- **Choose [[NoSQL database]] when** … schemas change often, you need horizontal scale across many machines, or your data fits a document, graph, or key-value shape.

## Related
- [[Relational database]]
- [[NoSQL database]]
- [[SQL]]
- [[ACID]]
- [[Schema]]

---
*A cheat sheet · part of [[Comparisons & Cheat Sheets (MOC)|Comparisons]]*
