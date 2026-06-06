---
title: "Concurrency"
aliases: []
tags: ["core-concepts/execution", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Execution"
status: new
level: advanced
---

# Concurrency

> [!abstract] In a nutshell
> Structuring a program so multiple tasks make progress in overlapping time periods.

## What it is
Concurrency is designing a program so that several tasks are all "in progress" during the same stretch of time, even if the computer is only really working on one of them at any given instant. Instead of finishing one task completely before starting the next, the program juggles them — making a little progress on each, switching between them as needed.

Importantly, concurrency is about structure and dealing with many things at once, not necessarily doing them at the literal same moment. That distinction separates it from [[Parallelism]], where multiple tasks truly run simultaneously on different cores.

Picture a single chef cooking three dishes for one order. They start the rice boiling, and while it cooks, they chop vegetables for the second dish, then flip something in the third pan. The chef is only ever doing one thing at a time, but all three dishes are progressing together. That's concurrency.

> [!tip] Why it matters
> - It keeps apps responsive — the program can keep handling user clicks while waiting on a slow network call instead of freezing.
> - It uses resources well: while one task is stuck waiting, another can use the time productively.
> - It's central to servers that handle many users at once, but it's tricky to get right — overlapping tasks that share data can step on each other.

## Example
A web server handling many requests at once: while one request waits on the database, the server switches to start another request rather than sitting idle.

```javascript
// Kick off several requests; they progress concurrently
const results = await Promise.all([
  fetchUser(1),
  fetchUser(2),
  fetchUser(3),
]);
```

None of these has to finish before the next begins.

## Diagram
```mermaid
flowchart TD
    A[Start task A] --> B[Task A waits on network]
    B --> C[Switch to task B]
    C --> D[Task B waits on database]
    D --> E[Resume task A]
    E --> F[Both tasks progress overlapping]
```

> [!warning] Common pitfalls
> - Confusing concurrency with [[Parallelism]] — concurrency is about structure, parallelism is about literally running at the same instant.
> - Sharing mutable data between concurrent tasks without protection, causing race conditions where the outcome depends on unpredictable timing.
> - Assuming concurrency always makes things faster; it mainly helps when tasks spend time waiting, not when they're pure computation.

## Review
What does concurrency mean in a program?::Structuring a program so multiple tasks are all in progress over the same period, by switching between them, even if only one runs at any given instant. #flashcard
How does concurrency differ from parallelism?::Concurrency is about structure — juggling many tasks (possibly on one core); parallelism is about literally running them at the same instant on multiple cores. #flashcard
When does concurrency actually help performance?::Mainly when tasks spend time waiting (e.g. on network or disk), not for pure computation. #flashcard

> [!info]- Learn more
> - [Difference between Concurrency and Parallelism - GeeksforGeeks](https://www.geeksforgeeks.org/operating-systems/difference-between-concurrency-and-parallelism/)
> - [Concurrency vs. Parallelism - Jenkov](https://jenkov.com/tutorials/java-concurrency/concurrency-vs-parallelism.html)

## Connections
prerequisite:: [[Asynchronous vs synchronous]]

## Related concepts
- [[Parallelism]] — Actually running multiple tasks at the same instant on multiple CPU cores.
- [[Asynchronous vs synchronous]] — Synchronous waits for each step to finish; asynchronous starts work and continues without waiting.
- [[Thread]] — A process is a running program with its own memory; a thread is a lighter unit of work inside a process.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
