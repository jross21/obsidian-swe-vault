---
title: "Class"
aliases: []
tags: ["core-concepts/oop", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "OOP"
status: new
level: intermediate
---

# Class

> [!abstract] In a nutshell
> A blueprint that defines what data and behavior its objects will have.

## What it is
A class is a template that describes a kind of thing: what information it holds and what it can do. By itself a class does not do anything — it is the plan. When you actually create one specific thing from that plan, you get an [[Object]].

Think of a cookie cutter. The cutter is the class: it defines the shape every cookie will have. Each cookie you stamp out is an object — a real, separate thing made from the same template, but with its own dough, its own sprinkles, its own existence. You can make a hundred cookies from one cutter.

So a `Dog` class might say "every dog has a name and a breed, and can bark()." From that one class you can create many dog objects, each with its own name, all sharing the same defined behavior.

> [!tip] Why it matters
> - It lets you create many similar objects from one template, with no copy-paste.
> - It keeps a single source of truth: change the class and every object made from it follows the new rules.
> - It is a foundation of [[Object-oriented programming]] and pairs with [[Inheritance]] to share logic between related classes.

## Example
```python
class Dog:
    def __init__(self, name):
        self.name = name
    def bark(self):
        print(f"{self.name} says woof")

rex = Dog("Rex")   # an object made from the class
rex.bark()         # "Rex says woof"
```
The class defines the shape once; `rex` is one real object built from it.

## Diagram
```mermaid
flowchart LR
    C[Dog class<br/>blueprint] -->|instantiate| O1[rex object<br/>name Rex]
    C -->|instantiate| O2[fido object<br/>name Fido]
    C -->|instantiate| O3[max object<br/>name Max]
```

> [!warning] Common pitfalls
> - Confusing the class (the blueprint) with the [[Object]] (a real instance made from it).
> - Putting actual data directly in the class when it belongs to individual objects, so all objects accidentally share one value.
> - Making one giant class that does everything, instead of several focused classes.

## Review
What is the relationship between a class and an object?::A class is the blueprint/template; an object is a specific real thing created from it. #flashcard
<!--SR:!2026-06-08,3,250-->
Why does a class keep a single source of truth?::Change the class once and every object made from it follows the new rules. #flashcard
What goes wrong if you put actual data directly in the class instead of in objects?::All objects accidentally share one value instead of each having their own. #flashcard

> [!info]- Learn more
> - [Classes and Objects in Java - GeeksforGeeks](https://www.geeksforgeeks.org/java/classes-objects-java/)
> - [Classes (OOP) - Brilliant](https://brilliant.org/wiki/classes-oop/)

## Related concepts
- [[Object]] — A bundle of related data (properties) and behavior (methods) treated as one thing.
- [[Inheritance]] — A class can reuse and extend the data/behavior of another class.
- [[Object-oriented programming]] — Organizing code around objects that combine data and behavior.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
