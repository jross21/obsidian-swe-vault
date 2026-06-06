---
title: "Two-phase commit"
aliases: []
tags: ["architecture/distributed-systems", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Distributed systems"
status: new
level: advanced
---

# Two-phase commit

> [!abstract] In a nutshell
> A protocol to commit a transaction across multiple systems atomically, with a prepare then commit step.

## What it is
Two-phase commit (2PC) is a protocol that makes a transaction spanning several separate systems behave as one all-or-nothing operation. Either every participant commits the change, or every participant rolls it back, with no in-between where some saved and some did not.

A special node called the **coordinator** runs the show in two steps. In the **prepare** phase it asks each participant, "Can you commit this?" Each one does the work, grabs any locks it needs, and replies "yes" or "no." In the **commit** phase, if and only if everyone said yes, the coordinator tells all of them to commit; if anyone said no, it tells all of them to abort.

It is like a group of friends agreeing to buy concert tickets together. First the organizer asks each person, "Are you in and do you have the cash ready?" Only after everyone confirms does the organizer say "okay, everyone pay now." If a single person backs out, the whole plan is called off.

> [!tip] Why it matters
> - It gives you atomic, all-or-nothing updates across multiple databases or services.
> - It preserves the "A" (atomicity) in [[ACID]] guarantees in a distributed setting.
> - It is used in financial and enterprise systems where consistency outweighs availability.
> - It is the strict, blocking alternative to looser approaches like the [[Saga pattern]].

## Example
An order service must charge a card and reserve inventory together. The coordinator runs 2PC across both.

```text
PHASE 1 (prepare):
  Coordinator -> Payment:   "prepare to charge $50"  -> Payment: YES (locks funds)
  Coordinator -> Inventory: "prepare to reserve item" -> Inventory: YES (locks stock)

PHASE 2 (commit):  all said YES
  Coordinator -> Payment:   "commit"   -> charged
  Coordinator -> Inventory: "commit"   -> reserved
```

If Inventory had said NO, the coordinator would tell Payment to abort, so no money moves.

## Diagram
```mermaid
sequenceDiagram
    participant C as Coordinator
    participant P1 as Participant A
    participant P2 as Participant B
    C->>P1: prepare
    C->>P2: prepare
    P1-->>C: yes
    P2-->>C: yes
    C->>P1: commit
    C->>P2: commit
    Note over C,P2: any no would mean abort all
```

> [!warning] Common pitfalls
> - The blocking problem: if the coordinator crashes after the vote, participants sit holding locks indefinitely until it recovers.
> - Long-held locks hurt throughput, so 2PC scales poorly under high load.
> - A single coordinator is a single point of failure unless made highly available.
> - Reaching for 2PC across microservices where the looser [[Saga pattern]] is usually a better fit.

## Review
What are the two phases of two-phase commit?::The prepare (voting) phase and the commit phase. #flashcard
What does 2PC guarantee?::Atomicity, so all participants commit or all abort, never a mix. #flashcard
What is 2PC's most famous weakness?::Blocking, where a coordinator crash leaves participants stuck holding locks. #flashcard

## Related concepts
- [[ACID]] — 2PC extends atomicity across multiple systems.
- [[Saga pattern]] — a non-blocking alternative using compensating actions.
- Database transaction — the local all-or-nothing unit 2PC coordinates across systems.
- [[Consensus algorithm]] — a more fault-tolerant way to agree, avoiding 2PC's blocking.
- [[Eventual consistency]] — the relaxed model often chosen instead of strict 2PC.

> [!info]- Learn more
> - [Two-phase commit protocol — Wikipedia](https://en.wikipedia.org/wiki/Two-phase_commit_protocol)
> - [Two Phase Commit Protocol (GeeksforGeeks)](https://www.geeksforgeeks.org/dbms/two-phase-commit-protocol-distributed-transaction-management/)
> - [Two-Phase Commit (Martin Fowler)](https://martinfowler.com/articles/patterns-of-distributed-systems/two-phase-commit.html)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
