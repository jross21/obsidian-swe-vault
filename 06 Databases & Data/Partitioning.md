---
title: "Partitioning"
aliases: []
tags: ["databases/scaling", "type/concept", "topic/data", "topic/performance"]
category: "Databases & Data"
sub-category: "Scaling"
status: new
level: advanced
---

# Partitioning

> [!abstract] In a nutshell
> Splitting a large table into smaller pieces by a key to improve performance and manageability.

## What it is
Partitioning means taking one huge table and breaking it into smaller chunks called partitions, based on the value of a chosen column (the **partition key**). To the application it still looks like a single table, but underneath the data is organized into manageable pieces.

There are two common shapes. **Horizontal partitioning** splits by rows, for example, all 2024 orders in one partition and 2025 orders in another. **Vertical partitioning** splits by columns, for example, keeping hot fields like name and email in one place and rarely-used fields like a long bio in another. When horizontal partitions are spread across separate servers, that is called **sharding**.

Think of a giant filing cabinet stuffed with one year's paperwork. Instead of one overflowing drawer, you label drawers by month. When you need March's papers, you open just that drawer rather than digging through everything.

> [!tip] Why it matters
> - Queries can **skip irrelevant partitions** (read only March's drawer), speeding up reads.
> - Makes **maintenance** easier: you can archive or drop an old partition without touching the rest.
> - Enables **horizontal scaling** (sharding) by spreading data across many servers instead of buying one giant machine.

## Example
A PostgreSQL table partitioned by date range:

```sql
CREATE TABLE orders (id INT, order_date DATE, amount NUMERIC)
PARTITION BY RANGE (order_date);

CREATE TABLE orders_2024 PARTITION OF orders
  FOR VALUES FROM ('2024-01-01') TO ('2025-01-01');
```

A query filtering on 2024 dates only scans `orders_2024`, ignoring the rest.

## Diagram
```mermaid
flowchart TB
    T[orders table] --> P1[orders_2023]
    T --> P2[orders_2024]
    T --> P3[orders_2025]
```

> [!warning] Common pitfalls
> - Picking a poor **partition key** that bunches most data into one partition (a "hot" partition), defeating the purpose.
> - Queries that do not filter on the partition key still scan every partition, so plan keys around your real queries.
> - Confusing partitioning (within one database) with sharding (across multiple servers); sharding adds cross-server complexity like distributed joins.

## Review
What is partitioning?::Splitting a large table into smaller pieces by a partition key to improve performance and manageability #flashcard
What is the difference between horizontal and vertical partitioning?::Horizontal splits by rows; vertical splits by columns #flashcard
How does partitioning relate to sharding?::Sharding is horizontal partitioning where the partitions are spread across separate servers #flashcard

## Related concepts
- [[Sharding]] — horizontal partitioning across multiple servers
- [[Scalability]] — partitioning is a key technique for scaling data
- [[Index]] — another structure for speeding up data access
- [[Replication]] — copying data, often combined with partitioning
- [[Database]] — the system being partitioned

> [!info]- Learn more
> - [Horizontal and vertical partitioning (Baeldung)](https://www.baeldung.com/cs/databases-horizontal-vertical-partitioning)
> - [Database partitioning vs sharding (SingleStore)](https://www.singlestore.com/blog/database-sharding-vs-partitioning-whats-the-difference/)
> - [Database sharding strategies: horizontal vs vertical partitioning (GoCodeo)](https://www.gocodeo.com/post/database-sharding-strategies-horizontal-vs-vertical-partitioning-explained)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
