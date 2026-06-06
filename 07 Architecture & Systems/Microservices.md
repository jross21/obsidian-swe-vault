---
title: "Microservices"
aliases: []
tags: ["architecture/pattern", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Pattern"
status: new
level: advanced
---

# Microservices

> [!abstract] In a nutshell
> An app split into many small, independent services that talk over a network.

## What it is
Microservices is an approach where, instead of building one big app, you split it into many small services that each handle one job — authentication, billing, notifications — and run on their own. They cooperate by sending messages to each other over a network, usually through an [[API]].

Because each service is independent, different teams can build, update, and deploy them separately. The billing team can ship a change without touching, or even understanding, the authentication service, as long as the agreed-upon interfaces between them stay stable.

Think of a food court instead of one big restaurant. There's a pizza stall, a sushi counter, and a coffee kiosk — each with its own staff, menu, and hours. If the pizza place closes for cleaning, the rest keep serving. You get flexibility and independence, but now someone has to manage the whole court, shared seating, and the crowds moving between stalls.

> [!tip] Why it matters
> - Lets large organizations scale: many teams can work and deploy in parallel without stepping on each other.
> - Each service can be scaled, updated, or even rewritten on its own.
> - A failure in one service doesn't have to take the whole system down.
> - But it adds real complexity — network calls, more moving parts, and harder debugging — so it's not free.

## Example
A big app runs separate services for auth, billing, and search. Each is often packaged in its own [[Container]] and deployed independently, with a [[Load balancer]] spreading traffic across copies of a service when demand spikes. They communicate through [[API]]s.

## Diagram
```mermaid
flowchart TD
    Client --> Gateway[API gateway]
    Gateway --> Auth[Auth service]
    Gateway --> Billing[Billing service]
    Gateway --> Search[Search service]
    Auth --> AuthDB[(Auth DB)]
    Billing --> BillingDB[(Billing DB)]
    Search --> SearchDB[(Search DB)]
```

> [!warning] Common pitfalls
> - Adopting microservices too early — the overhead can crush a small team that would do fine with a [[Monolith]].
> - Underestimating the operational burden: monitoring, networking, and deployment all get much harder.
> - Splitting services along the wrong lines, so a single change still touches many of them at once.
> - Forgetting that network calls can fail or be slow, unlike direct calls inside one app.

## Review
Why does microservices let large organizations move faster than a single big app?::Because services are independent, separate teams can build, deploy, and scale them in parallel without stepping on each other, as long as the interfaces stay stable. #flashcard
How do microservices communicate, given they run as separate processes?::They send messages to each other over a network, usually through well-defined APIs, rather than via direct in-process function calls. #flashcard
What is the main cost of adopting microservices that the food-court analogy highlights?::Added operational complexity — network calls that can fail or be slow, more moving parts, and harder monitoring/debugging — so it's a poor fit for a small team. #flashcard

> [!info]- Learn more
> - [What are Microservices? (AWS)](https://aws.amazon.com/microservices/)
> - [Microservices (Wikipedia)](https://en.wikipedia.org/wiki/Microservices)
> - [Microservices (GeeksforGeeks)](https://www.geeksforgeeks.org/system-design/microservices/)

## Connections
prerequisite:: [[Monolith]], [[API]], [[Container]]
contrast:: [[Monolith]]

## Related concepts
- [[Monolith]] — An application built and deployed as one single, unified codebase.
- [[API]] — A defined set of requests one piece of software can make to another, and the responses it gets back.
- [[Load balancer]] — A system that spreads incoming traffic across multiple servers.
- [[Container]] — A lightweight, isolated package holding an app plus everything it needs to run.

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
