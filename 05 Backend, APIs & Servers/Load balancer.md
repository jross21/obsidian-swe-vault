---
title: "Load balancer"
aliases: []
tags: ["backend/infrastructure", "type/concept", "topic/performance", "topic/devops"]
category: "Backend, APIs & Servers"
sub-category: "Infrastructure"
status: new
level: advanced
---

# Load balancer

> [!abstract] In a nutshell
> A system that spreads incoming traffic across multiple servers.

## What it is
A load balancer is a traffic director that sits in front of a group of servers and decides which one should handle each incoming request. When your app gets too busy for a single [[Server]], you run several copies of it — and the load balancer shares the work evenly among them so no single machine gets buried.

It also makes your app more reliable. If one [[Server]] crashes or is taken down for maintenance, the load balancer simply stops sending traffic there and routes everyone to the healthy machines. Users never notice.

Think of a load balancer like the host at a busy restaurant with several servers (the waitstaff kind). As guests arrive, the host seats them across different waiters so no one waiter is overwhelmed and every table gets served promptly. If a waiter goes on break, the host just routes new guests to the others.

> [!tip] Why it matters
> - Keeps apps fast under heavy load by sharing work across many machines.
> - Improves availability — if one [[Server]] fails, traffic shifts to the rest, avoiding downtime.
> - Enables [[Scalability]]: you handle more users by adding more servers behind the same load balancer.

## Example
A load balancer receiving web traffic might distribute it like this:

```
            ┌──> Server A
Internet ──▶ Load Balancer ──┬──> Server B
            └──> Server C
```

Each new request is sent to whichever server is least busy (or simply taken in turn), so all three share the demand.

## Diagram
```mermaid
flowchart LR
    Internet[Internet traffic] --> LB[Load balancer]
    LB -->|Health check ok| A[Server A]
    LB -->|Health check ok| B[Server B]
    LB -.->|Crashed skip| C[Server C down]
```

> [!warning] Common pitfalls
> - Forgetting it can become a single point of failure itself — production setups usually run more than one.
> - Session problems: if user data is stored on one [[Server]], later requests routed elsewhere lose it (solved with shared sessions or "sticky" routing).
> - Skipping health checks, so the balancer keeps sending traffic to a server that's actually broken.

## Review
How does a load balancer improve availability when a server fails?::It runs health checks and stops routing traffic to the failed machine, sending requests only to the healthy servers so users notice no downtime. #flashcard
How does a load balancer enable scalability?::You handle more users by adding more servers behind the same load balancer, which spreads incoming traffic across all of them. #flashcard
Why can storing user session data on a single server cause problems behind a load balancer?::Later requests may be routed to a different server that doesn't have that data; it's solved with shared sessions or sticky routing. #flashcard

> [!info]- Learn more
> - [What is load balancing? - Cloudflare](https://www.cloudflare.com/learning/performance/what-is-load-balancing/)
> - [Load Balancer - GeeksforGeeks](https://www.geeksforgeeks.org/system-design/what-is-load-balancer-system-design/)

## Connections
prerequisite:: [[Server]], [[Scalability]]

## Related concepts
- [[Server]] — A computer (or program) that provides data or services to other computers (clients) over a network.
- [[Scalability]] — A system's ability to handle growth in load without breaking.
- [[Microservices]] — An app split into many small, independent services that talk over a network.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
