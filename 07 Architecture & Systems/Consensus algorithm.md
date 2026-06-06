---
title: "Consensus algorithm"
aliases: []
tags: ["architecture/distributed-systems", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Distributed systems"
status: new
level: advanced
---

# Consensus algorithm

> [!abstract] In a nutshell
> A method for many machines to agree on a single value or order of events despite failures.

## What it is
A consensus algorithm is a set of rules that lets a group of computers agree on one answer, even when some of them crash, run slow, or get cut off by a flaky network. The "answer" might be a single value, who is in charge, or the exact order in which a list of events happened.

The hard part is that the machines can only talk by sending messages, and messages can be lost or delayed. Despite this, a good consensus algorithm guarantees that all the healthy machines end up agreeing on the *same* thing, and that they eventually stop and decide rather than waiting forever.

Imagine a group of friends planning where to eat, but they can only text each other and some phones keep dropping signal. A consensus algorithm is the agreed-upon texting etiquette that guarantees everyone ends up walking into the same restaurant, even if a couple of people missed some messages.

> [!tip] Why it matters
> - It is the backbone of Fault tolerance in distributed databases, coordination services, and blockchains.
> - It lets a cluster keep working correctly even when individual machines fail.
> - Common algorithms include [[Raft]] and [[Paxos]]; both rely on a [[Quorum]] (a majority) to make decisions.
> - Without it, replicas could disagree and silently corrupt your data.

## Example
A 5-node cluster needs to agree on the next command to run. A node proposes it, and the others vote. Once a majority (3 of 5) agree, the value is "committed" and applied everywhere.

```text
Proposal: "set x = 7"
Node A: yes   Node B: yes   Node C: yes   Node D: (slow)   Node E: (down)
Votes = 3 of 5  →  majority reached  →  COMMIT "set x = 7"
```

Even with one node down and one slow, the cluster still reaches agreement.

## Diagram
```mermaid
flowchart TD
    P[Proposer suggests a value] --> V{Majority of nodes vote yes?}
    V -- yes --> C[Value is committed everywhere]
    V -- no --> R[Retry with a new proposal]
    R --> P
```

> [!warning] Common pitfalls
> - Thinking consensus needs *everyone* to agree. It only needs a [[Quorum]] (a majority), which is what keeps it alive when some nodes fail.
> - Confusing crash failures with malicious ("Byzantine") failures. Basic consensus assumes nodes fail by stopping, not by lying.
> - Assuming consensus is free. It costs extra message round-trips, so it adds [[Latency]].
> - Trying to roll your own. Subtle bugs are easy; use a battle-tested algorithm like [[Raft]].

## Review
What is the core goal of a consensus algorithm?::To make many machines agree on a single value or order of events despite failures. #flashcard
How many nodes typically must agree for consensus?::A majority, also called a [[Quorum]]. #flashcard
Name two well-known consensus algorithms.::Paxos and Raft. #flashcard

## Related concepts
- [[Raft]] — a popular, easier-to-understand consensus algorithm.
- [[Paxos]] — the foundational but famously tricky consensus algorithm.
- [[Quorum]] — the majority of nodes needed to make a decision.
- Fault tolerance — staying correct despite machine failures, which consensus enables.
- [[Replication]] — keeping copies of data in sync, often coordinated by consensus.

> [!info]- Learn more
> - [Consensus Algorithms in Distributed System (GeeksforGeeks)](https://www.geeksforgeeks.org/operating-systems/consensus-algorithms-in-distributed-system/)
> - [Consensus Algorithms in Distributed Systems (Baeldung)](https://www.baeldung.com/cs/consensus-algorithms-distributed-systems)
> - [Why Distributed Systems Need Consensus Algorithms Like Raft (Arpit Bhayani)](https://arpitbhayani.me/blogs/why-consensus/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
