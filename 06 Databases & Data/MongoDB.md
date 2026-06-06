---
title: "MongoDB"
aliases: []
tags: ["databases/product", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Product"
status: new
level: intermediate
---

# MongoDB

> [!abstract] In a nutshell
> A popular NoSQL document database that stores records as flexible, JSON-like documents.

## What it is
MongoDB is a [[NoSQL database]] — meaning it doesn't organize data into the rigid rows-and-columns tables of a [[Relational database]]. Instead, it stores each record as a "document," which looks a lot like a [[JSON]] object: a bundle of fields and values that can nest inside each other.

The big difference from traditional databases is flexible structure. Two documents in the same collection don't have to have the same fields. One user record might have a phone number and another might not, and MongoDB doesn't mind. You can add new fields whenever you want without redesigning a [[Schema]] up front.

Imagine a filing cabinet where every folder can hold a slightly different set of papers. A relational table forces every folder to have the exact same printed form; MongoDB lets each folder hold whatever makes sense for that item.

> [!tip] Why it matters
> - Flexible structure makes it quick to start building when your data is still evolving.
> - Documents map naturally onto the objects in your code, so there's less translation work.
> - It scales horizontally — spreading data across many machines — which suits large, fast-growing apps.
> - A common default choice for projects that want to move fast without locking down a rigid table design early.

## Example
A single user document stored in MongoDB:

```json
{
  "name": "Ada",
  "email": "ada@example.com",
  "roles": ["admin", "editor"],
  "address": { "city": "London" }
}
```

Notice the nested address and the list of roles all live inside one document — no separate tables or [[Join]] needed.

> [!warning] Common pitfalls
> - "Flexible" doesn't mean "no design." Without discipline, documents drift into inconsistent shapes that are painful to query later.
> - Data that's naturally relational (lots of cross-references) can be awkward in MongoDB; sometimes a [[Relational database]] is the better fit.
> - Beginners often duplicate the same data across many documents, then struggle to keep all the copies in sync when something changes.

## Review
How does MongoDB store records instead of using rows and columns?::Each record is a "document" — a JSON-like bundle of fields and values that can nest inside each other. #flashcard
What does MongoDB's flexible structure allow that a relational table doesn't?::Two documents in the same collection don't need the same fields; you can add new fields anytime without redesigning a schema up front. #flashcard
When is MongoDB often the wrong fit?::When data is naturally relational with many cross-references — that can be awkward, and a relational database may be the better choice. #flashcard

> [!info]- Learn more
> - [What is MongoDB? - Database Manual (official docs)](https://www.mongodb.com/docs/manual/)
> - [Document Database - NoSQL | MongoDB](https://www.mongodb.com/resources/basics/databases/document-databases)
> - [Documents - Database Manual - MongoDB Docs](https://www.mongodb.com/docs/manual/core/document/)

## Related concepts
- [[NoSQL database]] — Non-table databases (documents, key-value, graph, wide-column) built for flexibility/scale.
- [[DOM]] — A live, tree-shaped representation of a web page that code can read and change.
- [[JSON]] — A lightweight, human-readable text format for structured data.

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
