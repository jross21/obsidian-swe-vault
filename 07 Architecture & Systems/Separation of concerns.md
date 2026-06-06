---
title: "Separation of concerns"
aliases: []
tags: ["architecture/principles", "type/concept"]
category: "Architecture & Systems"
sub-category: "Principles"
status: new
level: intermediate
---

# Separation of concerns

> [!abstract] In a nutshell
> Splitting a program into distinct parts that each handle one aspect of the problem.

## What it is
Separation of concerns (SoC) is the idea that a program should be organized into distinct sections, where each section deals with one "concern" — one well-defined slice of the overall job. The classic example is keeping how data looks on screen separate from how data is stored separate from the rules that decide what happens. Each part minds its own business.

The term was coined by computer scientist Edsger Dijkstra in 1974. The benefit is that when concerns are kept apart, you can think about, change, and test one of them without disturbing the others. Mixing concerns together creates tangled code where touching one thing breaks something unrelated.

Think of a restaurant. The waiters take orders, the chefs cook, and the cashier handles money. Each role is a separate concern. If the chefs also had to ring up bills and seat guests, the kitchen would descend into chaos. Clear roles let each person focus and let you swap out one role without retraining everyone.

> [!tip] Why it matters
> - Makes code more modular, so parts can be understood and changed independently.
> - Reduces the ripple effect where one change breaks distant code.
> - Improves reuse — a self-contained part can be dropped into another project.
> - Underpins bigger ideas like the [[Single responsibility principle]] and layered architecture.

## Example
A web app split by concern:

```text
presentation layer  -> renders the UI, handles clicks
business logic layer -> decides what is allowed and what happens
data access layer    -> reads and writes the database
```

Want to switch from a web UI to a mobile app? Replace the presentation layer; the business and data layers stay untouched.

## Diagram
```mermaid
flowchart TD
    U[User] --> P[Presentation: UI]
    P --> B[Business logic: rules]
    B --> D[Data access: storage]
    D --> DB[(Database)]
```

> [!warning] Common pitfalls
> - Over-splitting: chopping code into so many tiny pieces that following the flow becomes hard.
> - Leaky boundaries, like putting business rules inside UI code or SQL inside a button handler.
> - Confusing "files in separate folders" with truly separated concerns — organization isn't the same as decoupling.

## Review
- What is separation of concerns?::Organizing a program so each part handles one distinct aspect of the problem. #flashcard
- Who coined the term?::Edsger Dijkstra, in his 1974 paper on the role of scientific thought. #flashcard

## Related concepts
- [[Single responsibility principle]] — the same idea applied to a single class or module.
- [[Cohesion]] — measures how well a module sticks to one concern.
- [[Coupling]] — measures how much separated parts still depend on each other.
- Modularity — the broader goal SoC helps achieve.

> [!info]- Learn more
> - [Separation of Concerns (SoC) — GeeksforGeeks](https://www.geeksforgeeks.org/software-engineering/separation-of-concerns-soc/)
> - [Separation of concerns — Wikipedia](https://en.wikipedia.org/wiki/Separation_of_concerns)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
