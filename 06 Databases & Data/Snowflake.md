---
title: "Snowflake"
aliases: []
tags: ["databases/more-concepts", "type/concept"]
category: "Databases & Data"
sub-category: "More concepts"
status: new
level: intermediate
---

# Snowflake

> [!abstract] In a nutshell
> A cloud-based data warehouse that stores huge amounts of data and lets teams analyze it quickly, with storage and computing power scaled separately.

## What it is
Snowflake is a place to keep and analyze very large amounts of data, running entirely in the cloud. Companies load data from many sources into Snowflake and then run queries to answer questions like "how many customers signed up last quarter?" — even across billions of rows.

Its clever trick is keeping *storage* (where the data lives) separate from *compute* (the engines that crunch it). That means you can grow your stored data without paying for more processing, or spin up extra processing power for a big report without touching storage. Different teams can even run heavy queries at the same time without slowing each other down.

Think of Snowflake like a giant rented warehouse with separate, on-demand work crews. The goods (your data) sit on the shelves cheaply. When you need work done, you call in exactly as many crews (compute) as you want, and dismiss them when you're finished — paying only for what you use.

> [!tip] Why it matters
> - Handles enormous datasets without you managing any servers or hardware.
> - Separating storage and compute keeps costs flexible and predictable.
> - Multiple teams can query at once without competing for resources.
> - Makes it easy to share live data securely with partners.

## Example
```sql
-- A typical analytics query run inside Snowflake
SELECT region, COUNT(*) AS signups
FROM customers
WHERE signup_date >= '2026-01-01'
GROUP BY region
ORDER BY signups DESC;
```
This counts new customers by region — Snowflake spins up compute to scan the data and returns the answer fast.

## Diagram
```mermaid
flowchart TD
  subgraph Snowflake
    ST[Storage layer: data on cloud disks]
    C1[Compute warehouse: Sales team]
    C2[Compute warehouse: Finance team]
    SV[Services layer: security and management]
  end
  C1 --> ST
  C2 --> ST
  SV --> C1
  SV --> C2
```

> [!warning] Common pitfalls
> - Leaving compute warehouses running when idle, which racks up costs.
> - Assuming Snowflake is a place to run a live app — it's built for analytics, not transactions.
> - Forgetting that bigger warehouses cost more, even for small queries.
> - Loading messy, untransformed data and expecting clean results.

## Review
What is Snowflake?::A cloud data warehouse for storing and analyzing large amounts of data, with storage and compute scaled separately. #flashcard
Why is separating storage from compute useful?::You can grow data cheaply and add processing power on demand without the two affecting each other. #flashcard
What is Snowflake mainly used for?::Analytics on large datasets, not running everyday live application transactions. #flashcard

## Related concepts
- [[Data warehouse]] — the category Snowflake belongs to
- [[SQL]] — the language used to query data in Snowflake
- [[Analytics]] — the main purpose Snowflake serves
- [[dbt]] — a tool often used to transform data inside Snowflake
- [[Cloud computing]] — the foundation Snowflake runs on

> [!info]- Learn more
> - [Snowflake key concepts and architecture - Snowflake Docs](https://docs.snowflake.com/en/user-guide/intro-key-concepts)
> - [What Is Snowflake? A Beginner's Guide - DataCamp](https://www.datacamp.com/blog/what-is-snowflake)
> - [What is Snowflake? - GeeksforGeeks](https://www.geeksforgeeks.org/cloud-computing/what-is-snowflake/)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
