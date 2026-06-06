---
title: "Closure"
aliases: []
tags: ["core-concepts/techniques", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Techniques"
status: new
level: advanced
---

# Closure

> [!abstract] In a nutshell
> A [[Function]] that remembers variables from where it was created, even after that context is gone.

## What it is
A closure is what you get when a [[Function]] "captures" variables from the place it was defined and carries them along, even after the surrounding code has finished running. The inner function keeps a private link to those outer variables, so it can still read and update them later.

This happens because of [[Scope]]: an inner function can see the variables of the function that created it. A closure is simply that inner function plus the snapshot of variables it hangs onto. Those captured variables aren't visible to the rest of the program — they're effectively private to the closure.

Imagine a chef who learns a secret family recipe in their childhood kitchen. Years later, working in a completely different restaurant, the chef still remembers and uses that recipe. The kitchen is long gone, but the knowledge travels with them. The chef is the function; the remembered recipe is the captured variable.

> [!tip] Why it matters
> - Closures power callbacks and event handlers — small functions you hand off to run later that still remember the data they need.
> - They give you data privacy: variables captured in a closure can't be touched directly from outside, only through the function.
> - They're the foundation for many common patterns in JavaScript and other languages, like factory functions and counters that keep their own state.

## Example
A counter that keeps its own private count:

```javascript
function makeCounter() {
  let count = 0;            // captured by the inner function
  return function () {
    count += 1;
    return count;
  };
}

const next = makeCounter();
next(); // 1
next(); // 2
```

The inner function still remembers `count` every time you call `next()`, even though `makeCounter()` already finished.

> [!warning] Common pitfalls
> - Capturing a variable inside a loop and being surprised that all closures share the same final value (a classic gotcha with loop counters).
> - Forgetting that closures keep their captured variables alive in memory, which can cause leaks if you hold onto them too long.
> - Confusing "remembers the variable" with "remembers a copy" — a closure shares the live variable, so changes are visible across calls.

## Review
What is a closure?::A function bundled with references to the variables it captured from its surrounding scope, which it can still read and update after the outer context has finished. #flashcard
Why does a closure happen — what language feature makes it possible?::Lexical scope: an inner function can see the variables of the function that defined it, and it keeps a live link to them. #flashcard
How does a closure provide data privacy?::Variables captured in a closure can't be accessed directly from outside — only through the function itself. #flashcard

> [!info]- Learn more
> - [Closures - MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures)
> - [Closure in JavaScript - GeeksforGeeks](https://www.geeksforgeeks.org/javascript/closure-in-javascript/)
> - [Variable scope, closure - javascript.info](https://javascript.info/closure)

## Connections
prerequisite:: [[Function]], [[Scope]]

## Related concepts
- [[Function]] — A reusable, named block of code that takes inputs and (often) returns an output.
- [[Scope]] — The region of code where a given variable exists and can be used.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
