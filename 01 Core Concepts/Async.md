---
title: "Async/await"
aliases: ["Async/await", "await"]
tags: ["core-concepts/concurrency", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Concurrency"
status: new
level: advanced
---

# Async

> [!abstract] In a nutshell
> Syntax that lets you write non-blocking asynchronous code that reads like ordinary step-by-step code.

## What it is
`async`/`await` is a way of writing code that has to wait for slow things — like a network reply or a file read — without freezing your program while it waits. You mark a function `async`, and inside it you `await` the slow operation. Even though the code reads top-to-bottom like normal, the `await` quietly lets the program go do other useful work until the result is ready.

Crucially, `await` does not block the whole program. It pauses just that one function and hands control back, so other tasks keep running. When the awaited result arrives, your function picks up right where it left off. It is "syntactic sugar" that makes asynchronous code look like simple synchronous code.

Think of ordering at a coffee shop. You place your order (`await coffee`), then step aside so the next customer can order. You aren't frozen at the counter blocking everyone — you wait off to the side until your name is called, then continue. The shop keeps serving people while your drink is made.

> [!tip] Why it matters
> - It keeps apps responsive: a UI stays clickable and a server keeps handling requests while waiting on slow I/O.
> - It expresses concurrency without the complexity of managing raw [[Thread|threads]] — async usually runs on a single thread.
> - It makes code that juggles many waits far easier to read than nested callbacks ("callback hell").

## Example
```javascript
async function loadProfile(id) {
  const user = await fetchUser(id);     // pause here, let other work run
  const posts = await fetchPosts(id);   // resume, then pause again
  return { user, posts };
}
```
The function reads like simple sequential code, but the program isn't frozen during either `await`.

## Diagram
```mermaid
sequenceDiagram
    participant Fn as async function
    participant Loop as Event loop
    participant Net as Network
    Fn->>Net: await fetchUser()
    Fn-->>Loop: pause, return control
    Loop->>Loop: run other tasks
    Net-->>Fn: data ready
    Fn->>Fn: resume after await
```

> [!warning] Common pitfalls
> - Forgetting `await`, so you get a pending promise/future instead of the actual value.
> - Awaiting calls one-by-one when they could run together; gather independent awaits in parallel instead.
> - Assuming `async` creates threads — it usually doesn't; CPU-heavy work still blocks the single thread.
> - Mixing blocking calls into async code, which stalls the whole event loop.

## Review
Does `await` block the entire program::No — it pauses only its own function and lets other tasks run. #flashcard
What problem does async/await mainly solve::Waiting on slow I/O without freezing the program, written in readable sequential style. #flashcard
Does async/await require multiple threads::No — it typically runs concurrent tasks on a single thread. #flashcard

## Related concepts
- [[Concurrency]] — doing multiple things in overlapping time, which async enables.
- [[Thread]] — a heavier alternative for running work in parallel.
- [[Thread pool]] — often used together with async for CPU-bound work.
- [[Callback]] — the older pattern that async/await cleans up.
- [[Promise]] — the object an async function returns and `await` unwraps.

> [!info]- Learn more
> - [Async/await - Wikipedia](https://en.wikipedia.org/wiki/Async/await)
> - [Asynchronous programming - C# - Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
