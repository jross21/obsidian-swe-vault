---
title: "Saga pattern"
aliases: []
tags: ["architecture/distributed-systems", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Distributed systems"
status: new
level: advanced
---

# Saga pattern

> [!abstract] In a nutshell
> Managing a multi-service transaction as a sequence of local steps with compensating undo actions.

## What it is
The saga pattern is a way to handle a business transaction that spans several services without using one big locking transaction across all of them. Instead, you break the work into a chain of small **local transactions**, one per service, where each step commits on its own and then triggers the next.

The trick is handling failure. Since there is no global rollback, each step has a matching **compensating action**, a new operation that undoes its effect. If step 4 fails, the saga runs the compensations for steps 3, 2, and 1 in reverse to walk the system back to a consistent state. A compensation is not a database undo; it is a deliberate inverse action, like issuing a refund rather than erasing the charge.

Think of booking a vacation: flight, hotel, and rental car, each through a different company. You book them one at a time. If the car rental falls through, you do not magically rewind time, you cancel the hotel and refund the flight. Those cancellations are the compensating actions.

> [!tip] Why it matters
> - It enables data consistency across [[Microservices]] without the locking and blocking of [[Two-phase commit]].
> - It embraces [[Eventual consistency]], keeping services loosely coupled and available.
> - It comes in two flavors: choreography (services react to each other's events) and orchestration (a central coordinator drives the steps).
> - It is the go-to pattern for long-running, multi-service business workflows.

## Example
An e-commerce order saga, with compensations ready in case a later step fails.

```text
Step 1: Create order        (compensation: cancel order)
Step 2: Charge payment       (compensation: refund payment)
Step 3: Reserve inventory    (compensation: release inventory)
Step 4: Ship order

If Step 3 fails:
  -> refund payment (undo step 2)
  -> cancel order   (undo step 1)
```

The system ends back in a clean state without ever locking all services at once.

## Diagram
```mermaid
flowchart LR
    A[Create order] --> B[Charge payment]
    B --> C[Reserve inventory]
    C -->|success| D[Ship order]
    C -->|fail| E[Refund payment]
    E --> F[Cancel order]
```

> [!warning] Common pitfalls
> - Treating compensations like rollbacks. They are real, visible new operations that may leave audit trails and side effects.
> - Forgetting to make steps idempotent and retryable, which causes double charges or duplicate refunds on retry.
> - Underestimating complexity. Reasoning about partial failures and out-of-order events is genuinely hard.
> - Choosing choreography for a long chain, where the flow becomes tangled; orchestration is often clearer.

## Review
How does a saga handle a failed step?::It runs compensating transactions for the already-completed steps to undo their effects. #flashcard
What are the two ways to coordinate a saga?::Choreography (event-driven) and orchestration (a central coordinator). #flashcard
Why must saga steps be idempotent?::So retries do not cause duplicate effects like double charges or refunds. #flashcard

## Related concepts
- [[Two-phase commit]] — the blocking alternative the saga pattern avoids.
- [[Microservices]] — the architecture where sagas are most commonly used.
- [[Eventual consistency]] — the consistency model sagas accept.
- Database transaction — each saga step is its own local transaction.
- [[Idempotency]] — a required property of saga steps and compensations.

> [!info]- Learn more
> - [Pattern: Saga (microservices.io)](https://microservices.io/patterns/data/saga.html)
> - [Saga Design Pattern (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/architecture/patterns/saga)
> - [Saga Pattern in Microservices (Baeldung)](https://www.baeldung.com/cs/saga-pattern-microservices)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
