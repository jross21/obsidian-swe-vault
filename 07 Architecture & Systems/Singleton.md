---
title: "Singleton"
aliases: []
tags: ["architecture/design-patterns", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Design patterns"
status: new
level: intermediate
---

# Singleton

> [!abstract] In a nutshell
> A pattern that ensures a class has only one shared instance across the whole program.

## What it is
A singleton is a [[Design pattern]] for when you want exactly one of something in your whole program — and you want everyone to share that same one. Instead of letting code create new copies freely, the singleton hands back the same single instance every time it is asked.

It works by hiding the normal way of creating objects (making the constructor private) and offering a single access method instead. The first time you ask, it creates the object and stashes it away; every time after that, it just returns the stored one. So no matter where in the code you ask, you get the identical object.

Think of the manager on duty at a shop. There is only one at a time, and any staff member who needs a decision goes to that same manager. You don't spin up a fresh manager for every question — you all share the one in charge.

> [!tip] Why it matters
> - Useful for things there should only ever be one of: a config holder, a logger, a connection pool, a cache.
> - Gives a single global access point, so different parts of the app coordinate through the same object.
> - Saves resources when creating the object is expensive and one is enough.

## Example
A simple singleton in Python:

```python
class Config:
    _instance = None

    @classmethod
    def get(cls):
        if cls._instance is None:
            cls._instance = cls()   # create once
        return cls._instance        # reuse forever

a = Config.get()
b = Config.get()
print(a is b)   # True - same object
```

`a` and `b` are literally the same instance.

## Diagram
```mermaid
flowchart TD
    A[Code asks for instance] --> B{Already created?}
    B -- No --> C[Create the one instance]
    C --> D[Store it]
    B -- Yes --> D
    D --> E[Return the same instance]
```

> [!warning] Common pitfalls
> - It is essentially a global variable in disguise — overuse creates hidden, tangled dependencies.
> - Hard to unit test: the shared state leaks between tests unless you reset it.
> - Not thread-safe by default — two threads can each create an instance at once (a Race condition).
> - People reach for it out of habit; often passing the object in explicitly ([[Dependency injection]]) is cleaner.

## Review
What does the singleton pattern guarantee?::That a class has only one instance, shared through a single global access point. #flashcard
How does a singleton stop extra instances being created?::It makes the constructor private and only hands out the one stored instance. #flashcard
Name one common criticism of singletons.::They act like global state, making code harder to test and reason about. #flashcard

## Related concepts
- [[Design pattern]] — the family singleton belongs to.
- [[Dependency injection]] — a common alternative that avoids global state.
- Race condition — the threading bug a naive singleton can hit.
- Global variable — what a singleton effectively becomes.
- [[Encapsulation]] — singletons rely on hiding the constructor.

> [!info]- Learn more
> - [Singleton | Refactoring.Guru](https://refactoring.guru/design-patterns/singleton)
> - [Singleton Method Design Pattern - GeeksforGeeks](https://www.geeksforgeeks.org/system-design/singleton-design-pattern/)
> - [Singleton pattern - Wikipedia](https://en.wikipedia.org/wiki/Singleton_pattern)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
