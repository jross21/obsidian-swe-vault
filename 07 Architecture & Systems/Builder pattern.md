---
title: "Builder pattern"
aliases: []
tags: ["architecture/design-patterns", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Design patterns"
status: new
level: intermediate
---

# Builder pattern

> [!abstract] In a nutshell
> Constructing a complex object step by step, separating construction from its representation.

## What it is
The builder pattern is a way to create a complicated object piece by piece, instead of cramming everything into one giant constructor with a dozen arguments. You use a separate "builder" object, set the parts you care about one at a time, and then ask it to hand you the finished result.

This is especially handy when an object has many optional fields. Rather than calling something like `new Pizza(true, false, true, false, "thin", 12)` and trying to remember which `true` means what, you call clear, named steps: add cheese, add mushrooms, set the size. You only call the steps you actually need, and the meaning of each step is obvious.

Think of ordering a custom sandwich. You don't get one fixed sandwich; you tell the maker each thing you want, step by step: bread, then protein, then toppings, then sauce. At the end you say "that's it," and they hand over exactly the sandwich you described.

> [!tip] Why it matters
> - It tames constructors that have too many parameters, especially many optional ones.
> - The named steps make object creation readable and self-documenting.
> - It's great for building [[Immutability|immutable]] objects cleanly, all fields set before the object exists.
> - The same building steps can produce different variations of an object.

## Example
A fluent builder constructs a pizza using clear, chainable steps.

```java
Pizza pizza = new Pizza.Builder()
    .size("large")
    .addCheese()
    .addMushrooms()
    .build();   // returns the finished, ready-to-use Pizza
```

Compare that to a constructor full of true/false flags; the builder reads like a sentence and you skip what you don't need.

## Diagram
```mermaid
sequenceDiagram
    participant Client
    participant Builder
    participant Product
    Client->>Builder: size("large")
    Client->>Builder: addCheese()
    Client->>Builder: addMushrooms()
    Client->>Builder: build()
    Builder->>Product: create finished object
    Builder-->>Client: return Product
```

> [!warning] Common pitfalls
> - Using a builder for simple objects where a plain constructor is clearer.
> - Forgetting to call `build()`, leaving you with an unfinished builder instead of the object.
> - Letting the builder allow invalid combinations because validation only happens at the end.
> - Confusing it with the [[Factory pattern]]; a factory chooses what to make, a builder assembles one thing step by step.

## Review
What problem does the builder pattern solve?::Creating objects with many (often optional) fields without a giant, hard-to-read constructor. #flashcard
What method typically returns the finished object?::A build() method, called after the desired steps are set. #flashcard
How does a builder differ from a factory?::A factory decides which object to create; a builder assembles a single complex object step by step. #flashcard

## Related concepts
- [[Factory pattern]] — another creational pattern, but it chooses which object to make
- [[Immutability]] — builders are a clean way to create immutable objects
- [[Design pattern]] — the family of reusable solutions this belongs to
- Fluent interface — the method-chaining style builders often use
- Constructor — what a builder replaces when there are too many parameters

> [!info]- Learn more
> - [Builder (Refactoring Guru)](https://refactoring.guru/design-patterns/builder)
> - [Builder Design Pattern (GeeksforGeeks)](https://www.geeksforgeeks.org/system-design/builder-design-pattern/)
> - [Java Builder Pattern (HowToDoInJava)](https://howtodoinjava.com/design-patterns/creational/builder-pattern-in-java/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
