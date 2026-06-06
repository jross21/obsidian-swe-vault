---
title: "Spark"
aliases: []
tags: ["programming-languages/more-concepts", "type/language", "topic/web"]
category: "Programming Languages"
sub-category: "More concepts"
status: new
level: intermediate
---

# Spark

> [!abstract] In a nutshell
> Apache Spark is an open-source engine that processes huge amounts of data quickly by spreading the work across many computers at once.

## What it is
Apache Spark is a tool for crunching very large datasets — far more data than a single computer could comfortably handle. Instead of working through the data one piece at a time on one machine, Spark splits the job into smaller chunks and hands them out to a whole group of machines (called a cluster) that all work in parallel. When they finish, Spark stitches the results back together.

A big reason Spark is fast is that it keeps data in memory (RAM) while working on it, rather than constantly reading and writing to slow disk storage. You write your instructions once, in languages like Python, Scala, Java, or R, and Spark figures out how to run them efficiently across the cluster.

Think of it like a giant kitchen during a dinner rush. One cook making 500 meals alone would take all night. Spark is the head chef who divides the order list among 50 cooks working side by side, then collects the finished plates — the same total work, done in a fraction of the time.

> [!tip] Why it matters
> - Lets companies analyze datasets that are too big for one machine (web logs, sensor data, transaction histories).
> - Supports many kinds of work in one tool: batch jobs, real-time streams, machine learning, and graph analysis.
> - Much faster than older big-data tools like MapReduce, especially for repeated calculations.
> - Used widely in industry — including the majority of large enterprises.

## Example
```python
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("example").getOrCreate()

# Read a huge log file split across the cluster
df = spark.read.csv("s3://logs/web-traffic.csv", header=True)

# Count visits per country - Spark distributes this work automatically
df.groupBy("country").count().show()
```
This counts website visits per country across a dataset too large for one machine; Spark handles splitting and combining the work behind the scenes.

## Diagram
```mermaid
flowchart TD
    A[Big dataset] --> B[Spark Driver splits the job]
    B --> C[Worker 1]
    B --> D[Worker 2]
    B --> E[Worker 3]
    C --> F[Combine results]
    D --> F
    E --> F
    F --> G[Final answer]
```

> [!warning] Common pitfalls
> - Spark is overkill for small datasets — a plain script or [[SQL]] query is often faster and simpler.
> - Keeping too much data in memory at once can crash workers with out-of-memory errors.
> - Forgetting that operations are lazy: Spark only runs the work when you ask for a result, which surprises beginners.
> - Confusing Spark (the processing engine) with the storage it reads from (like a database or file system).

## Review
What problem does Apache Spark solve?::Processing datasets too large for a single computer by spreading the work across a cluster of machines. #flashcard
Why is Spark fast compared to older tools?::It keeps data in memory while working, avoiding slow repeated reads and writes to disk. #flashcard
What does it mean that Spark work is split across a "cluster"?::The job is broken into chunks and run in parallel on many machines, then combined. #flashcard

## Related concepts
- [[Python]] — a common language for writing Spark jobs.
- [[SQL]] — Spark can run SQL-style queries on big data.
- [[Concurrency]] — the idea of doing many tasks at once, which Spark relies on.
- [[Database]] — where Spark often reads from and writes results to.
- [[API]] — Spark exposes APIs in several languages for writing jobs.

> [!info]- Learn more
> - [Apache Spark - official site](https://spark.apache.org/)
> - [Apache Spark - Wikipedia](https://en.wikipedia.org/wiki/Apache_Spark)
> - [What is Spark? - AWS](https://aws.amazon.com/what-is/apache-spark/)

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
