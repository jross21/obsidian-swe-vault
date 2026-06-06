---
title: "Message queue"
aliases: []
tags: ["architecture/pattern", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Pattern"
status: new
level: advanced
---

# Message queue

> [!abstract] In a nutshell
> A buffer where one service drops off messages and another service picks them up to process later.

## What it is
A message queue sits between two parts of a system. One side (the "producer") writes a message into the queue and moves on with its life. The other side (the "consumer") reads messages out of the queue, one at a time, and does the work. The two sides never have to talk directly or be available at the same moment.

This is useful because it lets work happen on its own schedule. If the producer suddenly creates a thousand messages, they just wait in line in the queue, and the consumer chews through them as fast as it can. Nothing gets lost, and the producer isn't slowed down waiting for the work to finish.

It's exactly like the ticket-number system at a busy deli. You take a number and walk away; you don't stand frozen at the counter waiting. The staff serve numbers in order at their own pace, and the line absorbs the lunch rush so the counter never gets overwhelmed.

> [!tip] Why it matters
> - Decouples services: the sender and receiver can be deployed, restarted, or scaled independently.
> - Smooths out load spikes — a sudden flood of work waits in the queue instead of crashing the consumer.
> - Makes work reliable: if a consumer crashes mid-job, the message can be retried rather than lost.

## Example
Popular message queue tools include RabbitMQ, Kafka, and Amazon SQS.

```
Order service ──"new order #42"──▶ [ Queue: #42, #43, #44 ] ──▶ Email service
   (producer, fast)                  (messages wait in line)     (consumer, processes
                                                                   when ready)
```

The order service confirms the order instantly; the slower email-sending work happens later via the queue. This is a core piece of [[Asynchronous vs synchronous]] design.

## Diagram
```mermaid
flowchart LR
    Producer[Order service<br/>producer] -->|enqueue| Queue[(Message queue<br/>FIFO buffer)]
    Queue -->|dequeue| Consumer[Email service<br/>consumer]
    Consumer -->|crash before ack| Queue
```

> [!warning] Common pitfalls
> - Expecting instant results — by design, work happens later, so the answer isn't ready the moment you send a message.
> - Forgetting that messages can arrive more than once, so consumers should handle duplicates safely (be "idempotent").
> - Ignoring what happens when the consumer falls behind — queues can grow unbounded if you don't monitor them.
> - Confusing message order: many queues don't guarantee strict ordering unless you specifically configure for it.

## Review
What are the producer and consumer roles in a message queue?::The producer writes a message into the queue and moves on; the consumer reads messages out one at a time and does the work — they never have to talk directly or be available at the same moment. #flashcard
How does a message queue smooth out load spikes?::A sudden flood of messages waits in line in the queue, and the consumer processes them at its own pace, so the consumer isn't overwhelmed and the producer isn't slowed down. #flashcard
Why should message queue consumers be idempotent?::Because messages can arrive more than once, so processing a duplicate must produce the same result safely without doubling the work. #flashcard

> [!info]- Learn more
> - [Difference between RabbitMQ and Kafka (AWS)](https://aws.amazon.com/compare/the-difference-between-rabbitmq-and-kafka/)
> - [When to use RabbitMQ or Apache Kafka (CloudAMQP)](https://www.cloudamqp.com/blog/when-to-use-rabbitmq-or-apache-kafka.html)

## Connections
prerequisite:: [[Asynchronous vs synchronous]], [[Event-driven architecture]]

## Related concepts
- [[Microservices]] — An app split into many small, independent services that talk over a network.
- [[Asynchronous vs synchronous]] — Synchronous waits for each step to finish; asynchronous starts work and continues without waiting.
- [[Event-driven architecture]] — A design where components react to events rather than calling each other directly.

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
