---
title: "Stateful vs stateless"
aliases: ["Stateful/stateless", "Stateless"]
tags: ["core-concepts/concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Concepts"
status: new
level: intermediate
---

# Stateful vs stateless

> [!abstract] In a nutshell
> Stateful systems remember data between interactions; stateless ones treat each request fresh with no memory of what came before.

## What it is
This is a contrast between two ways a system can handle memory. A stateful system keeps track of what happened earlier: it remembers who you are, what you did, and where you left off. A stateless system has amnesia by design: every request stands completely on its own, carrying all the information it needs, because the server remembers nothing from last time.

Neither is "better" in the abstract; they're trade-offs. Stateful feels natural and convenient (the system knows you), but that memory has to live somewhere and be kept in sync. Stateless is simpler to scale, because any server can handle any request without needing to know your history. This is the [[State]] question applied to whole systems.

Think of two coffee shops. At the stateful one, the barista knows your usual order the moment you walk in. At the stateless one, you state your full order every single time, but it means any barista, at any branch, can serve you with no handoff needed.

> [!tip] Why it matters
> - Stateless designs scale more easily: you can add servers freely because none of them hold special memory.
> - It's a foundational idea in web development and [[Microservices]], where requests bounce across many machines.
> - Understanding the split helps explain why the web uses things like cookies and tokens to fake memory on top of a stateless foundation.

## Example
HTTP, the language of the web, is stateless by default:

```
Request 1: GET /profile      → server has no idea who you are
Request 2: GET /profile      → still no idea; each request is independent
```

To "remember" you across requests, the system adds a [[Session]] or a token, layering memory on top of a stateless protocol.

## Diagram
```mermaid
sequenceDiagram
    participant C as Client
    participant S as Stateless server
    participant Sf as Stateful server
    C->>S: Request 1 with full identity
    S-->>C: Response no memory kept
    C->>S: Request 2 with full identity again
    S-->>C: Response no memory kept
    C->>Sf: Request with session token
    Sf-->>C: Response server recalls you
```

> [!warning] Common pitfalls
> - Assuming a [[REST API]] can quietly "remember" you between calls; it shouldn't, so you must send identity each time.
> - Storing user state on one specific server, which breaks the moment a request lands on a different server.
> - Confusing "stateless" with "no data at all." It just means no memory between requests, not that data never exists.

## Review
What is the core difference between stateful and stateless systems?::Stateful systems remember data between interactions; stateless systems treat each request fresh with no memory of what came before. #flashcard
Why do stateless designs scale more easily?::Any server can handle any request because none of them hold special memory, so you can add servers freely. #flashcard
Does "stateless" mean there is no data at all?::No; it means no memory is kept between requests, not that data never exists. #flashcard

> [!info]- Learn more
> - [Stateful vs stateless applications (Red Hat)](https://www.redhat.com/en/topics/cloud-native-apps/stateful-vs-stateless)
> - [Stateful vs Stateless Architecture (GeeksforGeeks)](https://www.geeksforgeeks.org/system-design/stateful-vs-stateless-architecture/)
> - [Stateful vs Stateless Architecture Explained for Beginners (freeCodeCamp)](https://www.freecodecamp.org/news/stateful-vs-stateless-architectures-explained/)

## Related concepts
- [[State]] — The current data a program or component holds at a moment in time.
- [[REST API]] — A common style of web API using HTTP verbs and URLs to work with resources.
- [[Session]] — A cookie is small data the browser stores; a session is server-side memory of a logged-in user.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
