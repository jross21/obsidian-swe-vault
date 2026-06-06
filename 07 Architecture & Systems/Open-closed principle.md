---
title: "Open-closed principle"
aliases: []
tags: ["architecture/principles", "type/concept"]
category: "Architecture & Systems"
sub-category: "Principles"
status: new
level: intermediate
---

# Open-closed principle

> [!abstract] In a nutshell
> Software should be open to extension but closed to modification.

## What it is
The Open-Closed Principle (OCP) — the "O" in [[SOLID]] — says you should be able to add new behavior to a piece of software without editing the existing, already-tested code. "Open for extension" means you can plug in new capabilities; "closed for modification" means you do so without reopening and rewriting the code that already works.

Why bother? Every time you edit working code, you risk introducing a bug into something that was fine yesterday. If instead you design so new features arrive as new code (a new class implementing a shared interface, for example), the old code stays untouched and stays trustworthy.

Imagine a power strip with universal sockets. When you buy a new appliance, you don't rewire the strip — you just plug the appliance in. The strip is "closed" (you never open it up) but "open" (it happily accepts new devices). OCP asks you to design code with sockets like that.

> [!tip] Why it matters
> - Reduces the risk of breaking working features when adding new ones.
> - Lets teams add capabilities by writing new code rather than editing shared code.
> - Encourages interfaces and polymorphism, which lower coupling.
> - Makes a codebase scale to new requirements more gracefully.

## Example
```java
// Closed-for-modification: this never changes when shapes are added
interface Shape { double area(); }

class Circle implements Shape { public double area() { /* ... */ return 0; } }
class Square implements Shape { public double area() { /* ... */ return 0; } }

// Open-for-extension: add Triangle WITHOUT touching AreaCalculator
class Triangle implements Shape { public double area() { /* ... */ return 0; } }

class AreaCalculator {
    double total(Shape[] shapes) {
        double t = 0;
        for (Shape s : shapes) t += s.area();
        return t;
    }
}
```

Adding a new shape means writing a new class — `AreaCalculator` is never edited.

## Diagram
```mermaid
classDiagram
    class Shape {
        <<interface>>
        +area() double
    }
    Shape <|.. Circle
    Shape <|.. Square
    Shape <|.. Triangle
    AreaCalculator --> Shape : uses
```

> [!warning] Common pitfalls
> - Over-applying it: adding abstractions for variations that will never actually happen.
> - Using long if/else or switch chains on a "type" field — a classic OCP violation.
> - Editing a base class for every new case instead of extending via new subclasses.
> - Forgetting that OCP relies on good abstractions; a bad interface makes extension painful.

## Review
What does the Open-Closed Principle state?::Software entities should be open for extension but closed for modification. #flashcard
How do you typically achieve OCP?::By coding to interfaces or abstractions so new behavior is added as new implementations, not edits. #flashcard
Why is "closed for modification" valuable?::Not editing tested code avoids introducing bugs into features that already work. #flashcard

## Related concepts
- [[SOLID]] — OCP is the "O" of these five principles.
- [[Single responsibility principle]] — a companion SOLID principle.
- [[Liskov substitution principle]] — works with OCP to make substitution safe.
- [[Polymorphism]] — the mechanism that makes extension without modification possible.
- [[Interface]] — the abstraction that lets new implementations plug in.

> [!info]- Learn more
> - [Open–closed principle - Wikipedia](https://en.wikipedia.org/wiki/Open%E2%80%93closed_principle)
> - [Open-Closed Principle Explained - freeCodeCamp](https://www.freecodecamp.org/news/open-closed-principle-solid-architecture-concept-explained/)
> - [The Open/Closed Principle with Code Examples - Stackify](https://stackify.com/solid-design-open-closed-principle/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
