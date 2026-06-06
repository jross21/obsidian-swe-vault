---
title: "Event sourcing"
aliases: []
tags: ["architecture/architecture-styles", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Architecture styles"
status: new
level: advanced
---

# Event sourcing

> [!abstract] In a nutshell
> Storing state as a log of events rather than just the current snapshot, so you can replay history.

## What it is
Event sourcing is a pattern where, instead of saving only the *current* state of something, you save the full sequence of *events* that led to that state. Every change is recorded as an event and appended to a never-deleted, never-edited log called the event store. The current state is then derived by replaying those events from the beginning.

So a normal database might store `account balance = $100`. An event-sourced system instead stores: `deposited $150`, `withdrew $30`, `withdrew $20`. To get the balance, you replay those events and add them up. Nothing is overwritten — the history is the source of truth.

It's like a bank statement versus just a balance number. The statement lists every transaction ever made, so you can always reconstruct your balance at any past date, audit exactly what happened, and trust that nothing was silently changed. A lone balance figure tells you where you are but throws away the story of how you got there.

> [!tip] Why it matters
> - You get a complete, tamper-evident audit trail for free.
> - You can reconstruct the state of the system at any past moment ("time travel").
> - It pairs powerfully with [[CQRS]] to build optimized read views from the event log.
> - Great for domains like finance and e-commerce where history is critical.

## Example
An order's life stored as events:

```text
OrderCreated   { id: 7, item: "book" }
ItemAdded      { id: 7, item: "pen" }
OrderShipped   { id: 7 }
```

Replaying these in order rebuilds the order's current state. Want to know what the order looked like before shipping? Replay only the first two events.

## Diagram
```mermaid
sequenceDiagram
    participant U as User
    participant A as App
    participant L as Event log
    U->>A: Place order
    A->>L: Append OrderCreated
    U->>A: Add item
    A->>L: Append ItemAdded
    Note over A,L: Current state = replay all events
```

> [!warning] Common pitfalls
> - Events are immutable — changing the meaning of old events later is painful, so design them carefully.
> - Rebuilding state by replaying everything gets slow; snapshots are often needed as a shortcut.
> - It adds real complexity; for simple apps, a plain database storing current state is usually better.

## Review
- What does event sourcing store instead of current state?::An append-only log of all the events that led to the current state. #flashcard
- How do you get the current state in an event-sourced system?::By replaying the stored events in order from the beginning. #flashcard

## Related concepts
- [[CQRS]] — frequently paired with event sourcing for read/write separation.
- [[Event-driven architecture]] — the broader style events fit into.
- [[Eventual consistency]] — read models built from events may lag the log.
- [[Immutability]] — events are never changed once written.

> [!info]- Learn more
> - [Event Sourcing — Martin Fowler](https://martinfowler.com/eaaDev/EventSourcing.html)
> - [Event Sourcing Pattern — Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
