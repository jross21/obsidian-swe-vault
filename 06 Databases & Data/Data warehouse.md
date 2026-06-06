---
title: "Data warehouse"
aliases: []
tags: ["databases/analytics", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Analytics"
status: new
level: intermediate
---

# Data warehouse

> [!abstract] In a nutshell
> A database optimized for analyzing large volumes of historical data, not day-to-day app use.

## What it is
A data warehouse is a special kind of database built for answering big analytical questions across huge amounts of data — things like "what were our total sales by region for the last five years?" It's tuned for reading and crunching enormous datasets, not for the rapid, tiny reads and writes that a live app does.

The database powering your app (often a [[Relational database]]) is built for speed on small operations: look up one user, save one order. A data warehouse is the opposite — it happily scans billions of rows to produce a report, but it's not where your app reads a single customer's profile in real time.

Think of it like the difference between your kitchen and a massive industrial food warehouse. The kitchen is small and fast for making one meal right now. The warehouse stores everything in bulk, organized for moving large quantities efficiently — perfect when you need to count and analyze the whole inventory, not cook a single dish.

> [!tip] Why it matters
> - It's where companies run business intelligence and [[Analytics]] at scale.
> - Keeps heavy reporting queries off your live app database, so customers don't see slowdowns.
> - Pulls data from many sources into one place for a unified view of the business.
> - Designed to handle "big" questions over years of history without falling over.

## Example
Popular data warehouses include **[[Snowflake]]** and **BigQuery**. A company might load all its sales, marketing, and support data into one, then ask:
```sql
SELECT region, SUM(amount)
FROM sales
WHERE year >= 2021
GROUP BY region;
```
Data usually arrives via an [[ETL]] process that extracts it from sources and loads it in.

> [!warning] Common pitfalls
> - Using a warehouse as your app's main database — it's slow for the tiny, frequent reads apps need.
> - Expecting data to appear instantly; warehouses are often loaded in batches, so data can be hours old.
> - Underestimating cost: scanning huge datasets repeatedly can get expensive fast.
> - Confusing a data warehouse (structured, analysis-ready) with a "data lake" (raw, unprocessed storage).

## Review
How does a data warehouse differ from the database powering an app?::An app database is tuned for fast, tiny reads and writes (one user, one order); a warehouse is tuned to scan billions of rows for big analytical reports. #flashcard
Why keep heavy reporting queries on a warehouse instead of the live database?::So expensive analytical scans don't slow down the live app that customers depend on. #flashcard
How does a data warehouse differ from a data lake?::A warehouse holds structured, analysis-ready data, while a data lake holds raw, unprocessed storage. #flashcard

> [!info]- Learn more
> - [Data Warehouse vs. Database: 7 Key Differences (Integrate.io)](https://www.integrate.io/blog/data-warehouse-vs-database-what-are-the-key-differences/)
> - [Database vs Data Warehouse: A Comparative Review (Health Catalyst)](https://www.healthcatalyst.com/learn/insights/database-vs-data-warehouse-a-comparative-review)

## Related concepts
- [[ETL]] — Processes to Extract data from sources, Transform it, and Load it into a warehouse (order varies).
- [[Snowflake]]
- [[Analytics]]

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
