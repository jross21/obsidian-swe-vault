---
title: "Query"
aliases: []
tags: ["databases/concept", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Concept"
status: new
level: intermediate
---

# Query

> [!abstract] In a nutshell
> A request to read or change data in a database.

## What it is
A query is how you ask a database to do something with your data. You might be reading (give me all users in London), adding (save this new order), changing (update this email), or deleting. Every interaction with a database happens through a query — there's no other way in or out.

Most relational databases speak [[SQL]], a language designed for this. The neat part is that SQL is declarative: you describe *what* you want, not *how* to fetch it. You say "give me all users older than 30," and the database figures out the fastest way to find them, possibly using an [[Index]].

It's like ordering at a restaurant. You tell the waiter what dish you want; you don't march into the kitchen and explain how to chop the onions. The query is your order, and the database is the kitchen that works out how to fulfill it.

> [!tip] Why it matters
> - It's the one and only way apps actually read and write their data.
> - [[SQL]] is a widely shared skill, so the same query language works across many databases.
> - Well-written queries are fast and clear; poorly written ones are a top cause of slow apps.
> - Understanding queries helps you debug why an app shows wrong or missing data.

## Example
A `SELECT ... WHERE` query reads just the rows you care about:

```sql
SELECT name, email FROM users WHERE city = 'London';
```

This asks the database for the name and email of every user whose city is London — nothing more.

> [!warning] Common pitfalls
> - Building queries by gluing raw user input into the text invites SQL injection attacks; always use safe, parameterized queries.
> - Asking for everything (`SELECT *`) when you only need two columns wastes time and memory on big tables.
> - A query against a column with no [[Index]] can be quietly slow, even when it returns correct results.

## Review
What does it mean that SQL is a declarative language?::You describe what data you want, not how to fetch it; the database figures out the fastest way to produce the result. #flashcard
Why are parameterized queries important?::Gluing raw user input into query text invites SQL injection attacks, so user values must be passed safely as parameters. #flashcard
Why can SELECT * be wasteful?::Asking for every column when you only need a couple wastes time and memory, especially on big tables. #flashcard

> [!info]- Learn more
> - [Select (SQL) - Wikipedia](https://en.wikipedia.org/wiki/Select_(SQL))
> - [What Is Structured Query Language (SQL)? | IBM](https://www.ibm.com/think/topics/structured-query-language)

## Related concepts
- [[SQL]] — A declarative language for querying and managing data in relational databases.
- [[Database]] — An organized, persistent store of data that apps can query and update.
- [[Endpoint]] — A specific URL/route in an API that performs an operation.

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
