---
title: "Monolith"
aliases: []
tags: ["architecture/pattern", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Pattern"
status: new
level: intermediate
---

# Monolith

> [!abstract] In a nutshell
> An application built and deployed as one single, unified codebase.

## What it is
A monolith is an application where all the parts — the user interface, the business logic, the database access — live together in one codebase and ship as one unit. When you deploy, you deploy the whole thing at once. It's the most straightforward way to build software, and for a long time it was simply *the* way.

This is the opposite approach to [[Microservices]], where an app is broken into many small, independently deployable services that talk over a network. In a monolith, those parts just call each other directly inside the same program — no network, no separate deployments to coordinate.

Think of a single, large department store. Clothing, groceries, electronics, and the checkout are all under one roof, sharing one building, one staff, and one set of doors. It's simple to run and easy for a customer to navigate — but if you need to renovate one section, the whole store feels it.

> [!tip] Why it matters
> - Simple to start, build, and reason about — usually the right default for new and small-to-medium apps.
> - One codebase means easy local development, straightforward testing, and no network calls between internal parts.
> - A single deployment is far less operational overhead than coordinating many services.
> - You can always split pieces out later if and when scale genuinely demands it.

## Example
A startup builds its entire product — sign-up, billing, dashboard, and admin tools — as one app. To make a change, a developer edits the shared codebase and redeploys the whole thing in one step. Compare this to running [[Microservices]] for each feature on day one.

## Diagram
```mermaid
flowchart TD
    subgraph Monolith[Single deployable app]
        UI[User interface]
        BL[Business logic]
        DA[Database access]
        UI --> BL
        BL --> DA
    end
    DA --> DB[(Database)]
```

> [!warning] Common pitfalls
> - Believing "monolith" means messy — a well-organized monolith can be clean and modular inside.
> - Letting it grow into a tangled "big ball of mud" where everything depends on everything.
> - Splitting into microservices too early to feel modern, taking on huge complexity for no real benefit.
> - A single deploy means a bug in one area can require redeploying (and risking) the whole app.

## Review
What defines a monolith architecturally?::All parts — UI, business logic, database access — live in one codebase and deploy as a single unit, calling each other directly with no network in between. #flashcard
Why is a monolith often the right default for a new or small app?::It's simple to build and reason about, with easy local development, straightforward testing, low operational overhead, and the option to split out pieces later. #flashcard
What is a downside of the monolith's single deployment?::A bug in one area can require redeploying — and risking — the whole app. #flashcard

> [!info]- Learn more
> - [Microservices vs. monolithic architecture (Atlassian)](https://www.atlassian.com/microservices/microservices-architecture/microservices-vs-monolith)
> - [Monolithic vs Microservices Architecture - GeeksforGeeks](https://www.geeksforgeeks.org/software-engineering/monolithic-vs-microservices-architecture/)

## Connections
contrast:: [[Microservices]]

## Related concepts
- [[Microservices]] — An app split into many small, independent services that talk over a network.
- [[Architecture]]

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
