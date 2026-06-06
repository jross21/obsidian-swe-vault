---
title: "Event-driven architecture"
aliases: ["Event", "Event-driven"]
tags: ["architecture/pattern", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Pattern"
status: new
level: intermediate
---

# Event-driven architecture

> [!abstract] In a nutshell
> A design where components react to things that happen (events) instead of calling each other directly.

## What it is
In most software, one part of the system directly calls another: "Hey orders service, do this thing, and I'll wait for your answer." In an event-driven architecture, that direct command flips into an announcement. A component simply broadcasts that something happened — "an order was placed" — and any other component that cares can react on its own.

The component that announces the event doesn't know or care who's listening. It might be one listener, or ten, or none. New reactions can be added later just by having a new component subscribe to the event, without touching the original code. This keeps the parts loosely connected.

Imagine a wedding announcement in a newspaper. The couple announces the event once; they don't personally phone every relative, caterer, and gift shop. Each interested party reads the announcement and reacts in their own way — sending a gift, booking travel, prepping food. The couple stays blissfully unaware of all the downstream activity.

> [!tip] Why it matters
> - Flexible: you can add new reactions to an event without modifying the part that emits it.
> - Scalable: reactions happen independently and often in parallel, which suits systems with many moving parts.
> - Resilient: if one listener is down, the others still react, and slow work can be buffered (often via a [[Message queue]]).

## Example
A single event triggering many independent reactions:

```
Event: "Order #42 placed"
        │
        ├─▶ Email service      → send confirmation
        ├─▶ Inventory service  → reduce stock
        ├─▶ Analytics service  → record the sale
        └─▶ Shipping service   → schedule delivery
```

The order code emits one event; four services react without the order code knowing they exist. This often relies on [[Asynchronous vs synchronous]] messaging.

## Diagram
```mermaid
flowchart TD
    Order[Order service] -->|emits OrderPlaced| Bus[Event bus]
    Bus --> Email[Email service]
    Bus --> Inventory[Inventory service]
    Bus --> Analytics[Analytics service]
    Bus --> Shipping[Shipping service]
```

> [!warning] Common pitfalls
> - Harder to follow the flow — there's no single line of code showing "what happens next," which makes debugging trickier.
> - Easy to lose track of who reacts to what as the number of events grows.
> - Eventual consistency: reactions happen slightly later, so data can be briefly out of sync.
> - Over-using events for everything, when a simple direct call would have been clearer.

## Review
How does event-driven architecture differ from one component directly calling another?::Instead of issuing a direct command and waiting for an answer, a component broadcasts that something happened, and any component that cares reacts on its own. #flashcard
Why does event-driven design keep components loosely connected?::The emitter doesn't know or care who's listening, so new reactions can be added later just by subscribing a new component, without touching the original code. #flashcard
What is eventual consistency in an event-driven system?::Because reactions happen slightly later than the event, data across components can be briefly out of sync before everything catches up. #flashcard

> [!info]- Learn more
> - [Event-Driven Architecture and Pub/Sub Pattern Explained (AltexSoft)](https://www.altexsoft.com/blog/event-driven-architecture-pub-sub/)
> - [What is Pub/Sub Messaging? (AWS)](https://aws.amazon.com/what-is/pub-sub-messaging/)

## Related concepts
- [[Message queue]] — A buffer where one service drops messages for another to process later.
- [[Webhook]] — An automatic HTTP callback a service sends to your app when an event happens.
- [[Asynchronous vs synchronous]] — Synchronous waits for each step to finish; asynchronous starts work and continues without waiting.

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
