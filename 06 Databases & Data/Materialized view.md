---
title: "Materialized view"
aliases: []
tags: ["databases/internals", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Internals"
status: new
level: intermediate
---

# Materialized view

> [!abstract] In a nutshell
> A precomputed, stored result of a query that speeds up reads at the cost of staleness.

## What it is
A materialized view is the saved answer to a query. You write a query once, maybe a heavy one that joins several tables and adds up totals, and the database runs it and stores the result like a regular table. From then on, reading the view is instant because the work is already done.

The catch is freshness. A normal (non-materialized) view re-runs its query every time, so it is always up to date but can be slow. A materialized view is fast but goes **stale**: it only changes when it is **refreshed**, so between refreshes it can be slightly out of date.

Think of it like a printed sales report taped to the office wall. Reading it is instant, but it only shows the numbers from the last time someone printed it. To see the latest figures, someone has to re-run the report, that is the refresh.

> [!tip] Why it matters
> - Speeds up **expensive, repeated queries** like dashboards and reports that aggregate lots of data.
> - Trades a little freshness for a lot of read speed, ideal when "a few minutes old" is fine.
> - **Refresh strategies** let you tune the trade-off: full refresh (recompute everything), incremental (update only what changed), or continuous (update as data arrives).

## Example
A materialized view storing daily sales totals:

```sql
CREATE MATERIALIZED VIEW daily_sales AS
SELECT sale_date, SUM(amount) AS total
FROM orders
GROUP BY sale_date;

-- Later, to bring it up to date:
REFRESH MATERIALIZED VIEW daily_sales;
```

Reports read `daily_sales` instantly; the heavy `SUM` only runs on refresh.

## Diagram
```mermaid
flowchart LR
    Q[Heavy query] -->|run once| MV[(Materialized view)]
    MV -->|instant reads| R[Reports]
    Q -.->|refresh| MV
```

> [!warning] Common pitfalls
> - Forgetting to refresh, so readers silently see stale data.
> - Refreshing too often (or always doing a full refresh) can be as costly as just running the original query.
> - Assuming it is always current; unlike a plain view, a materialized view is only as fresh as its last refresh.

## Review
What does a materialized view store?::The precomputed result of a query, saved like a table for instant reads #flashcard
What is the main trade-off of a materialized view?::Faster reads in exchange for possible staleness between refreshes #flashcard
How does a materialized view differ from a normal view?::A normal view re-runs its query every read (always fresh, slower); a materialized view stores the result (fast, but stale until refreshed) #flashcard

## Related concepts
- [[SQL]] — the language used to define the view's query
- [[Caching]] — a similar idea of storing computed results for speed
- [[Denormalization]] — another read-speed-for-freshness/storage trade-off
- [[Index]] — a different structure that also speeds up reads
- [[Stored procedure]] — another way to push work into the database

> [!info]- Learn more
> - [What is a materialized view? (RisingWave)](https://risingwave.com/blog/what-is-a-materialized-view/)
> - [Materialization view in DBMS (GeeksforGeeks)](https://www.geeksforgeeks.org/dbms/materialization-view-in-dbms/)
> - [Refreshing materialized views (Oracle docs)](https://docs.oracle.com/en/database/oracle/oracle-database/19/dwhsg/refreshing-materialized-views.html)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
