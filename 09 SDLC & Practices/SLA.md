---
title: "SLA"
aliases: []
tags: ["sdlc/sre-and-operations", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "SRE & operations"
status: new
level: intermediate
---

# SLA

> [!abstract] In a nutshell
> A Service Level Agreement is a formal promise to customers about reliability, often backed by penalties if it is missed.

## What it is
An SLA (Service Level Agreement) is a written, often legally binding contract between a service provider and its customers. It states the level of service the provider promises to deliver — for example, "the service will be available 99.9% of the time each month." Crucially, an SLA usually spells out what happens if the promise is broken, such as refunds, service credits, or other penalties.

Think of it like a pizza delivery guarantee: "Your pizza arrives in 30 minutes or it's free." The 30-minute promise is the agreement, and the "or it's free" part is the penalty for breaking it. The customer knows exactly what to expect, and the shop has a clear consequence for falling short.

Because SLAs carry real business and legal consequences, they are usually set more loosely than a team's internal targets. If the internal goal is 99.95% uptime, the SLA might only promise 99.9%, leaving a safety margin so the company rarely has to pay out.

> [!tip] Why it matters
> - SLAs set customer expectations clearly and build trust.
> - They create accountability: missing the promise costs the provider money or credibility.
> - They influence engineering decisions — teams build to comfortably beat the SLA, not just meet it.
> - They are central to enterprise sales, where buyers demand uptime guarantees before signing.

## Example
A cloud provider's SLA might read:

```text
Monthly Uptime Percentage >= 99.9%   -> No credit
99.0% <= Uptime < 99.9%              -> 10% service credit
Uptime < 99.0%                       -> 25% service credit
```

If the service drops to 98.5% uptime in a month, the customer is owed a 25% credit on their bill — a concrete penalty for missing the agreement.

## Diagram
```mermaid
flowchart TD
    A[Measure monthly uptime] --> B{Meets SLA target?}
    B -->|Yes| C[No penalty owed]
    B -->|No| D[Apply service credit or refund]
```

> [!warning] Common pitfalls
> - Confusing the SLA (external promise with penalties) with the [[SLO]] (internal target). The SLA is usually looser.
> - Promising "100% uptime" — no real system can guarantee it, so this sets you up to fail.
> - Writing vague terms like "high availability" without a measurable number.
> - Forgetting that the SLA depends on a measurable [[SLI]] to even tell whether it was met.

## Review
- What is an SLA?::A formal agreement with customers promising a level of service, usually with penalties if missed. #flashcard
- Why is an SLA usually looser than the internal target?::To leave a safety margin so the company rarely has to pay penalties. #flashcard
- What typically happens when an SLA is breached?::The provider owes the customer something, like a refund or service credit. #flashcard

## Related concepts
- [[SLO]] — the internal reliability target the team aims for, usually stricter than the SLA.
- [[SLI]] — the measured metric that determines whether the SLA was met.
- [[Error budget]] — the allowed unreliability derived from the SLO, which keeps you above the SLA.
- Uptime — the availability measure most SLAs are written around.

> [!info]- Learn more
> - [SRE fundamentals: SLIs, SLAs and SLOs (Google Cloud Blog)](https://cloud.google.com/blog/products/devops-sre/sre-fundamentals-slis-slas-and-slos)
> - [SLA vs SLO vs SLI Explained (NovelVista)](https://www.novelvista.com/blogs/devops/sla-vs-slo-vs-sli-differences)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
