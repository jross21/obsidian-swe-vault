---
title: "Chaos engineering"
aliases: []
tags: ["sdlc/sre-and-operations", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "SRE & operations"
status: new
level: intermediate
---

# Chaos engineering

> [!abstract] In a nutshell
> Deliberately injecting failures into a system to find weaknesses before they cause real outages.

## What it is
Chaos engineering is the practice of intentionally breaking parts of your own system — on purpose, in a controlled way — to see how it copes. Instead of waiting for a server to crash at the worst possible moment, you crash one yourself while you're watching, and learn how the rest of the system reacts. The goal is to discover hidden weaknesses before they turn into a real, customer-facing outage.

It's like a fire drill for software. You don't wait for an actual fire to find out the exits are blocked. You schedule a drill, set things off deliberately, and discover problems while everyone is calm and prepared. Chaos engineering does the same thing for distributed systems: it surfaces fragile assumptions safely.

The classic example is Netflix's Chaos Monkey, a tool that randomly shuts down production servers during working hours. Because engineers knew servers could vanish at any time, they were forced to build software that survives such failures gracefully. The standard approach is scientific: define what "normal" looks like, predict the system will stay normal, inject a real-world failure, and see whether your prediction holds.

> [!tip] Why it matters
> - Finds weaknesses proactively, before they cause an unplanned outage.
> - Builds genuine confidence that the system can survive turbulent conditions.
> - Forces teams to design for failure rather than assuming everything stays up.
> - Validates that redundancy, failovers, and [[Runbook]] procedures actually work.

## Example
A controlled chaos experiment follows a clear pattern:

```text
1. Steady state: 99.9% of checkout requests succeed.
2. Hypothesis: killing one payment server won't drop success below 99.9%.
3. Inject: terminate one of three payment-service instances.
4. Observe: did success rate hold, or did errors spike?
5. Learn: if it dropped, the failover is broken -> fix it.
```

## Diagram
```mermaid
flowchart LR
    A[Define steady state] --> B[Form hypothesis]
    B --> C[Inject controlled failure]
    C --> D[Observe real behavior]
    D --> E{Stayed healthy?}
    E -->|Yes| F[Confidence confirmed]
    E -->|No| G[Found weakness to fix]
```

> [!warning] Common pitfalls
> - Running experiments without a way to stop them, turning a drill into a real outage.
> - Skipping the hypothesis and steady-state baseline, so you can't tell what changed.
> - Testing only in staging — production behaves differently and is where it matters.
> - Starting too big; begin with a small "blast radius" and expand as confidence grows.

## Review
- What is chaos engineering?::Deliberately injecting failures into a system to uncover weaknesses before they cause real outages. #flashcard
- What was Netflix's Chaos Monkey?::A tool that randomly terminates production servers to force engineers to build failure-resilient software. #flashcard
- What are the basic steps of a chaos experiment?::Define steady state, form a hypothesis, inject a failure, observe, and learn. #flashcard

## Related concepts
- [[Runbook]] — chaos tests reveal where runbooks or failovers are missing.
- [[Postmortem]] — chaos engineering aims to avoid the incidents postmortems analyze.
- Fault tolerance — the resilience property chaos engineering verifies.
- [[Error budget]] — experiments are run within the budget for acceptable failure.

> [!info]- Learn more
> - [Chaos engineering (Wikipedia)](https://en.wikipedia.org/wiki/Chaos_engineering)
> - [What is Chaos Monkey? Chaos engineering explained (InfoWorld)](https://www.infoworld.com/article/2257835/what-is-chaos-monkey-chaos-engineering-explained.html)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
