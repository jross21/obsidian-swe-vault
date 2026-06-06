---
title: "Inheritance"
aliases: []
tags: ["core-concepts/oop", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "OOP"
status: new
level: intermediate
---

# Inheritance

> [!abstract] In a nutshell
> A class can reuse and extend the data/behavior of another class.

## What it is
Inheritance lets one [[Class]] build on top of another. The new class (the "child") automatically gets all the properties and methods of the existing class (the "parent"), and can then add its own or tweak what it inherited. You write the shared parts once in the parent and reuse them everywhere.

Think of a family recipe. Grandma's basic bread recipe is the parent. Your "cinnamon bread" recipe inherits every step of the basic bread, then adds cinnamon and sugar. You did not rewrite the whole thing — you started from the base and extended it.

In code, you might have an `Animal` class with a `name` and an `eat()` method, then a `Cat` class that inherits all of that and adds a `meow()` method. Every cat is still an animal and can do everything an animal can, plus a little extra.

> [!tip] Why it matters
> - It avoids duplication by sharing common logic between related classes.
> - It makes a family of related types easier to maintain: fix the parent once and every child benefits.
> - It sets up [[Polymorphism]], where different child classes can be used through the same shared interface.

## Example
```python
class Animal:
    def eat(self):
        print("eating")

class Cat(Animal):   # Cat inherits from Animal
    def meow(self):
        print("meow")

c = Cat()
c.eat()    # inherited from Animal
c.meow()   # added by Cat
```
`Cat` gets `eat()` for free from `Animal` and adds its own `meow()`.

## Diagram
```mermaid
classDiagram
    Animal <|-- Cat
    class Animal {
        +name
        +eat()
    }
    class Cat {
        +meow()
    }
```

> [!warning] Common pitfalls
> - Overusing inheritance for things that are not truly "a kind of" the parent, creating tangled hierarchies.
> - Building deep chains of classes that become hard to follow and easy to break.
> - Forgetting that changing the parent class quietly affects every child that inherits from it.

## Review
What does a child class automatically get from its parent class?::All of the parent's properties and methods, which it can then extend or tweak. #flashcard
How does inheritance reduce duplication?::Shared logic is written once in the parent and reused by every child class. #flashcard
What is a common pitfall when overusing inheritance?::Using it for things that are not truly "a kind of" the parent, creating tangled or deep hierarchies. #flashcard

> [!info]- Learn more
> - [Inheritance (object-oriented programming) - Wikipedia](https://en.wikipedia.org/wiki/Inheritance_(object-oriented_programming))
> - [What is Inheritance in OOP? - Codecademy](https://www.codecademy.com/resources/blog/what-is-inheritance)

## Related concepts
- [[Class]] — A blueprint that defines what data and behavior its objects will have.
- [[Polymorphism]] — The ability for different classes to be used through the same interface.
- [[Object-oriented programming]] — Organizing code around objects that combine data and behavior.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
