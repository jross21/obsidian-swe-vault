---
title: "Object"
aliases: []
tags: ["core-concepts/oop", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "OOP"
status: new
level: intermediate
---

# Object

> [!abstract] In a nutshell
> A bundle of related data (properties) and behavior (methods) treated as one thing.

## What it is
An object packages together the information about something and the actions it can take, all under one name. The information is stored in properties (like a person's name and age), and the actions are stored in methods (like `login()` or `greet()`). You interact with the whole bundle as a single unit.

Think of a smartphone. It has properties (its color, its battery level, its phone number) and behaviors (it can call, it can take a photo). You do not deal with the screen and the camera and the battery as separate loose parts — you hold one phone that has both data and abilities. An object is that phone in code.

Objects are usually created from a [[Class]], which is the blueprint that says what properties and methods every object of that kind will have. The whole approach of building software out of objects is called [[Object-oriented programming]].

> [!tip] Why it matters
> - It models real-world entities in code in a way that feels natural — a user, an order, a car.
> - It keeps related data and behavior together instead of scattered, an idea called [[Encapsulation]].
> - It is the core idea of object-oriented programming, one of the most common ways software is structured.

## Example
```python
user = User(name="Ana")
user.login()          # calling a method on the object
print(user.name)      # reading a property of the object
```
The `user` object carries its own data (`name`) and its own behavior (`login`) together.

## Diagram
```mermaid
classDiagram
    class User {
        +name
        +age
        +login()
        +greet()
    }
    note for User "Properties hold data<br/>Methods hold behavior"
```

> [!warning] Common pitfalls
> - Confusing an object (a specific thing that exists) with its [[Class]] (the blueprint it was made from).
> - Cramming unrelated data and behavior into one object, which makes it hard to understand and reuse.
> - Forgetting that two objects from the same class are separate — changing one does not change the other.

## Review
What two things does an object bundle together?::Related data (properties) and behavior (methods), treated as one unit. #flashcard
How does an object differ from the class it was made from?::An object is a specific thing that exists; the class is the blueprint it was made from. #flashcard
Are two objects made from the same class connected?::No — they are separate, so changing one does not change the other. #flashcard

> [!info]- Learn more
> - [Object-oriented programming - Wikipedia](https://en.wikipedia.org/wiki/Object-oriented_programming)
> - [Object-oriented programming - MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Advanced_JavaScript_objects/Object-oriented_programming)

## Related concepts
- [[Class]] — A blueprint that defines what data and behavior its objects will have.
- [[Object-oriented programming]] — Organizing code around objects that combine data and behavior.
- [[Encapsulation]] — Bundling data with the methods that use it, and hiding internal details.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
