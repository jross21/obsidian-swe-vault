---
title: "Generics"
aliases: []
tags: ["core-concepts/language-and-types", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Language & types"
status: new
level: advanced
---

# Generics

> [!abstract] In a nutshell
> A way to write code that works with any type while keeping full type safety, like a `List<T>` that can hold strings, numbers, or anything else.

## What it is
Imagine you wrote a "box" that holds one item. You could write one `BoxOfString`, another `BoxOfInt`, another `BoxOfUser`, and so on, copying nearly identical code each time. That is wasteful and error-prone. **Generics** let you write the box once, leaving a placeholder for the type, and the compiler fills it in wherever you use it.

That placeholder is called a **type parameter**, usually written as `T`. A `List<T>` means "a list of some type `T`," and when you create a `List<String>`, the compiler treats it as a list that holds only strings. The big win is **type safety**: the compiler stops you from putting a number into a `List<String>` and catches the mistake before the program ever runs, instead of crashing later.

Think of a labeled storage tote. The tote design is the same regardless of contents, but once you slap a "Winter Clothes" label on one, everyone knows only winter clothes go in it. The generic is the tote design; `T` is the label you choose when you actually use it.

> [!tip] Why it matters
> - **Reuse without copy-paste:** one generic implementation works for every type.
> - **Type safety:** mistakes are caught at compile time instead of becoming runtime crashes.
> - **No casting clutter:** you get values back as the right type automatically, instead of manually casting and hoping.

## Example
```java
// One generic class works for any type T.
class Box<T> {
    private T value;
    public void set(T value) { this.value = value; }
    public T get() { return value; }
}

Box<String> nameBox = new Box<>();
nameBox.set("Ada");
String name = nameBox.get();   // no cast needed
// nameBox.set(42);            // compile error: caught before it can break
```
The same `Box` code safely serves strings, integers, or any other type without rewriting it.

## Diagram
```mermaid
flowchart LR
    G["Generic List of T"] --> A["List of String"]
    G --> B["List of Integer"]
    G --> C["List of User"]
    A --> S["Compiler blocks non-strings"]
```

> [!warning] Common pitfalls
> - Expecting type information to survive at runtime; some languages use **type erasure**, so `List<Integer>` and `List<String>` look identical once running.
> - Overusing generics until signatures become unreadable; sometimes a concrete type is clearer.
> - Confusing generics with inheritance; a `List<Dog>` is not automatically a `List<Animal>` even though a dog is an animal.

## Review
What problem do generics solve?::Writing reusable code that works with any type while keeping compile-time type safety. #flashcard
What is a type parameter?::A placeholder, often written T, that stands in for a real type chosen when the generic is used. #flashcard
What is type erasure?::A feature where generic type details are removed at runtime, so the type is only enforced at compile time. #flashcard

## Related concepts
- Type safety — the guarantee generics strengthen
- [[Polymorphism]] — the broader idea of one form working with many types
- [[Data type]] — what a type parameter ultimately stands for
- Collection — the most common place generics appear, like lists and maps
- [[Compiler]] — the tool that enforces generic type rules

> [!info]- Learn more
> - [Why Use Generics? (Oracle Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/generics/why.html)
> - [Generic types and methods - C# (Microsoft Learn)](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/generics)
> - [Generics in Java (GeeksforGeeks)](https://www.geeksforgeeks.org/java/generics-in-java/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
