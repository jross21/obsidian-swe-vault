---
title: "Event loop"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: advanced
---

# Event loop

> [!abstract] In a nutshell
> The event loop is a perpetual cycle that lets a single-threaded program stay responsive by picking up finished background work and running its waiting callbacks one at a time.

## What it is
Many languages, JavaScript most famously, run your code on a single thread, meaning they can only do one thing at a time. That sounds limiting, but the event loop is the trick that lets such programs juggle timers, network requests, and user clicks without freezing. It does this by never blocking on slow work; instead it hands that work off and keeps checking for results.

Here's the cycle: your code runs on a call stack. When you start something slow (a timer, a file read, a web request), the program offloads it and moves on. When that work finishes, its follow-up function (a callback) is placed in a queue. The event loop's job is simple but endless: whenever the call stack is empty, grab the next waiting callback from the queue and run it. It also gives higher priority to a special microtask queue (used by promises) before the ordinary task queue.

Picture a single receptionist at a busy desk. They never sit waiting for one phone call to be answered; they place the call, hang a "waiting" note, and help the next person. As replies come back, the notes pile up in an inbox, and whenever the desk is clear, the receptionist handles the next note. That receptionist is the event loop.

> [!tip] Why it matters
> - It's why a single-threaded language can handle thousands of simultaneous connections or keep a web page responsive while data loads.
> - Understanding it explains confusing behavior like why `setTimeout(fn, 0)` doesn't run immediately, or why promises resolve before timers.
> - It underpins asynchronous patterns: [[Callback]]s, [[Promise]]s, and `async`/`await`.

## Example
```javascript
console.log("1");
setTimeout(() => console.log("2 (timer)"), 0);
Promise.resolve().then(() => console.log("3 (promise)"));
console.log("4");

// Output order: 1, 4, 3 (promise), 2 (timer)
```
Synchronous lines (`1`, `4`) run first. Then the event loop drains the microtask queue (the promise, `3`) before the task queue (the timer, `2`), even though the timer was `0` ms.

## Diagram
```mermaid
flowchart TD
    A[Call stack runs your code] --> B{Stack empty?}
    B -- No --> A
    B -- Yes --> C{Microtask queue has work?}
    C -- Yes --> D[Run next microtask] --> C
    C -- No --> E{Task queue has work?}
    E -- Yes --> F[Run next task] --> A
    E -- No --> B
```

> [!warning] Common pitfalls
> - Assuming `setTimeout(fn, 0)` runs immediately; it waits until the stack is empty and microtasks are done.
> - Blocking the event loop with a long synchronous loop freezes everything else, including the UI.
> - Expecting promise `.then` callbacks to run after timers; microtasks actually run first.

## Review
Why does a single-threaded language need an event loop?::To stay responsive by offloading slow work and running its callbacks later instead of blocking. #flashcard
Which runs first, the microtask queue or the task queue?::The microtask queue (promises) runs before the task queue (timers, I/O). #flashcard
When does the event loop pick up the next queued callback?::Whenever the call stack is empty. #flashcard

## Connections
prerequisite:: [[Callback]], [[Promise]]

## Related concepts
- Asynchronous programming — starting work now and handling its result later
- [[Callback]] — a function queued to run when async work finishes
- [[Promise]] — an object representing a future async result, handled via microtasks
- [[Concurrency]] — managing many tasks in overlapping time, which the event loop enables
- [[Thread]] — a single line of execution; the event loop lets one thread do a lot

> [!info]- Learn more
> - [JavaScript execution model - MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model)
> - [Event Loop in JavaScript - GeeksforGeeks](https://www.geeksforgeeks.org/javascript/what-is-an-event-loop-in-javascript/)
> - [Understanding the Event Loop, Callbacks, Promises, and Async/Await - DigitalOcean](https://www.digitalocean.com/community/tutorials/understanding-the-event-loop-callbacks-promises-and-async-await-in-javascript)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
