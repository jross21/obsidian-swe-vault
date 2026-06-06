---
title: "ACID"
aliases: []
tags: ["databases/concept", "type/concept"]
category: "Databases & Data"
sub-category: "Concept"
status: new
level: intermediate
---

# ACID

> [!abstract] In a nutshell
> Four guarantees — Atomicity, Consistency, Isolation, Durability — that make database transactions reliable.

## What it is
ACID is a set of four promises a database makes about how it handles a [[Transaction]] — a group of changes that should be treated as one unit. The letters stand for **Atomicity** (all the changes happen, or none of them do), **Consistency** (the database never ends up in a broken, half-finished state), **Isolation** (transactions happening at the same time don't trip over each other), and **Durability** (once a change is confirmed, it survives even a power cut or crash).

Think of moving money between two bank accounts. You take $100 out of one account and put $100 into another. If the system crashed right after the withdrawal but before the deposit, the $100 would simply vanish. ACID guarantees that either both steps complete or neither does — there's no "money in limbo."

Most traditional [[Relational database]] systems are built to be ACID-compliant, which is exactly why people trust them with money, orders, and other data where mistakes are unacceptable.

> [!tip] Why it matters
> - It's the gold standard for data you can't afford to corrupt — financial records, inventory, bookings.
> - It lets developers reason simply: a transaction either fully happened or didn't, no messy middle states.
> - It protects against the chaos of many users writing to the same data at once.
> - When evaluating a database, "is it ACID-compliant?" is a quick way to gauge how safe your writes are.

## Example
```sql
BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE id = 1;
UPDATE accounts SET balance = balance + 100 WHERE id = 2;
COMMIT;
```
If anything fails between `BEGIN` and `COMMIT`, the whole [[Transaction]] is rolled back — both balances stay as they were, so no money is lost or duplicated.

## Diagram
```mermaid
flowchart TD
    T[Transaction] --> A[Atomicity<br/>all or nothing]
    T --> C[Consistency<br/>valid state]
    T --> I[Isolation<br/>no interference]
    T --> D[Durability<br/>survives crash]
    A --> R[Reliable writes]
    C --> R
    I --> R
    D --> R
```

> [!warning] Common pitfalls
> - Assuming every database is ACID — many [[NoSQL database]] systems trade some of these guarantees for speed or scale.
> - Confusing the four letters: Consistency here means "valid state per the rules," not "everyone sees the same data instantly."
> - Forgetting that ACID applies to a transaction as a whole — wrapping unrelated work in one transaction can cause unexpected locking.
> - Believing ACID makes your app bug-free; it protects data integrity, not your business logic.

## Review
What do the four letters in ACID stand for?::Atomicity (all or nothing), Consistency (never a broken state), Isolation (concurrent transactions don't interfere), and Durability (committed changes survive a crash). #flashcard
In ACID, what does Consistency actually mean?::It means the database stays in a valid state per its rules — not that everyone instantly sees the same data. #flashcard
Why can't you assume every database is ACID-compliant?::Many NoSQL systems trade away some ACID guarantees for speed or scale. #flashcard

> [!info]- Learn more
> - [ACID Properties in DBMS - GeeksforGeeks](https://www.geeksforgeeks.org/dbms/acid-properties-in-dbms/)
> - [What is ACID? Atomicity, Consistency, Isolation, Durability - Cockroach Labs](https://www.cockroachlabs.com/glossary/distributed-db/acid-database/)
> - [Database ACID Properties - BMC Software](https://www.bmc.com/blogs/acid-atomic-consistent-isolated-durable/)

## Related concepts
- [[Transaction]] — A group of database operations that all succeed or all fail together.
- [[Relational database]] — A database storing data in tables of rows and columns with defined relationships.

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
