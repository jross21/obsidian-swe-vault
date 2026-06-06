---
title: "Distributed tracing"
aliases: []
tags: ["sdlc/sre-and-operations", "type/practice", "topic/devops", "topic/architecture"]
category: "SDLC & Practices"
sub-category: "SRE & operations"
status: new
level: intermediate
---

# Distributed tracing

> [!abstract] In a nutshell
> Following a single request as it hops across many services to find where time or errors occur.

## What it is
Modern apps are rarely one program. A single user action — say, "place order" — might touch a web service, then a payments service, then an inventory service, then a database. When something is slow or breaks, you need to know *which* hop was responsible. Distributed tracing is the technique that follows one request across all those hops and stitches the journey back together.

It works by attaching a shared **trace ID** to a request when it first arrives. Every service the request touches records a **span** — a timed segment with a start, an end, and a label like "charge card" — all tagged with that same trace ID. Collect the spans, line them up by their trace ID, and you get a complete timeline of where the request went and how long each step took.

Think of it like tracking a parcel. The package gets one tracking number when you ship it. Each warehouse, truck, and depot it passes through scans that number and logs a timestamp. At the end you can see the whole route and spot exactly where the package sat for three days — without that, you'd just know it was "late somewhere."

> [!tip] Why it matters
> - **Find bottlenecks fast:** see which service ate the time instead of guessing across many [[Logging]] files.
> - **Debug across boundaries:** reproduce-in-production-only bugs become visible when you can follow one request end to end.
> - **Essential for [[Microservices]]:** the more services involved, the harder it is to debug without tracing.
> - It's a core pillar of [[Observability]], alongside metrics and logs.

## Example
A trace for one request, shown as nested spans with their durations:

```
Trace abc-123  (total 420ms)
├─ web-service        420ms
│  ├─ auth-service     30ms
│  ├─ payment-service 350ms   ← the slow one
│  │  └─ stripe-api   340ms
│  └─ inventory-svc    25ms
```

The payment call dominates the request, and almost all of it is the external Stripe API — so that's where to focus, not the web service.

## Diagram
```mermaid
sequenceDiagram
    participant U as User
    participant W as Web service
    participant P as Payment service
    participant I as Inventory service
    U->>W: Place order (trace abc-123)
    W->>P: Charge card (span)
    P-->>W: OK
    W->>I: Reserve stock (span)
    I-->>W: OK
    W-->>U: Order confirmed
```

> [!warning] Common pitfalls
> - **Not propagating the trace ID:** if a service forgets to pass the ID along, the trace breaks into disconnected pieces.
> - **Tracing everything always:** full tracing in high-traffic systems is expensive, so teams often **sample** a fraction of requests.
> - **Confusing traces with logs:** logs tell you *what* happened in one place; traces tell you *where time went* across places.
> - **Inconsistent span names:** vague labels like "process" make traces hard to read across teams.

## Review
What does a trace ID do?::It is a shared identifier attached to a request so all its spans across services can be linked together. #flashcard
What is a span?::A single timed operation within a trace, such as one database query or API call. #flashcard
When is distributed tracing most valuable?::When debugging slowness or errors in systems made of many services, like microservices. #flashcard

## Related concepts
- [[Observability]] — the broader goal that tracing supports
- [[Microservices]] — the architecture that makes tracing necessary
- [[Logging]] — complementary signal for what happened at each step
- [[Latency]] — the thing traces help you measure and reduce
- [[API]] — the boundaries between services that spans cross

> [!info]- Learn more
> - [Observability primer (OpenTelemetry docs)](https://opentelemetry.io/docs/concepts/observability-primer/)
> - [What is Distributed Tracing? (Uptrace)](https://uptrace.dev/opentelemetry/distributed-tracing)
> - [OpenTelemetry](https://opentelemetry.io/)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
