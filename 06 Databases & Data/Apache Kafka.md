---
title: "Apache Kafka"
aliases: []
tags: ["databases/data-engineering", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Data engineering"
status: new
level: intermediate
---

# Apache Kafka

> [!abstract] In a nutshell
> A distributed event-streaming platform widely used as the backbone for real-time data pipelines.

## What it is
Apache Kafka is an open-source system for moving streams of events between programs reliably and fast. An "event" is just a record that something happened: a user logged in, an order was placed, a sensor reported a reading. Programs that produce these events (producers) write them into Kafka, and programs that need them (consumers) read them out, all without the two sides having to know about each other directly.

Kafka stores events in ordered logs called topics. A topic is like a folder or a labeled mailbox where related events pile up in the order they arrived, and Kafka keeps them durably on disk so they are not lost. Because it runs as a cluster of machines, it can handle enormous volumes, trillions of messages a day, with very low delays.

Imagine a busy newspaper printing press. Reporters (producers) keep submitting stories into labeled bins by topic. The press archives every story in order, and any number of readers (consumers) can subscribe to the bins they care about and read at their own pace, even catching up on older stories. Kafka is that durable, replayable conveyor for data.

> [!tip] Why it matters
> - **Decoupling:** Producers and consumers do not need to run at the same time or speed, which keeps systems flexible and resilient.
> - **Real-time backbone:** It is the standard plumbing feeding [[Stream processing]] engines, analytics, and microservices.
> - **Replayability:** Because events are stored, a new consumer can read the full history, not just what is happening right now.
> - **Scale and durability:** It handles huge throughput while keeping data safe across many machines.

## Example
A minimal producer sending an event to a topic using the Python client:

```python
from kafka import KafkaProducer
import json

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)

producer.send("orders", {"order_id": 42, "total": 19.99})
producer.flush()
```

This drops one order event into the `orders` topic, where any consumer subscribed to that topic can later pick it up.

## Diagram
```mermaid
flowchart LR
    P1[Producer A] --> T[Topic: orders]
    P2[Producer B] --> T
    T --> C1[Consumer: billing]
    T --> C2[Consumer: analytics]
```

> [!warning] Common pitfalls
> - **Confusing it with a database:** Kafka is a streaming log, not a place to run rich queries; it complements databases rather than replacing them.
> - **Ignoring partitions:** Ordering is only guaranteed within a partition, not across a whole topic, which surprises people.
> - **Forgetting consumer offsets:** If consumers do not track where they left off correctly, they can reprocess or skip events.
> - **Underestimating operations:** Running a Kafka cluster well takes real attention to retention, replication, and monitoring.

## Review
What is a Kafka topic::An ordered, durable log where related events are stored, similar to a labeled folder that producers write to and consumers read from. #flashcard
How do producers and consumers relate in Kafka::They are decoupled; producers write events to topics without knowing who reads them, and consumers read independently at their own pace. #flashcard
Why is Kafka described as replayable::Events are stored durably, so a consumer can read the full history of a topic rather than only new events. #flashcard

## Related concepts
- [[Stream processing]] — the real-time computation that often consumes Kafka events.
- [[Message queue]] — a related pattern for passing messages between systems.
- [[Publish-subscribe]] — the messaging model Kafka topics follow.
- [[Event-driven architecture]] — the design style Kafka frequently enables.
- [[Schema evolution]] — managing how event formats change over time in Kafka topics.

> [!info]- Learn more
> - [Apache Kafka Documentation](https://kafka.apache.org/documentation/)
> - [What is Kafka? Topics, Producers, Consumers, Brokers Explained — Confluent](https://docs.confluent.io/kafka/introduction.html)
> - [What is Apache Kafka? — IBM](https://www.ibm.com/think/topics/apache-kafka)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
