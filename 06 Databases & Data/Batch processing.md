---
title: "Batch processing"
aliases: []
tags: ["databases/data-engineering", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Data engineering"
status: new
level: intermediate
---

# Batch processing

> [!abstract] In a nutshell
> Processing data in large chunks on a schedule, rather than one record at a time.

## What it is
**Batch processing** means collecting data over a period of time, then processing it all together in one go, usually on a schedule. Instead of reacting to each piece of data the instant it arrives, the system waits, gathers a big pile, and crunches the whole batch at once, say every hour, every night, or every week.

This is the natural fit for jobs that don't need to be instant: generating yesterday's sales report, billing customers monthly, or retraining a model overnight. The system starts, processes the accumulated data, finishes, and shuts down until the next scheduled run.

Think of doing laundry. You don't run the machine for every single sock the moment it gets dirty. You let dirty clothes pile up in the hamper, then wash a full load at once. It's far more efficient to handle everything together than to react to each item individually. Batch processing applies that same logic to data.

> [!tip] Why it matters
> - Efficient and cost-predictable. Jobs run on a schedule, use compute while they run, then shut down.
> - Ideal for large, complex transformations where a few hours of delay is perfectly fine.
> - Simpler to build and reason about than always-on systems, since you process a fixed, known set of data each run.

## Example
A nightly batch job scheduled with cron-style timing:

```text
# Run every night at 2:00 AM
0 2 * * *   python summarize_daily_sales.py

# The script reads the whole day's orders at once,
# computes totals, and writes a single report.
```

All of the day's data is processed together in one scheduled run, not order by order.

## Diagram
```mermaid
flowchart LR
    A[Data accumulates over time] --> B[Scheduled trigger]
    B --> C[Process entire batch]
    C --> D[Write results]
    D --> E[Job ends until next schedule]
```

> [!warning] Common pitfalls
> - Using batch when you actually need fresh data fast. By definition, results lag behind reality.
> - Batches that grow so large they no longer finish before the next run starts.
> - A single failed run can leave stale results until the next batch, so you need monitoring and retries.
> - Confusing it with [[stream processing]], which handles each record continuously as it arrives.

## Review
What is batch processing?::Collecting data over time and processing it all together in scheduled chunks rather than one record at a time. #flashcard
When is batch processing a good fit?::For large transformations or reports where some delay is acceptable, like nightly summaries or monthly billing. #flashcard
How does batch differ from stream processing?::Batch handles accumulated data on a schedule; stream processing handles each record continuously as it arrives. #flashcard

## Related concepts
- [[Stream processing]] — the real-time counterpart that processes records as they arrive.
- [[Data pipeline]] — batch jobs are a common building block of pipelines.
- [[ETL]] — extract-transform-load workflows are often run in batches.
- [[Data warehouse]] — a frequent destination for batch-processed data.

> [!info]- Learn more
> - [Difference between Batch Processing and Stream Processing - GeeksforGeeks](https://www.geeksforgeeks.org/operating-systems/difference-between-batch-processing-and-stream-processing/)
> - [Batch Processing vs. Stream Processing: Key Differences - Striim](https://www.striim.com/blog/batch-processing-vs-stream-processing/)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
