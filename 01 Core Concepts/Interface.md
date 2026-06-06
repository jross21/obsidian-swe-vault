---
title: "Interface"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Interface

> [!abstract] In a nutshell
> An interface is a contract that lists what a piece of code must be able to do, without saying how it does it.

## What it is
In programming, an interface defines a set of actions (method names and their inputs/outputs) that any class promising to "implement" it must provide. The interface says *what* must happen; the class decides *how*. It's a promise of capabilities, not the actual work.

This matters because it lets different parts of a system agree on a shared vocabulary. If many classes all implement the same interface, your code can treat them interchangeably, knowing they all respond to the same requests, even if each does so differently inside.

Think of a wall power socket. The socket is an interface: it guarantees a certain shape and voltage. A lamp, a laptop charger, and a phone charger all plug into the exact same socket. The socket doesn't care what's on the other end, and each device handles the electricity its own way. Swap one device for another and the wall socket still works the same.

> [!tip] Why it matters
> - **Interchangeability** — code written against an interface can swap one implementation for another without changes (a core enabler of [[Polymorphism]]).
> - **Decoupling** — callers depend on the contract, not the messy details, so internals can change freely.
> - **Testing** — you can supply a fake implementation of an interface to test code in isolation.

## Example
```java
// The contract: anything that can be drawn
interface Drawable {
    void draw();
}

// Two different classes honor the same contract
class Circle implements Drawable {
    public void draw() { System.out.println("Drawing a circle"); }
}
class Square implements Drawable {
    public void draw() { System.out.println("Drawing a square"); }
}
```
Code that holds a `Drawable` can call `draw()` without knowing or caring whether it's a circle or a square.

## Diagram
```mermaid
classDiagram
    class Drawable {
        <<interface>>
        +draw()
    }
    class Circle {
        +draw()
    }
    class Square {
        +draw()
    }
    Drawable <|.. Circle
    Drawable <|.. Square
```

> [!warning] Common pitfalls
> - Confusing an interface (the contract) with a [[Class]] (a full implementation) — interfaces usually have no working code inside.
> - Cramming too many unrelated methods into one interface; smaller, focused interfaces are easier to implement.
> - Forgetting that a class can implement *several* interfaces at once, combining behaviors.
> - The word "interface" also means a UI or an [[API]] in other contexts; here it specifically means the OOP contract.

## Review
What does an interface define?::The set of actions a class must provide (the "what"), without specifying how they work. #flashcard
Why are interfaces useful?::They let different implementations be swapped interchangeably and decouple callers from internal details. #flashcard
What is the analogy for an interface?::A wall power socket — a fixed contract that many different devices can plug into. #flashcard

## Related concepts
- [[Class]] — the full implementation that fulfills an interface's contract
- [[Polymorphism]] — treating different implementations uniformly through a shared interface
- [[Abstraction]] — hiding details behind a simple contract, which interfaces enable
- [[API]] — a broader contract between whole systems
- [[Encapsulation]] — keeping internals private while exposing a clean surface

> [!info]- Learn more
> - [What Is an Interface? (Oracle Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/concepts/interface.html)
> - [What does it mean to program to an interface? (DesignGurus)](https://www.designgurus.io/answers/detail/what-does-it-mean-to-program-to-an-interface)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
