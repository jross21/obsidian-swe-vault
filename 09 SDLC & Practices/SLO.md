---
title: "SLO"
aliases: []
tags: ["sdlc/sre-and-operations", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "SRE & operations"
status: new
level: intermediate
---

# SLO

> [!abstract] In a nutshell
> A Service Level Objective is the internal reliability target a team aims to hit, such as 99.9% uptime.

## What it is
An SLO (Service Level Objective) is the goal a team sets for how reliable their service should be. It is a specific, measurable target — like "99.9% of requests should succeed each month" or "95% of pages should load in under 300 milliseconds." Unlike an [[SLA]], an SLO is an internal aim, not a contract with penalties. It answers the simple question: "How good is good enough?"

Imagine you're a runner training for a race. Your SLO is your personal goal time — say, finishing a 10K in under 50 minutes. It's not a promise to anyone else; it's the target you organize your training around. If you keep beating it comfortably, great. If you keep missing it, you know something needs to change.

SLOs sit in the middle of the reliability picture: they are stricter than the customer-facing SLA (giving a safety buffer) and they are based on a measured [[SLI]]. They give engineers a clear, agreed-upon line so debates about "is this reliable enough?" become objective rather than opinion-based.

> [!tip] Why it matters
> - Turns "reliable enough" from a vague feeling into a concrete, measurable number.
> - Aligns engineers, product managers, and leadership on a shared reliability goal.
> - Forms the basis of the [[Error budget]], which decides whether to ship features or fix stability.
> - Sets the bar higher than the SLA, so customers rarely see a breach.

## Example
A team might define an availability SLO like this:

```text
SLO: 99.9% of HTTP requests return a success status (non-5xx)
     measured over a rolling 28-day window.
```

If success drops to 99.7% over the window, the team is missing its SLO and should prioritize reliability work — even though customers may not have complained yet.

## Diagram
```mermaid
flowchart LR
    A[SLI: measured success rate] --> B{Above SLO target?}
    B -->|Yes| C[Healthy: keep shipping]
    B -->|No| D[At risk: focus on stability]
```

> [!warning] Common pitfalls
> - Setting the SLO at 100% — impossible to sustain and leaves no room for normal change.
> - Setting it equal to the [[SLA]], which removes your safety margin against penalties.
> - Choosing targets that don't reflect what users actually care about (vanity metrics).
> - Defining an SLO without a reliable [[SLI]] to measure it against.

## Review
- What is an SLO?::An internal target for how reliable a service should be, like 99.9% uptime. #flashcard
- How does an SLO relate to an SLA?::The SLO is the stricter internal goal; the SLA is the looser external promise to customers. #flashcard
- What does an SLO let a team calculate?::An error budget — the amount of unreliability allowed before they must stop shipping features. #flashcard

## Related concepts
- [[SLI]] — the actual measurement an SLO is set against.
- [[SLA]] — the customer-facing promise, usually looser than the SLO.
- [[Error budget]] — derived directly from the SLO to balance features versus stability.
- Uptime — the availability dimension many SLOs target.

> [!info]- Learn more
> - [SRE fundamentals: SLI vs SLO vs SLA (Google Cloud Blog)](https://cloud.google.com/blog/products/devops-sre/sre-fundamentals-sli-vs-slo-vs-sla)
> - [Implementing SLOs (Google SRE Workbook)](https://sre.google/workbook/implementing-slos/)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
