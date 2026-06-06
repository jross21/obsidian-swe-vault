---
title: "Raft"
aliases: []
tags: ["architecture/distributed-systems", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Distributed systems"
status: new
level: advanced
---

# Raft

> [!abstract] In a nutshell
> An understandable consensus algorithm that elects a leader to keep replicas in sync.

## What it is
Raft is a [[Consensus algorithm]]: a way for a cluster of machines to agree on the same data even when some of them fail. It was created at Stanford specifically to be *easier to understand* than older algorithms like [[Paxos]], while giving the same guarantees.

Raft works by electing one machine as the **leader**. The leader is the single source of truth: it receives all updates, writes them to its log, and copies that log to the **followers**. If the leader goes silent, the followers notice the missing "heartbeats," start an election, and vote in a new leader. Time is divided into numbered "terms," each starting with an election, which keeps everyone in agreement about who is currently in charge.

Think of a class group project where one person is elected note-taker. Everyone funnels their changes through the note-taker, who keeps the master copy and shares it. If the note-taker disappears, the group quickly votes in a new one and keeps going.

> [!tip] Why it matters
> - It powers real systems like etcd, Consul, and CockroachDB for reliable coordination.
> - It is far easier to learn and implement correctly than [[Paxos]], reducing bugs.
> - It cleanly separates the problem into leader election, log replication, and safety.
> - It tolerates failures as long as a [[Quorum]] (majority) of nodes is alive.

## Example
A 3-node cluster: Node A is leader. A client sends "set x = 5". A appends it to its log and forwards it to B and C. Once a majority (A plus one follower) have stored it, A commits the entry and tells the followers to apply it.

```text
Leader A log:   [set x=5]  --> commit (2 of 3 acked)
Follower B log: [set x=5]  ack
Follower C log: [set x=5]  ack (arrives later, still fine)
```

If A crashes, B or C times out, becomes a candidate, and gets elected the new leader.

## Diagram
```mermaid
stateDiagram-v2
    [*] --> Follower
    Follower --> Candidate: no heartbeat from leader
    Candidate --> Leader: wins majority of votes
    Candidate --> Follower: another leader found
    Leader --> Follower: discovers higher term
```

> [!warning] Common pitfalls
> - Forgetting Raft needs a [[Quorum]] to elect a leader, so a cluster of 2 cannot tolerate any failure usefully. Use odd numbers like 3 or 5.
> - Assuming followers can serve the latest writes. By default only the leader has guaranteed up-to-date data.
> - Confusing a "term" (an election period) with a log index (a position in the log).
> - Network partitions can briefly create a stale leader, but Raft's term numbers stop it from corrupting committed data.

## Review
What problem does Raft solve?::Reaching consensus so replicas stay in sync despite failures, in an understandable way. #flashcard
What are the three roles a Raft node can have?::Leader, follower, and candidate. #flashcard
What triggers a Raft leader election?::A follower stops receiving heartbeats from the leader and times out. #flashcard

## Related concepts
- [[Consensus algorithm]] — the general problem Raft solves.
- [[Paxos]] — the older, harder-to-understand alternative Raft improves on.
- [[Quorum]] — the majority Raft needs to elect a leader and commit entries.
- [[Replication]] — copying the log to followers is how Raft keeps data safe.
- [[Leader election]] — Raft's mechanism for choosing the single coordinator.

> [!info]- Learn more
> - [Raft (algorithm) — Wikipedia](https://en.wikipedia.org/wiki/Raft_(algorithm))
> - [Understanding Raft Algorithm: Consensus and Leader Election Explained (Medium)](https://medium.com/@jitenderkmr/understanding-raft-algorithm-consensus-and-leader-election-explained-faadf28fd047)
> - [What is the Raft Consensus Algorithm? (Yugabyte)](https://www.yugabyte.com/key-concepts/raft-consensus-algorithm/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
