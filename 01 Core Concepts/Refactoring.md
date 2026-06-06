---
title: "Refactoring"
aliases: []
tags: ["core-concepts/practices", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Practices"
status: new
level: intermediate
---

# Refactoring

> [!abstract] In a nutshell
> Restructuring existing code to make it cleaner and easier to work with, without changing what it actually does.

## What it is
Refactoring means improving the inside of your code while keeping the outside behavior exactly the same. The program still produces the same results for the same inputs; you have just made the code itself tidier, clearer, or better organized. You are not adding features and you are not fixing a [[Bug]] — you are cleaning up.

The key promise of refactoring is "same behavior, better shape." If the program does something different afterward, that is not refactoring; that is a change in functionality (and possibly a new bug).

Think of it like reorganizing a messy kitchen. The food you can cook is the same before and after, but now the pots are grouped together, the spices are labeled, and you can find everything fast. The meals don't change; your ability to cook them efficiently does.

> [!tip] Why it matters
> Code tends to get messier as it grows and as different people patch it over time. Refactoring is how you keep a codebase maintainable instead of letting it rot into something nobody dares to touch. Clean code is faster to read, safer to change, and less likely to hide bugs. It is also how teams pay down [[Technical debt]] before it slows them to a crawl.

## Example
Splitting one giant function into small, named pieces:

```python
# Before: one function doing everything
def handle_order(o): ...  # validates, charges, emails, logs — all here

# After: each step is its own clear function
def handle_order(o):
    validate(o)
    charge(o)
    send_confirmation(o)
```

The order is processed the same way; the code now reads like a checklist.

> [!warning] Common pitfalls
> - Mixing refactoring with new features in one go, so when something breaks you can't tell which change caused it.
> - Refactoring without [[Testing]] in place. Tests are what prove you didn't accidentally change behavior.
> - "Refactoring" so aggressively that you rewrite working code for taste alone, introducing fresh bugs for no real benefit.

## Review
What is the core promise of refactoring?::"Same behavior, better shape" — improving the code's internal structure without changing what it does. #flashcard
If a program behaves differently after a change, was it refactoring?::No — that's a change in functionality (and possibly a new bug), not refactoring. #flashcard
Why is having tests in place important before refactoring?::Tests prove you didn't accidentally change behavior while restructuring the code. #flashcard

> [!info]- Learn more
> - [Code refactoring - Wikipedia](https://en.wikipedia.org/wiki/Code_refactoring)
> - [Definition of Refactoring (Martin Fowler)](https://martinfowler.com/bliki/DefinitionOfRefactoring.html)

## Related concepts
- [[Technical debt]] — The future cost of taking shortcuts now instead of doing it cleanly.
- [[Code smell]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
