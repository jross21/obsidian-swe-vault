---
title: "CAP theorem"
aliases: []
tags: ["architecture/patterns", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Patterns"
status: new
level: advanced
---

# CAP theorem

> [!abstract] In a nutshell
> The rule that a distributed system can fully guarantee only two of: Consistency, Availability, and Partition tolerance.

## What it is
The CAP theorem is a famous rule about systems whose data lives on more than one machine. It names three desirable properties: **Consistency** (everyone sees the same, latest data), **Availability** (every request gets a response), and **Partition tolerance** (the system keeps working even when machines can't talk to each other). The theorem says you can fully guarantee at most two of these three at the same time.

In practice, network breaks happen, so partition tolerance is basically mandatory for any real distributed system. That turns CAP into a hard choice: *when the network splits, do you prefer Consistency or Availability?* You can favor giving correct, up-to-date answers (and refuse to answer if you can't be sure), or you can favor always answering (and risk giving slightly stale data).

Imagine two bank tellers in different towns who normally sync their ledgers, but the phone line between them goes down. A customer wants to withdraw money from the town-B teller. The teller can refuse until the line is back (choosing consistency, no risk of overdraft) or hand over the cash and reconcile later (choosing availability, but risking a mismatch). They can't do both perfectly.

> [!tip] Why it matters
> - It frames the core trade-off you must make when designing data systems that span machines.
> - It explains *why* databases behave differently: some prefer correctness, others prefer uptime.
> - It helps you pick the right database for a job (e.g., banking vs. a social feed).

## Example
```text
Network partition happens between Node A and Node B:

CP choice (consistency + partition tolerance):
  -> Node B refuses or delays writes until it can sync. Always correct, sometimes unavailable.

AP choice (availability + partition tolerance):
  -> Node B accepts writes and reconciles later. Always answers, sometimes stale.
```
A banking ledger leans CP; a "likes" counter happily leans AP.

## Diagram
```mermaid
flowchart TD
    P["Network partition occurs"] --> Choice{"Pick one"}
    Choice -->|Consistency| CP["Refuse or delay to stay correct"]
    Choice -->|Availability| AP["Answer now, reconcile later"]
```

> [!warning] Common pitfalls
> - Thinking you "pick two of three" freely; in reality partition tolerance is forced, so the real choice is C vs. A.
> - Treating CAP as all-or-nothing; modern systems tune the trade-off per operation.
> - Forgetting that CAP only bites *during* a partition; the rest of the time you can have both C and A.
> - Confusing consistency here (latest data everywhere) with the "C" in [[ACID]].

## Review
What three properties does the CAP theorem name?::Consistency, Availability, and Partition tolerance. #flashcard
Why is the real CAP choice usually Consistency vs. Availability?::Because network partitions are unavoidable, so partition tolerance is required. #flashcard
When does the CAP trade-off actually force a choice?::Only during a network partition; otherwise you can have both C and A. #flashcard

## Connections
prerequisite:: [[ACID]], [[Database]]

## Related concepts
- Distributed systems — the kind of system CAP applies to
- [[ACID]] — a different consistency model, for single-database transactions
- Eventual consistency — what AP systems typically offer
- [[Database]] — different databases make different CAP trade-offs
- Fault tolerance — partition tolerance is one form of it

> [!info]- Learn more
> - [What Is the CAP Theorem? - IBM](https://www.ibm.com/think/topics/cap-theorem)
> - [CAP Theorem Explained - BMC Software](https://www.bmc.com/blogs/cap-theorem/)
> - [The CAP Theorem in DBMS - GeeksforGeeks](https://www.geeksforgeeks.org/dbms/the-cap-theorem-in-dbms/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
