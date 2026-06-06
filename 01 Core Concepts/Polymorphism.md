---
title: "Polymorphism"
aliases: []
tags: ["core-concepts/oop", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "OOP"
status: new
level: intermediate
---

# Polymorphism

> [!abstract] In a nutshell
> The ability for different classes to be used through the same interface.

## What it is
Polymorphism is a fancy word for a simple idea: many different things can respond to the same command, each in its own way. You ask for an action, and whatever object you're holding figures out the right way to do it. The word literally means "many shapes."

Imagine a remote control with a "play" button. Press it for a music player and it plays a song; press it for a video app and it plays a movie. The button is the same, but each device knows how to "play" in its own way. You don't need a different button for every device.

In code, this means you can write one piece of logic that works with many [[Class|classes]], as long as they all understand the same [[Method|method]] name. A circle and a square can both answer to `area()`, even though the math inside each is different. This often works through [[Inheritance]] or a shared [[Interface]], and it's a pillar of [[Object-oriented programming]].

> [!tip] Why it matters
> - Lets one piece of code work with many types, so you avoid long chains of "if it's this, do that" special-casing.
> - Makes adding new types easy: write a new class that follows the shared interface and existing code just works with it.
> - Keeps code cleaner and more flexible, since callers don't need to know the exact type they're dealing with.

## Example
```python
class Circle:
    def area(self): return 3.14 * self.r ** 2

class Square:
    def area(self): return self.side ** 2

for shape in [Circle(), Square()]:
    print(shape.area())   # same call, different behavior each time
```
The loop calls `area()` without caring which shape it has; each class responds in its own way.

## Diagram
```mermaid
flowchart TD
    Call[Call area on shape] --> Circle[Circle<br/>pi times r squared]
    Call --> Square[Square<br/>side times side]
    Circle --> Result[Area returned]
    Square --> Result
```

> [!warning] Common pitfalls
> - Expecting it to work when classes don't actually share the same method names or [[Interface]].
> - Confusing polymorphism with [[Inheritance]]; inheritance is one way to enable it, but not the only way.
> - Overusing it and creating layers of indirection that make code harder to follow than a simple direct call.

## Review
What does polymorphism let you do with different classes?::Use them through the same interface, with each class responding to a shared method name in its own way. #flashcard
How is polymorphism related to inheritance?::Inheritance is one way to enable polymorphism, but not the only way; a shared interface also works. #flashcard
Why does polymorphism reduce "if it's this type, do that" special-casing?::One piece of code can work with many types as long as they share the same method, so callers don't need to know the exact type. #flashcard

> [!info]- Learn more
> - [Polymorphism (computer science) - Wikipedia](https://en.wikipedia.org/wiki/Polymorphism_(computer_science))
> - [Polymorphism in Java - GeeksforGeeks](https://www.geeksforgeeks.org/java/polymorphism-in-java/)
> - [Polymorphism - C# | Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/object-oriented/polymorphism)

## Related concepts
- [[Inheritance]] — A class can reuse and extend the data/behavior of another class.
- [[Interface]]
- [[Object-oriented programming]] — Organizing code around objects that combine data and behavior.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
