---
title: "Idempotency"
aliases: ["Idempotent"]
tags: ["architecture/patterns", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Patterns"
status: new
level: advanced
---

# Idempotency

> [!abstract] In a nutshell
> A property where doing the same operation many times has the same effect as doing it once.

## What it is
Idempotency is a fancy word for a simple idea: an operation is idempotent if running it once or running it ten times leaves things in exactly the same state. The result of the first run "sticks," and repeating it doesn't pile up extra changes.

This matters a lot in software because messages get lost, networks time out, and clients retry. If a "charge the customer $100" request is *not* idempotent, a retry might charge them twice. If it *is* idempotent, the system recognizes the repeat and the customer is charged only once, no matter how many times the request arrives.

Think of a light switch set to "on." Pressing "on" once turns the light on. Pressing "on" again, and again, changes nothing, the light is still just on. That's idempotent. Compare that to a "toggle" button, which flips state every press, that is *not* idempotent.

> [!tip] Why it matters
> - Makes retries safe, which is essential when networks are unreliable.
> - Prevents duplicate side effects like double charges, duplicate orders, or repeated emails.
> - A core building block for reliable Distributed systems and well-behaved APIs.
> - In HTTP, GET, PUT, and DELETE are idempotent by design; POST usually is not.

## Example
```http
POST /transfers
Idempotency-Key: 8f2c-41ab-9d
{ "amount": 100, "to": "alice" }
```
The client sends a unique idempotency key. If the same request is retried with the same key, the server returns the original result instead of transferring $100 again.

## Diagram
```mermaid
flowchart TD
    Req["Request with idempotency key"] --> Check{"Key seen before?"}
    Check -->|No| Do["Perform operation and store result"]
    Check -->|Yes| Replay["Return stored result, do not repeat"]
    Do --> Resp["Response"]
    Replay --> Resp
```

> [!warning] Common pitfalls
> - Assuming a retry is harmless when the operation actually causes a side effect each time.
> - Treating POST as if it were idempotent without adding an idempotency key.
> - Storing idempotency keys forever (or not at all); they usually need a sensible expiry.
> - Confusing idempotency with "safe": a DELETE is idempotent but still changes state.

## Review
What does idempotent mean for an operation?::Running it many times has the same effect as running it once. #flashcard
Why does idempotency make retries safe?::Repeating the request causes no extra side effects, so duplicates are avoided. #flashcard
Which HTTP method is typically NOT idempotent?::POST, because each call usually creates a new resource. #flashcard

## Connections
prerequisite:: [[REST API]], [[Publish-subscribe]]

## Related concepts
- Distributed systems — where unreliable networks make idempotency essential
- [[REST]] — defines which HTTP methods are idempotent
- [[Publish-subscribe]] — subscribers often need idempotency for duplicate messages
- Retry — the behavior idempotency makes safe
- Fault tolerance — idempotency helps systems recover gracefully

> [!info]- Learn more
> - [What is an Idempotent REST API? - GeeksforGeeks](https://www.geeksforgeeks.org/javascript/what-is-an-idempotent-rest-api/)
> - [Idempotence Explained with Real-World Examples - freeCodeCamp](https://www.freecodecamp.org/news/idempotence-explained/)
> - [Idempotent REST APIs - restfulapi.net](https://restfulapi.net/idempotent-rest-apis/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
