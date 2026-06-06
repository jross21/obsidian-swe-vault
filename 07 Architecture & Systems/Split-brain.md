---
title: "Split-brain"
aliases: []
tags: ["architecture/distributed-systems", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Distributed systems"
status: new
level: advanced
---

# Split-brain

> [!abstract] In a nutshell
> A failure where a cluster splits into groups that each think they're in charge, risking data divergence.

## What it is
In a cluster of machines, a network problem can cut the group in two so that the halves can no longer talk to each other. Each half can't tell whether the others crashed or are just unreachable — so each may assume it's the only survivor and keep accepting work. Now you have two "brains" both acting as the boss. That's a split-brain.

The danger is that both halves accept writes independently. When the network heals and they reconnect, they have conflicting versions of the data, and there may be no clean way to merge them. This can mean lost orders, duplicated charges, or corrupted records — which is why split-brain is considered one of the most dangerous distributed-systems failures.

Imagine a company whose two offices lose all phone and email contact during a storm. Each office, fearing the other is gone, starts making big decisions on behalf of the whole company. When communication returns, both have signed conflicting contracts. Untangling that mess is split-brain in a nutshell.

> [!tip] Why it matters
> - It can silently corrupt or diverge your data, which is far worse than a clean outage.
> - It's a core reason distributed databases use majority voting (a [[Quorum]]) before acting.
> - Understanding it explains why clusters prefer odd numbers of nodes and use fencing.

## Example
A 4-node database cluster gets partitioned 2-and-2 by a switch failure:

```text
Before:   [A B C D]  -- one healthy cluster
Partition: [A B] | [C D]   <- network split

Without protection:
  A,B accept writes  ->  "balance = $100"
  C,D accept writes  ->  "balance = $250"
Network heals -> two conflicting truths. Which is right? Nobody knows.
```

With quorum protection, neither side has a majority (3 of 4), so both refuse writes and the data stays safe.

## Diagram
```mermaid
flowchart TD
    subgraph Partition_1
        A[Node A] --- B[Node B]
    end
    subgraph Partition_2
        C[Node C] --- D[Node D]
    end
    X[Network split] -.cuts.-> A
    X -.cuts.-> C
    A -->|thinks it leads| W1[Accepts writes]
    C -->|thinks it leads| W2[Accepts writes]
    W1 --> Conflict[Conflicting data on heal]
    W2 --> Conflict
```

> [!warning] Common pitfalls
> - Assuming a silent node has crashed when it may just be unreachable — you can't tell the two apart.
> - Building clusters with even node counts, which makes ties (and split-brain) more likely.
> - Relying only on a heartbeat check without a quorum or fencing rule to break ties.
> - Thinking split-brain only loses availability — it can also silently corrupt data.

## Review
What is a split-brain scenario?::When a network partition divides a cluster into groups that each believe they're in charge and act independently. #flashcard
Why is split-brain especially dangerous compared to a normal outage?::Multiple partitions can accept conflicting writes, causing permanent data divergence or corruption. #flashcard
Name one common defense against split-brain.::Quorum (require a majority to act) or fencing (forcibly isolate the minority partition). #flashcard

## Related concepts
- [[Quorum]] — requiring a majority is the main defense against split-brain.
- [[Leader election]] — must be designed so only one leader can win after a split.
- [[CAP theorem]] — split-brain is the partition case where you trade consistency vs. availability.
- [[Distributed system]] — the setting where partitions and split-brain occur.
- Consensus — protocols like Raft and Paxos are built to avoid split-brain.

> [!info]- Learn more
> - [Split-Brain in Distributed Systems - DZone](https://dzone.com/articles/split-brain-in-distributed-systems)
> - [What is a split-brain scenario in a distributed cluster - DesignGurus](https://www.designgurus.io/answers/detail/what-is-a-split-brain-scenario-in-a-distributed-cluster-and-how-can-systems-prevent-or-resolve-it)
> - [Split Brain Scenario Explained For DevOps Engineers - DevOpsCube](https://devopscube.com/split-brain-scenarios/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
