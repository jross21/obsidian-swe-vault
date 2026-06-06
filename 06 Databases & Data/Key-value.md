---
title: "Key-value"
aliases: []
tags: ["databases/more-concepts", "type/concept"]
category: "Databases & Data"
sub-category: "More concepts"
status: new
level: intermediate
---

# Key-value

> [!abstract] In a nutshell
> A simple way of storing data as pairs, where each unique key points to a value you can fetch instantly.

## What it is
A key-value store is one of the simplest kinds of database. You give each piece of data a unique label (the *key*), and you store something under it (the *value*). To get the data back, you just hand over the key and the store returns the value. There's no complex querying — mostly just "put this", "get that", and "delete that".

The value can be almost anything: a number, a word, a whole user profile, or even an image. Because the lookup is so direct, key-value stores are blazingly fast and easy to spread across many machines.

Think of it like a coat check at a theater. You hand over your coat (the value) and get a numbered ticket (the key). When you come back, you don't describe your coat — you just show the ticket and instantly get your coat back. The attendant doesn't need to search; the number points straight to it.

> [!tip] Why it matters
> - Extremely fast reads and writes, ideal when you know exactly what you're looking for.
> - Scales easily across many servers because data splits cleanly by key.
> - Common for caching, user sessions, settings, and shopping carts.
> - Trade-off: you can't easily query by anything other than the key.

## Example
```text
SET user:42:name   "Ada Lovelace"
GET user:42:name   -> "Ada Lovelace"
DEL user:42:name
```
You store a value under a descriptive key, fetch it instantly by that key, and remove it when done — no tables or joins involved.

## Diagram
```mermaid
flowchart LR
  K1[Key: user:42] --> V1[Value: Ada Lovelace]
  K2[Key: cart:7] --> V2[Value: 3 items]
  K3[Key: theme] --> V3[Value: dark]
```

> [!warning] Common pitfalls
> - Trying to search by value — key-value stores only look things up by key efficiently.
> - Designing keys badly, making related data hard to find or group.
> - Treating it like a relational database with joins and complex queries.
> - Storing huge values when a slimmer reference would be faster.

## Review
What is a key-value store?::A database that stores data as unique key and value pairs, fetched instantly by key. #flashcard
What is the main limitation of a key-value store?::You can efficiently look things up by key, but not search or filter by the value. #flashcard
Name a common use for key-value stores.::Caching, user sessions, settings, or shopping carts where fast key lookups matter. #flashcard

## Related concepts
- [[NoSQL]] — the family of non-relational databases key-value stores belong to
- Cache — a frequent use case for fast key-value lookups
- [[Redis]] — a popular in-memory key-value store
- Hash table — the in-memory structure key-value stores resemble
- [[Relational database]] — the table-based alternative with richer querying

> [!info]- Learn more
> - [What is a Key Value Database? - AWS](https://aws.amazon.com/nosql/key-value/)
> - [Key-Value Data Model in NoSQL - GeeksforGeeks](https://www.geeksforgeeks.org/nosql/key-value-data-model-in-nosql/)
> - [Key-value database - Wikipedia](https://en.wikipedia.org/wiki/Key%E2%80%93value_database)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
