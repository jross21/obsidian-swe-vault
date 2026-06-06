---
title: "SOLID"
aliases: []
tags: ["architecture/principles", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Principles"
status: new
level: intermediate
---

# SOLID

> [!abstract] In a nutshell
> A memorable set of five object-oriented design principles for writing maintainable, flexible code.

## What it is
SOLID is an acronym for five guidelines that help you organize object-oriented code so it's easier to understand, change, and test. Each letter stands for one principle, all popularized by Robert C. Martin (often called "Uncle Bob"). They aren't rigid laws — they're rules of thumb that nudge your design toward loose coupling and small, focused pieces.

The five principles are: Single Responsibility (one job per class), Open-Closed (extend without editing existing code), Liskov Substitution (subtypes must behave like their parents), Interface Segregation (many small interfaces over one big one), and Dependency Inversion (depend on abstractions, not concrete details).

Think of SOLID like the rules of good kitchen organization. Each tool has one purpose, you can add new gadgets without rebuilding the cupboards, any whisk works where a whisk is expected, drawers are sorted by task instead of one giant junk drawer, and the recipes refer to "a mixer" rather than one exact brand. Follow these and the kitchen stays workable as it grows.

> [!tip] Why it matters
> - **Maintainability:** smaller, focused classes are easier to read and fix.
> - **Flexibility:** new requirements often mean adding code, not rewriting it.
> - **Testability:** loosely coupled parts can be tested in isolation.
> - **Shared vocabulary:** "that violates SRP" is a quick way for teams to discuss design.

## Example
Each letter maps to one principle:

```text
S - Single Responsibility : a class has one reason to change
O - Open-Closed           : open to extension, closed to modification
L - Liskov Substitution   : subtypes work wherever the base type does
I - Interface Segregation : prefer small, specific interfaces
D - Dependency Inversion  : depend on abstractions, not concretions
```

A class that parses a file, validates it, and emails a report breaks SRP — it has three reasons to change. Splitting it into three classes is the SOLID fix.

## Diagram
```mermaid
flowchart LR
    SOLID --> S[Single Responsibility]
    SOLID --> O[Open-Closed]
    SOLID --> L[Liskov Substitution]
    SOLID --> I[Interface Segregation]
    SOLID --> D[Dependency Inversion]
```

> [!warning] Common pitfalls
> - Treating SOLID as hard rules and over-engineering simple code with needless abstractions.
> - Applying every principle everywhere; sometimes a small, direct class is the right call.
> - Confusing Single Responsibility with "one method per class" — it's about one reason to change.
> - Forgetting these are object-oriented heuristics; other paradigms have different idioms.

## Review
What does the SOLID acronym stand for?::Single Responsibility, Open-Closed, Liskov Substitution, Interface Segregation, and Dependency Inversion. #flashcard
Who popularized the SOLID principles?::Robert C. Martin, also known as "Uncle Bob." #flashcard
What is the overall goal of following SOLID?::To produce maintainable, flexible, and testable object-oriented code through loose coupling and focused classes. #flashcard

## Related concepts
- [[Single responsibility principle]] — the "S" in SOLID.
- [[Open-closed principle]] — the "O" in SOLID.
- [[Liskov substitution principle]] — the "L" in SOLID.
- [[Interface segregation principle]] — the "I" in SOLID.
- [[Dependency inversion principle]] — the "D" in SOLID.

> [!info]- Learn more
> - [SOLID - Wikipedia](https://en.wikipedia.org/wiki/SOLID)
> - [The SOLID Principles Explained in Plain English - freeCodeCamp](https://www.freecodecamp.org/news/solid-principles-explained-in-plain-english/)
> - [SOLID Design Principles Explained - DigitalOcean](https://www.digitalocean.com/community/conceptual-articles/s-o-l-i-d-the-first-five-principles-of-object-oriented-design)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
