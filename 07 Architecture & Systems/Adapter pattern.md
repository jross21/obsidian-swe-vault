---
title: "Adapter pattern"
aliases: []
tags: ["architecture/design-patterns", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Design patterns"
status: new
level: intermediate
---

# Adapter pattern

> [!abstract] In a nutshell
> Translating one interface into another so incompatible classes can work together.

## What it is
The adapter pattern lets two pieces of code that weren't designed to fit together work as if they were. You write a small middleman, the adapter, that takes the interface your code expects and translates it into the interface the other class actually offers.

Your code keeps calling the methods it knows. The adapter receives those calls and quietly converts them into whatever the wrapped class understands, passing data and results back and forth in the right shape. Neither side has to change; the adapter absorbs the mismatch in the middle.

Think of a travel power adapter. Your laptop plug is one shape, the foreign wall socket is another, and they simply don't fit. The adapter sits between them: your plug goes in one end, the wall shape comes out the other, and electricity flows as if they were always compatible.

> [!tip] Why it matters
> - It lets you reuse existing or third-party classes that don't match your code's expected interface.
> - You avoid rewriting either side; the adapter handles the translation.
> - It's perfect for integrating legacy systems or external libraries into a clean codebase.
> - It keeps the mismatch isolated in one small place instead of scattered everywhere.

## Example
Your app expects a `print()` method, but a legacy class only offers `printDocument()`. An adapter bridges them.

```java
class PrinterAdapter implements Printer {   // interface your code expects
    private LegacyPrinter legacy = new LegacyPrinter();

    public void print(String text) {
        legacy.printDocument(text);   // translate the call
    }
}
```

Your code calls `print()`; the adapter forwards it to the legacy `printDocument()`.

## Diagram
```mermaid
classDiagram
    class Client
    class Target {
        +print()
    }
    class Adapter {
        +print()
    }
    class LegacyPrinter {
        +printDocument()
    }
    Client --> Target
    Target <|.. Adapter
    Adapter --> LegacyPrinter
```

> [!warning] Common pitfalls
> - Confusing it with the [[Facade pattern]]; an adapter converts an interface, a facade simplifies a whole subsystem.
> - Stuffing extra behavior into the adapter; it should translate, not add new features.
> - Building chains of adapters on adapters, which signals a deeper design problem.
> - Forgetting that an adapter can't fix fundamentally missing functionality, only reshape what exists.

## Review
What does an adapter translate between?::The interface your code expects and the different interface an existing class actually provides. #flashcard
When is the adapter pattern especially useful?::When integrating legacy code or third-party libraries that don't match your expected interface. #flashcard
How does an adapter differ from a decorator?::An adapter changes an interface to make things compatible; a decorator keeps the interface but adds behavior. #flashcard

## Related concepts
- [[Facade pattern]] — simplifies a subsystem rather than converting an interface
- [[Decorator pattern]] — keeps the same interface while adding behavior
- [[Interface]] — the contract an adapter translates between
- Wrapper — the general idea of one object enclosing another
- [[Design pattern]] — the family of reusable solutions this belongs to

> [!info]- Learn more
> - [Adapter (Refactoring Guru)](https://refactoring.guru/design-patterns/adapter)
> - [Adapter pattern (Wikipedia)](https://en.wikipedia.org/wiki/Adapter_pattern)
> - [Adapter Design Pattern (GeeksforGeeks)](https://www.geeksforgeeks.org/system-design/adapter-pattern/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
