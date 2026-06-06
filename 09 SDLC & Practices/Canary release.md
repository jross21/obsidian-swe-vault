---
title: "Canary release"
aliases: []
tags: ["sdlc/operations", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "Operations"
status: new
level: intermediate
---

# Canary release

> [!abstract] In a nutshell
> Rolling out a change to a small slice of users first to catch problems before a full release.

## What it is
A canary release means you give a new version of your software to only a small percentage of users at first — say 5% — while everyone else keeps using the stable version. You watch how that small group fares. If everything looks healthy, you gradually send more traffic to the new version until 100% of users are on it. If something goes wrong, only a few people were affected and you roll back fast.

The name comes from coal miners who carried canaries underground. The birds reacted to dangerous gases before humans did, giving an early warning. Your small group of users plays the same role: they reveal trouble before it reaches everyone.

Imagine a restaurant trying a new recipe. Instead of putting it on every plate tonight, the chef serves it to a handful of tables and watches their reactions. If diners love it, it goes on the full menu; if not, only a few meals were affected.

> [!tip] Why it matters
> - **Limits the blast radius:** bugs hit a small fraction of users, not the whole base.
> - **Real-world validation:** you test against actual production traffic and data, which catches problems that staging misses.
> - **Easy rollback:** just route the small slice back to the stable version.
> - Pairs naturally with strong [[Monitoring]] and metrics to decide whether to proceed.

## Example
```text
Stable v1.0 serves 95% of traffic
New     v1.1 serves  5% of traffic   ← the "canary"
Watch error rate, latency, crashes for 10 min
Healthy? -> bump canary to 25%, then 50%, then 100%
Unhealthy? -> route 5% back to v1.0 and investigate
```
The percentage is increased step by step only while the metrics stay green.

## Diagram
```mermaid
flowchart TD
  U[Incoming traffic] --> R{Router}
  R -->|95%| S[Stable v1.0]
  R -->|5% canary| N[New v1.1]
  N --> M[Monitor metrics]
  M -->|healthy| P[Increase canary share]
  M -->|errors| B[Roll back canary]
```

> [!warning] Common pitfalls
> - **Too small a sample, too short a window:** rare bugs may not show up in a tiny canary group.
> - **Weak monitoring:** without good metrics you cannot tell if the canary is actually healthy.
> - **Picking unrepresentative users:** if your canary group does not behave like your real audience, results mislead you.
> - Forgetting that database or shared-state changes affect everyone, not just the canary slice.

## Review
Where does the term "canary release" come from?::Coal miners used canaries to detect dangerous gases early; a small user group similarly gives early warning of problems. #flashcard
How does a canary release differ from blue-green deployment?::Canary shifts traffic gradually to a small slice first, while blue-green switches all traffic at once. #flashcard
What two things do you most need for a safe canary release?::Traffic routing control and strong monitoring of real-time metrics. #flashcard

## Related concepts
- [[Blue-green deployment]] — switch all traffic at once instead of gradually.
- [[Feature flag]] — often used to control who gets the canary version.
- A/B testing — comparing variants with user groups for product insight.
- [[Monitoring]] — how you decide whether the canary is healthy.
- [[Rollback]] — reverting the small slice if metrics go bad.

> [!info]- Learn more
> - [Canary Release (Martin Fowler)](https://martinfowler.com/bliki/CanaryRelease.html)
> - [Canarying Releases (Google SRE Workbook)](https://sre.google/workbook/canarying-releases/)
> - [Use a canary deployment strategy (Google Cloud)](https://docs.cloud.google.com/deploy/docs/deployment-strategies/canary)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
