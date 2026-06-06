---
title: "Currying"
aliases: []
tags: ["core-concepts/language-and-types", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Language & types"
status: new
level: advanced
---

# Currying

> [!abstract] In a nutshell
> Turning a function that takes many arguments into a chain of functions that each take one argument.

## What it is
Normally you call a function with all its arguments at once, like `add(1, 2, 3)`. **Currying** rewrites that function so you supply the arguments one at a time. Instead of taking everything at once, the function takes the first argument and returns a *new* function waiting for the next argument, which returns another function, and so on, until all arguments are in and you finally get the result: `add(1)(2)(3)`.

Each step "remembers" the arguments given so far thanks to [[Closure]]s. This unlocks **partial application**: you can lock in some arguments early and reuse the resulting specialized function later. For instance, a generic `multiply(a, b)` can become `double = multiply(2)`, a ready-made function that just needs one more number.

Think of ordering a custom sandwich one decision at a time: first you pick the bread (and the worker remembers it), then the filling, then the sauce. Each choice narrows things down and hands you a more specific "in-progress order" until the sandwich is finally complete.

> [!tip] Why it matters
> - **Reusable specializations:** bake in common arguments once and reuse the tailored function everywhere.
> - **Cleaner pipelines:** curried functions slot neatly into [[Higher-order function]] chains like `map`.
> - **Less repetition:** avoid passing the same argument over and over by fixing it ahead of time.

## Example
```javascript
// Normal function:
function add(a, b, c) { return a + b + c; }

// Curried version: one argument per step.
const addCurried = a => b => c => a + b + c;

addCurried(1)(2)(3); // 6

// Partial application: fix the first argument, reuse the rest.
const addTen = addCurried(10);
addTen(5)(1); // 16
```
Each call returns a function awaiting the next argument until the final result is produced.

## Diagram
```mermaid
flowchart LR
    A["add(1)"] --> B["returns fn waiting for b"]
    B --> C["add(1)(2)"]
    C --> D["returns fn waiting for c"]
    D --> E["add(1)(2)(3) = 6"]
```

> [!warning] Common pitfalls
> - Confusing currying with **partial application**; currying always produces single-argument steps, while partial application just fixes some arguments of any function.
> - Overusing it until call sites read like `f(a)(b)(c)(d)` and become hard to follow.
> - Forgetting that each step creates a closure; capturing large objects in long chains can hold onto memory.

## Review
What is currying?::Transforming a multi-argument function into a chain of single-argument functions. #flashcard
What is partial application?::Fixing some of a function's arguments now and supplying the rest later. #flashcard
How do curried functions remember earlier arguments?::Through closures, which capture the values from previous calls. #flashcard

## Related concepts
- [[Higher-order function]] — currying relies on returning functions
- [[Closure]] — how each step remembers earlier arguments
- [[Function]] — the thing being transformed
- [[Functional programming]] — the paradigm where currying is common
- [[Pure function]] — currying pairs naturally with side-effect-free functions

> [!info]- Learn more
> - [Currying - Wikipedia](https://en.wikipedia.org/wiki/Currying)
> - [Currying in JavaScript Explained with Examples (Built In)](https://builtin.com/software-engineering-perspectives/currying-javascript)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
