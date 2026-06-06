---
title: "CQRS"
aliases: []
tags: ["architecture/architecture-styles", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Architecture styles"
status: new
level: advanced
---

# CQRS

> [!abstract] In a nutshell
> Command Query Responsibility Segregation: separating the read model from the write model.

## What it is
CQRS stands for Command Query Responsibility Segregation. It's an architectural pattern that splits a system into two distinct sides: one for changing data (commands) and one for reading data (queries). Instead of a single model that does both, you build separate models optimized for each job.

A *command* is an instruction that changes state — "place this order," "update this address." It does the work but doesn't return data. A *query* is a request for information — "show me my orders" — it returns data but never changes anything. By keeping these apart, each side can be designed, scaled, and optimized independently. The write side can focus on enforcing business rules, while the read side can be tuned for fast lookups.

Think of a busy restaurant kitchen. Orders come in through one channel (commands: "make this dish"), while a separate display board shows customers what's ready (queries: "what can I pick up?"). The cooking process and the display are optimized for completely different things, and separating them keeps both running smoothly.

> [!tip] Why it matters
> - Read and write workloads often have very different needs; separating them lets you optimize each.
> - The read side can scale independently, often using fast read replicas or caches.
> - The write side can enforce complex business rules without slowing down reads.
> - It pairs naturally with [[Event sourcing]] for systems that need a full history.

## Example
A simple split between command and query handlers:

```text
COMMAND side                     QUERY side
PlaceOrder(items) -----> writes  GetOrderHistory(user) --> reads
UpdateAddress(addr) ---> to DB   GetOrderStatus(id) ------> from
                                 read-optimized views
```

Commands flow into the write store; a separate, denormalized read store answers queries quickly.

## Diagram
```mermaid
flowchart LR
    U[User] -->|Command: change data| C[Command handler]
    C --> W[(Write store)]
    W -. sync .-> R[(Read store)]
    U -->|Query: read data| Q[Query handler]
    Q --> R
```

> [!warning] Common pitfalls
> - Using it everywhere — CQRS adds complexity and is overkill for simple CRUD apps.
> - Forgetting that read and write stores may be eventually consistent, so reads can lag behind writes.
> - Assuming CQRS requires [[Event sourcing]]; they pair well but are independent choices.

## Review
- What does CQRS stand for?::Command Query Responsibility Segregation. #flashcard
- What is the difference between a command and a query in CQRS?::A command changes state and returns nothing; a query returns data and changes nothing. #flashcard

## Related concepts
- [[Event sourcing]] — frequently combined with CQRS as the write-side store.
- [[Eventual consistency]] — why the read side can briefly lag the write side.
- [[Microservices]] — CQRS often shows up inside service-based systems.
- [[Separation of concerns]] — the broader principle CQRS applies to reads vs writes.

> [!info]- Learn more
> - [Command Query Responsibility Segregation — Wikipedia](https://en.wikipedia.org/wiki/Command_Query_Responsibility_Segregation)
> - [CQRS Design Pattern — GeeksforGeeks](https://www.geeksforgeeks.org/system-design/cqrs-command-query-responsibility-segregation/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
