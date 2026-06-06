---
title: "Data pipeline"
aliases: ["Pipeline"]
tags: ["databases/analytics", "type/concept", "topic/data", "topic/devops"]
category: "Databases & Data"
sub-category: "Analytics"
status: new
level: intermediate
---

# Data pipeline

> [!abstract] In a nutshell
> An automated flow that moves and processes data from source to destination.

## What it is
A data pipeline is an automated series of steps that takes data from one place, optionally cleans or reshapes it along the way, and delivers it somewhere useful — like a [[Data warehouse]], a dashboard, or another app. Once set up, it runs on its own, on a schedule or whenever new data arrives, so people don't have to move data by hand.

The "pipeline" name is literal: data flows through a connected series of stages, each doing one job before passing it to the next. A common pattern inside a pipeline is [[ETL]] (Extract, Transform, Load), but a pipeline can include many other steps too, like validation or alerting.

Picture a factory conveyor belt. Raw parts go on at one end, pass through stations that wash, assemble, and inspect them, and finished products come out the other end — automatically, again and again. A data pipeline is that conveyor belt for data.

> [!tip] Why it matters
> - Keeps analytics, dashboards, and downstream systems supplied with fresh data automatically.
> - Removes slow, error-prone manual steps like exporting and re-uploading files.
> - Makes data flow repeatable and reliable, so the same process runs the same way every time.
> - Provides a single place to monitor, retry, and fix data movement when something goes wrong.

## Example
A nightly pipeline syncs the day's sales: at midnight it pulls new orders from the app's database, cleans them up, and loads them into the warehouse so the morning's reports are ready. Tools like Airflow are often used to schedule and orchestrate these steps.

## Diagram
```mermaid
flowchart LR
    S[Source database] --> E[Extract]
    E --> T[Transform<br/>clean and validate]
    T --> L[Load]
    L --> W[Data warehouse]
    W --> R[Reports and dashboards]
```

> [!warning] Common pitfalls
> - No monitoring, so a silently broken pipeline serves stale data without anyone noticing.
> - No retry or error handling, meaning one bad record can halt the entire flow.
> - Assuming data is always clean — pipelines need validation, not blind trust.
> - Building one giant, tangled pipeline instead of clear, separate stages that are easy to debug.

## Review
What is a data pipeline?::An automated series of stages that moves data from a source, optionally cleans or reshapes it, and delivers it somewhere useful — running on a schedule or on new data without manual effort. #flashcard
How does a data pipeline relate to ETL?::ETL (Extract, Transform, Load) is a common pattern inside a pipeline, but a pipeline can also include other steps like validation or alerting. #flashcard
Why is monitoring important for a data pipeline?::Without it, a silently broken pipeline can keep serving stale data without anyone noticing. #flashcard

> [!info]- Learn more
> - [What Is Data Pipeline Orchestration & Why You Need It (Ascend.io)](https://www.ascend.io/blog/what-is-data-pipeline-orchestration-and-why-you-need-it)
> - [What is Data Orchestration? A Guide to Modern Pipelines (Snowflake)](https://www.snowflake.com/en/fundamentals/data-orchestration/)

## Related concepts
- [[ETL]] — Processes to Extract data from sources, Transform it, and Load it into a warehouse (order varies).
- [[Data warehouse]] — A database optimized for analyzing large volumes of historical data, not day-to-day app use.

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
