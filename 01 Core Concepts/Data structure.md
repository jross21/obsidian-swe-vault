---
title: "Data structure"
aliases: []
tags: ["core-concepts/fundamentals", "type/concept", "topic/data"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Data structure

> [!abstract] In a nutshell
> A way of organizing data in memory so it can be used efficiently.

## What it is
A data structure is simply a chosen way to arrange information inside a program so the computer can find it and work with it quickly. The same set of values can be stored in many different shapes, and the shape you pick changes how easy it is to add, remove, search, or sort that data.

Think of a kitchen. You could throw every utensil into one giant drawer, or you could use a divided tray with a slot for forks, a slot for knives, and a slot for spoons. The utensils are identical either way, but the divided tray (the "structure") makes grabbing the right one almost instant. A pile in a drawer makes you rummage.

Common data structures include the [[Array]] (an ordered row of items), the [[Hash map]] (values looked up by a key), trees, and linked lists. Each one is good at certain jobs and clumsy at others.

> [!tip] Why it matters
> - The right structure makes operations fast; the wrong one makes them painfully slow.
> - It is one of the biggest factors in how well a program scales as data grows.
> - Choosing well is a core skill in interviews and in real engineering, and it pairs directly with the [[Algorithm]] you run on top of the data.

## Example
```python
prices = [10, 20, 30]          # an Array: good for ordered items
person = {"name": "Ana"}       # a Hash map: good for lookup by key
```
The list keeps things in order; the dictionary lets you fetch a value instantly by its label.

> [!warning] Common pitfalls
> - Assuming one structure (often the [[Array]]) fits every situation, then wondering why things get slow.
> - Forgetting that each structure has trade-offs: fast lookups may cost more memory, and ordered access may cost slower inserts.
> - Confusing the data structure (how data is stored) with the [[Algorithm]] (the steps run on it) — they work together but are not the same thing.

## Review
What is a data structure?::A chosen way to organize data in memory so a program can find and work with it efficiently. #flashcard
How does the choice of data structure affect a program?::The shape you pick changes how easy it is to add, remove, search, or sort data, which is a major factor in how well a program scales. #flashcard
What is the difference between a data structure and an algorithm?::A data structure is how data is stored; an algorithm is the steps run on it. They work together but are not the same thing. #flashcard

> [!info]- Learn more
> - [Data structure - Wikipedia](https://en.wikipedia.org/wiki/Data_structure)
> - [What is a Data Structure? - IBM](https://www.ibm.com/think/topics/data-structure)

## Related concepts
- [[Algorithm]] — A step-by-step procedure for solving a problem or completing a task.
- [[Array]] — An ordered collection of items stored under one name and accessed by position (index).
- [[Hash map]] — A collection that stores values by a unique key for near-instant lookup.
- [[Big O notation]] — A shorthand for how an algorithm's time or memory grows as the input gets bigger.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
