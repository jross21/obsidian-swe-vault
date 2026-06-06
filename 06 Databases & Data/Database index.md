---
title: "Database index"
aliases: ["Index", "Index (database)"]
tags: ["databases/performance", "type/concept", "topic/data", "topic/performance"]
category: "Databases & Data"
sub-category: "Performance"
status: new
level: intermediate
---

# Database index

> [!abstract] In a nutshell
> A lookup structure that lets a database find rows fast without scanning the whole table, like a book's index.

## What it is
A database index is a separate, sorted helper structure that points to where your data lives. Without one, finding a specific row means the database reads every single row from top to bottom — a "full table scan." On a table with millions of rows, that's painfully slow. An index lets the database jump close to the answer in just a few hops.

The idea is exactly like the index at the back of a textbook. If you want every mention of "photosynthesis," you don't read all 600 pages — you flip to the index, find the word, and it tells you the exact pages. The database index does the same: it keeps the indexed column's values in sorted order with pointers back to the full rows.

Most databases build indexes using a structure called a **B-tree** (balanced tree). Its shape stays shallow even as data grows, so even a billion rows can be found in just three or four steps. That's the difference between checking every page and following a handful of signposts.

> [!tip] Why it matters
> - Turns slow searches into near-instant lookups, often the single biggest speed win in a database.
> - Speeds up filtering (`WHERE`), sorting (`ORDER BY`), and joining tables.
> - Lets apps stay fast as data grows from thousands to millions of rows.
> - Enforces uniqueness too: a unique index guarantees no two rows share the same value.

## Example
```sql
-- Without an index, this scans every row to find matching emails:
SELECT * FROM users WHERE email = 'sam@example.com';

-- Add an index on the email column:
CREATE INDEX idx_users_email ON users (email);

-- Now the same query jumps straight to the matching row.
```
The query text doesn't change, but the index makes it dramatically faster.

## Diagram
```mermaid
flowchart TD
    Q[Query: find email sam@example.com] --> Idx[Index B-tree, sorted]
    Idx --> Hop1[Pick branch]
    Hop1 --> Hop2[Narrow further]
    Hop2 --> Ptr[Pointer to exact row]
    Ptr --> Row[Return the matching row]
```

> [!warning] Common pitfalls
> - Adding too many indexes: each one speeds reads but slows writes, since every insert or update must also update the indexes.
> - Indexing low-variety columns (like a yes/no flag), where an index barely helps.
> - Forgetting that indexes take up extra disk space.
> - Assuming an index is always used; the query has to be written so the database can actually take advantage of it.

## Review
What does a database index do?::It keeps indexed values sorted with pointers to rows, letting the database find data fast instead of scanning the whole table. #flashcard
What is the trade-off of adding an index?::It speeds up reads but slows down writes and uses more disk space, because every change must also update the index. #flashcard
What structure do most database indexes use, and why?::A B-tree, because it stays shallow as data grows so even huge tables are searchable in just a few steps. #flashcard

## Related concepts
- [[Query]] — the request an index helps the database answer quickly.
- [[Primary key]] — usually backed by an index automatically.
- Full table scan — the slow alternative an index avoids.
- [[Connection pool]] — another database performance technique.
- B-tree — the balanced structure most indexes are built on.

> [!info]- Learn more
> - [B-trees and database indexes | PlanetScale](https://planetscale.com/blog/btrees-and-database-indexes)
> - [How Database B-Tree Indexing Works | Built In](https://builtin.com/data-science/b-tree-index)
> - [The Balanced Search Tree (B-Tree) in SQL Databases | Use The Index, Luke](https://use-the-index-luke.com/sql/anatomy/the-tree)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
