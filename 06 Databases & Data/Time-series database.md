---
title: "Time-series database"
aliases: []
tags: ["databases/type", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Type"
status: new
level: intermediate
---

# Time-series database

> [!abstract] In a nutshell
> A database optimized for timestamped data like metrics, sensor readings, and logs.

## What it is
A time-series database (TSDB) is built for one specific shape of data: measurements that arrive with a timestamp, over and over, forever. Think CPU usage every second, a thermostat's temperature every minute, or a stock price as it ticks. The data is almost always written once and rarely changed.

Because the data is so predictable, a TSDB can do clever tricks that a general-purpose database can't. It compresses old points tightly, automatically deletes data past a certain age, and answers "what was the average over the last hour?" extremely fast.

Imagine a security guard's logbook where every entry is stamped with the exact time. You almost never edit old entries, you just keep adding new ones at the bottom, and you frequently ask "what happened between 2pm and 3pm?" A time-series database is that logbook, supercharged for billions of entries.

> [!tip] Why it matters
> - Powers **monitoring and alerting** for servers and apps (Prometheus is a classic example).
> - Handles **IoT and sensor data**, ingesting millions of readings per second (InfluxDB is built for this).
> - Makes time-window questions, like averages, trends, and spikes, fast and cheap.
> - Saves storage by compressing and aging out old data automatically.

## Example
A PromQL query (Prometheus) showing the average request rate over the last 5 minutes:

```promql
rate(http_requests_total[5m])
```

This reads a constantly growing stream of timestamped counter values and turns it into a smooth per-second rate, exactly the kind of time-window math a TSDB excels at.

## Diagram
```mermaid
flowchart LR
    S1[Server metrics] --> T[(Time-series DB)]
    S2[IoT sensors] --> T
    S3[App logs] --> T
    T --> D[Dashboards]
    T --> A[Alerts]
```

> [!warning] Common pitfalls
> - Using a TSDB for data that needs frequent updates or complex relationships; it is tuned for append-only writes.
> - Forgetting to set a retention policy, so old data piles up and storage costs balloon.
> - Confusing the **pull** model (Prometheus scrapes apps) with the **push** model (apps send to InfluxDB) when choosing a tool.

## Review
What kind of data is a time-series database optimized for?::Timestamped measurements written repeatedly over time, like metrics, sensor readings, and logs #flashcard
Why can a TSDB compress data so aggressively?::The data is predictable and append-only, so it can store sequential timestamped points very efficiently #flashcard
What is a retention policy in a TSDB?::A rule that automatically deletes data once it passes a certain age, controlling storage growth #flashcard

## Related concepts
- [[Database]] — the general category time-series databases specialize within
- [[NoSQL]] — many TSDBs fall outside the traditional relational model
- [[Observability]] — monitoring practice that relies heavily on time-series data
- [[Log]] — append-only records that share the timestamped, write-once shape
- [[Data warehouse]] — for broader analytical storage beyond pure time series

> [!info]- Learn more
> - [InfluxDB vs Prometheus (GeeksforGeeks)](https://www.geeksforgeeks.org/blogs/influxdb-vs-prometheus/)
> - [InfluxDB vs Prometheus comparison (InfluxData)](https://www.influxdata.com/comparison/influxdb-vs-prometheus/)
> - [Time-series databases explained (The Basic Tech Info)](https://www.thebasictechinfo.com/data-persistence/time-series-databases-explained-prometheus-influxdb-and-timescaledb/)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
