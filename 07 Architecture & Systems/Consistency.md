---
title: "Consistency"
aliases: []
tags: ["architecture/more-concepts", "type/concept"]
category: "Architecture & Systems"
sub-category: "More concepts"
status: new
level: intermediate
---

# Consistency

> [!abstract] In a nutshell
> Consistency means that everyone who reads the data sees the same, most up-to-date value, no matter which copy of the system they happen to talk to.

## What it is
In a system that keeps multiple copies of data on different machines, consistency is the promise that all those copies agree. When you write a new value, a consistent system makes sure every copy reflects that change before anyone is allowed to read it back.

This matters because big systems rarely keep data in just one place. They spread copies across many servers for speed and reliability. The catch is keeping all those copies in sync. Strong consistency means a read always returns the latest write; eventual consistency means copies may briefly disagree before catching up.

Think of a shared online document. If two people are editing and the system is strongly consistent, the moment you type a sentence everyone else sees it instantly. If it is eventually consistent, your friend might see the old version for a second or two until the change spreads. Both can be fine, but you need to know which one you have.

> [!tip] Why it matters
> - It decides whether users can ever see stale or conflicting data.
> - It is one of the three pieces of the [[CAP Theorem]], so it trades off against availability.
> - Bank balances and inventory counts usually demand strong consistency; likes and view counts can tolerate eventual consistency.
> - Choosing the right level shapes how fast and how fault-tolerant your system can be.

## Example
Two ATMs read the same account. With strong consistency, a withdrawal at one is instantly visible at the other, preventing overdrafts.

```text
Strong:    write balance=90  ->  every node returns 90 immediately
Eventual:  write balance=90  ->  some nodes briefly return old 100, then sync to 90
```

## Diagram
```mermaid
sequenceDiagram
    participant User
    participant NodeA
    participant NodeB
    User->>NodeA: Write balance = 90
    NodeA->>NodeB: Replicate change
    NodeB-->>NodeA: Acknowledged
    NodeA-->>User: Write confirmed
    User->>NodeB: Read balance
    NodeB-->>User: 90 (same as NodeA)
```

> [!warning] Common pitfalls
> - Confusing CAP consistency (latest value) with [[ACID]] consistency (valid data rules); they are different ideas.
> - Assuming all databases are strongly consistent by default; many trade it away for speed.
> - Eventual consistency surprises users when they read their own write and see old data.
> - Stronger consistency usually costs latency, so demanding it everywhere can slow a system.

## Review
In simple terms, what is consistency?::Every read returns the same, most recent value across all copies of the data. #flashcard
What is the difference between strong and eventual consistency?::Strong returns the latest write immediately; eventual lets copies briefly disagree before syncing. #flashcard
Which theorem forces a trade-off involving consistency?::The CAP theorem, which trades consistency against availability during a network partition. #flashcard

## Related concepts
- [[CAP Theorem]] — the rule that pits consistency against availability and partition tolerance.
- [[ACID]] — database guarantees that include a different kind of consistency.
- Eventual Consistency — the relaxed model where copies catch up over time.
- [[Distributed System]] — the setting where consistency becomes a real challenge.
- [[Replication]] — copying data across nodes, which is what consistency keeps in sync.

> [!info]- Learn more
> - [CAP theorem (Wikipedia)](https://en.wikipedia.org/wiki/CAP_theorem)
> - [The CAP Theorem in DBMS (GeeksforGeeks)](https://www.geeksforgeeks.org/dbms/the-cap-theorem-in-dbms/)
> - [What Is the CAP Theorem? (IBM)](https://www.ibm.com/think/topics/cap-theorem)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
