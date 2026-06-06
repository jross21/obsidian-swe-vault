---
title: "Decorator pattern"
aliases: []
tags: ["architecture/design-patterns", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Design patterns"
status: new
level: intermediate
---

# Decorator pattern

> [!abstract] In a nutshell
> Wrapping an object to add behavior dynamically without changing its class.

## What it is
The decorator pattern lets you add new behavior to an object by wrapping it inside another object that shares the same interface. The wrapper, called a decorator, holds the original inside it. When you call a method, the decorator can do something extra before or after passing the call along to the original.

Because the decorator has the same shape as what it wraps, the rest of your code can't tell the difference; it just sees "something I can use normally." And since you can wrap a wrapper, you can stack behaviors as many layers deep as you like, mixing and matching at runtime instead of creating a new subclass for every combination.

Think of a plain coffee. Add milk, and it's still coffee, just with a milk layer. Add sugar on top of that, still coffee, now with milk and sugar. You never invented a "MilkSugarCoffee" class; you just kept wrapping the original drink with new ingredients, each adding its own bit of flavor and cost.

> [!tip] Why it matters
> - It adds features without modifying the original class, which keeps existing code safe and untouched.
> - You can combine behaviors freely at runtime instead of exploding into dozens of subclasses.
> - It favors Composition over inheritance, wrapping objects rather than building deep class hierarchies.
> - It follows the [[Open-closed principle|Open–closed principle]]: open for extension, closed for modification.

## Example
A data stream in Java is decorated to add buffering and compression, each layer wrapping the last.

```java
OutputStream out =
    new GZIPOutputStream(          // compresses
        new BufferedOutputStream(  // buffers
            new FileOutputStream("data.txt")  // writes to disk
        )
    );
out.write(data);  // flows through: buffer -> compress -> file
```

Each wrapper adds one behavior; the innermost stream still just writes bytes.

## Diagram
```mermaid
classDiagram
    class Component {
        +operation()
    }
    class ConcreteComponent {
        +operation()
    }
    class Decorator {
        -wrapped: Component
        +operation()
    }
    Component <|.. ConcreteComponent
    Component <|.. Decorator
    Decorator o-- Component
```

> [!warning] Common pitfalls
> - Confusing it with Inheritance (OOP); decorators wrap at runtime, subclasses are fixed at compile time.
> - Stacking so many layers that debugging becomes hard to follow.
> - Forgetting the decorator must implement the same interface, or callers will break.
> - Mixing it up with Python's `@decorator` syntax, which is a related-but-different language feature.

## Review
What does a decorator wrap, and why does it match the original's interface?::It wraps another object of the same interface so callers can't tell the difference and behaviors can stack. #flashcard
Why use a decorator instead of subclassing?::To add and combine behaviors at runtime without creating a new subclass for every combination. #flashcard
Which design principle does the decorator pattern support?::The open–closed principle: open for extension, closed for modification. #flashcard

## Related concepts
- Composition over inheritance — the core idea decorators rely on
- [[Open-closed principle|Open–closed principle]] — the principle decorators help you follow
- [[Adapter pattern]] — also wraps an object, but changes the interface
- [[Facade pattern]] — wraps complexity behind a simpler interface
- Inheritance (OOP) — the alternative decorators avoid

> [!info]- Learn more
> - [Decorator (Refactoring Guru)](https://refactoring.guru/design-patterns/decorator)
> - [Decorator Design Pattern (GeeksforGeeks)](https://www.geeksforgeeks.org/system-design/decorator-pattern/)
> - [The Decorator Pattern (Python Patterns Guide)](https://python-patterns.guide/gang-of-four/decorator-pattern/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
