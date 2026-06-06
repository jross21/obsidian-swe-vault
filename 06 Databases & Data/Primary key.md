---
title: "Primary key / foreign key"
aliases: ["foreign key", "Primary key / foreign key"]
tags: ["databases/concept", "type/concept"]
category: "Databases & Data"
sub-category: "Concept"
status: new
level: intermediate
---

# Primary key

> [!abstract] In a nutshell
> A primary key uniquely identifies each row in a table, and a foreign key points to another table's primary key.

## What it is
A primary key is a column whose value is guaranteed to be unique for every row in a [[Table]] — no two rows can share it. It's how the database tells one record apart from another, even if other fields happen to match. Most tables use an `id` number for this.

A foreign key is the other half of the story. It's a column in one table that holds the primary key value from another table, creating a link between them. That's literally how a [[Relational database]] connects related data: orders point back to the user who placed them by storing that user's id.

Think of a primary key like a person's unique membership number at a gym — exactly one person has number 4172, no matter how many people share the name "Sam." A foreign key is like writing that membership number on a guest sign-in sheet: the number on the sheet refers to the one real member it belongs to.

> [!tip] Why it matters
> - Primary keys guarantee you can always pinpoint exactly one record, with no ambiguity.
> - Foreign keys are how relational databases reliably connect related data across tables.
> - They're what makes a [[Join]] possible — you combine tables along the key that links them.
> - The database can enforce that a foreign key always points to a real, existing row, preventing orphaned data.

## Example
A `user_id` foreign key links each order to the user who placed it:

```sql
CREATE TABLE orders (
  id      INTEGER PRIMARY KEY,        -- this order's primary key
  user_id INTEGER REFERENCES users(id) -- foreign key to users
);
```

Order id `7` with `user_id` `2` means "order number 7 belongs to user number 2."

> [!warning] Common pitfalls
> - Using a value that can change (like an email) as a primary key causes pain later when it changes; prefer a stable, meaningless id.
> - Forgetting to declare a foreign key relationship lets bad data sneak in — like an order pointing to a user who doesn't exist.
> - Assuming foreign keys make queries automatic; they define the link, but you still write a [[Join]] to actually pull the connected data together.

## Review
What guarantee does a primary key give you about the rows in a table?::Every row has a unique value for it, so you can always pinpoint exactly one record with no ambiguity. #flashcard
How does a foreign key make a relational database "relational"?::It stores another table's primary key value, creating a link between tables (e.g. an order's user_id points to the user who placed it). #flashcard
Why prefer a stable, meaningless id over something like an email for a primary key?::A value that can change (like an email) causes pain later, since everything referencing it must be updated when it changes. #flashcard

> [!info]- Learn more
> - [Difference between Primary Key and Foreign Key - GeeksforGeeks](https://www.geeksforgeeks.org/dbms/difference-between-primary-key-and-foreign-key/)
> - [Foreign key - Wikipedia](https://en.wikipedia.org/wiki/Foreign_key)
> - [Primary and foreign key constraints - SQL Server | Microsoft Learn](https://learn.microsoft.com/en-us/sql/relational-databases/tables/primary-and-foreign-key-constraints?view=sql-server-ver17)

## Related concepts
- [[Relational database]] — A database storing data in tables of rows and columns with defined relationships.
- [[Join]] — Combining rows from two or more tables based on a related column.
- [[Schema]] — The defined structure of a database: tables, columns, types, and relationships.

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
