---
title: "Replication"
aliases: []
tags: ["databases/scaling", "type/concept", "topic/data", "topic/performance"]
category: "Databases & Data"
sub-category: "Scaling"
status: new
level: advanced
---

# Replication

> [!abstract] In a nutshell
> Keeping copies of data on multiple servers for reliability and faster reads.

## What it is
Replication means keeping live copies of your database on more than one server, so they all hold the same data. The most common setup has one *primary* (sometimes called the master or leader) that accepts all the writes, and one or more *replicas* (followers) that copy those changes and serve reads.

Here's the flow: when a write happens on the primary, it records the change in a log and streams that log to each replica. The replicas replay the same changes in order, so they stay in sync. Applications then send their read queries to the replicas, which frees the primary to focus on writes. This is great for read-heavy apps, where far more people view data than change it.

Think of a popular recipe that one head chef perfects and writes down. The head chef sends the recipe to several branch kitchens, and each one can now cook it for their own customers. Only the head chef changes the recipe; the branches just follow the latest copy. That's a primary and its replicas.

> [!tip] Why it matters
> - **Reliability:** if the primary fails, a replica can take over (failover), so the app keeps running.
> - **Faster reads:** spread read traffic across many replicas, and place replicas near users for lower latency.
> - **Safer maintenance:** run backups and heavy analytics on a replica without slowing the live primary.
> - **Handles traffic spikes:** more replicas absorb bursts of read requests.

## Example
```
Write "new order" --> Primary DB --> writes to transaction log
                                 |--> streams log to Replica 1 (reads)
                                 |--> streams log to Replica 2 (reads)

App reads "order history" --> served by a Replica, not the Primary
```
Writes go to one place; reads are spread across the copies.

## Diagram
```mermaid
flowchart TD
    Client[App writes] --> Primary[(Primary DB)]
    Primary -->|stream changes| R1[(Replica 1)]
    Primary -->|stream changes| R2[(Replica 2)]
    Reads[App reads] --> R1
    Reads --> R2
```

> [!warning] Common pitfalls
> - **Replication lag:** asynchronous replicas can be a moment behind, so a freshly written value may not appear on a replica yet.
> - Sending writes to a read replica by mistake; only the primary should accept writes in a single-leader setup.
> - Assuming replication is a backup; it copies mistakes too — if you delete data, the deletion replicates instantly.
> - Confusing replication (full copies for reliability) with [[Sharding]] (different slices for capacity).

## Review
What is database replication?::Keeping synchronized copies of data on multiple servers, typically one primary for writes and replicas for reads. #flashcard
What is replication lag?::The short delay before a write on the primary appears on an asynchronous replica, so replicas can briefly be out of date. #flashcard
How does replication differ from sharding?::Replication makes full copies of the same data for reliability and read scaling, while sharding splits different data across servers for capacity. #flashcard

## Connections
prerequisite:: [[High availability]], [[Database index]]

## Related concepts
- [[Sharding]] — splits data into pieces, often combined with replication.
- [[High availability]] — the reliability goal replication helps achieve.
- [[Database index]] — a complementary way to speed up reads.
- [[Load balancer]] — distributes read traffic across replicas.
- Eventual consistency — the trade-off behind asynchronous replication lag.

> [!info]- Learn more
> - [Database Replication in System Design | GeeksforGeeks](https://www.geeksforgeeks.org/system-design/database-replication-and-their-types-in-system-design/)
> - [Master Slave Replication (Single Leader Replication) | EnjoyAlgorithms](https://www.enjoyalgorithms.com/blog/master-slave-replication-databases/)
> - [Database Replication: How It Works, Types & Benefits | Matillion](https://www.matillion.com/learn/blog/database-replication)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
