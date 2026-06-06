---
title: "Leader election"
aliases: []
tags: ["architecture/distributed-systems", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Distributed systems"
status: new
level: advanced
---

# Leader election

> [!abstract] In a nutshell
> The process by which a group of distributed machines agree to pick one node to coordinate the work.

## What it is
When you run software across many machines (a "cluster"), some jobs need a single boss: someone to decide the order of writes, hand out tasks, or hold the official copy of the truth. Leader election is the agreed-upon procedure the machines use to choose that boss, and to choose a new one automatically if the current boss crashes or disappears.

The tricky part is that the machines can only talk over a network that may be slow or drop messages, and any of them can fail at any moment. So leader election can't just be "whoever volunteers first" — it needs rules that guarantee everyone ends up agreeing on the same single leader, even when things go wrong. Algorithms like [[Raft]] handle this with terms, votes, and timeouts.

Think of a group of coworkers in a meeting room who lose their team lead. To avoid chaos, they hold a quick vote: someone raises their hand, others agree, and the majority crowns them the new lead. If that person later goes silent for too long, the group notices and votes again. That heartbeat-and-vote dance is exactly what leader election does.

> [!tip] Why it matters
> - It prevents two machines from both thinking they're in charge (see [[Split-brain]]), which would corrupt data.
> - It gives the cluster a single point of coordination for ordering writes or scheduling work.
> - It enables automatic recovery: if the leader dies, a new one is elected without a human stepping in.
> - It underpins real systems like Kubernetes (via etcd), Kafka, and ZooKeeper.

## Example
In the Raft algorithm, each follower waits for a "heartbeat" from the leader. If none arrives within a random timeout, the follower becomes a candidate and asks others to vote for it:

```text
1. Follower hears no heartbeat for 200ms  -> becomes Candidate
2. Candidate increments its "term" number and votes for itself
3. Candidate sends "RequestVote" to all other nodes
4. If it collects votes from a MAJORITY (quorum) -> becomes Leader
5. New Leader starts sending heartbeats to keep its position
```

The random timeout makes it unlikely that two nodes start an election at the exact same instant.

## Diagram
```mermaid
stateDiagram-v2
    [*] --> Follower
    Follower --> Candidate: heartbeat timeout
    Candidate --> Leader: wins majority of votes
    Candidate --> Follower: another leader found
    Leader --> Follower: discovers higher term
```

> [!warning] Common pitfalls
> - Forgetting that a network split can produce two "leaders" at once — you need a [[Quorum]] (majority) so only one side can win.
> - Using an even number of nodes, which makes ties more likely; clusters usually use odd counts like 3, 5, or 7.
> - Assuming election is instant — there's always a brief window where the cluster has no leader and can't make progress.
> - Confusing leader election with load balancing; the leader coordinates, it doesn't necessarily serve all traffic.

## Review
What problem does leader election solve in a distributed system?::It lets many machines agree on a single coordinator node and automatically pick a new one if it fails. #flashcard
Why do leader-election systems require a majority (quorum) to elect a leader?::So that at most one partition can ever win, preventing two leaders and split-brain. #flashcard
In Raft, what triggers a follower to start an election?::Not receiving a heartbeat from the leader before its random timeout expires. #flashcard

## Related concepts
- [[Split-brain]] — the dangerous failure leader election aims to prevent.
- Consensus — the broader agreement problem that leader election is part of.
- [[Raft]] — a popular consensus algorithm built around leader election.
- [[Quorum]] — the majority needed to elect a leader safely.
- [[Distributed system]] — the multi-machine setting where this is needed.

> [!info]- Learn more
> - [Raft (algorithm) - Wikipedia](https://en.wikipedia.org/wiki/Raft_(algorithm))
> - [Raft Consensus Algorithm - GeeksforGeeks](https://www.geeksforgeeks.org/system-design/raft-consensus-algorithm/)
> - [Raft Protocol: What is the Raft Consensus Algorithm? - Yugabyte](https://www.yugabyte.com/key-concepts/raft-consensus-algorithm/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
