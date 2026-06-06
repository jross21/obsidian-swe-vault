---
title: "Mutability / immutability"
aliases: ["immutability", "Mutability / immutability"]
tags: ["core-concepts/techniques", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Techniques"
status: new
level: advanced
---

# Mutability

> [!abstract] In a nutshell
> Whether a value can be changed after creation (mutable) or not (immutable).

## What it is
Mutability is about whether a piece of data can be changed once it has been created. If a value is "mutable," you can modify it in place — add to it, edit it, remove parts. If it's "immutable," it's frozen: once made, it can never change. To get a different value, you have to create a brand-new one.

This matters because when several parts of a program share the same mutable value, a change made in one place is suddenly visible everywhere — sometimes helpfully, sometimes as a nasty surprise. Immutable values sidestep this entirely: since nothing can alter them, you never have to wonder who changed your data behind your back.

Think of a printed book versus a whiteboard. A whiteboard is mutable — anyone can walk up and rewrite it, and everyone sees the new version. A printed book is immutable — once it's printed, the words are fixed; if you want different content, you print a new edition. Both are useful, but you reason about them very differently.

> [!tip] Why it matters
> - Immutable data is easier to reason about: you can pass it around freely knowing nobody can secretly change it.
> - It's safer in concurrent code, where two tasks changing the same mutable value at once causes hard-to-find bugs.
> - Mutable data can be more efficient (no copying) and is convenient for things that genuinely need to change over time, like a running [[State]].

## Example
In Python, tuples are immutable and lists are mutable:

```python
point = (3, 4)     # tuple — immutable
point[0] = 99      # Error: can't change it

nums = [3, 4]      # list — mutable
nums[0] = 99       # fine: nums is now [99, 4]
```

The tuple refuses the change; the list happily updates in place.

> [!warning] Common pitfalls
> - Assuming assigning a mutable value to a new name makes a copy — often both names point to the same underlying data, so changing one changes both.
> - "Immutable" applying to the container but not its contents (an immutable list of mutable objects can still have its objects changed).
> - Overusing mutable shared [[State]], which makes bugs harder to trace because anything could have changed the data.

## Review
What is the difference between a mutable and an immutable value?::A mutable value can be changed in place after creation; an immutable value is frozen, so getting a different value means creating a brand-new one. #flashcard
Why is immutable data safer in concurrent code?::Since nothing can alter it, two tasks can't change the same value at once, avoiding hard-to-find race-condition bugs. #flashcard
What is a common pitfall when assigning a mutable value to a new name?::Both names often point to the same underlying data, so changing one changes both — no copy is made. #flashcard

> [!info]- Learn more
> - [What Is Mutable vs Immutable? - IBM](https://www.ibm.com/think/topics/mutable-vs-immutable)
> - [Python's Mutable vs Immutable Types - Real Python](https://realpython.com/python-mutable-vs-immutable-types/)
> - [Mutable vs Immutable Objects in Python - GeeksforGeeks](https://www.geeksforgeeks.org/python/mutable-vs-immutable-objects-in-python/)

## Connections
prerequisite:: [[State]], [[Variable]], [[Functional programming]]

## Related concepts
- [[State]] — The current data a program or component holds at a moment in time.
- [[Variable]] — A named box that stores a piece of data your program can read and change.
- [[Functional programming]] — Building software from pure functions that avoid changing shared state.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
