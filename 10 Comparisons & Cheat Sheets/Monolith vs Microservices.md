---
title: "Monolith vs Microservices"
tags: ["comparison", "type/comparison", "topic/architecture"]
status: new
level: advanced
---

# Monolith vs Microservices

> A [[Monolith]] packages the whole application as one deployable unit, while [[Microservices]] split it into many small services that deploy and scale independently.

## TL;DR
Reach for a [[Monolith]] when you want simplicity and speed early on; reach for [[Microservices]] when teams and load grow large enough that independent deployment and scaling outweigh the added operational complexity.

## Side by side
| Aspect | [[Monolith]] | [[Microservices]] |
| --- | --- | --- |
| Structure | One codebase, one deploy | Many services, many deploys |
| Communication | In-process calls | Network calls over [[API]] or messaging |
| Scaling | Scale the whole app | Scale hot services on their own |
| Deployment | Simple, all-at-once | Independent per service |
| Failure blast radius | One process affects all | Faults can be isolated |
| Operational cost | Lower, fewer moving parts | Higher, needs strong DevOps |
| Team fit | Small to mid teams | Many autonomous teams |

## When to use which
- **Choose [[Monolith]] when** … you are early or moving fast; the team is small; you want simple local development and deployment.
- **Choose [[Microservices]] when** … many teams need to ship independently; parts of the system scale very differently; you have the platform and observability to run distributed systems.

## Related
- [[Monolith]]
- [[Microservices]]
- [[API]]
- [[Scalability]]

---
*A cheat sheet · part of [[Comparisons & Cheat Sheets (MOC)|Comparisons]]*
