---
title: "Functional programming (FP)"
aliases: ["FP", "Functional programming (FP)"]
tags: ["core-concepts/paradigms", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Paradigms"
status: new
level: beginner
---

# Functional programming

> [!abstract] In a nutshell
> A style of building software out of pure functions that avoid changing shared state.

## What it is
Functional programming, or FP, is a way of writing programs where the main building block is the function — specifically the [[Pure function]], which takes some input, returns an output, and does nothing else. It doesn't quietly change data elsewhere or depend on hidden information. You feed values in, you get values out, and that's the whole story.

A key habit in FP is avoiding changing shared [[State]]. Instead of modifying existing data in place, you create new data. This sidesteps a big source of bugs: data getting changed unexpectedly by some far-off part of the program. Because each function is self-contained and predictable, FP code tends to be easier to test and safer to run in parallel.

Think of it like a vending machine. Put in the same coins and press the same button, and you always get the same snack. The machine doesn't remember your last visit or secretly affect the machine next to it. Pure functions behave the same dependable way.

> [!tip] Why it matters
> - Leads to predictable, testable code, since [[Pure function]]s always behave the same way.
> - Avoiding shared, changeable [[State]] makes code friendlier to concurrency (doing many things at once).
> - Encourages a [[Declarative]] style that's often shorter and easier to reason about.

## Example
```javascript
// Functional style: transform data without changing the original
const numbers = [1, 2, 3, 4];
const doubled = numbers.map(n => n * 2);   // [2, 4, 6, 8]
// `numbers` is untouched; `doubled` is brand new
```
`map`, `filter`, and `reduce` are everyday functional tools that build new results instead of mutating the input.

> [!warning] Common pitfalls
> - Thinking FP means "no [[Side effect]]s ever" — real programs need them, FP just isolates and controls them.
> - Trying to force every problem into a functional shape when a simpler approach fits better.
> - Accidentally relying on shared state, which quietly breaks the predictability FP promises.

## Review
Why does avoiding shared mutable state make functional code friendlier to concurrency?::Because self-contained functions don't depend on or alter shared state, they can run in parallel without unexpected interference. #flashcard
In the FP example, why is the original `numbers` array untouched after calling `map`?::FP transforms data by building a brand-new result (`doubled`) instead of mutating the input in place. #flashcard
Does functional programming mean a program has no side effects at all?::No — real programs need side effects; FP isolates and controls them rather than eliminating them. #flashcard

> [!info]- Learn more
> - [Functional programming - Wikipedia](https://en.wikipedia.org/wiki/Functional_programming)
> - [Understanding the Functional Programming Paradigm (ITNEXT)](https://itnext.io/understanding-the-functional-programming-paradigm-ffbd1474e4e6)

## Connections
contrast:: [[Object-oriented programming]]

## Related concepts
- [[Mutability]] — Whether a value can be changed after creation (mutable) or not (immutable).
- [[Pure function]] — A function that always gives the same output for the same input and changes nothing outside itself.
- [[Imperative vs declarative]] — Imperative says HOW to do something step by step; declarative says WHAT result you want.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
