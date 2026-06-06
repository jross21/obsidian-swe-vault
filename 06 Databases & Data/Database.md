---
title: "Database"
aliases: []
tags: ["databases/concept", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Concept"
status: new
level: intermediate
---

# Database

> [!abstract] In a nutshell
> An organized, persistent store of data that apps can query and update.

## What it is
A database is a structured place where an app keeps its data so the data survives even after the app closes or the computer restarts ("persistent"). Unlike scribbling notes on a sticky pad, a database stores information in a deliberate, organized way and gives you fast, reliable tools to find, add, change, and delete it.

The other half of the magic is querying: you can ask a database precise questions like "give me all users who signed up this week" and get back exactly that, even from millions of records, in a fraction of a second. Software for managing all this is called a database management system, and it handles the messy details of storing data safely on disk.

Think of a database like a well-run library. Books (your data) aren't piled randomly — they're cataloged and shelved by a system, so a librarian can fetch any title in moments. And the books stay on the shelves whether or not anyone is currently reading them.

> [!tip] Why it matters
> - Almost every app needs to store data reliably — it's the backbone of most software.
> - Lets you find and update specific data quickly, even at huge scale.
> - Keeps data safe and consistent, so it isn't lost when the app or [[Server]] restarts.

## Example
A simple [[SQL]] query asking a database for recent users:

```sql
SELECT name, email FROM users
WHERE signup_date >= '2026-06-01';
```

The database scans its stored records and returns just the matching names and emails.

## Diagram
```mermaid
flowchart LR
    App[Application]
    DBMS[Database<br/>Management<br/>System]
    Disk[(Persistent<br/>Storage)]
    App -->|Query| DBMS
    App -->|Insert Update Delete| DBMS
    DBMS -->|Read Write| Disk
    Disk -->|Stored Records| DBMS
    DBMS -->|Results| App
```

> [!warning] Common pitfalls
> - Confusing a database with a spreadsheet — databases handle concurrency, integrity, and scale that spreadsheets can't.
> - Storing no backups, then losing everything when hardware fails.
> - Picking a database type before understanding the data; a [[Relational database]] and a [[NoSQL database]] suit very different needs.

## Review
What does it mean for a database to store data "persistently"?::The data survives even after the app closes or the computer restarts, because it's stored safely on disk by the database management system. #flashcard
Besides storing data, what is the other core capability a database provides?::Querying — asking precise questions (e.g. all users who signed up this week) and getting back exactly the matching records quickly, even from millions. #flashcard
Why is a database not just a fancy spreadsheet?::Databases handle concurrency, data integrity, and scale that spreadsheets can't. #flashcard

> [!info]- Learn more
> - [What is a DBMS? - TechTarget](https://www.techtarget.com/searchdatamanagement/definition/database-management-system)
> - [What is Data Persistence? A Complete Guide - Rivery](https://rivery.io/data-learning-center/data-persistence/)

## Related concepts
- [[SQL]] — A declarative language for querying and managing data in relational databases.
- [[NoSQL database]] — Non-table databases (documents, key-value, graph, wide-column) built for flexibility/scale.
- [[Backend]] — The server-side part users don't see: logic, databases, and APIs.

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
