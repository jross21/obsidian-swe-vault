---
title: "Semaphore"
aliases: []
tags: ["core-concepts/concurrency", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Concurrency"
status: new
level: advanced
---

# Semaphore

> [!abstract] In a nutshell
> A counter-based signal that limits how many threads can use a resource at once.

## What it is
A semaphore is a counter that controls how many threads may use a shared resource at the same time. The counter starts at the number of available "slots." Each time a thread wants in, it decrements the counter (a "wait" or "acquire"). When it finishes, it increments the counter (a "signal" or "release"). If the counter hits zero, new threads must wait until someone releases a slot.

There are two main kinds. A counting semaphore allows up to N threads through at once, perfect for managing a pool of identical resources. A binary semaphore only ever holds 0 or 1, behaving much like a simple lock. Unlike a [[Mutex]], a semaphore is not tied to a particular owner; any thread can signal it.

Picture a parking lot with a sign showing "Spaces: 5." When a car enters, the number drops; when one leaves, it rises. When the sign reads 0, arriving cars wait at the gate. The sign is the semaphore: it never tracks which car parked where, only how many spots are free.

> [!tip] Why it matters
> - Limits concurrency to a safe number, such as a database connection pool of 10.
> - Coordinates producer and consumer threads passing work between them.
> - More flexible than a mutex when several threads may share a resource.
> - A classic operating-system synchronization primitive.

## Example
Allow at most 3 threads to run a section at once.

```python
import threading

pool = threading.Semaphore(3)   # 3 slots

def use_resource(worker_id):
    with pool:                  # acquire a slot, release on exit
        do_expensive_work(worker_id)
```

The 4th thread blocks until one of the first three releases its slot.

## Diagram
```mermaid
stateDiagram-v2
    [*] --> Available
    Available --> Available: acquire (count down)
    Available --> Full: count reaches 0
    Full --> Available: release (count up)
    note right of Full: new threads wait here
```

> [!warning] Common pitfalls
> - Acquiring without a matching release slowly drains all slots until everything stalls.
> - Using a counting semaphore where you really needed exclusive access (a mutex).
> - Setting the initial count wrong, allowing too many or too few threads.
> - Because any thread can signal, ownership bugs are easy to introduce.

## Review
- What does a semaphore's counter represent?::The number of available slots for using a shared resource. #flashcard
- What is the difference between a binary and counting semaphore?::Binary holds only 0 or 1; counting allows up to N concurrent users. #flashcard
- How does a semaphore differ from a mutex?::A semaphore has no single owner and can permit several threads at once. #flashcard

## Related concepts
- [[Mutex]] — a binary semaphore is similar but ownership-bound
- [[Lock]] — the broader family of access-control primitives
- [[Deadlock]] — careless semaphore use can still cause it
- [[Thread]] — the entities a semaphore counts and gates
- [[Race condition]] — the hazard semaphores help prevent

> [!info]- Learn more
> - [What is Semaphore - Guru99](https://www.guru99.com/semaphore-in-operating-system.html)
> - [Binary vs Counting Semaphores - Baeldung on Computer Science](https://www.baeldung.com/cs/binary-counting-semaphores)
> - [Difference Between Counting and Binary Semaphores - GeeksforGeeks](https://www.geeksforgeeks.org/difference-between-counting-and-binary-semaphores/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
