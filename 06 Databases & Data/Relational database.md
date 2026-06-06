---
title: "Relational database (RDBMS)"
aliases: ["RDBMS", "Relational database (RDBMS)"]
tags: ["databases/type", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Type"
status: new
level: intermediate
---

# Relational database

> [!abstract] In a nutshell
> A [[Database]] storing data in tables of rows and columns with defined relationships.

## What it is
A relational database organizes data into tables — much like spreadsheets — where each row is one record and each column is one field. A `users` table might have columns for name and email, with each row a different person. The "relational" part is that tables can be linked to each other through shared values, so an `orders` table can point back to the customer in the `users` table.

You work with this kind of [[Database]] using [[SQL]], a language for asking precise questions and combining related tables. Because the structure (the [[Schema]]) is defined up front, the database can enforce rules — like "every order must belong to a real user" — keeping your data consistent and trustworthy.

Think of a relational database like a set of interconnected spreadsheets in a binder, where a customer ID written in the orders sheet always refers to the same customer in the customers sheet. Follow the ID and you reliably find the matching person every time.

> [!tip] Why it matters
> - It's the default choice for structured, related data — reliable and very well understood.
> - Strong consistency guarantees mean you can trust the data even with many users writing at once.
> - A huge ecosystem of tools, hosting, and expertise has grown around [[SQL]] over decades.

## Example
Two related tables connected by a shared `user_id`:

```sql
-- users: id | name
-- orders: id | user_id | total

SELECT users.name, orders.total
FROM orders
JOIN users ON orders.user_id = users.id;
```

The [[Join]] stitches each order back to the user who placed it. PostgreSQL and MySQL are popular examples.

## Diagram
```mermaid
erDiagram
    USERS ||--o{ ORDERS : places
    USERS {
        int id PK
        string name
        string email
    }
    ORDERS {
        int id PK
        int user_id FK
        decimal total
    }
```

> [!warning] Common pitfalls
> - Designing a rigid [[Schema]] that's painful to change later — plan your tables and relationships carefully.
> - Forgetting indexes, so queries crawl as tables grow large.
> - Trying to force loosely structured or rapidly changing data into tables when a [[NoSQL database]] might fit better.

## Review
What makes a relational database "relational"?::Tables are linked to each other through shared values (keys), so a row in one table (e.g. an order) can reliably point back to a row in another (e.g. its user). #flashcard
How does a defined schema help keep data trustworthy?::Because the structure is set up front, the database can enforce rules — like "every order must belong to a real user" — keeping data consistent even with many concurrent writers. #flashcard
What does a SQL JOIN do?::It combines rows from two or more tables based on a related column, stitching related records back together (e.g. each order back to the user who placed it). #flashcard

> [!info]- Learn more
> - [Relational database - Wikipedia](https://en.wikipedia.org/wiki/Relational_database)
> - [What Is a Relational Database? - Oracle](https://www.oracle.com/database/what-is-a-relational-database/)

## Connections
contrast:: [[NoSQL database]]

## Related concepts
- [[SQL]] — A declarative language for querying and managing data in relational databases.
- [[Table]] — Tables hold data; rows are individual records; columns are the fields.
- [[Schema]] — The defined structure of a database: tables, columns, types, and relationships.
- [[Join]] — Combining rows from two or more tables based on a related column.

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
