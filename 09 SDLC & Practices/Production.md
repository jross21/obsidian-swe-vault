---
title: "Production"
aliases: []
tags: ["sdlc/concept", "type/practice"]
category: "SDLC & Practices"
sub-category: "Concept"
status: new
level: intermediate
---

# Production

> [!abstract] In a nutshell
> The live environment real users actually use.

## What it is
Production — often just called "prod" — is the version of a system that's running for real, with real customers and real data flowing through it. When you open an app on your phone or visit a website, you're using its production [[Environment]]. It's the destination every other stage of work is aiming for.

Because real people depend on it, production is treated with the most care of any environment. Changes go through testing and staging first, [[Deployment]] to it is done carefully, and it's watched closely with [[Monitoring]]. A [[Bug]] in a development setup is an annoyance; the same bug in production can cost money, lose data, or frustrate thousands of users.

Think of production like a live broadcast versus a recorded rehearsal. In rehearsal you can stop, redo a take, and nobody notices. On a live broadcast, every slip-up goes out to the whole audience instantly — so you prepare thoroughly and stay alert.

> [!tip] Why it matters
> - It's the only environment that directly affects customers, so problems here have real consequences.
> - Because the stakes are highest, production gets the most safeguards: careful releases, [[Monitoring]], and a [[Rollback]] plan.
> - "Does it work in production?" is the question that ultimately matters — everything else is preparation for it.

## Example
A team finishes testing in staging, then promotes the same build to production:

```
staging   ✓ all tests pass, looks good
production → release goes live → 50,000 real users now see the new version
```

From this moment, any issue is a real-world incident, not a rehearsal hiccup.

> [!warning] Common pitfalls
> - Testing or debugging directly in production instead of in a safe [[Environment]] — a slip can break things for everyone.
> - Skipping [[Monitoring]], so you only learn something is broken when angry users report it.
> - Deploying with no [[Rollback]] plan, leaving you stuck if a release goes wrong.
> - Storing the only copy of important data in production without Backup — there's no rehearsal to fall back on.

## Review
Why is production treated with more care than any other environment?::Because it's the only environment with real users and real data, so problems here have direct, costly consequences. #flashcard
What three safeguards does production get because the stakes are highest?::Careful releases, monitoring, and a rollback plan. #flashcard
Why is debugging directly in production a common pitfall?::A slip can break things for everyone at once, since there's no rehearsal to fall back on. #flashcard

> [!info]- Learn more
> - [Software deployment (Atlassian)](https://www.atlassian.com/agile/software-development/software-deployment)
> - [Production Deployment Best Practices (Microtica)](https://microtica.com/blog/deployment-production-best-practices)

## Related concepts
- [[Deployment]] — Releasing software to an environment where it runs (especially production).
- [[Environment]] — Separate copies of a system for development, testing, and live use.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
