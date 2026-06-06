---
title: "Pessimistic locking"
aliases: []
tags: ["databases/internals", "type/concept"]
category: "Databases & Data"
sub-category: "Internals"
status: new
level: intermediate
---

# Pessimistic locking

> [!abstract] In a nutshell
> Locking data up front so no one else can change it while you work, preventing conflicts.

## What it is
Pessimistic locking takes a cautious view: it *assumes conflicts will happen*, so it grabs a lock on the data the moment you start working with it. While you hold that lock, no one else can change (and sometimes can't even read) that data until you're done and release it.

The lock guarantees that nobody can sneak in a change behind your back. You read, you modify, you commit — all knowing the data couldn't have shifted underneath you. The trade-off is that other transactions wanting the same data must wait their turn, which reduces how much work can happen in parallel.

It's like checking out a library book. Once it's in your hands, nobody else can read or edit it until you return it. That keeps things consistent, but if it's a popular book, a line forms while everyone waits for their turn.

> [!tip] Why it matters
> - Best when conflicts are likely or when a clash would be costly to redo.
> - Guarantees a transaction sees stable data the whole time it works.
> - Avoids the retry loops that optimistic locking needs under heavy contention.
> - The cost is reduced concurrency and the risk of [[deadlock]] if locks are acquired in conflicting orders.

## Example
Locking a row for the duration of a transaction in SQL:

```sql
BEGIN;
-- Lock this row so no one else can modify it until we commit
SELECT balance FROM accounts WHERE id = 42 FOR UPDATE;
-- Safe to read, compute, and write without interference
UPDATE accounts SET balance = balance - 100 WHERE id = 42;
COMMIT;  -- lock released here
```

The `FOR UPDATE` clause holds the row locked until the transaction ends.

## Diagram
```mermaid
sequenceDiagram
    participant A as Transaction A
    participant DB as Database
    participant B as Transaction B
    A->>DB: SELECT ... FOR UPDATE (lock row 42)
    B->>DB: SELECT ... FOR UPDATE (row 42)
    DB-->>B: Wait, row is locked
    A->>DB: UPDATE and COMMIT (release lock)
    DB-->>B: Lock granted, proceed
```

> [!warning] Common pitfalls
> - Deadlocks: two transactions each waiting on a lock the other holds; acquire locks in a consistent order to avoid this.
> - Holding locks too long (especially across user "think time"), blocking everyone else.
> - Reduced throughput when locks are taken on hot rows that many transactions need.
> - Forgetting to release locks on error paths, stalling other work.

## Review
What core assumption does pessimistic locking make?::That conflicts are likely, so it locks the data up front before working with it. #flashcard
What SQL clause is commonly used to lock a row for update?::`SELECT ... FOR UPDATE`. #flashcard
What is a key risk of pessimistic locking?::Deadlocks and reduced concurrency from transactions waiting on held locks. #flashcard

## Related concepts
- [[Optimistic locking]] — the opposite approach: proceed freely and check for conflicts at commit.
- [[Deadlock]] — a hazard that pessimistic locking can cause.
- [[Isolation level]] — the broader setting controlling transaction interference.
- Database transaction — the scope over which locks are held.
- [[Mutex]] — the same lock-it-first idea applied within a single program.

> [!info]- Learn more
> - [Optimistic vs. Pessimistic Locking (Vlad Mihalcea)](https://vladmihalcea.com/optimistic-vs-pessimistic-locking/)
> - [Pessimistic vs Optimistic Locking (ByteByteGo)](https://bytebytego.com/guides/pessimistic-vs-optimistic-locking/)
> - [Pessimistic Locking vs. Optimistic Locking (Modern Treasury)](https://www.moderntreasury.com/learn/pessimistic-locking-vs-optimistic-locking)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
