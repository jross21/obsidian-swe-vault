---
title: "Schema"
aliases: []
tags: ["databases/concept", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Concept"
status: new
level: intermediate
---

# Schema

> [!abstract] In a nutshell
> The defined structure of a database: its tables, columns, data types, and how everything relates.

## What it is
A schema is the blueprint for your data. Before you store anything in a [[Relational database]], you describe what shape it should take: which [[Table]]s exist, what columns each table has, what type each column holds (text, number, date), and which tables connect to which.

Once the schema is set, the database enforces it. If you try to save a date into a number column, or leave out a required field, the database refuses. In that sense the schema is also a contract — a promise about what your data will always look like, which the database holds you to.

Think of it like the blank form at a doctor's office. The form decides there's a box for your name, a box for your date of birth, and a checkbox for allergies. Every patient fills out the same form the same way. The schema is that form; the actual filled-in forms are the rows of data.

> [!tip] Why it matters
> - Acts as the single source of truth for what your data looks like, so everyone on a team agrees.
> - Prevents messy, inconsistent data by rejecting anything that doesn't fit the defined shape.
> - Makes data predictable, which keeps your [[Query]] code and reports reliable.
> - Changing it safely over time is its own discipline, handled through a [[Migration]].

## Example
Defining a `users` table is defining part of your schema:

```sql
CREATE TABLE users (
  id    INTEGER PRIMARY KEY,
  email TEXT NOT NULL,
  age   INTEGER
);
```

This says every user has a numeric id, a required email text, and an optional numeric age — the database now enforces those rules.

## Diagram
```mermaid
flowchart TD
    Schema[Schema Blueprint]
    Tables[Tables]
    Columns[Columns]
    Types[Data Types]
    Rels[Relationships]
    Enforce{Database Enforces}
    Accept[Accept Row]
    Reject[Reject Row]
    Schema --> Tables
    Schema --> Columns
    Schema --> Types
    Schema --> Rels
    Schema --> Enforce
    Enforce -->|Fits shape| Accept
    Enforce -->|Wrong type or missing field| Reject
```

> [!warning] Common pitfalls
> - Designing a schema you can never change is a myth; real apps evolve, so plan to update it with a [[Migration]] rather than fearing changes.
> - Cramming everything into one giant table feels simple early but becomes a tangled mess; relate smaller tables instead.
> - Some [[NoSQL database]] systems are called "schemaless," but in practice the structure still exists in your code — you've just moved the responsibility, not removed it.

## Review
What does a database schema define?::The structure of the data — which tables exist, each table's columns, the data type of each column, and how tables relate. #flashcard
In what sense is a schema a "contract"?::Once set, the database enforces it, rejecting data that doesn't fit (wrong type, missing required field) — a promise about what your data will always look like. #flashcard
How should a schema be changed safely over time?::Through a migration — a versioned, repeatable change — rather than treating the schema as something that can never change. #flashcard

> [!info]- Learn more
> - [Database schema - Wikipedia](https://en.wikipedia.org/wiki/Database_schema)
> - [What is a Database Schema? - AWS](https://aws.amazon.com/what-is/database-schema/)
> - [Database Schemas - GeeksforGeeks](https://www.geeksforgeeks.org/dbms/database-schemas/)

## Related concepts
- [[Relational database]] — A database storing data in tables of rows and columns with defined relationships.
- [[Table]] — Tables hold data; rows are individual records; columns are the fields.
- [[Migration]] — A versioned, repeatable change to a database's schema.

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
