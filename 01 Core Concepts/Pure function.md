---
title: "Pure function"
aliases: []
tags: ["core-concepts/paradigms", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Paradigms"
status: new
level: beginner
---

# Pure function

> [!abstract] In a nutshell
> A function that always gives the same output for the same input and changes nothing outside itself.

## What it is
A pure function is a piece of code with two strict rules. First, given the same inputs, it always returns the same output — no surprises, no randomness, no dependence on hidden information. Second, it has no [[Side effect]]s: it doesn't change anything outside itself, like a global [[Variable]], a file, or a database. It just takes values in and hands a result back.

These two rules make pure functions wonderfully predictable. You can run one a thousand times with the same input and get the same answer every time, and you never have to worry about it secretly altering something elsewhere in your program. That predictability is exactly why pure functions are a cornerstone of [[Functional programming]].

Think of a coffee grinder. Put in the same beans on the same setting, and you get the same grind every time. It doesn't reach over and rearrange your kitchen or remember yesterday's beans. Pure functions are just as self-contained and reliable.

> [!tip] Why it matters
> - Easy to test: you give an input, check the output, and that's it — no complicated setup.
> - Easy to reason about, since they can't reach out and change things behind your back.
> - A foundational idea in [[Functional programming]] and clean, maintainable code generally.

## Example
```javascript
// Pure: same input always gives same output, nothing else changes
function square(x) {
  return x * x;
}
square(5);  // always 25
```
Compare that to a function that reads the current time or writes to a log — those depend on or change the outside world, so they're not pure.

> [!warning] Common pitfalls
> - Sneaking in a hidden dependency, like reading a global [[Variable]] or the current time.
> - Thinking a function is pure when it actually modifies one of its inputs in place.
> - Believing every function should be pure — programs need [[Side effect]]s too; the goal is keeping them separate.

## Review
What two strict rules must a function satisfy to be considered pure?::Same input always yields the same output, and it produces no side effects (changes nothing outside itself). #flashcard
Why are pure functions especially easy to test?::You just give an input and check the output — no setup, mocks, or worry about hidden state changes. #flashcard
Why is a function that reads the current time or writes to a log not pure?::It depends on or changes the outside world, breaking the "same input, same output, no side effects" guarantee. #flashcard

> [!info]- Learn more
> - [Pure function - Wikipedia](https://en.wikipedia.org/wiki/Pure_function)
> - [Referential transparency (Ada Beat)](https://adabeat.com/fp/referential-transparency/)

## Related concepts
- [[Functional programming]] — Building software from pure functions that avoid changing shared state.
- [[Side effect]] — Anything a function does beyond returning a value, like writing a file or changing a global variable.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
