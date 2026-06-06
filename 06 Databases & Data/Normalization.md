---
title: "Normalization"
aliases: []
tags: ["databases/concept", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Concept"
status: new
level: intermediate
---

# Normalization

> [!abstract] In a nutshell
> Organizing data to reduce duplication by splitting it across related tables.

## What it is
Normalization is the practice of structuring a database so that each piece of information lives in exactly one place. Instead of repeating the same data over and over, you split it into separate, related tables and link them together. This is a core idea in designing a [[Relational database]].

Imagine a spreadsheet of customer orders where every row repeats the customer's full address. If that customer moves, you'd have to find and fix every single row — and if you miss one, your data now disagrees with itself. Normalization fixes this by storing the address once in its own table and pointing each order at it. Update the one address, and every order reflects the change.

A good real-world analogy is a contacts app on your phone. You store a friend's number once, then your messages, calls, and emails all reference that single contact. You don't retype the number into every text — and if it changes, you update it in one spot.

> [!tip] Why it matters
> - Prevents inconsistencies where the "same" fact is stored in two places that disagree.
> - Saves storage by not repeating the same data across many rows.
> - Makes updates simpler and safer: change a fact once, everywhere stays correct.
> - Produces a cleaner [[Schema]] that's easier to reason about as the app grows.

## Example
Instead of one big `orders` table that repeats the address on every row, split it:
```
customers: id | name        | address_id
addresses: id | street      | city
orders:    id | customer_id | total
```
To see an order with its address, you use a [[Join]] to combine the rows by their linking IDs.

## Diagram
```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    CUSTOMERS }o--|| ADDRESSES : has
    CUSTOMERS {
        int id PK
        string name
        int address_id FK
    }
    ADDRESSES {
        int id PK
        string street
        string city
    }
    ORDERS {
        int id PK
        int customer_id FK
        decimal total
    }
```

> [!warning] Common pitfalls
> - Over-normalizing: splitting data so much that every query needs many joins and slows down.
> - Forgetting that analytics workloads often *want* duplication (denormalization) for speed.
> - Confusing normalization with cleaning data — it's about structure, not fixing typos.
> - Assuming more tables always means better design; the right level depends on how data is used.

## Review
Why does normalization prevent data inconsistencies?::Because each fact is stored in exactly one place, so updating it once keeps every reference correct instead of risking rows that disagree. #flashcard
What is over-normalization and why is it a problem?::Splitting data into so many tables that queries need many joins, which slows things down — the right level depends on how the data is used. #flashcard
When might you deliberately want duplication instead of normalization?::For analytics workloads, where denormalization trades storage for query speed. #flashcard

> [!info]- Learn more
> - [Database normalization - Wikipedia](https://en.wikipedia.org/wiki/Database_normalization)
> - [Database Normalization – Normal Forms 1NF, 2NF, 3NF Table Examples (freeCodeCamp)](https://www.freecodecamp.org/news/database-normalization-1nf-2nf-3nf-table-examples/)
> - [Normal Forms in DBMS - GeeksforGeeks](https://www.geeksforgeeks.org/dbms/normal-forms-in-dbms/)

## Related concepts
- [[Relational database]] — A database storing data in tables of rows and columns with defined relationships.
- [[Schema]] — The defined structure of a database: tables, columns, types, and relationships.
- [[Join]] — Combining rows from two or more tables based on a related column.

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
