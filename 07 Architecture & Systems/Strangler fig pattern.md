---
title: "Strangler fig pattern"
aliases: []
tags: ["architecture/patterns", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Patterns"
status: new
level: intermediate
---

# Strangler fig pattern

> [!abstract] In a nutshell
> Gradually replacing a legacy system by routing pieces of it to new code until the old one is gone.

## What it is
The strangler fig pattern is a way to replace an old system without the terrifying "big bang" of switching everything off and turning a brand-new system on overnight. Instead, you build the new system one piece at a time, alongside the old one, and gradually move traffic over until nothing is left running on the old code.

The trick is a routing layer (often called a facade or proxy) that sits in front of both systems. When a request comes in, the router decides: does this go to the new code, or the old code? As you rebuild more features, you flip more of those routing decisions toward the new system. Eventually the old system handles nothing and can be safely deleted.

The name comes from the strangler fig tree, which Martin Fowler observed in Australian rainforests. The fig seed sprouts high in a host tree, grows its roots down around the trunk, and slowly takes over until the original tree is gone, but the fig is now standing strong in its place.

> [!tip] Why it matters
> - It dramatically lowers the risk of a rewrite, since you migrate small slices instead of betting everything on one cutover.
> - Users keep using the system the whole time and usually don't notice the migration happening.
> - You deliver value continuously rather than waiting years for a finished replacement.
> - You can pause, learn, and adjust between slices instead of being locked into one giant plan.

## Example
A retailer wants to replace its aging monolith. They start with the "product reviews" feature.

```text
1. Build a new reviews service.
2. Put a proxy in front of the old app.
3. Route /reviews/* to the new service; everything else still hits the old app.
4. Confirm it works, then pick the next feature (e.g. /cart).
5. Repeat until the old app handles nothing, then delete it.
```

Each step is small, reversible, and shippable on its own.

## Diagram
```mermaid
flowchart LR
    U[User request] --> P[Proxy / facade]
    P -->|reviews| N[New service]
    P -->|everything else| L[Legacy monolith]
```

> [!warning] Common pitfalls
> - Letting the migration stall halfway, so you're stuck maintaining two systems forever.
> - Forgetting that the proxy itself becomes critical infrastructure that must be reliable.
> - Underestimating shared data; the old and new systems often need the same database for a while.
> - Not setting a clear "done" goal, so the old system never actually gets deleted.

## Review
Why is the strangler fig pattern safer than a big-bang rewrite?::You migrate small, reversible slices while the old system keeps running, instead of risking everything on one switch. #flashcard
What piece of infrastructure makes the gradual cutover possible?::A routing facade or proxy that sends each request to either the new or the old system. #flashcard
Where does the pattern's name come from?::The strangler fig tree, which grows around a host tree and slowly replaces it. #flashcard

## Related concepts
- [[Refactoring]] — improving code structure, often the goal of a strangler migration
- [[Microservices]] — new slices are frequently carved out as small services
- [[Facade pattern]] — the routing facade that fronts old and new code
- [[Technical debt]] — the legacy burden a strangler migration pays down
- Monolithic architecture — the kind of system often replaced this way

> [!info]- Learn more
> - [Strangler Fig (Martin Fowler)](https://martinfowler.com/bliki/StranglerFigApplication.html)
> - [Strangler Fig Pattern (Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig)
> - [Refactoring Legacy Code with the Strangler Fig Pattern (Shopify)](https://shopify.engineering/refactoring-legacy-code-strangler-fig-pattern)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
