---
title: "Optimistic locking"
aliases: []
tags: ["databases/internals", "type/concept"]
category: "Databases & Data"
sub-category: "Internals"
status: new
level: intermediate
---

# Optimistic locking

> [!abstract] In a nutshell
> Assuming conflicts are rare: let transactions proceed and check for clashes only at commit time.

## What it is
When two people might edit the same piece of data at once, you need a way to stop them from silently overwriting each other. Optimistic locking takes a hopeful approach: it *assumes conflicts are rare*, so it lets everyone read and work on the data freely, and only checks for a clash at the very end, when someone tries to save.

The usual trick is a version number (or timestamp) on each record. When you read the data you note its version. When you save, the database checks that the version hasn't changed since you read it. If it's still the same, your write succeeds and the version bumps up. If someone else got there first and changed it, your save is rejected and you have to re-read and try again.

It's like editing a shared Google Doc where nobody is locked out, but if two people change the same paragraph at once, the second one to hit save gets a polite "this changed since you opened it — please refresh and redo your edit."

> [!tip] Why it matters
> - High concurrency: nobody waits for locks, so reads and writes stay fast when conflicts are uncommon.
> - No deadlocks from holding locks, because no long-lived locks are taken.
> - Ideal for web apps where the same row is rarely edited by two users simultaneously.
> - The cost shows up only when a real conflict happens: the loser must retry.

## Example
A version-checked update in SQL:

```sql
-- You read this row earlier and saw version = 7
UPDATE accounts
SET balance = 500, version = version + 1
WHERE id = 42 AND version = 7;
-- If 0 rows are updated, someone else changed it first → retry
```

If the `version = 7` no longer matches, the update touches zero rows, signaling a conflict.

## Diagram
```mermaid
sequenceDiagram
    participant U as Your transaction
    participant DB as Database
    U->>DB: Read row, version = 7
    Note over U: Do work in memory
    U->>DB: UPDATE ... WHERE version = 7
    alt Version still 7
        DB-->>U: Success, version becomes 8
    else Version changed
        DB-->>U: 0 rows updated, conflict
        U->>DB: Re-read and retry
    end
```

> [!warning] Common pitfalls
> - Forgetting to actually check the version on update, which silently reintroduces lost updates.
> - No retry logic, so a rejected write surfaces as a confusing error to the user.
> - Using it when conflicts are *frequent* — then constant retries make it slower than just locking.
> - Not bumping the version atomically, leaving a race between the check and the write.

## Review
What core assumption does optimistic locking make?::That conflicts between transactions are rare, so it checks for them only at commit time. #flashcard
How is a conflict typically detected in optimistic locking?::By comparing a version number or timestamp at write time against the one read earlier. #flashcard
What must your code do when an optimistic write is rejected?::Re-read the latest data and retry the operation. #flashcard

## Related concepts
- [[Pessimistic locking]] — the opposite approach: lock the data up front.
- [[Isolation level]] — the broader setting governing transaction interference.
- Database transaction — the unit of work being protected.
- MVCC — multi-version concurrency control, which is optimistic in spirit.
- [[Race condition]] — the kind of bug optimistic locking guards against.

> [!info]- Learn more
> - [Optimistic vs. Pessimistic Locking (Vlad Mihalcea)](https://vladmihalcea.com/optimistic-vs-pessimistic-locking/)
> - [Pessimistic vs Optimistic Locking (ByteByteGo)](https://bytebytego.com/guides/pessimistic-vs-optimistic-locking/)
> - [Pessimistic Locking vs. Optimistic Locking (Modern Treasury)](https://www.moderntreasury.com/learn/pessimistic-locking-vs-optimistic-locking)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
