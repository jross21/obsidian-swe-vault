---
title: "Data lakehouse"
aliases: []
tags: ["databases/data-engineering", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Data engineering"
status: new
level: intermediate
---

# Data lakehouse

> [!abstract] In a nutshell
> An architecture that combines a data lake's flexibility with a warehouse's structure and performance.

## What it is
A data lakehouse is a way of storing and analyzing data that blends two older approaches into one. A [[Data lake]] is cheap, flexible storage that holds raw data of any kind, structured tables, messy logs, images, whatever, but it can be slow and chaotic to query. A [[Data warehouse]] is highly organized and fast for analytics, but rigid and expensive. A lakehouse tries to give you the best of both.

It does this by keeping data in low-cost cloud storage (like a lake) but adding a smart "table layer" on top. This layer brings warehouse-style features such as schema enforcement, ACID transactions, indexing, and governance, so the same data is both cheap to store and fast to query.

Picture a giant warehouse full of unsorted boxes (the data lake): cheap to fill, but a nightmare to find anything. A lakehouse is that same warehouse after you add labeled shelves, an index card catalog, and rules about where things go. You still benefit from cheap bulk storage, but now you can grab exactly what you need quickly and trust that it is organized.

> [!tip] Why it matters
> - **One platform, fewer silos:** You avoid running separate systems for machine learning and business intelligence, reducing duplication and cost.
> - **Single source of truth:** All workloads read the same governed data, so dashboards and models stay consistent.
> - **Handles any data:** Structured, semi-structured, and unstructured data all live together at low cost.
> - **Fresh and fast:** Open table formats add warehouse-grade performance without copying data around.

## Example
Open table formats like Delta Lake, Apache Iceberg, and Apache Hudi are what make a plain data lake behave like a lakehouse. A query feels just like hitting a warehouse:

```sql
-- Querying a lakehouse table stored as cheap files,
-- but with warehouse-style speed and ACID guarantees
SELECT region, SUM(revenue) AS total
FROM sales_iceberg_table
WHERE order_date >= '2026-01-01'
GROUP BY region;
```

The data lives as files in object storage, yet the table format gives you reliable, fast SQL over it.

## Diagram
```mermaid
flowchart TD
    A[Raw data: structured, semi, unstructured] --> B[Cheap cloud object storage]
    B --> C[Open table format layer]
    C --> D[ACID transactions and schema enforcement]
    C --> E[BI and analytics]
    C --> F[Machine learning]
```

> [!warning] Common pitfalls
> - **Thinking the file format alone is enough:** Without an open table format, a lake stays a lake; the metadata layer is what makes it a lakehouse.
> - **Skipping governance:** Cheap storage tempts teams to dump everything, recreating the "data swamp" the lakehouse was meant to fix.
> - **Expecting it to beat warehouses at everything:** For some narrow high-concurrency workloads, a tuned warehouse can still win.
> - **Underestimating table maintenance:** Lakehouse tables need compaction and cleanup to stay performant.

## Review
What two systems does a data lakehouse combine::The low-cost flexible storage of a data lake with the structure and query performance of a data warehouse. #flashcard
What makes a data lake behave like a lakehouse::An open table format layer such as Delta Lake, Iceberg, or Hudi that adds schema enforcement, ACID transactions, and indexing. #flashcard
What is a key benefit of using one lakehouse platform::It removes silos so BI and machine learning read the same governed data, cutting duplication and cost. #flashcard

## Related concepts
- [[Data lake]] — the flexible raw-storage half of the lakehouse.
- [[Data warehouse]] — the structured, high-performance half it borrows from.
- ACID transactions — the reliability guarantee the table layer brings to cheap storage.
- [[Schema evolution]] — how lakehouse tables change shape safely over time.
- [[Data pipeline]] — the flows that load and transform data into the lakehouse.

> [!info]- Learn more
> - [What is a Data Lakehouse? — AWS](https://aws.amazon.com/what-is/data-lakehouse/)
> - [Data Warehouses vs. Data Lakes vs. Data Lakehouses — IBM](https://www.ibm.com/think/topics/data-warehouse-vs-data-lake-vs-data-lakehouse)
> - [What is a Data Lakehouse? Architecture & Benefits — Google Cloud](https://cloud.google.com/discover/what-is-a-data-lakehouse)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
