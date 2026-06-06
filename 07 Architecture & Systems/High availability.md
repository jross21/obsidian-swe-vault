---
title: "High availability"
aliases: []
tags: ["architecture/concept", "type/concept"]
category: "Architecture & Systems"
sub-category: "Concept"
status: new
level: intermediate
---

# High availability

> [!abstract] In a nutshell
> Designing systems so they stay up and keep working even when parts of them fail.

## What it is
High availability (often shortened to "HA") is the goal of keeping a service running with as little downtime as possible. Hardware breaks, networks hiccup, and software crashes — that's a given. A highly available system is built so that any single failure doesn't take the whole thing offline.

The core idea is avoiding a "single point of failure": any one component whose death would kill the entire service. You remove these by having backups. If one server fails, another takes over. If one data center loses power, traffic shifts to another. The system keeps serving users who often never notice anything happened.

It's like a commercial airplane having two (or more) engines. If one engine fails mid-flight, the plane keeps flying safely on the others. The redundancy means a single failure is an inconvenience, not a disaster. High availability builds that same kind of backup into software systems.

> [!tip] Why it matters
> - Critical for services people depend on — banking, hospitals, payments, and anything where downtime means lost money or trust.
> - Availability is often measured in "nines" (99.9%, 99.99%), where each extra nine means dramatically less allowed downtime per year.
> - It's achieved through [[Redundancy]], failover, and spreading traffic with a [[Load balancer]].

## Example
Removing single points of failure with redundancy:

```
Not HA:   users → [ one server ]            ← if it dies, everyone is offline
HA:       users → [ load balancer ] → [ server A ]
                                     → [ server B ]   ← if A dies, B keeps serving
```

If server A crashes, the [[Load balancer]] simply sends all traffic to server B, and users stay online.

> [!warning] Common pitfalls
> - Adding a backup but leaving the failover untested — many "redundant" systems fail to switch over when it actually matters.
> - Forgetting hidden single points of failure, like one shared database or one network switch behind all the "redundant" servers.
> - Confusing high availability with disaster recovery — HA keeps you running through small failures; disaster recovery is about restoring after a big catastrophe.
> - Over-engineering for five-nines uptime when the service genuinely doesn't need it, paying huge cost for little benefit.

## Review
What is the core idea behind high availability?::Eliminating single points of failure so that any one component's failure doesn't take the whole service offline, achieved through redundancy and failover. #flashcard
How is availability commonly measured?::In "nines" (99.9%, 99.99%, etc.), where each additional nine means dramatically less allowed downtime per year. #flashcard
How does high availability differ from disaster recovery?::HA keeps you running through small failures in real time; disaster recovery is about restoring service after a large catastrophe. #flashcard

> [!info]- Learn more
> - [Build highly available systems through resource redundancy - Google Cloud](https://cloud.google.com/architecture/framework/reliability/build-highly-available-systems)
> - [Failover Mechanisms in System Design - GeeksforGeeks](https://www.geeksforgeeks.org/system-design/failover-mechanisms-in-system-design/)

## Related concepts
- [[Redundancy]]
- [[Load balancer]] — A system that spreads incoming traffic across multiple servers.

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
