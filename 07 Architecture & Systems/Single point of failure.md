---
title: "Single point of failure (SPOF)"
aliases: ["Single point of failure (SPOF)", "SPOF"]
tags: ["architecture/concept", "type/concept"]
category: "Architecture & Systems"
sub-category: "Concept"
status: new
level: intermediate
---

# Single point of failure

> [!abstract] In a nutshell
> One component whose failure brings down the entire system.

## What it is
A single point of failure (SPOF) is any one part of a system that, if it breaks, takes everything else down with it. Because there's no backup or alternative, the whole system depends on that single piece staying healthy. SPOFs are the weak links that turn a small problem into a total outage.

Finding and eliminating SPOFs is a core part of building reliable systems. The usual fix is [[Redundancy]] — having more than one of the critical component so that if one fails, another takes over. A system with no SPOFs can lose any single piece and keep running.

Think of a chain holding up a heavy weight: it's only as strong as its weakest link. One faulty link and the whole thing drops, no matter how strong the other links are. A SPOF is that weak link in your system.

> [!tip] Why it matters
> - Identifying and removing SPOFs is central to reliability and [[High availability]].
> - A single SPOF can undo all your other reliability work — one failure equals total downtime.
> - Common SPOFs include a lone database, a single network connection, or one machine everyone depends on.

## Example
An app stores everything in one database with no backup or replica. If that database crashes, every user is locked out and recent data may be lost — a textbook single point of failure.

> [!warning] Common pitfalls
> - Only thinking about servers — power supplies, network links, DNS, and even a single person who knows a critical system can all be SPOFs.
> - Adding a "backup" that's never actually tested, so it fails too when the real one goes down.
> - Removing one SPOF but quietly creating another (e.g., two servers that both depend on the same single power source).

## Review
What is a single point of failure (SPOF)?::Any one component whose failure takes the entire system down because there is no backup or alternative for it. #flashcard
What is the usual fix for a SPOF?::Redundancy — having more than one of the critical component so another can take over if one fails. #flashcard
Besides servers, what are some commonly overlooked SPOFs?::Power supplies, network links, DNS, and even a single person who knows a critical system. #flashcard

> [!info]- Learn more
> - [Single point of failure - Wikipedia](https://en.wikipedia.org/wiki/Single_point_of_failure)
> - [What is a single point of failure (SPOF) and how to avoid them? - TechTarget](https://www.techtarget.com/searchdatacenter/definition/Single-point-of-failure-SPOF)

## Related concepts
- [[High availability]] — Designing systems to stay up despite failures.
- [[Redundancy]]

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
