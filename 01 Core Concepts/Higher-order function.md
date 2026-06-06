---
title: "Higher-order function"
aliases: []
tags: ["core-concepts/language-and-types", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Language & types"
status: new
level: intermediate
---

# Higher-order function

> [!abstract] In a nutshell
> A function that takes one or more functions as arguments, or returns a function as its result.

## What it is
In many languages, functions are **first-class**: you can store them in variables, pass them around, and return them, just like numbers or strings. A **higher-order function** takes advantage of that by either accepting a function as an input or producing a function as an output (or both).

This sounds abstract, but you have probably used it. When you tell a list to "run this little operation on every item," you are handing one function to another function. Classic examples are `map` (transform every element), `filter` (keep elements that pass a test), and `reduce` (combine elements into a single result). Each takes your function and decides how and when to call it.

Think of a coffee machine with a slot where you insert different flavor pods. The machine is the higher-order function: it handles the water and heating, while you supply the "what flavor" function. Swap the pod (the function you pass in) and you get a different drink from the same machine.

> [!tip] Why it matters
> - **Less repetition:** common patterns (loop over a list, transform each item) are written once and reused with different behaviors.
> - **Expressiveness:** `numbers.filter(isEven)` reads closer to plain English than a manual loop.
> - **Composability:** small functions can be combined and passed around to build complex behavior from simple parts.

## Example
```javascript
const numbers = [1, 2, 3, 4, 5];

// map and filter are higher-order: they accept a function argument.
const doubled = numbers.map(n => n * 2);        // [2, 4, 6, 8, 10]
const evens   = numbers.filter(n => n % 2 === 0); // [2, 4]

// A function that RETURNS a function is also higher-order.
function multiplier(factor) {
  return n => n * factor;
}
const triple = multiplier(3);
triple(10); // 30
```
`map` and `filter` take a function in; `multiplier` hands a function back out.

## Diagram
```mermaid
flowchart LR
    F["Function to apply"] --> HOF["Higher-order function: map"]
    Data["List: 1, 2, 3"] --> HOF
    HOF --> Result["New list: 2, 4, 6"]
```

> [!warning] Common pitfalls
> - Passing a function call instead of the function itself (writing `fn()` where `fn` is meant), which runs it immediately rather than handing it over.
> - Forgetting that callbacks may capture surrounding variables ([[Closure]]), leading to surprising shared state.
> - Overusing chained higher-order calls until the data flow becomes hard to follow; sometimes a plain loop is clearer.

## Review
What is a higher-order function?::A function that takes a function as an argument or returns a function. #flashcard
Name three common higher-order functions on lists.::map, filter, and reduce. #flashcard
What does "functions are first-class" mean?::Functions can be stored in variables, passed as arguments, and returned like any other value. #flashcard

## Related concepts
- [[Function]] — the building block higher-order functions operate on
- [[Callback]] — a function passed in to be called later
- [[Closure]] — how passed functions remember their surrounding variables
- [[Currying]] — a technique that relies on returning functions
- [[Functional programming]] — the paradigm that leans heavily on higher-order functions

> [!info]- Learn more
> - [Higher Order Functions in JavaScript Explained (freeCodeCamp)](https://www.freecodecamp.org/news/higher-order-functions-in-javascript-explained/)
> - [JavaScript Higher Order Functions (GeeksforGeeks)](https://www.geeksforgeeks.org/javascript/javascript-higher-order-functions/)
> - [Reading 25: Map, Filter, Reduce (MIT 6.005)](https://web.mit.edu/6.005/www/fa15/classes/25-map-filter-reduce/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
