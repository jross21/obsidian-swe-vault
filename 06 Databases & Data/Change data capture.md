---
title: "Change data capture"
aliases: []
tags: ["databases/analytics", "type/concept"]
category: "Databases & Data"
sub-category: "Analytics"
status: new
level: intermediate
---

# Change data capture

> [!abstract] In a nutshell
> Streaming a database's row-level changes to other systems in near real time.

## What it is
Change data capture (CDC) is a way to notice every insert, update, and delete that happens in a database and send each one out as an event, almost the moment it happens. Instead of other systems repeatedly asking "anything new?", they receive a live feed of changes.

The clever part is *how* it watches. Databases already keep a transaction log (the write-ahead log or binlog) for crash recovery. CDC simply reads that log, so it captures every change without slowing down the database or needing changes to your tables.

Think of it like a building's security camera feed. Rather than walking through every room each hour to check what moved, you watch a live stream of exactly what changed and when. CDC is that live stream for your data.

> [!tip] Why it matters
> - Keeps other systems, like a Cache, Search engine index, or [[Data warehouse]], in sync in near real time.
> - Avoids slow, wasteful **polling** where you constantly re-query the whole table looking for changes.
> - Captures deletes and the order of changes, which simple periodic exports often miss.
> - A backbone of modern data pipelines (tools like Debezium stream changes into Apache Kafka).

## Example
A CDC event for a single updated row might look like:

```json
{
  "op": "u",
  "table": "orders",
  "before": { "id": 7, "status": "pending" },
  "after":  { "id": 7, "status": "shipped" }
}
```

`op: "u"` means update; downstream systems can react instantly to the status change.

## Diagram
```mermaid
flowchart LR
    DB[(Source DB)] -->|reads transaction log| CDC[CDC tool]
    CDC --> K[Event stream]
    K --> W[Data warehouse]
    K --> S[Search index]
    K --> C[Cache]
```

> [!warning] Common pitfalls
> - Treating CDC as a real-time guarantee; there is still small latency, and consumers must handle events arriving out of order or more than once.
> - Forgetting to handle **schema changes** in the source table, which can break downstream consumers.
> - Confusing log-based CDC (efficient, reads the transaction log) with query-based polling (heavier on the database).

## Review
What does change data capture do?::Detects row-level inserts, updates, and deletes and streams them to other systems in near real time #flashcard
How does log-based CDC usually capture changes?::By reading the database's transaction log (write-ahead log or binlog), so it does not slow the database #flashcard
Why is CDC better than polling for keeping systems in sync?::It avoids constantly re-querying whole tables and reliably captures every change, including deletes and their order #flashcard

## Related concepts
- [[Event-driven architecture]] — CDC feeds the change events such systems react to
- [[Message queue]] — change events often flow through a queue or stream
- [[Data warehouse]] — a common destination kept fresh by CDC
- [[Replication]] — related idea of keeping copies of data in sync
- [[ETL]] — CDC is often the extract step in modern data pipelines

> [!info]- Learn more
> - [Debezium (official site)](https://debezium.io/)
> - [CDC explained: streaming database changes with Kafka and Debezium (Medium)](https://ijaniszewski.medium.com/cdc-explained-streaming-database-changes-with-kafka-and-debezium-cff3e03afae7)
> - [Capture database changes in real time with Debezium (Confluent)](https://www.confluent.io/blog/cdc-and-data-streaming-capture-database-changes-in-real-time-with-debezium/)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
