---
title: "Stored procedure"
aliases: []
tags: ["databases/internals", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Internals"
status: new
level: intermediate
---

# Stored procedure

> [!abstract] In a nutshell
> Code stored and run inside the database itself to encapsulate logic close to the data.

## What it is
A stored procedure is a named chunk of SQL (and database-specific logic) that lives *inside* the database. Instead of your application sending a long list of SQL statements over the network each time, you save those statements once as a procedure and then just call it by name, optionally passing in a few values.

The database compiles the procedure once and keeps it ready to run, so repeated calls are quick. It also means the logic sits right next to the data, which can reduce network chatter and keep business rules in one shared place.

Think of it like a recipe card pinned up in the kitchen. Rather than reading out every step over the phone each time you want a dish, you just say "make recipe number 5", and the kitchen already knows the full process.

> [!tip] Why it matters
> - **Performance**: compiled once and cached, and only the call travels over the network, not a wall of SQL.
> - **Security**: you can let users run a procedure without giving them direct access to the underlying tables.
> - **Reuse**: shared logic lives in one named place instead of being copy-pasted across apps.

## Example
A simple stored procedure that returns all orders for a given customer:

```sql
CREATE PROCEDURE GetOrdersForCustomer (IN customer_id INT)
BEGIN
    SELECT * FROM orders WHERE customer = customer_id;
END;

-- Called from the app with just:
CALL GetOrdersForCustomer(42);
```

The app sends one short call instead of the full query each time.

## Diagram
```mermaid
sequenceDiagram
    participant App
    participant DB as Database
    App->>DB: CALL GetOrdersForCustomer(42)
    Note over DB: Runs precompiled, cached logic
    DB-->>App: Result rows
```

> [!warning] Common pitfalls
> - Hard to **version-control, test, and debug** compared with application code, so bugs surface only at runtime.
> - **Portability**: procedures are often specific to one database vendor and may not move cleanly to another.
> - Burying too much business logic in the database can make the system harder to understand and maintain.

## Review
Where does a stored procedure live and run?::Inside the database itself, stored by name and run close to the data #flashcard
Name one performance benefit of a stored procedure.::It is compiled once and cached, and only the call (not the full SQL) crosses the network #flashcard
What is a common downside of stored procedures?::They are harder to version-control, test, and debug, and are often tied to one database vendor #flashcard

## Related concepts
- [[SQL]] — the language stored procedures are written in
- [[Relational database]] — where stored procedures are most commonly used
- Trigger — database logic that runs automatically on data changes
- [[Materialized view]] — another way to push computation into the database
- Business logic — the rules a stored procedure may encapsulate

> [!info]- Learn more
> - [Advantages and disadvantages of stored procedures (GeeksforGeeks)](https://www.geeksforgeeks.org/sql/advantages-and-disadvantages-of-using-stored-procedures-sql/)
> - [Advantages of stored procedures (Oracle docs)](https://docs.oracle.com/en/database/oracle/oracle-database/18/jjdev/stored-procedure-advantages.html)
> - [SQL stored procedures: examples, benefits & use cases (OWOX)](https://www.owox.com/blog/articles/stored-procedures-sql-benefits-examples-use-cases)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
