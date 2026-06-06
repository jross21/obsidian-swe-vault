---
title: "Environment (dev/staging/prod)"
aliases: ["dev/staging/prod", "Environment (dev", "Environment (dev/staging/prod)", "prod)", "staging"]
tags: ["sdlc/concept", "type/practice"]
category: "SDLC & Practices"
sub-category: "Concept"
status: new
level: intermediate
---

# Environment

> [!abstract] In a nutshell
> Separate copies of a system for development, testing, and live use.

## What it is
An environment is a self-contained setup where a piece of software runs — its own servers, [[Database]], settings, and data. Teams keep several of these around so that work-in-progress doesn't collide with the version real people are using. The same application code can run in each one, but the surroundings differ.

The classic trio is dev, staging, and prod. **Dev** (development) is where engineers experiment and break things freely. **Staging** is a near-identical rehearsal of production, used to test changes under realistic conditions. **Prod** ([[Production]]) is the real, live system that actual customers touch.

Think of a stage play. Rehearsals in an empty room are like dev — messy, low-stakes, lots of restarts. The dress rehearsal on the real stage with costumes is staging — as close to the real thing as possible. Opening night with a paying audience is production — mistakes now are visible to everyone.

> [!tip] Why it matters
> - Lets you test changes safely before they reach real users, so a [[Bug]] gets caught in dev or staging instead of in front of customers.
> - Keeps experimental work isolated from live data, preventing accidents like wiping real customer records.
> - Gives a realistic place (staging) to verify that something works under production-like conditions before [[Deployment]].

## Example
The same app pointed at different settings per environment:

```
dev      -> database: dev_db        (fake test data, safe to wipe)
staging  -> database: staging_db    (realistic copy, for final checks)
production -> database: prod_db      (real customer data, handle with care)
```

A risky change gets tried in dev, verified in staging, then promoted to production.

> [!warning] Common pitfalls
> - Letting environments drift apart — if staging differs too much from production, "it worked in staging" stops meaning anything.
> - Accidentally pointing dev code at the production [[Database]] and corrupting real data.
> - Hardcoding settings (like which server to talk to) instead of configuring them per environment.
> - Treating staging as optional and pushing changes straight to production.

## Review
What are the roles of the classic dev, staging, and prod trio?::Dev is where engineers experiment freely, staging is a near-identical rehearsal of production for realistic testing, and prod is the live system real customers touch. #flashcard
Why does environment "drift" undermine the value of staging?::If staging differs too much from production, "it worked in staging" stops meaning anything, because the conditions are no longer realistic. #flashcard
Why should per-environment settings be configured rather than hardcoded?::So the same application code can safely run in each environment pointing at the right servers and databases, avoiding accidents like dev code corrupting production data. #flashcard

> [!info]- Learn more
> - [Deployment environment - Wikipedia](https://en.wikipedia.org/wiki/Deployment_environment)
> - [Dev, Staging, and Production Environments - DEV Community](https://dev.to/chrismbah/dev-staging-and-production-environments-what-they-mean-in-software-development-90a)

## Related concepts
- [[Deployment]] — Releasing software to an environment where it runs (especially production).
- [[CI]] — Continuous Integration (auto-test merged code) and Continuous Delivery/Deployment (auto-ship it).

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
