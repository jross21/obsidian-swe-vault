---
title: "CRDT"
aliases: []
tags: ["architecture/distributed-systems", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Distributed systems"
status: new
level: advanced
---

# CRDT

> [!abstract] In a nutshell
> Conflict-free Replicated Data Type: a structure that merges concurrent edits without conflicts.

## What it is
A CRDT, short for Conflict-free Replicated Data Type, is a special kind of data structure designed to be copied across many machines and edited everywhere at once, without ever producing a conflict. Each replica can be changed independently, with no need to coordinate or ask permission first, and the math behind the structure guarantees that all copies will merge into the exact same final state.

The secret is that CRDT operations are designed so that merging is commutative and order-independent: it does not matter who applied which change first, or in what order updates arrive, the merged result is always the same. This gives a property called **strong eventual consistency**: once two replicas have seen the same set of updates, they are guaranteed to be identical.

Imagine two people keeping separate tally counters at opposite doors of a stadium. They never talk during the event. At the end, you just add their counts together. It does not matter who counted faster or in what order; the sum is correct and the same no matter how you combine it. CRDTs apply that "always-mergeable" idea to richer data like text, sets, and maps.

> [!tip] Why it matters
> - It enables real-time collaboration (shared documents, whiteboards) where many people edit at once offline or online.
> - It gives high Availability and partition tolerance because replicas never need to coordinate before accepting writes.
> - It removes the need for a [[Consensus algorithm]] or central lock for many use cases.
> - It powers products like collaborative editors, multiplayer apps, and offline-first mobile apps.

## Example
A simple grow-only counter CRDT: each replica tracks its own count, and the merged value is the sum.

```text
Replica A: {A: 3, B: 0}    Replica B: {A: 0, B: 5}
Both go offline, edit independently:
Replica A: {A: 4, B: 0}    Replica B: {A: 0, B: 7}
Merge (take max per replica, then sum): {A: 4, B: 7} -> total = 11
```

No matter the order of merges, both replicas converge to 11.

## Diagram
```mermaid
flowchart TD
    A[Replica A edits offline] --> M[Merge function]
    B[Replica B edits offline] --> M
    M --> S[Both replicas converge to identical state]
```

> [!warning] Common pitfalls
> - Assuming CRDTs make conflicts impossible at the *intent* level. They guarantee a deterministic merge, but the merged result may not always match what a human expected.
> - Ignoring memory growth. Some CRDTs accumulate metadata (tombstones) that must be garbage-collected.
> - Picking the wrong CRDT type. A grow-only counter, a last-write-wins register, and a sequence CRDT have very different semantics.
> - Thinking CRDTs replace [[Consensus algorithm|consensus]] everywhere. They suit mergeable data, not decisions that need a single global order.

## Review
What does CRDT stand for?::Conflict-free Replicated Data Type. #flashcard
What guarantee do CRDTs provide?::Strong eventual consistency, so replicas that have seen the same updates are identical. #flashcard
Why can CRDT replicas be edited without coordination?::Their merge operation is order-independent, so concurrent changes always combine to the same result. #flashcard

## Related concepts
- [[Eventual consistency]] — CRDTs provide a strong form of it.
- [[Replication]] — CRDTs are built specifically to be replicated and merged.
- [[Consensus algorithm]] — CRDTs avoid the need for it in mergeable use cases.
- Availability — CRDTs maximize it by never blocking writes.
- [[CAP theorem]] — CRDTs lean toward availability and partition tolerance.

> [!info]- Learn more
> - [Conflict-free replicated data type — Wikipedia](https://en.wikipedia.org/wiki/Conflict-free_replicated_data_type)
> - [About CRDTs (crdt.tech)](https://crdt.tech/)
> - [Diving into CRDTs (Redis)](https://redis.io/blog/diving-into-crdts/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
