---
title: "Software architecture"
aliases: ["Architecture"]
tags: ["architecture/concept", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Concept"
status: new
level: intermediate
---

# Software architecture

> [!abstract] In a nutshell
> The high-level structure of a system: its major parts and how they fit together.

## What it is
Software architecture is the big-picture design of a software system — the major pieces it's made of, what each piece is responsible for, and how they communicate. It's about the decisions that are hard to change later, like whether you build one big app or many small services, where data lives, and how parts talk to each other.

It deliberately stays high-level. Architecture isn't about the exact lines of code inside a function; it's about the shape of the whole thing. A useful contrast is a [[Design pattern]], which solves a smaller, repeatable problem *within* the code — architecture is the layout of the entire building, patterns are the well-tested ways to frame individual rooms.

Think of designing a house. The architecture is the floor plan: how many floors, where the kitchen and bathrooms go, how the plumbing and wiring run. You decide these things early because moving a load-bearing wall later is painful and expensive. Software architecture is that floor plan for a system.

> [!tip] Why it matters
> - Good architecture makes a system easier to scale, maintain, and change as needs grow.
> - Early structural choices are the hardest and most costly to reverse, so getting them roughly right pays off for years.
> - It gives the whole team a shared mental map of how everything fits together.
> - It shapes how well the system handles more users, more features, and more developers.

## Example
A team deciding the overall shape of an app picks between a [[Monolith]] (one unified codebase) and [[Microservices]] (many small, independent services). That single choice ripples through how they build, deploy, and scale everything afterward.

## Diagram
```mermaid
flowchart TD
    A[Software architecture] --> S[Major components]
    A --> C[How they communicate]
    A --> D[Where data lives]
    A --> Choice{Overall shape}
    Choice --> M[Monolith]
    Choice --> MS[Microservices]
```

> [!warning] Common pitfalls
> - Over-engineering up front: designing for millions of users before you have ten.
> - Treating architecture as a one-time document instead of something that evolves with the system.
> - Copying a big company's complex architecture without their scale or problems.
> - Ignoring it entirely until the codebase becomes a tangled mess that's painful to change.

## Review
How does software architecture differ from a design pattern?::Architecture is the high-level layout of the whole system (its major parts and how they fit), while a design pattern solves a smaller, repeatable problem within the code. #flashcard
Why is it worth getting architecture roughly right early?::Early structural choices are the hardest and most costly to reverse, so good ones pay off for years. #flashcard
What is the over-engineering pitfall in architecture?::Designing for millions of users before you have ten, or copying a big company's complex architecture without their scale or problems. #flashcard

> [!info]- Learn more
> - [Software Architecture vs Design (Lucidchart Blog)](https://www.lucidchart.com/blog/software-architecture-vs-design)
> - [List of software architecture styles and patterns - Wikipedia](https://en.wikipedia.org/wiki/List_of_software_architecture_styles_and_patterns)

## Related concepts
- [[Monolith]] — An application built and deployed as one single, unified codebase.
- [[Microservices]] — An app split into many small, independent services that talk over a network.
- [[Design pattern]] — A proven, reusable solution to a common software design problem.

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
