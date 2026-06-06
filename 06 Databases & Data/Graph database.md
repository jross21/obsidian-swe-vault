---
title: "Graph database"
aliases: []
tags: ["databases/type", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Type"
status: new
level: intermediate
---

# Graph database

> [!abstract] In a nutshell
> A database that stores data as nodes and relationships, making it ideal for highly connected data.

## What it is
A graph database stores information as two simple building blocks: **nodes** (the things, like a person, a product, or an account) and **relationships** (the connections between them, like "knows", "bought", or "follows"). Both nodes and relationships can carry extra details called properties, such as a person's name or the date a friendship started.

The big difference from a traditional table-based database is that the connections are stored directly. Each node holds pointers straight to its relationships, so hopping from one node to its neighbors is instant, no matter how big the whole database gets.

Think of it like a social network drawn on a whiteboard. Each person is a dot, and you draw arrows between dots for "is friends with". To find a friend of a friend, you just follow two arrows. A graph database works the same way, where following an arrow is a fast, direct step rather than searching through giant lists.

> [!tip] Why it matters
> - Great when the **relationships between data** are as important as the data itself, like social networks, fraud rings, or recommendation engines.
> - Answering "friend of a friend of a friend" stays fast even with millions of nodes, because traversals follow direct pointers instead of repeatedly joining tables.
> - Models messy, interconnected real-world data more naturally than rows and columns.

## Example
A Cypher query (Neo4j's language) finding which products a user's friends bought:

```cypher
MATCH (me:Person {name: 'Ada'})-[:FRIEND]->(friend)-[:BOUGHT]->(product)
RETURN product.name
```

This walks from Ada, along her FRIEND links, then along each friend's BOUGHT links, returning the product names, a natural fit for a recommendation feature.

## Diagram
```mermaid
flowchart LR
    A[Person: Ada] -->|FRIEND| B[Person: Lin]
    B -->|BOUGHT| C[Product: Headphones]
    A -->|FRIEND| D[Person: Sam]
    D -->|BOUGHT| C
```

> [!warning] Common pitfalls
> - Reaching for a graph database for simple, tabular data where a [[Relational database]] would be simpler and faster.
> - Forgetting that relationships have a direction; "Ada FOLLOWS Sam" is not the same as "Sam FOLLOWS Ada".
> - Letting node and relationship properties grow huge; graphs shine at connections, not at storing large blobs.

## Review
What two building blocks make up a graph database?::Nodes (entities) and relationships (the connections between them) #flashcard
Why are deep "friend of a friend" queries fast in a graph database?::Each node points directly to its relationships, so traversal is a direct step rather than a table join or scan #flashcard
When is a graph database a poor fit?::When data is simple and tabular with few connections, where a relational database is simpler #flashcard

## Related concepts
- [[Relational database]] — table-based alternative best for structured, less-connected data
- [[NoSQL]] — the broader family of non-relational stores that graph databases belong to
- Document database — another NoSQL type, storing self-contained documents
- [[Index]] — used to quickly locate starting nodes before traversing
- [[Schema]] — graph databases are often flexible about structure

> [!info]- Learn more
> - [What is a graph database (Neo4j)](https://neo4j.com/docs/getting-started/graph-database/)
> - [Neo4j: The Graph Database (GeeksforGeeks)](https://www.geeksforgeeks.org/dbms/neo4j-introduction/)
> - [Graph databases explained: how relationships change everything (Neo4j blog)](https://neo4j.com/blog/developer/neo4j-graph-databases-for-beginners-2023-edition-chapter-1-relationships/)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
