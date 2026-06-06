---
title: "Sharding"
aliases: []
tags: ["databases/scaling", "type/concept", "topic/data", "topic/performance"]
category: "Databases & Data"
sub-category: "Scaling"
status: new
level: advanced
---

# Sharding

> [!abstract] In a nutshell
> Splitting one big database into smaller pieces (shards) spread across servers to handle more load.

## What it is
Sharding is a way to scale a database by chopping one giant table into smaller chunks called *shards* and spreading them across multiple servers. Instead of one machine straining under all the data and all the traffic, each shard lives on its own server and handles only its slice. This is also called *horizontal partitioning*, because you're splitting the data row by row.

How do you decide which row goes where? You pick a *shard key* — usually a column like customer region or user ID — and a rule maps each row to a shard based on that key. For example, customers in North America go to shard 1, Europe to shard 2, Asia to shard 3. When a query comes in, the system uses the shard key to send it straight to the right server.

Imagine one overwhelmed librarian trying to run a library of ten million books alone. Sharding is like splitting the collection across ten branch libraries by topic. Each branch handles its own visitors, so no single librarian is buried — and the whole system serves far more people at once.

> [!tip] Why it matters
> - Lets a database scale *horizontally*: add more servers to handle more data and traffic, instead of buying one ever-bigger machine.
> - Keeps queries fast, since each shard works on a smaller subset of the data.
> - Supports huge applications that no single server could ever hold.
> - Can place shards in different regions, putting data physically closer to users.

## Example
```
Shard key = user_id

user_id 1-1,000,000      -> Shard A  (server 1)
user_id 1,000,001-2,000,000 -> Shard B  (server 2)
user_id 2,000,001-3,000,000 -> Shard C  (server 3)

A request for user_id 1,500,000 is routed directly to Shard B.
```
Each server stores and serves only its own range of users.

## Diagram
```mermaid
flowchart TD
    App[Application] --> Router{Shard router by key}
    Router -->|users 1 to 1M| A[(Shard A)]
    Router -->|users 1M to 2M| B[(Shard B)]
    Router -->|users 2M to 3M| C[(Shard C)]
```

> [!warning] Common pitfalls
> - Choosing a bad shard key that sends most traffic to one shard, creating a "hot spot" that overloads a single server.
> - Queries that need data from many shards become slow and complex, since the system must gather and combine results.
> - Re-sharding (changing the split later) is hard and risky once data is live.
> - Adding sharding too early; it brings real complexity, so reach for [[Database index|indexing]] and [[Replication]] first.

## Review
What is sharding?::Splitting a large database into smaller pieces (shards) spread across multiple servers so each handles only part of the data and load. #flashcard
What is a shard key?::The column whose value decides which shard a given row lives on, like region or user ID. #flashcard
What is a "hot spot" in sharding?::A single shard that receives a disproportionate share of traffic because of an uneven shard key, overloading one server. #flashcard

## Connections
prerequisite:: [[Database index]], [[Connection pool]]

## Related concepts
- [[Replication]] — copies data across servers, often used alongside sharding.
- [[Database index]] — a simpler performance fix to try before sharding.
- Horizontal scaling — the broader strategy sharding enables.
- [[Connection pool]] — manages connections to each shard efficiently.
- [[Load balancer]] — distributes requests, much like a shard router distributes data.

> [!info]- Learn more
> - [Understanding Database Sharding | DigitalOcean](https://www.digitalocean.com/community/tutorials/understanding-database-sharding)
> - [Shard (database architecture) | Wikipedia](https://en.wikipedia.org/wiki/Shard_(database_architecture))
> - [Sharding vs. partitioning | PlanetScale](https://planetscale.com/blog/sharding-vs-partitioning-whats-the-difference)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
