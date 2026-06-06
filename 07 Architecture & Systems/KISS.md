---
title: "KISS"
aliases: []
tags: ["architecture/principles", "type/concept"]
category: "Architecture & Systems"
sub-category: "Principles"
status: new
level: intermediate
---

# KISS

> [!abstract] In a nutshell
> Keep It Simple, Stupid: prefer the simplest design that solves the problem in front of you.

## What it is
KISS is a design principle that says simplicity should be a goal in itself. When you have a choice between a clever, intricate solution and a plain, boring one that does the same job, you should pick the plain one. The phrase comes from the U.S. military in the 1960s, where an engineer challenged his team to build aircraft that an average mechanic could repair in the field with basic tools.

In software, KISS means resisting the urge to be fancy. It pushes back against "smart" one-liners that nobody can read, layers of abstraction added "just in case," and architectures that solve problems you don't actually have yet. Simple code is easier to read, change, test, and hand off to someone else.

Think of it like packing for a weekend trip. You could bring a gadget for every imaginable situation, but you'll end up with a heavy bag you can barely carry. Packing only what you'll really use makes the whole trip lighter and easier.

> [!tip] Why it matters
> - Simple code is easier to understand, so new teammates get up to speed faster.
> - Fewer moving parts means fewer places for bugs to hide.
> - Simple designs are cheaper to change when requirements shift.
> - It guards against Over-engineering and wasted effort.

## Example
Two ways to check if a number is even:

```python
# Over-clever
is_even = lambda n: not (n & 1)

# KISS
def is_even(n):
    return n % 2 == 0
```

Both work, but the second one is instantly readable by anyone. The "clever" bit-trick saves nothing and costs clarity.

## Diagram
```mermaid
flowchart TD
    A[Problem to solve] --> B{Two solutions work}
    B --> C[Simple and clear]
    B --> D[Clever and complex]
    C --> E[Pick this one]
    D --> F[Avoid unless truly needed]
```

> [!warning] Common pitfalls
> - Confusing "simple" with "simplistic" — KISS doesn't mean cutting corners or skipping needed features.
> - Adding abstraction or configuration for problems you only imagine you'll have.
> - Treating brevity as simplicity; short, dense code is often harder to read than longer, plain code.

## Review
- What does KISS stand for?::Keep It Simple, Stupid — prefer the simplest design that works. #flashcard
- Does KISS mean writing low-quality code?::No — it means avoiding unnecessary complexity, not skipping needed quality or features. #flashcard

## Related concepts
- [[YAGNI]] — sibling principle: don't build features until you actually need them.
- Over-engineering — the problem KISS helps you avoid.
- [[Separation of concerns]] — one tool for keeping each part simple.
- [[Technical debt]] — what accumulates when complexity gets out of hand.

> [!info]- Learn more
> - [KISS Principle in Software Development — GeeksforGeeks](https://www.geeksforgeeks.org/software-engineering/kiss-principle-in-software-development/)
> - [KISS Software Design Principle — Baeldung](https://www.baeldung.com/cs/kiss-software-design-principle)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
