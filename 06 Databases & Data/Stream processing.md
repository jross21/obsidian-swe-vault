---
title: "Stream processing"
aliases: []
tags: ["databases/data-engineering", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Data engineering"
status: new
level: intermediate
---

# Stream processing

> [!abstract] In a nutshell
> Processing data continuously as it arrives, enabling near-real-time results.

## What it is
Stream processing means handling data piece by piece, the moment each piece shows up, instead of waiting to gather a big pile and crunch it all at once later. Every event, a click, a sensor reading, a payment, flows through your system within milliseconds or seconds of happening, and your code reacts right away. The data is treated as an endless, never-ending river rather than a finished bucket you scoop from after the fact.

The opposite approach is [[Batch processing]], where you collect data all day and process it overnight in one big job. Stream processing trades that "wait and process everything" model for "process each thing as it lands."

Think of it like a sushi conveyor belt versus a buffet. With a buffet (batch), the kitchen cooks a huge spread, sets it out, and you serve yourself later. With a conveyor belt (stream), each plate is made and sent down the line continuously, and you grab what you want the instant it passes by, fresh and immediate.

> [!tip] Why it matters
> - **Freshness:** Use it when up-to-the-second answers matter more than perfect completeness, like fraud detection or live dashboards.
> - **Reacting instantly:** Power recommendation engines, monitoring, and alerting that respond to events as they occur.
> - **Smoothing load:** Spreading work out continuously avoids the giant resource spikes that batch jobs cause.
> - **Common in modern pipelines:** Tools like [[Apache Kafka]] feed events into stream processors such as Apache Flink or Kafka Streams.

## Example
A simple windowed average over a stream of temperature readings, expressed in pseudocode:

```python
# Group incoming sensor events into 1-minute windows
stream = source("sensor-readings")
stream \
    .window(size="1 minute") \
    .aggregate(lambda events: avg(e.temperature for e in events)) \
    .sink("dashboard")
```

Every minute, the processor emits a fresh average temperature without ever stopping, so the dashboard stays live.

## Diagram
```mermaid
flowchart LR
    A[Event sources] --> B[Message broker]
    B --> C[Stream processor]
    C --> D[Live dashboard]
    C --> E[Database]
```

> [!warning] Common pitfalls
> - **Out-of-order events:** Data does not always arrive in the order it happened; you need concepts like event time and watermarks to handle late arrivals.
> - **State management:** Keeping running totals or windows in memory means you must plan for failures so that state is not lost.
> - **Assuming exactly-once is free:** Guaranteeing each event is processed once and only once takes careful configuration, not magic.
> - **Reaching for streaming too early:** If hourly or daily results are fine, batch is simpler and cheaper.

## Review
What is the core difference between stream and batch processing::Stream processes each event as it arrives continuously; batch collects data and processes it in large scheduled chunks. #flashcard
When should you choose stream processing::When data freshness matters more than completeness, such as fraud detection, alerting, or live dashboards. #flashcard
Why are out-of-order events a challenge in streaming::Events may arrive later than they actually occurred, so the system needs event-time logic and watermarks to compute correct results. #flashcard

## Related concepts
- [[Apache Kafka]] — the event-streaming platform that commonly feeds stream processors.
- [[Batch processing]] — the contrasting approach that processes data in scheduled bulk jobs.
- [[Event-driven architecture]] — a broader design style built around reacting to events.
- [[Message queue]] — the buffering mechanism that delivers events to processors.
- [[Data pipeline]] — the end-to-end flow that stream processing often forms part of.

> [!info]- Learn more
> - [What Is Stream Processing? — IBM](https://www.ibm.com/think/topics/stream-processing)
> - [Stream Processing: An Introduction — Confluent](https://www.confluent.io/learn/stream-processing/)
> - [What is Stream Processing? — GeeksforGeeks](https://www.geeksforgeeks.org/data-engineering/what-is-stream-processing/)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
