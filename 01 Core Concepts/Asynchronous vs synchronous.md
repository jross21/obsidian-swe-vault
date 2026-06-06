---
title: "Asynchronous vs synchronous"
aliases: ["Asynchronous"]
tags: ["core-concepts/execution", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Execution"
status: new
level: intermediate
---

# Asynchronous vs synchronous

> [!abstract] In a nutshell
> Synchronous waits for each step to finish; asynchronous starts work and continues without waiting.

## What it is
Synchronous code runs one step at a time, in order, and each step must fully finish before the next one starts. If a step is slow — like fetching data over the network — everything behind it simply waits. It's predictable but can leave the program stuck doing nothing while it waits.

Asynchronous code, by contrast, can kick off a slow task and then move on to other work without waiting for that task to complete. When the slow task eventually finishes, the program comes back to handle the result. This keeps things moving instead of freezing.

Imagine ordering coffee. The synchronous way: you order, then stand frozen at the counter staring at the machine until your drink is done, doing nothing else. The asynchronous way: you order, get a buzzer, go sit down and read, and the buzzer calls you back when the coffee is ready. Same coffee, but you didn't waste the wait.

> [!tip] Why it matters
> - Async keeps apps from freezing while waiting on slow things like network calls, file reads, or database queries.
> - It's what makes user interfaces stay responsive — buttons still work while data loads in the background.
> - It underpins modern web and server code, often using a [[Promise]], a [[Callback]], or the [[Event loop]] to manage "come back to this later" work.

## Example
Using `await` to start a network request and resume when it returns:

```javascript
const response = await fetch(url);  // start the request, wait without blocking everything else
const data = await response.json();
```

The `await` lets other work continue, then picks back up once the [[Promise]] resolves.

## Diagram
```mermaid
flowchart LR
    Start[Start task] --> Sync{Sync or async}
    Sync -->|Synchronous| Wait[Block and wait for result]
    Wait --> Next1[Run next step]
    Sync -->|Asynchronous| Kick[Start work and continue]
    Kick --> Other[Do other work]
    Other --> Resume[Resume when result ready]
```

> [!warning] Common pitfalls
> - Forgetting to `await` an async call, so you get back a pending [[Promise]] instead of the actual result.
> - Assuming async means "faster" — it's about not blocking while waiting, not raw speed.
> - Mixing synchronous, blocking calls into async code, which freezes the [[Event loop]] and defeats the purpose.

## Review
How does synchronous code differ from asynchronous code?::Synchronous code runs one step at a time and each step must finish before the next starts; asynchronous code can start a slow task and continue other work, returning to handle the result later. #flashcard
Does asynchronous mean faster?::No — it's about not blocking while waiting, not raw speed. #flashcard
What happens if you forget to `await` an async call?::You get back a pending Promise instead of the actual result. #flashcard

> [!info]- Learn more
> - [How to use promises - MDN Web Docs](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Async_JS/Promises)
> - [Synchronous and Asynchronous Programming - GeeksforGeeks](https://www.geeksforgeeks.org/javascript/synchronous-and-asynchronous-programming/)

## Related concepts
- [[Concurrency]] — Structuring a program so multiple tasks make progress in overlapping time periods.
- [[Promise]]
- [[Callback]]
- [[Event loop]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
