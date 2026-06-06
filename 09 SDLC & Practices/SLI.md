---
title: "SLI"
aliases: []
tags: ["sdlc/sre-and-operations", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "SRE & operations"
status: new
level: intermediate
---

# SLI

> [!abstract] In a nutshell
> A Service Level Indicator is the actual measured metric, like error rate, that an SLO is based on.

## What it is
An SLI (Service Level Indicator) is a real, measured number that tells you how a service is actually behaving. Common SLIs include the percentage of requests that succeed, how fast responses come back (latency), or how often the service is available. It is the raw data — the thermometer reading — that everything else in reliability is built on top of.

Picture the dashboard of your car. The speedometer shows your actual speed right now — that's the SLI, a direct measurement of reality. The speed limit sign is your target (the [[SLO]]). The fine you pay for speeding too much is the consequence (like an [[SLA]] penalty). The SLI is just the honest reading of what's happening, with no judgement attached.

A good SLI is measured from the user's point of view: "did the user's request succeed quickly?" rather than internal trivia like CPU usage. Because the SLI is a number, you can compare it against your target ([[SLO]]) to instantly tell whether the service is healthy or in trouble.

> [!tip] Why it matters
> - Provides objective evidence of how the service is really performing.
> - Is the foundation that [[SLO]] targets and [[SLA]] promises are measured against.
> - Forces teams to focus on metrics users actually feel, not internal noise.
> - Without a trustworthy SLI, you can't tell whether you're meeting your goals at all.

## Example
A common availability SLI is calculated as:

```text
SLI = (successful requests / total valid requests) x 100

Example: 998,500 successful out of 1,000,000 requests
       = 99.85% availability
```

This 99.85% is then compared to the [[SLO]] target (say 99.9%) to see if the service is on track. Here it's slightly below target.

## Diagram
```mermaid
flowchart LR
    A[Raw events: requests, errors, latency] --> B[SLI: a single measured number]
    B --> C[Compare to SLO target]
    C --> D[Decide: healthy or needs attention]
```

> [!warning] Common pitfalls
> - Measuring internal stats like CPU load instead of what users experience.
> - Choosing too many SLIs — pick a few that truly reflect user happiness.
> - Counting the wrong events (e.g. including invalid requests) and skewing the number.
> - Confusing the SLI (the measurement) with the [[SLO]] (the target it's compared to).

## Review
- What is an SLI?::A directly measured metric of a service's behavior, such as success rate or latency. #flashcard
- How does an SLI relate to an SLO?::The SLI is the actual measurement; the SLO is the target you compare that measurement against. #flashcard
- From whose perspective should an SLI ideally be measured?::The user's — measuring what users actually experience. #flashcard

## Related concepts
- [[SLO]] — the target the SLI is compared against.
- [[SLA]] — the customer promise, judged using the SLI.
- [[Error budget]] — calculated from how the SLI tracks against the SLO.
- [[Latency]] — a very common dimension an SLI measures.

> [!info]- Learn more
> - [SRE fundamentals: SLI vs SLO vs SLA (Google Cloud Blog)](https://cloud.google.com/blog/products/devops-sre/sre-fundamentals-sli-vs-slo-vs-sla)
> - [Understanding SRE Fundamentals: SLI vs SLO vs SLA (Baeldung on Ops)](https://www.baeldung.com/ops/site-reliability-engineering-sli-slo-sla-differences)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
