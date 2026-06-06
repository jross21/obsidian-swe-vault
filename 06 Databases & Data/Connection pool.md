---
title: "Connection pool"
aliases: []
tags: ["databases/performance", "type/concept", "topic/data", "topic/performance"]
category: "Databases & Data"
sub-category: "Performance"
status: new
level: intermediate
---

# Connection pool

> [!abstract] In a nutshell
> A reusable set of open database connections shared by an app to avoid the cost of opening new ones.

## What it is
Every time an app talks to a database, it needs a *connection* — a live channel between the two. Opening one isn't free: the database has to authenticate credentials, set aside memory, and establish the communication link. Doing that fresh for every single query, hundreds of times a second, wastes enormous time.

A connection pool fixes this by opening a handful of connections up front and keeping them ready in a shared "pool." When the app needs to run a query, it *borrows* a connection from the pool, uses it, and then *returns* it — instead of closing it — so the next request can reuse it. The expensive setup happens only a few times at startup, not on every query.

Think of a tool library where neighbors share a set of drills. Instead of everyone buying and unboxing a new drill for each small job, you borrow one, use it, and bring it back for the next person. The pool keeps a ready supply of "drills" (connections) circulating.

> [!tip] Why it matters
> - **Speed:** reusing an open connection is far faster than building a new one each time.
> - **Resource control:** caps the number of simultaneous connections so the database isn't overwhelmed.
> - **Scalability:** smoothly handles traffic spikes by sharing a fixed set of connections among many requests.
> - **Stability:** prevents the "too many connections" errors that crash databases under load.

## Example
```python
# Using a connection pool (pseudocode)
pool = create_pool(min_size=5, max_size=20)

def handle_request():
    conn = pool.acquire()      # borrow a ready connection
    try:
        conn.execute("SELECT * FROM orders WHERE id = 42")
    finally:
        pool.release(conn)     # return it for reuse, do NOT close it
```
The connection goes back to the pool, ready for the next request instead of being torn down.

## Diagram
```mermaid
flowchart LR
    R1[Request 1] --> Pool[Connection Pool]
    R2[Request 2] --> Pool
    R3[Request 3] --> Pool
    Pool -->|borrow / return| DB[(Database)]
```

> [!warning] Common pitfalls
> - Forgetting to return a connection, which "leaks" it from the pool until none are left and requests hang.
> - Setting the pool too large, which can overwhelm the database with more connections than it can handle.
> - Setting it too small, so requests queue up waiting for a free connection under load.
> - Holding a borrowed connection during slow work (like calling an external API), tying it up needlessly.

## Review
What is a connection pool?::A cache of pre-opened database connections that an app borrows and returns, avoiding the cost of opening a new connection per query. #flashcard
Why is reusing a connection faster than opening a new one?::Opening a connection requires authentication, memory allocation, and setup; reusing skips all of that. #flashcard
What is a connection leak?::When borrowed connections are never returned to the pool, eventually exhausting it and stalling new requests. #flashcard

## Connections
prerequisite:: [[Latency]]

## Related concepts
- [[Database index]] — another core database performance technique.
- [[Replication]] — pools often connect to several replicas for read scaling.
- [[Latency]] — what pooling reduces by skipping connection setup.
- Throughput — what pooling raises by serving more requests with fewer resources.
- [[Caching]] — a related idea: keep something ready instead of recreating it each time.

> [!info]- Learn more
> - [Connection pool | Wikipedia](https://en.wikipedia.org/wiki/Connection_pool)
> - [What is connection pooling in database management? | Prisma](https://www.prisma.io/dataguide/database-tools/connection-pooling)
> - [Improve database performance with connection pooling | Stack Overflow Blog](https://stackoverflow.blog/2020/10/14/improve-database-performance-with-connection-pooling/)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
