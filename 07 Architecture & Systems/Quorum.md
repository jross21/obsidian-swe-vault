---
title: "Quorum"
aliases: []
tags: ["architecture/distributed-systems", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Distributed systems"
status: new
level: advanced
---

# Quorum

> [!abstract] In a nutshell
> The minimum number of nodes that must agree for a distributed operation to count as successful.

## What it is
A quorum is the smallest group of machines in a cluster that must take part for an action to be considered official. Most often it means a **majority**: for N nodes, the quorum is floor(N/2) + 1. So a 5-node cluster has a quorum of 3, and a 3-node cluster has a quorum of 2.

The reason majorities are special is that any two majorities of the same group always share at least one member. That overlap means a fresh write and a later read can never completely miss each other, which is how quorum-based systems avoid handing back stale or conflicting data.

Think of a board of directors that can only make binding decisions when more than half the members are present. Even if a few directors are travelling, the present majority can act, and there is no way for two separate majorities to pass two contradictory resolutions at the same time.

> [!tip] Why it matters
> - It lets a system keep working even when a minority of nodes are down. To tolerate F failures you need 2F + 1 nodes.
> - Read and write quorums (R and W) can be tuned: if R + W > N, every read overlaps with the latest write, giving strong consistency.
> - It is the safety foundation under [[Consensus algorithm|consensus algorithms]] like [[Raft]] and [[Paxos]].
> - It balances Availability against [[Latency]]: bigger quorums are safer but slower.

## Example
A 5-node database with write quorum W = 3 and read quorum R = 3. Since R + W (6) is greater than N (5), reads and writes always overlap on at least one node.

```text
N = 5,  W = 3,  R = 3
Write "x=9" -> nodes A, B, C ack  (W met)
Read x      -> ask C, D, E        (R met)
C overlaps both sets -> read sees the newest x=9
```

## Diagram
```mermaid
flowchart TD
    W[Write goes to W nodes] --> O{R plus W greater than N?}
    R[Read asks R nodes] --> O
    O -- yes --> S[Read and write sets overlap, latest value is seen]
    O -- no --> T[Sets may miss each other, stale read possible]
```

> [!warning] Common pitfalls
> - Using an even cluster size like 4. It needs 3 for quorum, same as 5, but tolerates fewer failures and risks split-brain ties. Prefer odd numbers.
> - Forgetting the R + W > N rule and then being surprised by stale reads.
> - Assuming a quorum needs *all* nodes. It only needs a majority, which is the whole point.
> - Ignoring the cost: every quorum operation waits on multiple nodes, adding [[Latency]].

## Review
For 7 nodes, what is the majority quorum?::4, because floor(7/2) + 1 = 4. #flashcard
What does R + W > N guarantee?::The read and write sets overlap, so a read always sees the most recent write. #flashcard
How many nodes are needed to tolerate F failures?::2F + 1. #flashcard

## Related concepts
- [[Consensus algorithm]] — relies on quorums to make safe decisions.
- [[Raft]] — needs a quorum to elect a leader and commit entries.
- [[Paxos]] — uses overlapping majorities as its core safety idea.
- [[Replication]] — quorums decide how many replicas must confirm an operation.
- [[CAP theorem]] — quorum tuning is a practical way to trade consistency for availability.

> [!info]- Learn more
> - [Quorum in System Design (GeeksforGeeks)](https://www.geeksforgeeks.org/system-design/quorum-in-system-design/)
> - [Majority Quorum in Distributed Systems Explained (Ajit Singh)](https://singhajit.com/distributed-systems/majority-quorum/)
> - [What is Quorum in distributed systems? (Design Gurus)](https://www.designgurus.io/answers/detail/what-is-quorum-in-distributed-systems)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
