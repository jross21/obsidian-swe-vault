---
title: "SQL vs NoSQL"
tags: ["comparison", "type/comparison", "topic/data"]
status: new
level: intermediate
---

# SQL vs NoSQL

> [[SQL]] databases store data in rigid, related tables with a fixed schema, while a [[NoSQL database]] trades that structure for flexible, schema-light models that scale out more easily.

## TL;DR
Reach for [[SQL]] when your data is highly structured and you need strong consistency and complex queries; reach for a [[NoSQL database]] when you need flexible schemas, huge horizontal scale, or to model data that doesn't fit neatly into tables.

## Side by side
| Aspect | [[SQL]] | [[NoSQL database]] |
| --- | --- | --- |
| Data model | Tables with rows and columns | Documents, key-value, wide-column, or graph |
| Schema | Fixed and enforced up front | Flexible or schema-less |
| Scaling | Mostly vertical (bigger box) | Mostly horizontal (more nodes) |
| Consistency | Strong ACID Transactions | Often eventual, tunable |
| Querying | Rich joins via [[SQL]] | Simpler queries, app-side joins |
| Best fit | Relational, transactional data | High-volume, evolving, denormalized data |
| Examples | PostgreSQL, MySQL | MongoDB, Redis, Cassandra |

## When to use which
- **Choose [[SQL]] when** … your data is relational and well-defined; you need ACID Transactions and strong guarantees; you rely on complex joins and reporting.
- **Choose [[NoSQL database]] when** … your schema changes often or varies per record; you need to scale writes/reads across many machines; you store large volumes of semi-structured data.

## Related
- [[SQL]]
- [[NoSQL database]]
- ACID Transactions
- [[Database Index]]

---
*A cheat sheet · part of [[Comparisons & Cheat Sheets (MOC)|Comparisons]]*
