---
title: "Factory pattern"
aliases: []
tags: ["architecture/design-patterns", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Design patterns"
status: new
level: intermediate
---

# Factory pattern

> [!abstract] In a nutshell
> A pattern where a dedicated function or class creates objects, hiding the messy details of how they're built.

## What it is
The factory pattern is a way of organizing code so that one special piece of code is in charge of making (or "manufacturing") objects for you. Instead of every part of your program saying "build me a brand new car engine, here are all the parts and the order to assemble them," they just ask the factory: "give me an engine." The factory figures out the rest.

This matters because creating an object often involves fiddly setup: choosing the right type, passing the right settings, wiring up other pieces. If that logic is copy-pasted everywhere, changing it later is a nightmare. The factory keeps all that knowledge in one place.

Think of ordering a coffee. You don't walk behind the counter, grind the beans, and steam the milk yourself. You tell the barista "a latte," and they hand you one. The barista is the factory: you say what you want, and the creation details stay hidden behind the counter.

> [!tip] Why it matters
> - Keeps object-creation logic in one place, so a change only happens once.
> - The rest of your code asks for *what* it wants, not *how* to build it, which keeps it simpler.
> - Makes it easy to add new types later without rewriting the code that uses them.
> - Helps with Loose coupling because callers don't depend on specific concrete classes.

## Example
```python
def shape_factory(kind):
    if kind == "circle":
        return Circle()
    if kind == "square":
        return Square()
    raise ValueError("Unknown shape")

# The caller never says "Circle()" directly:
shape = shape_factory("circle")
shape.draw()
```
The caller just asks for `"circle"`; the factory decides which class to build and hands it back.

## Diagram
```mermaid
flowchart LR
    Caller["Caller asks for a shape"] --> Factory["shape_factory"]
    Factory -->|kind is circle| Circle["Circle object"]
    Factory -->|kind is square| Square["Square object"]
    Circle --> Caller
    Square --> Caller
```

> [!warning] Common pitfalls
> - Over-using factories for objects that are trivial to create just adds indirection and noise.
> - A giant factory with a huge `if/else` chain can become its own maintenance headache.
> - People confuse the simple "factory" idea with the more formal Factory Method and Abstract Factory variants; they're related but not identical.

## Review
What problem does the factory pattern solve?::It centralizes object-creation logic so callers don't need to know how objects are built. #flashcard
What does a caller give a factory, and what does it get back?::It gives a request or type and gets back a ready-made object. #flashcard
Why does the factory pattern help with loose coupling?::Callers depend on the factory, not on specific concrete classes. #flashcard

## Related concepts
- [[Design pattern]] — the broader idea of reusable solutions to common problems
- [[Strategy pattern]] — another pattern that swaps behavior behind an interface
- [[Dependency injection]] — supplies dependencies from outside, often using factories
- Loose coupling — the design goal factories help achieve
- [[Abstraction]] — hiding details behind a simpler interface

> [!info]- Learn more
> - [Factory method pattern - Wikipedia](https://en.wikipedia.org/wiki/Factory_method_pattern)
> - [Factory Method - Refactoring Guru](https://refactoring.guru/design-patterns/factory-method)
> - [Factory Method Design Pattern - GeeksforGeeks](https://www.geeksforgeeks.org/system-design/factory-method-for-designing-pattern/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
