---
title: "OLTP vs OLAP"
aliases: []
tags: ["databases/internals", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Internals"
status: new
level: intermediate
---

# OLTP vs OLAP

> [!abstract] In a nutshell
> Transactional databases for fast day-to-day writes versus analytical ones for big read-heavy queries.

## What it is
OLTP and OLAP are two different jobs a database can be built for. OLTP (Online Transaction Processing) is for the live, everyday operations of an app — placing an order, transferring money, booking a seat. These are lots of small, fast reads and writes touching just a row or two at a time.

OLAP (Online Analytical Processing) is for analysis — answering big questions like "what were our total sales by region over the last three years?" These queries scan and summarize huge amounts of historical data, and they prioritize fast reading over fast writing. OLTP and OLAP systems are usually tuned in opposite directions: OLTP often stores data by rows so a full record is quick to fetch and update, while OLAP often stores data by columns so it can crunch one field across millions of records efficiently.

Think of a busy restaurant. OLTP is the cash register at the counter: quick, constant, one order at a time. OLAP is the accountant in the back office at month's end, pulling all those receipts together to find trends and totals. Same business, very different tools.

> [!tip] Why it matters
> - Using the wrong type hurts you: heavy analytics on your live OLTP database can slow down customer transactions.
> - Most companies run both — an OLTP database for the app and a separate OLAP system (often a [[data warehouse]]) for reporting.
> - Knowing the split explains why data is regularly copied (via ETL/ELT pipelines) from operational systems into analytical ones.
> - It clarifies why row-oriented vs column-oriented storage exists.

## Example
The same data, two different workloads:

```text
OLTP query: "Insert one new order for customer #842"
            → touches a few rows, runs in milliseconds, happens thousands of times/sec

OLAP query: "Average order value per country for every month of 2024"
            → scans millions of rows, runs in seconds, happens a few times a day
```

## Diagram
```mermaid
flowchart LR
    App[Live application] -->|small fast writes| OLTP[(OLTP database)]
    OLTP -->|ETL copies data| OLAP[(OLAP / data warehouse)]
    OLAP -->|big analytical reads| BI[Reports and dashboards]
```

> [!warning] Common pitfalls
> - Running heavy analytical queries directly against the OLTP database and degrading app performance.
> - Expecting an OLAP system to handle thousands of tiny live writes per second — it's not built for that.
> - Forgetting that OLAP data is usually a slightly delayed copy, not perfectly real-time.
> - Confusing the row-vs-column storage detail with the higher-level workload distinction.

## Review
What is OLTP optimized for?::Many small, fast reads and writes for live, day-to-day transactions. #flashcard
What is OLAP optimized for?::Complex, read-heavy queries that scan and aggregate large amounts of historical data. #flashcard
Why keep OLTP and OLAP systems separate?::So heavy analytics don't slow down live transactions, and each can be tuned for its workload. #flashcard

## Related concepts
- [[Data warehouse]] — a common home for OLAP workloads.
- [[Data lake]] — raw storage that often feeds analytical (OLAP) systems.
- [[ETL]] — the pipeline that moves data from OLTP into OLAP.
- Database transaction — the unit of work at the heart of OLTP.
- Column-oriented database — the storage style favored by OLAP.

> [!info]- Learn more
> - [OLTP vs OLAP (AWS)](https://aws.amazon.com/compare/the-difference-between-olap-and-oltp/)
> - [OLAP vs. OLTP: What's the Difference? (IBM)](https://www.ibm.com/think/topics/olap-vs-oltp)
> - [Difference Between OLAP and OLTP (GeeksforGeeks)](https://www.geeksforgeeks.org/dbms/difference-between-olap-and-oltp-in-dbms/)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
