---
title: "Denormalization"
aliases: []
tags: ["databases/design", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Design"
status: new
level: intermediate
---

# Denormalization

> [!abstract] In a nutshell
> Deliberately duplicating data to speed up reads, trading storage and update complexity for performance.

## What it is
Denormalization is the practice of intentionally storing the same piece of data in more than one place, or pre-combining data, so that reading it is faster. It is the deliberate opposite of normalization, where each fact is stored exactly once to avoid duplication.

The reason to do this is **joins**. In a tidy, normalized database, answering a question often means stitching several tables together at read time, which can be slow. By keeping a copy of the data right where it is needed, you skip the stitching and read it directly.

Imagine a restaurant menu. Strictly, the kitchen could store ingredient prices in one list and dish names in another, and add them up every time you order. Instead, the menu just prints the final price next to each dish. That printed price is denormalized data: faster to read, but if an ingredient price changes, someone has to reprint the menu.

> [!tip] Why it matters
> - Speeds up **read-heavy systems** by cutting down on expensive joins.
> - Simplifies the queries your application has to write.
> - Comes with real costs: more **storage**, harder **writes** (you must update every copy), and risk of data getting out of sync.
> - Best used selectively, often on top of an otherwise normalized design, where a specific query is a bottleneck.

## Example
Instead of joining `orders` to `customers` to show a name, store the name on the order too:

```sql
-- Normalized: name lives only in customers, joined at read time
SELECT o.id, c.name FROM orders o JOIN customers c ON o.customer_id = c.id;

-- Denormalized: name copied onto orders, no join needed
SELECT id, customer_name FROM orders;
```

The second query is faster, but if a customer renames, every order copy must be updated.

## Diagram
```mermaid
flowchart TB
    subgraph Normalized
        O1[orders: customer_id] --> C1[customers: name]
    end
    subgraph Denormalized
        O2[orders: customer_id + customer_name]
    end
```

> [!warning] Common pitfalls
> - **Update anomalies**: change a value in one place, forget the copies, and your data disagrees with itself.
> - Denormalizing everything by default instead of only where reads are proven slow.
> - Underestimating the extra write logic and storage needed to keep copies consistent.

## Review
What is denormalization?::Deliberately duplicating or pre-combining data to make reads faster #flashcard
What is the main trade-off of denormalization?::Faster reads in exchange for more storage, harder writes, and risk of inconsistency #flashcard
What is an update anomaly?::When duplicated data is changed in one place but not its copies, leaving the data inconsistent #flashcard

## Related concepts
- [[Normalization]] — the opposite practice of storing each fact exactly once
- [[Relational database]] — where the normalize/denormalize trade-off lives
- [[Materialized view]] — a managed way to store precomputed, read-fast results
- [[Caching]] — another approach to speeding up reads with stored copies
- [[Index]] — a different read-speed tool that does not duplicate data

> [!info]- Learn more
> - [Denormalization: when and how to use it (DataCamp)](https://www.datacamp.com/tutorial/denormalization)
> - [Normalization vs denormalization (Exasol)](https://www.exasol.com/hub/database/normalization-vs-denormalization/)
> - [Data denormalization: the complete guide (Splunk)](https://www.splunk.com/en_us/blog/learn/data-denormalization.html)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
