---
title: "Promise"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Promise

> [!abstract] In a nutshell
> A Promise is a placeholder object for a result that isn't ready yet, which will eventually either succeed with a value or fail with an error.

## What it is
Some tasks take time — fetching data over the network, reading a file, waiting for a timer. Instead of freezing your whole program while it waits, a [[Promise]] is handed back immediately as an IOU: "I don't have the answer yet, but I promise to give you one later." Your code keeps running, and you attach instructions for what to do when the answer arrives.

A Promise lives in one of three states. It starts *pending* (still working), then settles into either *fulfilled* (success, with a value) or *rejected* (failure, with an error). You react to those outcomes by chaining handlers — typically `.then()` for success and `.catch()` for failure.

Imagine ordering at a busy coffee shop. You don't stand frozen at the counter; you get a buzzer (the promise). You go sit down and keep chatting (your program continues). When the buzzer lights up, your coffee is ready (fulfilled) — or they tell you they're out of beans (rejected).

> [!tip] Why it matters
> - It lets programs stay responsive during slow operations instead of blocking.
> - It replaces messy nested [[Callback|callbacks]] with cleaner, chainable steps.
> - It pairs with Async await to make asynchronous code read almost like normal top-to-bottom code.

## Example
```javascript
fetch("https://api.example.com/user")
  .then(response => response.json())  // runs when the request succeeds
  .then(data => console.log(data))    // use the result
  .catch(error => console.log("Failed:", error)); // runs on any failure
```
`fetch` returns a Promise right away; the `.then` handlers run later, once the data actually arrives.

## Diagram
```mermaid
flowchart LR
    A[Start async task] --> B[Promise: pending]
    B -->|success| C[Fulfilled with value]
    B -->|error| D[Rejected with reason]
    C --> E[.then runs]
    D --> F[.catch runs]
```

> [!warning] Common pitfalls
> - Forgetting to add a `.catch()` means failures pass silently and can crash later.
> - Not returning a value inside `.then()` breaks the chain so the next step gets `undefined`.
> - A Promise settles only once — it can't go from fulfilled back to pending.

## Review
What are the three states of a Promise?::Pending, fulfilled, and rejected. #flashcard
Why use a Promise instead of waiting for a slow task to finish?::So the program stays responsive and runs other code while waiting. #flashcard

## Related concepts
- [[Callback]] — the older pattern Promises were designed to clean up.
- Async await — syntax built on top of Promises for cleaner waiting.
- [[Asynchronous]] — the style of doing work without blocking.
- [[API]] — many web APIs return Promises.

> [!info]- Learn more
> - [Using promises - JavaScript - MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises)
> - [Promise - JavaScript - MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)
> - [How to use promises - MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Async_JS/Promises)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
