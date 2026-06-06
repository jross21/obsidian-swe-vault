---
title: "Library"
aliases: []
tags: ["core-concepts/code-reuse", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Code reuse"
status: new
level: intermediate
---

# Library

> [!abstract] In a nutshell
> A collection of prewritten code you call when you need it; you stay in control of the flow.

## What it is
A library is a bundle of ready-made code that solves common problems so you don't have to write that part yourself. When your program needs a feature the library provides, you call into it, get a result, and carry on. Your code stays in the driver's seat and decides when and whether to use the library.

This "you call it" relationship is the key thing to remember. A library waits to be used; it never takes over your program. That's the opposite of a [[Framework]], which runs your code on its own terms.

Think of a cookbook on your kitchen shelf. You decide what to make and when to open the book. The recipes are there to help, but you stay in charge of the whole meal. A library is that cookbook for your code.

> [!tip] Why it matters
> - It saves you from reinventing common functionality, so you ship faster.
> - It gives you battle-tested code that many people have already used and debugged.
> - It keeps your own code smaller and focused on what makes your project unique.

## Example
```python
import math               # the math library
result = math.sqrt(144)   # you call it when YOU decide you need a square root
print(result)             # 12.0
```
You chose exactly when to call the library; it didn't dictate your program's structure.

> [!warning] Common pitfalls
> - Confusing a library with a [[Framework]]: you call a library, but a framework calls your code (often described as "inversion of control").
> - Adding a heavy library for one tiny task, bloating your project's [[Dependency|dependencies]].
> - Forgetting that libraries are versioned: upgrading one can change behavior or break your code.

## Review
In a library relationship, who is in control of the program's flow?::Your code is; you decide when and whether to call into the library, and it never takes over your program. #flashcard
How does a library differ from a framework?::You call a library when you choose, but a framework calls your code at the moments it decides (inversion of control). #flashcard
Why should you avoid adding a heavy library for one tiny task?::It bloats your project's dependencies, and upgrading versioned libraries can change behavior or break your code. #flashcard

> [!info]- Learn more
> - [The Difference Between a Framework and a Library - freeCodeCamp](https://www.freecodecamp.org/news/the-difference-between-a-framework-and-a-library-bd133054023f/)
> - [Inversion of control - Wikipedia](https://en.wikipedia.org/wiki/Inversion_of_control)

## Connections
contrast:: [[Framework]]

## Related concepts
- [[Framework]] — A larger, opinionated structure that runs your code within its rules ('inversion of control').
- [[Package]] — A bundled, versioned unit of code (often a library) that can be installed and shared.
- [[Dependency]] — External code your project relies on to work.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
