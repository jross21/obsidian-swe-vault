---
title: "Eventual consistency"
aliases: []
tags: ["architecture/distributed-systems", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Distributed systems"
status: new
level: advanced
---

# Eventual consistency

> [!abstract] In a nutshell
> A guarantee that replicas will converge to the same value given enough time, not instantly.

## What it is
Eventual consistency is a relaxed promise made by distributed systems: if you write some data and then stop making changes, all the copies of that data across different machines will *eventually* end up holding the same value. The catch is that "eventually" is not "immediately," so for a short window different machines may hand back different answers.

This happens because a write is usually applied to one replica first and then spread to the others in the background. During that gap, a read from a not-yet-updated replica sees the old value. Once the update finishes propagating, everyone agrees again. The system trades instant agreement for higher Availability and lower [[Latency]].

It is like posting a photo to social media. The moment you upload it, your friend on the other side of the world might not see it for a few seconds because it is still copying to nearby servers. Nobody loses the photo; it just takes a little time to show up everywhere.

> [!tip] Why it matters
> - It keeps systems fast and available even during network partitions, instead of blocking until every replica agrees.
> - It is the default model for large-scale stores like DynamoDB, Cassandra, and DNS.
> - It is the practical answer to the [[CAP theorem]] when you choose availability over strict consistency.
> - It powers globally distributed apps where waiting for worldwide agreement on every read would be too slow.

## Example
You change your display name on a service with replicas in the US and Europe.

```text
t=0   Write "name = Sam" to US replica   -> US shows "Sam"
t=0   EU replica still has old value      -> EU shows "Alex"
t=2s  Update propagates to EU replica
t=2s+ Both replicas show "Sam"  (converged)
```

For two seconds the two regions disagreed; afterwards they matched. That gap is the "eventual" part.

## Diagram
```mermaid
sequenceDiagram
    participant C as Client
    participant R1 as Replica 1
    participant R2 as Replica 2
    C->>R1: write name=Sam
    R1-->>C: ok (fast)
    Note over R2: still has old value briefly
    R1->>R2: propagate update in background
    Note over R1,R2: both converge to name=Sam
```

> [!warning] Common pitfalls
> - Assuming a read right after a write returns the new value. It might not, until propagation finishes.
> - Using it for data that must always be correct, like a bank balance, where you need Strong consistency instead.
> - Ignoring conflict resolution. When two replicas are edited at once, you need a rule (last-write-wins, [[CRDT|CRDTs]], etc.) to merge them.
> - Confusing it with "no consistency." It is a real guarantee, just delayed.

## Review
What does eventual consistency promise?::That all replicas converge to the same value over time once writes stop. #flashcard
What does eventual consistency trade away to gain availability?::Immediate, up-to-the-instant agreement across all replicas. #flashcard
When is eventual consistency a poor choice?::For data needing instant correctness, like account balances, where strong consistency is required. #flashcard

## Related concepts
- [[CAP theorem]] — eventual consistency is the AP choice when partitions happen.
- Strong consistency — the stricter alternative that always returns the latest value.
- [[CRDT]] — data types that merge concurrent edits to guarantee convergence.
- [[Replication]] — copying data across nodes is what creates the temporary disagreement.
- [[Quorum]] — quorum tuning can dial how consistent reads and writes are.

> [!info]- Learn more
> - [Eventual consistency — Wikipedia](https://en.wikipedia.org/wiki/Eventual_consistency)
> - [Eventual Consistency in Distributed Systems (GeeksforGeeks)](https://www.geeksforgeeks.org/system-design/eventual-consistency-in-distributive-systems-learn-system-design/)
> - [Why Eventual Consistency is Preferred in Distributed Systems (Arpit Bhayani)](https://arpitbhayani.me/blogs/eventual-consistency/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
