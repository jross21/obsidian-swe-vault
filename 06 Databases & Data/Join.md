---
title: "Join"
aliases: []
tags: ["databases/concept", "type/concept"]
category: "Databases & Data"
sub-category: "Concept"
status: new
level: intermediate
---

# Join

> [!abstract] In a nutshell
> Combining rows from two or more tables based on a column they share.

## What it is
In a [[Relational database]], data is deliberately split across separate tables — users in one, orders in another — to keep it tidy and avoid repetition. A join is how you bring related pieces back together in a single result when you need them side by side.

You join two tables by matching them on a column they have in common, usually a [[Primary key]] in one table lined up against a foreign key in the other. The database walks through both tables and stitches together the rows where those values match.

Picture two guest lists at an event: one sheet has names and ticket numbers, another has ticket numbers and seat assignments. To see who sits where, you line up the two sheets on the shared ticket number. A join does exactly that lining-up automatically.

> [!tip] Why it matters
> - Lets you pull connected data from multiple tables into one combined answer.
> - Makes the split-into-tidy-tables design practical — you can store data cleanly and still report on it together.
> - It's a core part of almost every real-world [[SQL]] [[Query]] beyond the simplest ones.
> - The way you join (which rows to keep when there's no match) controls exactly what shows up in the result.

## Example
Joining `orders` with `users` to see who placed each order:

```sql
SELECT users.name, orders.id
FROM orders
JOIN users ON orders.user_id = users.id;
```

This matches each order to its user by the shared `user_id` and returns the buyer's name next to each order.

## Diagram
```mermaid
erDiagram
    USERS ||--o{ ORDERS : places
    USERS {
        int id PK
        string name
    }
    ORDERS {
        int id PK
        int user_id FK
        decimal total
    }
```

> [!warning] Common pitfalls
> - Forgetting the matching condition (the `ON` part) accidentally pairs every row with every other row, exploding the result into a giant mess.
> - Confusing join types: an inner join drops rows with no match, while a left join keeps them — picking the wrong one silently loses or adds data.
> - Joining big tables on columns with no [[Index]] can be very slow.

## Review
What does a JOIN do, and on what does it match rows?::It combines rows from two or more tables by matching them on a shared column, usually a primary key in one table against a foreign key in the other. #flashcard
What is the difference between an inner join and a left join?::An inner join drops rows with no match, while a left join keeps all left-table rows and fills the missing right-side columns with NULL. #flashcard
What happens if you forget the ON matching condition in a join?::Every row gets paired with every other row, exploding the result into a giant (cross-product) mess. #flashcard

> [!info]- Learn more
> - [SQL Joins (Inner, Left, Right and Full Join) - GeeksforGeeks](https://www.geeksforgeeks.org/sql/sql-join-set-1-inner-left-right-and-full-joins/)
> - [SQL Joins - W3Schools](https://www.w3schools.com/sql/sql_join.asp)
> - [SQL Joins – LEFT, RIGHT, and INNER Join Explained - freeCodeCamp](https://www.freecodecamp.org/news/understanding-sql-joins/)

## Related concepts
- [[Relational database]] — A database storing data in tables of rows and columns with defined relationships.
- [[Primary key]] — A primary key uniquely identifies a row; a foreign key links to another table's primary key.
- [[SQL]] — A declarative language for querying and managing data in relational databases.

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
