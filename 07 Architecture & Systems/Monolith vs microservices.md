---
title: "Monolith vs microservices"
aliases: []
tags: ["architecture/trade-off", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Trade-off"
status: new
level: advanced
---

# Monolith vs microservices

> [!abstract] In a nutshell
> A [[Monolith]] is one big unit that's simple and fast to start, while [[Microservices]] split an app into many small units that scale better but cost more in complexity.

## What it is
This is one of the biggest structural choices in software: do you build your whole app as a single piece, or as a bunch of small, independent pieces?

A [[Monolith]] is one application — all the code lives together, gets built together, and ships together. A microservices design breaks the same app into many small services, each handling one job, that talk to each other over a network. The trade-off is simplicity versus flexibility: a monolith is easier to build and run early on, while microservices let large teams and large systems grow independently — at the cost of a lot more moving parts.

Think of a restaurant. A monolith is one chef doing everything — taking orders, cooking, plating, washing up. It's fast to set up and easy to coordinate when it's just one person. Microservices are a full kitchen brigade where each station (grill, salads, dessert, dishwashing) is a specialist. The brigade handles a packed dinner rush far better, but now you need someone managing how all the stations communicate.

> [!tip] Why it matters
> - Choosing the wrong model early adds real cost — premature microservices can bury a small team in [[DevOps]] and networking overhead.
> - Most apps should start as a [[Monolith]]: it's faster to ship, easier to debug, and you can split later once you actually feel the pain.
> - The decision affects team structure, deployment, [[Scalability]], and how quickly you can change things.

## Example
The common advice: start monolithic, then split.

```
Day 1:   [ One app: users + orders + payments ]   ← monolith, ships fast
Year 2:  [ Users ] [ Orders ] [ Payments ]        ← split the parts that need it
```

You only break out the orders service into its own [[Microservices]] piece once it genuinely needs to scale or deploy on its own.

## Diagram
```mermaid
flowchart LR
    subgraph Monolith
        M[Users plus Orders plus Payments<br/>one deploy]
    end
    subgraph Microservices
        Users
        Orders
        Payments
    end
    Monolith -->|split when it hurts| Microservices
```

> [!warning] Common pitfalls
> - Reaching for microservices on day one "because big companies do it" — you inherit their complexity without their scale.
> - Forgetting that microservices add network calls, which can fail, slow down, and are harder to debug than a function call inside a monolith.
> - Treating a monolith as automatically "bad" — a well-organized monolith is often the right answer for years.
> - Building a "distributed monolith": services so tightly coupled they must all deploy together, giving you the downsides of both.

## Review
What is the core trade-off between a monolith and microservices?::A monolith trades flexibility for simplicity — faster to build, ship, and debug early on — while microservices trade simplicity for the ability of large teams and systems to scale independently. #flashcard
What does the common advice "start monolithic, then split" mean in practice?::Build the whole app as one unit so it ships fast, and only break out a part into its own service once it genuinely needs to scale or deploy independently. #flashcard
What is a "distributed monolith" and why is it a pitfall?::Services so tightly coupled they must all deploy together — you get the network/complexity downsides of microservices with none of the independence benefits. #flashcard

> [!info]- Learn more
> - [Monolithic vs Microservices (AWS)](https://aws.amazon.com/compare/the-difference-between-monolithic-and-microservices-architecture/)
> - [Microservices vs. monolithic architecture (Atlassian)](https://www.atlassian.com/microservices/microservices-architecture/microservices-vs-monolith)
> - [Monolithic vs Microservices Architecture (GeeksforGeeks)](https://www.geeksforgeeks.org/software-engineering/monolithic-vs-microservices-architecture/)

## Connections
prerequisite:: [[Monolith]]

## Related concepts
- [[Monolith]] — An application built and deployed as one single, unified codebase.
- [[Microservices]] — An app split into many small, independent services that talk over a network.

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
