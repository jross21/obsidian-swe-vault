---
title: "Horizontal vs vertical scaling"
aliases: []
tags: ["architecture/concept", "type/concept", "topic/performance"]
category: "Architecture & Systems"
sub-category: "Concept"
status: new
level: intermediate
---

# Horizontal vs vertical scaling

> [!abstract] In a nutshell
> Horizontal scaling adds more machines; vertical scaling adds more power to one machine.

## What it is
When a system needs to handle more load, there are two basic directions to grow. **Vertical scaling** ("scaling up") means making your single machine stronger — more CPU, more memory, faster disks. **Horizontal scaling** ("scaling out") means adding more machines and spreading the work across all of them.

Each has a sweet spot. Vertical scaling is simple — you don't change your code, you just rent a bigger box — but there's a ceiling: you can only buy so big, and one machine is still a single point of failure. Horizontal scaling has almost no ceiling and survives one machine dying, but it requires your app to work across many machines and usually needs a [[Load balancer]].

Think of moving house with a moving truck. Vertical scaling is renting a bigger truck so everything fits in one trip. Horizontal scaling is sending several normal trucks at once. The bigger truck is simple but eventually you can't get one large enough; the fleet of trucks can grow forever and one breaking down doesn't stop the move.

> [!tip] Why it matters
> - It's a key cost and architecture decision as you grow — the right choice depends on your workload and budget.
> - Vertical is the quick fix; horizontal is the long-term answer for serious [[Scalability]].
> - Horizontal scaling is what makes [[Cloud computing]] and [[Microservices]] so powerful — you add commodity machines on demand.

## Example
Two ways to handle more traffic:

```
Vertical (scale up):    [ 4-core box ]  →  [ 32-core box ]      one bigger machine
Horizontal (scale out): [ box ]         →  [ box ][ box ][ box ] more machines
```

Cloud providers make both easy: resize one server, or click to add five more behind a [[Load balancer]].

## Diagram
```mermaid
flowchart TD
    Load[Growing load] --> Choice{Scale how}
    Choice -->|Vertical scale up| Bigger[One bigger machine<br/>more CPU and RAM]
    Choice -->|Horizontal scale out| LB[Load balancer]
    LB --> Box1[Box]
    LB --> Box2[Box]
    LB --> Box3[Box]
```

> [!warning] Common pitfalls
> - Hitting the ceiling of vertical scaling and realizing too late your code can't run on multiple machines.
> - Assuming horizontal scaling is free — it adds complexity around shared data, sessions, and coordination.
> - Mixing up the terms: "scale up" = vertical, "scale out" = horizontal.
> - Forgetting that vertical scaling still leaves a single point of failure no matter how big the machine is.

## Review
What is the difference between vertical and horizontal scaling?::Vertical ("scaling up") makes a single machine stronger with more CPU/RAM; horizontal ("scaling out") adds more machines and spreads work across them. #flashcard
What is the main ceiling of vertical scaling?::You can only buy a machine so big, and that single machine remains a single point of failure no matter how powerful it is. #flashcard
What extra complexity does horizontal scaling introduce?::Your app must work across many machines, dealing with shared data, sessions, and coordination, and it usually needs a load balancer. #flashcard

> [!info]- Learn more
> - [Horizontal and Vertical Scaling - GeeksforGeeks](https://www.geeksforgeeks.org/system-design/system-design-horizontal-and-vertical-scaling/)
> - [Vertical vs. Horizontal Scaling - Cockroach Labs](https://www.cockroachlabs.com/blog/vertical-scaling-vs-horizontal-scaling/)

## Related concepts
- [[Scalability]] — A system's ability to handle growth in load without breaking.
- [[Load balancer]] — A system that spreads incoming traffic across multiple servers.

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
