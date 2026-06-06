---
title: "Callback"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Callback

> [!abstract] In a nutshell
> A callback is a function you hand to another function so it can call it back later, usually when some work is done or an event happens.

## What it is
Normally you call a function and it runs right away. A [[Callback]] flips this around: instead of running code now, you package it as a [[Function]] and pass it as an argument to some other code, which decides when to actually run ("call back") your function. You're saying, "here's what to do when you're ready."

Callbacks come in two flavors. *Synchronous* callbacks run immediately as part of the outer function — for example, the function you give to a list's "for each" loop. *Asynchronous* callbacks run later, after a slow task finishes — like the function you give to a timer or a network request.

Think of leaving your phone number with a shop when the item you want is out of stock. You don't wait at the counter; you hand them a way to reach you, and they call you back once it arrives. The phone number is the callback.

> [!tip] Why it matters
> - It lets code run *after* something happens — a click, a timer, a download — without freezing in the meantime.
> - It's the foundation of event handling in user interfaces (run this when the button is clicked).
> - It lets you customize how a general-purpose function behaves by passing in your own logic.

## Example
```javascript
function greet(name) {
  console.log("Hi " + name);
}

// Pass greet as a callback; setTimeout calls it back after 1 second
setTimeout(greet, 1000, "Sam");

// Synchronous callback: forEach calls our function for each item
[1, 2, 3].forEach(n => console.log(n * 2));  // 2 4 6
```
`setTimeout` stores `greet` and runs it later; `forEach` runs the given function once per item, right away.

## Diagram
```mermaid
sequenceDiagram
    participant You as Your code
    participant Outer as Outer function
    You->>Outer: pass callback function
    Note over Outer: do work / wait for event
    Outer->>You: call the callback back
```

> [!warning] Common pitfalls
> - Deeply nested callbacks ("callback hell") become very hard to read — [[Promise|promises]] and Async await were created to fix this.
> - Confusing calling a function `greet()` with passing it `greet` — the parentheses run it immediately instead of handing it over.
> - Errors inside async callbacks won't be caught by a surrounding [[Try|try/catch]] block.

## Review
What is a callback function?::A function passed to other code to be called later, often after work finishes or an event occurs. #flashcard
What is the difference between a synchronous and asynchronous callback?::A synchronous one runs immediately; an asynchronous one runs later after a task or event. #flashcard

## Connections
prerequisite:: [[Function]]

## Related concepts
- [[Function]] — a callback is just a function used in a special way.
- [[Promise]] — a cleaner alternative for handling delayed results.
- Async await — modern syntax that often replaces callbacks.
- [[Event]] — callbacks are commonly attached to events.

> [!info]- Learn more
> - [Callback function - MDN Web Docs Glossary](https://developer.mozilla.org/en-US/docs/Glossary/Callback_function)
> - [Callback (computer programming) - Wikipedia](https://en.wikipedia.org/wiki/Callback_(computer_programming))
> - [Introduction: callbacks - javascript.info](https://javascript.info/callbacks)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
