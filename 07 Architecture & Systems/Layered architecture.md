---
title: "Layered architecture"
aliases: []
tags: ["architecture/architecture-styles", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Architecture styles"
status: new
level: intermediate
---

# Layered architecture

> [!abstract] In a nutshell
> Organizing code into stacked layers (presentation, business, data) that each talk only to the one below.

## What it is
Layered architecture (also called n-tier architecture) splits an application into horizontal slices, each with one job. A classic version has three layers: the **presentation layer** (the UI and how users interact), the **business layer** (the rules and logic), and the **data layer** (reading and writing to storage). Each layer talks only to the layer directly beneath it.

The benefit is a clear separation of concerns. The UI doesn't write SQL, the database code doesn't know about buttons, and the business rules sit cleanly in the middle. If you need to change how data is stored, you ideally only touch the data layer.

Think of a restaurant. The waiter (presentation) takes your order and brings your food but never cooks. The kitchen (business logic) decides how to prepare the dish. The pantry and fridge (data layer) just store ingredients. Each role passes requests down the line and results back up; the waiter never rummages in the fridge.

> [!tip] Why it matters
> - It is the default, easy-to-understand structure for most business applications.
> - Separation of concerns makes each layer easier to test and maintain.
> - Teams can specialize: front-end devs on presentation, others on data access.
> - Swapping one layer's technology has limited blast radius if boundaries are respected.

## Example
A request flows top to bottom and the response flows back up:

```text
Presentation:  OrderController.placeOrder(request)
                 |
Business:        OrderService.place(order)   <- applies rules
                 |
Data:            OrderRepository.save(order)  <- writes to DB
```

The controller never calls the repository directly; it goes through the service.

## Diagram
```mermaid
flowchart TD
    P["Presentation Layer - UI"] --> B["Business Layer - Logic and Rules"]
    B --> D["Data Layer - Storage Access"]
    D --> DB[("Database")]
```

> [!warning] Common pitfalls
> - "Layer skipping," where the presentation layer reaches straight into the data layer, breaking the structure.
> - The "anemic" middle, where the business layer just passes calls through and holds no real logic.
> - Performance hits from too many thin layers each forwarding the same call.
> - Confusing logical *layers* with physical *tiers*; layers are code organization, tiers are deployment machines.

## Review
What are the three classic layers?::Presentation (UI), business (logic), and data (storage access). #flashcard
What rule do layers follow about communication?::Each layer talks only to the layer directly below it. #flashcard
What is the difference between a layer and a tier?::A layer is logical code organization; a tier is a separate physical or deployment unit. #flashcard

## Related concepts
- [[Clean architecture]] — a refinement that inverts dependencies inward.
- [[Hexagonal architecture]] — an alternative to rigid top-down layering.
- [[Separation of concerns]] — the core principle layers enforce.
- Three-tier architecture — the most common form of layered design.
- Monolithic architecture — layering is common within a monolith.

> [!info]- Learn more
> - [Multitier architecture — Wikipedia](https://en.wikipedia.org/wiki/Multitier_architecture)
> - [Layered Architecture — Software Architecture Patterns (O'Reilly)](https://www.oreilly.com/library/view/software-architecture-patterns/9781491971437/ch01.html)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
