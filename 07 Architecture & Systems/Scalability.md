---
title: "Scalability"
aliases: []
tags: ["architecture/concept", "type/concept", "topic/performance"]
category: "Architecture & Systems"
sub-category: "Concept"
status: new
level: intermediate
---

# Scalability

> [!abstract] In a nutshell
> A system's ability to handle growth in load without breaking.

## What it is
Scalability is about whether your app can keep working well as more people use it, more data piles up, or more requests pour in. A scalable system gets more capacity gracefully when you give it more resources. A non-scalable one slows to a crawl or falls over the moment it gets popular.

The key word is "growth." Plenty of apps run fine with 100 users and then collapse at 100,000. Designing for scalability means thinking ahead about where the bottlenecks will appear and making sure each part can grow — usually by adding more machines or spreading work out.

Picture a small coffee shop with one barista. It's perfect on a quiet morning. But when a tour bus unloads, the line wraps around the block. A scalable coffee shop can quickly add more baristas and registers to serve the rush without making everyone wait. Scalability is that ability to grow capacity to meet demand.

> [!tip] Why it matters
> - It determines whether an app survives its own success — a viral launch shouldn't crash the service.
> - It directly affects cost: scaling efficiently means you're not overpaying for capacity you don't need.
> - Many techniques exist to achieve it, including a [[Load balancer]], [[Caching]], and splitting into [[Microservices]].

## Example
A simple scaling story:

```
1 server,    100 users   → fast, happy
1 server,   10,000 users  → overloaded, slow, errors
4 servers,  10,000 users  → load spread out, fast again   ← scaled
```

Adding more servers behind a [[Load balancer]] lets the same app handle 10x the users — that's scalability in action.

> [!warning] Common pitfalls
> - Confusing scalability with raw speed — a system can be fast for one user but fail to scale to many.
> - Premature optimization: building for millions of users before you have ten wastes time and money.
> - Forgetting that the database is often the first thing to buckle under load, not the app servers.
> - Assuming "just add more servers" works automatically — code with shared state or bottlenecks may not scale by adding machines.

## Review
What does scalability measure about a system?::Its ability to handle growth in load — more users, data, or requests — without breaking or slowing down. #flashcard
Why is scalability different from raw speed?::A system can be fast for a single user yet fail to scale; scalability is about maintaining performance as load grows, not absolute speed for one request. #flashcard
Which component often buckles under load first?::The database typically becomes the bottleneck before the app servers do, so "just add more servers" doesn't automatically solve scaling. #flashcard

> [!info]- Learn more
> - [Scalability - Wikipedia](https://en.wikipedia.org/wiki/Scalability)
> - [What Software Scalability Actually Means - Dokploy](https://dokploy.com/blog/software-scalability)

## Related concepts
- [[Load balancer]] — A system that spreads incoming traffic across multiple servers.
- [[Microservices]] — An app split into many small, independent services that talk over a network.
- [[Caching]] — Storing the result of expensive work so it can be reused instead of recomputed.

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
