---
title: "Data lake"
aliases: []
tags: ["databases/analytics", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Analytics"
status: new
level: intermediate
---

# Data lake

> [!abstract] In a nutshell
> A central store that holds huge amounts of raw data in any format until it's needed.

## What it is
A data lake is a single, central place to dump *all* of an organization's data in its original, raw form — no matter the shape or source. Spreadsheets, JSON logs, images, video, sensor readings, database exports: it all goes in as-is, without first being cleaned or fit into a rigid structure.

The key idea is "schema-on-read." A traditional [[data warehouse]] makes you decide the structure *before* you store data ("schema-on-write"). A data lake flips that: you store first, and only impose structure later, when you actually read the data for a specific question. This makes it cheap and flexible to keep everything now and figure out how to use it later. Data lakes typically sit on inexpensive object storage like Amazon S3.

Picture an actual lake fed by many rivers. Every stream pours in its water unchanged; the lake just holds it all. When you need clean drinking water, you pull some out and filter it for that purpose. The lake itself stays raw and all-encompassing.

> [!tip] Why it matters
> - Cheap storage for massive volumes of data you might want later, even if you don't know how yet.
> - Handles structured, semi-structured, and unstructured data in one place — great for machine learning and exploratory analytics.
> - Lets data scientists and engineers explore raw data without waiting for it to be pre-modeled.
> - Underpins modern "data lakehouse" platforms that blend lake flexibility with warehouse-style querying.

## Example
What might land in a retailer's data lake, untouched:

```text
/raw/web-logs/2026-06-05/*.json        ← clickstream events
/raw/pos-exports/store-014.csv          ← point-of-sale records
/raw/product-images/*.jpg               ← catalog photos
/raw/sensor-feeds/warehouse-temp.parquet← IoT readings
```

Later, an analyst applies structure on read: "parse these JSON logs into a table of page views."

## Diagram
```mermaid
flowchart LR
    A[App logs] --> L[(Data lake — raw storage)]
    B[Database exports] --> L
    C[Images and video] --> L
    D[Sensor data] --> L
    L -->|schema applied on read| E[Analytics]
    L -->|schema applied on read| F[Machine learning]
```

> [!warning] Common pitfalls
> - Letting it become a "data swamp": dumping everything with no catalog, governance, or quality, so nothing is findable or trustworthy.
> - Confusing it with a [[data warehouse]] — a lake stores raw data; a warehouse stores cleaned, structured data.
> - Skipping metadata and access controls, making the lake unusable or insecure at scale.
> - Assuming raw data is analysis-ready; it usually needs cleaning before it's reliable.

## Review
What is a data lake?::A central store holding huge amounts of raw data in any format until it's needed. #flashcard
What does "schema-on-read" mean?::Structure is applied when data is read, not when it is stored. #flashcard
What is a "data swamp"?::A data lake gone bad — disorganized, ungoverned, and full of unusable data. #flashcard

## Related concepts
- [[Data warehouse]] — stores cleaned, structured data with schema-on-write.
- [[OLTP vs OLAP]] — data lakes mostly feed analytical (OLAP) workloads.
- [[ETL]] — pipelines that move data into and out of a lake.
- Object storage — the cheap storage layer data lakes are built on.
- Big data — the large-scale data challenge lakes are designed for.

> [!info]- Learn more
> - [What is a Data Lake? (Microsoft Azure)](https://azure.microsoft.com/en-us/resources/cloud-computing-dictionary/what-is-a-data-lake)
> - [Data Lakes vs Data Warehouses Explained (Databricks)](https://www.databricks.com/blog/data-lakes-vs-data-warehouses-what-your-organization-needs-know)
> - [Data Warehouse vs. Data Lake vs. Data Lakehouse (IBM)](https://www.ibm.com/think/topics/data-warehouse-vs-data-lake-vs-data-lakehouse)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
