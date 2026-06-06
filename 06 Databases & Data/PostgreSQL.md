---
title: "PostgreSQL"
aliases: []
tags: ["databases/product", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Product"
status: new
level: intermediate
---

# PostgreSQL

> [!abstract] In a nutshell
> A powerful, open-source [[Relational database]] known for reliability and features.

## What it is
PostgreSQL (often just "Postgres") is a specific [[Relational database]] product — a real piece of software you install and run to store your app's data. It's free and open-source, meaning anyone can use it and inspect how it works, and it has been refined by a global community over more than 30 years.

It's known for two things: rock-solid reliability (it's very careful never to lose or corrupt your data) and an unusually rich set of features. Beyond standard tables and [[SQL]], Postgres can store and search JSON documents, handle geographic data, run full-text search, and be extended with plugins — so it often does jobs you'd otherwise need extra tools for.

Think of PostgreSQL like a dependable, well-equipped Swiss Army knife. It's the trusty tool many engineers reach for first because it rarely lets them down and usually already has a blade for whatever the job needs.

> [!tip] Why it matters
> - A top default choice when starting a new project — sensible, capable, and battle-tested.
> - Genuinely loved by developers, with a strong reputation for correctness and stability.
> - Open-source and widely supported, so there's no license cost and plenty of hosting and help available.

## Example
Connecting and querying with the Postgres command-line tool:

```bash
psql -d myapp
```

```sql
SELECT count(*) FROM users WHERE active = true;
```

You're talking to PostgreSQL using ordinary [[SQL]], the same skills that transfer to other relational databases.

## Diagram
```mermaid
flowchart LR
    Client[Client psql]
    PG[PostgreSQL Server]
    Tables[(Tables and SQL)]
    JSON[(JSON Documents)]
    Geo[(Geographic Data)]
    FTS[(Full Text Search)]
    Client -->|SQL| PG
    PG --> Tables
    PG --> JSON
    PG --> Geo
    PG --> FTS
```

> [!warning] Common pitfalls
> - Treating it as "set and forget" — like any [[Database]], it still needs backups, tuning, and indexes to stay fast.
> - Confusing PostgreSQL (the product) with [[SQL]] (the language) — Postgres speaks SQL, but they aren't the same thing.
> - Under-provisioning resources, then blaming Postgres when the real issue is too little memory or a missing index.

## Review
What two qualities is PostgreSQL most known for?::Rock-solid reliability (it's careful never to lose or corrupt data) and an unusually rich set of features. #flashcard
Beyond standard tables and SQL, what extra kinds of data can Postgres handle?::JSON documents, geographic data, full-text search, and behavior added via plugins/extensions. #flashcard
Why is it a mistake to confuse PostgreSQL with SQL?::PostgreSQL is a database product (software you run); SQL is the language it speaks — they aren't the same thing. #flashcard

> [!info]- Learn more
> - [PostgreSQL: What Is PostgreSQL? (official docs)](https://www.postgresql.org/docs/current/intro-whatis.html)
> - [PostgreSQL: The world's most advanced open source database](https://www.postgresql.org/)
> - [PostgreSQL - Wikipedia](https://en.wikipedia.org/wiki/PostgreSQL)

## Related concepts
- [[Relational database]] — A database storing data in tables of rows and columns with defined relationships.
- [[SQL]] — A declarative language for querying and managing data in relational databases.

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
