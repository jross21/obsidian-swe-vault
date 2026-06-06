---
title: "Publish-subscribe"
aliases: []
tags: ["architecture/design-patterns", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Design patterns"
status: new
level: intermediate
---

# Publish-subscribe

> [!abstract] In a nutshell
> A messaging pattern where senders publish events and any interested subscribers receive them, without knowing each other.

## What it is
Publish-subscribe (often shortened to "pub/sub") is a way for different parts of a system to communicate without being directly wired together. Senders, called publishers, announce messages on a named "topic." Receivers, called subscribers, say which topics they care about. A middleman in between, called a broker or message bus, delivers each message to everyone subscribed to its topic.

The crucial part is that publishers and subscribers never need to know about each other. A publisher just throws a message at a topic and moves on; it doesn't care who, if anyone, is listening. A subscriber just listens to a topic; it doesn't care who sent the message. The broker handles matching and delivery.

Think of a radio station broadcasting on a frequency. The station (publisher) transmits without knowing who's tuned in. Anyone who tunes their radio to that frequency (subscribers) hears it. New listeners can tune in or out anytime, and the station's job never changes.

> [!tip] Why it matters
> - Decouples senders from receivers, so each side can change or scale independently.
> - Supports asynchronous communication: the publisher doesn't wait for receivers to finish.
> - Makes it easy to add new subscribers (e.g., a new analytics service) without touching publishers.
> - Common in event-driven systems, microservices, and real-time notifications.

## Example
```text
Publisher  ->  Topic: "order.placed"  ->  Broker
                                            |-> Subscriber: Email service
                                            |-> Subscriber: Inventory service
                                            |-> Subscriber: Analytics service
```
One "order placed" event fans out to three independent services, none of which know about each other.

## Diagram
```mermaid
flowchart LR
    Pub["Publisher"] -->|publishes to topic| Broker["Message broker"]
    Broker -->|delivers| SubA["Subscriber A"]
    Broker -->|delivers| SubB["Subscriber B"]
    Broker -->|delivers| SubC["Subscriber C"]
```

> [!warning] Common pitfalls
> - The broker becomes critical infrastructure; if it goes down, communication stops.
> - Debugging is harder because the flow is indirect and asynchronous.
> - Messages can arrive out of order or more than once, so subscribers often need [[Idempotency]].
> - It's easy to lose track of who is listening to what as the system grows.

## Review
What sits between publishers and subscribers in pub/sub?::A broker (or message bus) that routes messages by topic. #flashcard
Do publishers know who their subscribers are?::No, they publish to a topic and the broker handles delivery. #flashcard
Why might pub/sub subscribers need idempotency?::Because messages can be delivered more than once or out of order. #flashcard

## Related concepts
- [[Observer pattern]] — the in-process cousin, usually without a separate broker
- [[Event-driven architecture]] — a style built heavily on pub/sub messaging
- [[Message queue]] — related infrastructure for passing messages between parts
- [[Idempotency]] — helps subscribers safely handle duplicate messages
- [[Microservices]] — frequently communicate via pub/sub

> [!info]- Learn more
> - [Publish–subscribe pattern - Wikipedia](https://en.wikipedia.org/wiki/Publish%E2%80%93subscribe_pattern)
> - [What is Pub/Sub Messaging? - AWS](https://aws.amazon.com/what-is/pub-sub-messaging/)
> - [ELI5: What is the Publish-Subscribe Messaging Pattern? - Solace](https://solace.com/blog/publish-subscribe-messaging-pattern/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
