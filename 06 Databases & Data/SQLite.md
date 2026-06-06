---
title: "SQLite"
aliases: []
tags: ["databases/product", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Product"
status: new
level: intermediate
---

# SQLite

> [!abstract] In a nutshell
> A tiny relational database that lives in a single file and needs no separate server.

## What it is
SQLite is a [[Relational database]] — it stores data in tables of rows and columns — but unlike most databases, it doesn't run as a separate program your app has to connect to over a network. Instead, the entire database is just one file on disk, and your app reads and writes that file directly using a small library built into the app.

That "no server" design is the whole point. There's nothing to install, start, configure, or keep running. You point your code at a file like `data.db` and start storing data with ordinary [[SQL]].

Think of it like the difference between a shared library building you have to drive to (a full database server) versus a notebook you keep in your own backpack. The notebook goes everywhere with you, opens instantly, and needs no librarian — but it's meant for one person flipping through it at a time, not a crowd.

> [!tip] Why it matters
> - Perfect for local apps, prototypes, and getting started fast — zero setup.
> - It's the default storage on phones, so almost every mobile app uses it.
> - Great for testing and small tools where running a full database server would be overkill.
> - It's the most widely deployed database in the world, embedded in browsers, operating systems, and countless apps.

## Example
A note-taking app on your phone stores your notes in a single SQLite file:

```sql
CREATE TABLE notes (id INTEGER PRIMARY KEY, title TEXT, body TEXT);
INSERT INTO notes (title, body) VALUES ('Groceries', 'Milk, eggs');
```

All of that lives in one `.db` file on the device — no server, no internet needed.

## Diagram
```mermaid
flowchart LR
    subgraph App[Application Process]
        Code[Your Code]
        Lib[SQLite Library]
        Code -->|SQL calls| Lib
    end
    File[(data.db file)]
    Lib -->|Read Write| File
```

> [!warning] Common pitfalls
> - It's not built for many users writing at the exact same time; heavy concurrent writes can cause lock contention. For high-traffic web apps, reach for a server database like [[PostgreSQL]] instead.
> - Because it's one file, copying or syncing that file across machines while the app is running can corrupt it.
> - SQLite is loosely typed by default, so it may store the "wrong" type without complaining — don't assume it enforces column types as strictly as other databases.

## Review
What is SQLite's defining design choice compared to most databases?::It runs with no separate server — the whole database is one file on disk, accessed directly through a small library built into your app. #flashcard
Why is SQLite a poor fit for high-traffic web apps?::It isn't built for many users writing at the same time; heavy concurrent writes cause lock contention, so a server database like PostgreSQL is better. #flashcard
What does it mean that SQLite is "loosely typed" by default?::It may store the "wrong" type without complaining, so you can't assume it enforces column types as strictly as other databases. #flashcard

> [!info]- Learn more
> - [Distinctive Features Of SQLite (official site)](https://sqlite.org/different.html)
> - [What is SQLite? - SQLite Tutorial](https://www.sqlitetutorial.net/what-is-sqlite/)
> - [Introduction to SQLite - GeeksforGeeks](https://www.geeksforgeeks.org/sql/introduction-to-sqlite/)

## Related concepts
- [[Relational database]] — A database storing data in tables of rows and columns with defined relationships.
- [[SQL]] — A declarative language for querying and managing data in relational databases.

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
