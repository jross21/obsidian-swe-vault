---
title: "Bulkhead"
aliases: []
tags: ["architecture/resilience", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Resilience"
status: new
level: advanced
---

# Bulkhead

> [!abstract] In a nutshell
> Isolating resources so a failure in one part can't sink the whole system, like ship compartments.

## What it is
The bulkhead pattern divides your system's resources into separate, isolated pools so that trouble in one pool can't drain the others. If one feature starts misbehaving, it can only use up its own slice of threads, connections, or memory. Everything else keeps running on its own untouched slice.

It is named after the steel walls inside a ship's hull. Those walls (bulkheads) split the hull into watertight compartments. If one compartment is punctured and floods, the water is contained, and the ship stays afloat. Without bulkheads, a single leak would flood the entire hull and sink the ship. Software bulkheads do the same for resources: a flood of slow requests in one area can't drown the rest.

In practice this often means giving each downstream dependency its own thread pool or connection pool. A slow payment provider can max out the "payments" pool, but the "search" pool is untouched, so search keeps working normally.

> [!tip] Why it matters
> - Stops "resource exhaustion," where one slow dependency consumes every thread and freezes the app.
> - Contains failures so a problem in one feature doesn't take down unrelated features.
> - It is proactive: it prevents cascading failure by design, before anything goes wrong.
> - Lets you prioritize, giving critical features their own guaranteed resources.

## Example
With Resilience4j, you cap how many concurrent calls a dependency may use:

```java
// Only 10 concurrent calls to the recommendations service;
// extra calls are rejected instead of stealing shared threads.
@Bulkhead(name = "recommendations", type = Bulkhead.Type.SEMAPHORE)
public List<Item> recommend(String userId) {
    return recommendClient.fetch(userId);
}
```

If recommendations gets slow, only its 10 slots fill up; checkout keeps its own.

## Diagram
```mermaid
flowchart TD
    R["Incoming requests"] --> A["Pool A - Payments threads"]
    R --> B["Pool B - Search threads"]
    R --> C["Pool C - Recommendations threads"]
    A --> PA["Payment service"]
    B --> SB["Search service"]
    C --> RC["Recommendation service - slow"]
```

> [!warning] Common pitfalls
> - Pools too small, creating bottlenecks that reject healthy traffic.
> - Pools too large, so isolation is weak and one area can still starve others.
> - Forgetting the overhead; many separate pools cost extra memory and CPU.
> - Confusing it with a circuit breaker; bulkheads isolate resources, breakers stop calling failing services.

## Review
Where does the bulkhead name come from?::Watertight compartments in a ship's hull that stop one leak from sinking the whole ship. #flashcard
What does a software bulkhead isolate?::Resource pools like threads or connections, so one dependency can't exhaust them all. #flashcard
How is a bulkhead different from a circuit breaker?::A bulkhead isolates resources proactively; a circuit breaker stops calling a service after it starts failing. #flashcard

## Related concepts
- [[Circuit breaker]] — a complementary resilience pattern.
- [[Retry and backoff]] — handles transient errors alongside isolation.
- [[Microservices]] — where bulkheads are widely applied.
- Fault tolerance — the broader goal bulkheads serve.
- [[Thread pool]] — the resource most often partitioned by a bulkhead.

> [!info]- Learn more
> - [Bulkhead Pattern — Azure Architecture Center (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead)
> - [Bulkhead Pattern — GeeksforGeeks](https://www.geeksforgeeks.org/system-design/bulkhead-pattern/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
