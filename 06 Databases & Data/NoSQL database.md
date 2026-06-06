---
title: "NoSQL database"
aliases: ["NoSQL"]
tags: ["databases/type", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Type"
status: new
level: intermediate
---

# NoSQL database

> [!abstract] In a nutshell
> Non-table databases (documents, key-value, graph, wide-column) built for flexibility and scale.

## What it is
A NoSQL database is any [[Database]] that doesn't store data in the rigid rows-and-columns tables of a [[Relational database]]. The name means "not only SQL." Instead, NoSQL covers several different storage styles: document stores (JSON-like records), key-value stores (a giant dictionary of keys and values), graph databases (data connected like a web), and wide-column stores (huge sparse tables).

What they share is flexibility. You often don't need to define a strict [[Schema]] ahead of time, so different records can have different fields, and you can change shape as your app evolves. Many NoSQL databases are also built to spread across many machines easily, which helps them handle enormous scale.

Think of a [[Relational database]] like a filing cabinet where every folder must follow the same form. A NoSQL document store is more like a box of index cards — each card can hold whatever notes you like, and you can keep adding cards without redesigning the whole system.

> [!tip] Why it matters
> - Great for unstructured or fast-changing data, where a fixed [[Schema]] would get in the way.
> - Designed to scale horizontally across many servers for very large workloads.
> - Lets teams iterate quickly in early development without locking down the data shape first.

## Example
A document in MongoDB (a [[NoSQL database]]) looks like a flexible JSON object:

```json
{
  "name": "Ada",
  "email": "ada@example.com",
  "interests": ["math", "engines"]
}
```

The next document could add or drop fields freely — no table definition required. Redis (key-value) and Cassandra (wide-column) are other well-known examples.

## Diagram
```mermaid
flowchart TD
    NoSQL[NoSQL Database]
    Doc[Document Store<br/>MongoDB]
    KV[Key Value Store<br/>Redis]
    Graph[Graph Database]
    Wide[Wide Column<br/>Cassandra]
    NoSQL --> Doc
    NoSQL --> KV
    NoSQL --> Graph
    NoSQL --> Wide
```

> [!warning] Common pitfalls
> - Assuming "no schema" means "no design" — poorly modeled data becomes a mess to query later.
> - Expecting the same strict consistency guarantees a [[Relational database]] gives; many NoSQL systems trade some of that for speed and scale.
> - Reaching for NoSQL by default when your data is actually highly structured and relational.

## Review
What are the four main storage styles a NoSQL database can use?::Document stores (JSON-like records), key-value stores, graph databases, and wide-column stores. #flashcard
What is the main flexibility advantage of NoSQL over a relational database?::You often don't need a strict schema up front, so different records can have different fields and the shape can change as the app evolves. #flashcard
What trade-off do many NoSQL systems make for speed and scale?::They relax the strict consistency guarantees a relational database gives, in exchange for easier horizontal scaling across many machines. #flashcard

> [!info]- Learn more
> - [NoSQL - Wikipedia](https://en.wikipedia.org/wiki/NoSQL)
> - [Types of NoSQL Databases - GeeksforGeeks](https://www.geeksforgeeks.org/nosql/types-of-nosql-databases/)

## Connections
contrast:: [[Relational database]], [[SQL]]

## Related concepts
- [[Relational database]] — A database storing data in tables of rows and columns with defined relationships.
- [[MongoDB]] — A popular NoSQL document database storing JSON-like records.
- [[DOM]] — A live, tree-shaped representation of a web page that code can read and change.

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
