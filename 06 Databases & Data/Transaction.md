---
title: "Transaction"
aliases: []
tags: ["databases/concept", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Concept"
status: new
level: intermediate
---

# Transaction

> [!abstract] In a nutshell
> A group of database operations that all succeed together or all fail together — never halfway.

## What it is
Sometimes one logical action requires several database changes at once, and it would be a disaster if only some of them happened. A transaction bundles those operations into a single all-or-nothing unit: either every step completes and the changes are saved (committed), or something goes wrong and the database undoes everything (rolls back) as if nothing happened.

This protects you from the "half-done" state. If the power cuts out mid-way, or a later step fails, you never end up with a partial update that leaves your data inconsistent.

Think of transferring money between two bank accounts. It involves two steps: subtract from account A, add to account B. Imagine if step one ran and step two didn't — money would simply vanish. A transaction guarantees both steps happen, or neither does, so the books always balance.

> [!tip] Why it matters
> - Keeps data consistent when one action needs several changes that must stay in sync.
> - Critical anywhere a half-completed update would corrupt the meaning of your data (money, inventory, bookings).
> - Lets you safely retry: a failed transaction leaves no mess behind, so you can just try again.
> - The reliability guarantees behind transactions are summed up by [[ACID]].

## Example
A money transfer wrapped in a transaction so it can't half-complete:

```sql
BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE id = 1;
UPDATE accounts SET balance = balance + 100 WHERE id = 2;
COMMIT;
```

If anything fails before `COMMIT`, a rollback restores both balances — no money is lost or duplicated.

## Diagram
```mermaid
stateDiagram-v2
    [*] --> Active : BEGIN
    Active --> Active : run operations
    Active --> Committed : COMMIT
    Active --> RolledBack : error
    Committed --> [*]
    RolledBack --> [*]
```

> [!warning] Common pitfalls
> - Forgetting to commit (or to roll back on error) can leave changes hanging and lock up other queries.
> - Wrapping too much work in one long-running transaction blocks other operations and hurts [[Performance]].
> - Assuming every database guarantees the same isolation — the rules for how concurrent transactions see each other's changes vary, and getting them wrong causes subtle bugs.

## Review
What does a transaction guarantee about a group of operations?::They form a single all-or-nothing unit: either every step commits, or the database rolls back so it's as if nothing happened. #flashcard
Why is a money transfer the classic example of needing a transaction?::It takes two steps (subtract from A, add to B); if only one ran, money would vanish or duplicate, so both must happen or neither. #flashcard
Why is wrapping too much work in one long-running transaction a problem?::It blocks other operations and hurts performance by holding locks longer than necessary. #flashcard

> [!info]- Learn more
> - [SQL Transactions: COMMIT, ROLLBACK, ACID - DataCamp](https://www.datacamp.com/blog/acid-transactions)
> - [ACID Properties in DBMS - GeeksforGeeks](https://www.geeksforgeeks.org/dbms/acid-properties-in-dbms/)

## Related concepts
- [[ACID]] — Four guarantees (Atomicity, Consistency, Isolation, Durability) that make transactions reliable.
- [[Database]] — An organized, persistent store of data that apps can query and update.

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
