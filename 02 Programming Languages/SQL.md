---
title: "SQL"
aliases: []
tags: ["programming-languages/data", "type/language", "topic/data"]
category: "Programming Languages"
sub-category: "Data"
status: new
level: intermediate
---

# SQL

> [!abstract] In a nutshell
> A declarative language for querying and managing data in relational databases.

## What it is
SQL (Structured Query Language) is the language you use to talk to most databases. When you want to fetch some records, add new ones, update existing ones, or delete them, you write a SQL statement and the database does the work. It's the standard way to read and change data stored in a [[Relational database]] — data organized into tables of rows and columns.

What makes SQL special is that it's *declarative*: you describe *what* you want, not *how* to get it. You say "give me all users who signed up this month," and the database figures out the most efficient way to find them. This is the opposite of [[Imperative vs declarative|imperative]] code, where you'd spell out every step.

Think of SQL like ordering at a restaurant. You tell the waiter "I'll have the salmon with a side salad" — you don't go into the kitchen and explain how to cook it. You state the result you want, and the kitchen (the database) handles the rest.

> [!tip] Why it matters
> - It's the universal way to talk to most databases, so the skill transfers across nearly every job involving data.
> - It's essential for any data work — pulling reports, building features, or analyzing what users do.
> - Because it's declarative, the database can optimize your [[Query]] far better than hand-written step-by-step code.

## Example
```sql
SELECT name, email FROM users WHERE signup_date >= '2026-06-01';
```
This asks the database for the name and email of every user who signed up on or after June 1st — you describe the result, the database finds it.

## Diagram
```mermaid
flowchart LR
    App[Application] -->|SELECT name email WHERE| DB[(Relational database)]
    DB --> Plan[Query planner finds best path]
    Plan --> Tables[Scan tables rows and columns]
    Tables --> Result[Matching rows]
    Result --> App
```

> [!warning] Common pitfalls
> - Forgetting a `WHERE` clause on an `UPDATE` or `DELETE` can change or wipe *every* row — a classic, costly mistake.
> - Building queries by gluing in user input invites SQL injection attacks; use parameterized queries instead.
> - SQL dialects differ slightly between databases (PostgreSQL, MySQL, etc.), so code isn't always perfectly portable.

## Review
Why is SQL called a "declarative" language?::You describe *what* data you want, not *how* to fetch it; the database's query planner figures out the most efficient path. #flashcard
What makes forgetting a `WHERE` clause on `UPDATE` or `DELETE` so dangerous?::Without it, the statement applies to *every* row in the table, changing or wiping all of them. #flashcard
How should user input be combined into a query to avoid SQL injection?::Use parameterized queries instead of gluing raw user input into the SQL string. #flashcard

> [!info]- Learn more
> - [Structured Query Language (SQL) - GeeksforGeeks](https://www.geeksforgeeks.org/dbms/structured-query-language/)
> - [SQL Introduction - W3Schools](https://www.w3schools.com/sql/sql_intro.asp)

## Connections
contrast:: [[NoSQL database]]

## Related concepts
- [[Relational database]] — A database storing data in tables of rows and columns with defined relationships.
- [[Query]] — A request to read or change data in a database.
- [[Imperative vs declarative]] — Imperative says HOW to do something step by step; declarative says WHAT result you want.

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
