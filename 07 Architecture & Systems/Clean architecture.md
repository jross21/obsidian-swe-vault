---
title: "Clean architecture"
aliases: []
tags: ["architecture/architecture-styles", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Architecture styles"
status: new
level: advanced
---

# Clean architecture

> [!abstract] In a nutshell
> An architecture that keeps business rules at the center, independent of frameworks, UI, and databases.

## What it is
Clean architecture is a way of organizing code into concentric rings. The innermost rings hold the things that make your business special: the core rules and use cases of your app. The outer rings hold the replaceable details: the web framework, the database, the user interface, third-party services.

The one rule that holds it all together is the **Dependency Rule**: source code dependencies may only point *inward*. The inner business logic knows nothing about the database or the web. The outer layers depend on the inner ones, never the other way around.

Think of it like a company's mission versus its office building. The mission (the business rules) is the heart of the organization. The building, the desks, the brand of computers (the framework and database) are just tools you can swap out without changing what the company is actually about. Clean architecture keeps the "mission" code from ever depending on the "office furniture" code.

> [!tip] Why it matters
> - You can swap the database, web framework, or UI without rewriting your core logic.
> - Business rules can be tested in isolation, with no UI, server, or database running.
> - New developers can understand *what the app does* before learning *which tools it uses*.
> - It resists "framework lock-in," where your code becomes so tangled with a library you can never leave it.

## Example
A typical layout of the rings, from inside out:

```text
Entities        -> core business objects and rules (e.g. an Order)
Use Cases       -> application-specific actions (e.g. PlaceOrder)
Interface Adapters -> controllers, presenters, gateways
Frameworks & Drivers -> web, database, devices, external APIs
```

`PlaceOrder` calls a `SaveOrder` interface it *defines itself*; the database adapter implements that interface. So the database depends on the use case, not the reverse.

## Diagram
```mermaid
flowchart TD
    Frameworks["Frameworks and Drivers - Web, DB, UI"] --> Adapters["Interface Adapters - Controllers, Gateways"]
    Adapters --> UseCases["Use Cases - Application Rules"]
    UseCases --> Entities["Entities - Core Business Rules"]
```

> [!warning] Common pitfalls
> - Letting an entity import a database or framework type. That arrow points the wrong way and breaks the whole idea.
> - Over-engineering tiny apps. The ceremony of many layers can outweigh the benefit for a simple CRUD tool.
> - Confusing it with strict folder names; it is about *direction of dependencies*, not a specific folder template.
> - Leaking framework concepts (HTTP requests, ORM rows) deep into use cases instead of mapping them at the boundary.

## Review
What is the single overriding rule of clean architecture?::The Dependency Rule: source code dependencies point only inward, toward business logic. #flashcard
Why can business rules be tested without a database?::Because they never depend on it; the database depends on interfaces the core defines. #flashcard
What lives in the innermost ring?::Entities, the core enterprise-wide business rules. #flashcard

## Related concepts
- [[Hexagonal architecture]] — a closely related "ports and adapters" take on the same idea.
- [[Layered architecture]] — an older layering style clean architecture refines.
- [[Dependency injection]] — the mechanism that wires outer details into inner code.
- [[Separation of concerns]] — the principle each ring embodies.
- [[Domain-driven design]] — often paired with clean architecture for modeling the core.

> [!info]- Learn more
> - [The Clean Architecture — Uncle Bob (Clean Coder Blog)](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
> - [The Clean Architecture Dependency Rule — InformIT](https://www.informit.com/articles/article.aspx?p=2832399)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
