---
title: "Redundancy"
aliases: []
tags: ["architecture/more-concepts", "type/concept"]
category: "Architecture & Systems"
sub-category: "More concepts"
status: new
level: intermediate
---

# Redundancy

> [!abstract] In a nutshell
> Redundancy means deliberately keeping spare, duplicate components so that if one fails, a backup takes over and the system keeps running.

## What it is
In everyday speech "redundant" means unnecessary, but in systems design it's a good thing. Redundancy is the practice of having more than one of a critical component, two servers instead of one, two power supplies, two copies of your data, so that a single failure doesn't take the whole system down. When one part dies, a duplicate is ready to step in.

This is the foundation of Fault tolerance (the system keeps working correctly even when parts fail) and [[High availability]] (the system stays up and reachable almost all the time). The core idea is removing single points of failure: any one component whose failure would stop everything. By duplicating those components, you eliminate that risk.

Think of a long flight. The plane has multiple engines so it can keep flying if one fails, backup hydraulic systems, and two pilots. None of that duplication is "wasteful", it exists precisely so a single failure doesn't become a disaster. Redundancy in software systems works the same way.

> [!tip] Why it matters
> - It keeps services online during hardware failures, network outages, or maintenance.
> - It's how systems achieve high uptime targets like "99.99% available."
> - It enables maintenance and upgrades without downtime, since traffic can shift to the backup.

## Example
A web app behind a load balancer with redundant servers:
```text
                 +-- Server A (active)
Load balancer ---+
                 +-- Server B (active)

If Server A crashes, the load balancer simply routes
all traffic to Server B. Users notice nothing.
```
Because there are two servers (redundancy), the failure of one doesn't cause an outage.

## Diagram
```mermaid
flowchart TD
    U[Users] --> LB[Load balancer]
    LB --> A[Server A primary]
    LB --> B[Server B backup]
    A -. fails .-> X[Offline]
    LB -- reroutes traffic --> B
```

> [!warning] Common pitfalls
> - A hidden shared dependency (one database, one network switch) can still be a single point of failure even with duplicated servers.
> - Backups that are never tested may not actually work when failover is needed.
> - Redundancy costs money and complexity; over-duplicating low-risk parts wastes resources.

## Review
What is redundancy in systems design?::Keeping spare, duplicate components so a backup takes over if one fails. #flashcard
What is a single point of failure?::A component whose failure alone would bring down the whole system. #flashcard
How does redundancy relate to high availability?::Redundancy removes single points of failure, which is how systems achieve high uptime. #flashcard

## Related concepts
- Fault tolerance — a system continuing to work correctly despite component failures
- [[High availability]] — keeping a system up and reachable nearly all the time
- [[Single point of failure]] — the risk redundancy is designed to remove
- [[Load balancer]] — distributes traffic across redundant servers
- Failover — automatically switching to a backup when the primary fails

> [!info]- Learn more
> - [What is Fault Tolerance? - Imperva](https://www.imperva.com/learn/availability/fault-tolerance/)
> - [High Availability vs Fault Tolerance - Nfina](https://nfina.com/high-availability-vs-fault-tolerance/)
> - [Redundancy, Fault Tolerance, and High Availability - Professor Messer](https://www.professormesser.com/security-plus/sy0-401/redundancy-fault-tolerance-and-high-availability-2/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
