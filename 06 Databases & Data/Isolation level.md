---
title: "Isolation level"
aliases: []
tags: ["databases/internals", "type/concept"]
category: "Databases & Data"
sub-category: "Internals"
status: new
level: advanced
---

# Isolation level

> [!abstract] In a nutshell
> How strictly a database keeps concurrent transactions from interfering, trading consistency for speed.

## What it is
When many users hit a database at the same time, their transactions can step on each other — one reading half-finished changes from another, or seeing data change mid-way through its own work. An isolation level is a setting that controls how strictly the database keeps those concurrent transactions apart.

There's a spectrum. Looser levels let transactions see more of each other's in-progress work, which is faster but risks anomalies. Stricter levels make each transaction feel like it's running alone, which is safer but slower because the database has to do more coordination. The standard levels, from loose to strict, are Read Uncommitted, Read Committed, Repeatable Read, and Serializable.

Imagine several people editing a shared document. At a loose isolation level, everyone sees each other's half-typed sentences in real time — fast, but confusing. At the strictest level, it's as if each person gets the document one at a time, makes their edits, and hands it off; nobody ever sees a half-finished change, but they wait their turn.

> [!tip] Why it matters
> - It's the dial that balances correctness against performance under heavy concurrency.
> - Picking too loose a level can cause subtle bugs: dirty reads, non-repeatable reads, and phantom reads.
> - Picking too strict a level can slow things down or cause more transactions to be blocked or retried.
> - Knowing the levels helps you diagnose strange "the data changed underneath me" bugs.

## Example
The classic anomalies each level prevents:

```text
Read Uncommitted : allows dirty reads (seeing another transaction's uncommitted data)
Read Committed   : no dirty reads; still allows non-repeatable reads
Repeatable Read  : same row reads stay stable; still allows phantom rows
Serializable     : behaves as if transactions ran one after another — strongest
```

In SQL you set it explicitly, e.g. `SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;`.

## Diagram
```mermaid
flowchart LR
    A["Read Uncommitted — fastest, weakest"] --> B[Read Committed]
    B --> C[Repeatable Read]
    C --> D["Serializable — slowest, strongest"]
```

> [!warning] Common pitfalls
> - Assuming the default level is strict — many databases default to Read Committed, which still allows non-repeatable reads.
> - Confusing the named levels across vendors; the same name can behave differently in different databases.
> - Cranking everything to Serializable "to be safe" and then suffering from blocking or serialization failures.
> - Forgetting that stricter isolation can mean your code must handle retry-on-conflict.

## Review
What does an isolation level control?::How much concurrent transactions are allowed to see and interfere with each other's work. #flashcard
What is a dirty read?::Reading data another transaction has written but not yet committed. #flashcard
Which isolation level is the strictest?::Serializable — transactions behave as if run one at a time. #flashcard

## Related concepts
- [[ACID]] — isolation is the "I" in ACID.
- Database transaction — the unit of work isolation levels govern.
- [[Optimistic locking]] — a concurrency strategy used alongside isolation.
- [[Pessimistic locking]] — locks data up front to enforce isolation.
- MVCC — a mechanism many databases use to implement isolation.

> [!info]- Learn more
> - [PostgreSQL Documentation: Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html)
> - [Transaction Isolation Levels in DBMS (GeeksforGeeks)](https://www.geeksforgeeks.org/dbms/transaction-isolation-levels-dbms/)
> - [SQL Isolation Levels Explained (Cockroach Labs)](https://www.cockroachlabs.com/blog/sql-isolation-levels-explained/)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
