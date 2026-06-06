---
title: "Table / row / column"
aliases: ["column", "row", "Table / row / column"]
tags: ["databases/concept", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Concept"
status: new
level: intermediate
---

# Table

> [!abstract] In a nutshell
> Tables hold your data, rows are the individual records, and columns are the fields each record has.

## What it is
In a [[Relational database]], data is organized into tables, and a table works exactly like a spreadsheet. It has named columns running across the top and rows of data stacked underneath. Together, table, row, and column are the basic anatomy of relational data.

A column defines a single field — like "email" or "age" — and the kind of value it holds. A row is one complete record: one user, one order, one event, with a value in each column. The table is the whole collection of those rows, all sharing the same set of columns.

Picture a class attendance sheet. The columns are headings: Name, Student ID, Present. Each row is one student's line. The sheet itself is the table. Reading across a row tells you everything about one student; reading down a column tells you one fact about everyone.

> [!tip] Why it matters
> - It's the fundamental structure all relational data is built on — almost every database concept assumes tables.
> - The neat grid makes data easy to query, filter, and combine with a [[Join]].
> - Splitting data into separate tables (users, orders, products) keeps it tidy and avoids repeating yourself.
> - The columns and their types are defined by the table's [[Schema]].

## Example
A `users` table might look like this:

| id | name  | email           |
|----|-------|-----------------|
| 1  | Ada   | ada@example.com |
| 2  | Linus | linus@example.com |

Here `id`, `name`, and `email` are columns; each line is a row; the whole grid is the table.

> [!warning] Common pitfalls
> - Mixing unrelated things into one wide table (users and their orders and their payments) makes it hard to manage — give each kind of thing its own table.
> - Storing several values in a single cell (like "red, blue, green" in one column) defeats the point of a table; relational data prefers one value per cell.
> - Beginners confuse a row (one record) with a column (one field across all records) — reading across versus reading down.

## Review
What's the difference between a row and a column in a table?::A column defines a single field (like "email") across all records; a row is one complete record with a value in each column — reading down vs. reading across. #flashcard
What does a table correspond to, and what defines its columns and types?::A table is the whole collection of rows sharing the same columns; its columns and their types are defined by the table's schema. #flashcard
Why store several values like "red, blue, green" in one cell a pitfall?::It defeats the point of a table — relational data prefers one value per cell, which keeps querying and combining data clean. #flashcard

> [!info]- Learn more
> - [Tables, Columns and Rows - Cornell Virtual Workshop](https://cvw.cac.cornell.edu/RelationalDBs/intro/tables-columns-rows)
> - [Row (database) - Wikipedia](https://en.wikipedia.org/wiki/Row_(database))

## Related concepts
- [[Relational database]] — A database storing data in tables of rows and columns with defined relationships.
- [[Schema]] — The defined structure of a database: tables, columns, types, and relationships.

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
