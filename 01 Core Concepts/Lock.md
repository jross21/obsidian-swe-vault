---
title: "Lock"
aliases: []
tags: ["core-concepts/concurrency", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Concurrency"
status: new
level: advanced
---

# Lock

> [!abstract] In a nutshell
> A mechanism that prevents multiple threads from changing shared data at the same time.

## What it is
A lock is a general tool for making threads take turns. When a thread "acquires" a lock, it gets exclusive permission to run a protected piece of code; every other thread that tries to acquire the same lock must wait until the first thread "releases" it. This keeps shared data from being modified by two threads at once, which would otherwise produce corrupted or unpredictable results.

"Lock" is an umbrella term. A [[Mutex]] is the most common kind (one holder at a time). Other variants include read-write locks (many readers or one writer) and spinlocks (busy-wait instead of sleeping). They all share the same goal: serialize access to a critical section.

Think of a talking stick passed around a campfire. Only the person holding the stick may speak; everyone else listens and waits their turn. When the speaker hands the stick back, someone else can take it. The stick is the lock, and "speaking" is the protected work that must not happen simultaneously.

> [!tip] Why it matters
> - Stops [[Race condition]] bugs by serializing access to shared state.
> - The foundation of nearly all thread-safe code.
> - Different lock types let you trade simplicity for performance.
> - Required whenever concurrent code reads and writes the same data.

## Example
A shared counter protected by a lock in Python.

```python
import threading

counter = 0
lock = threading.Lock()

def increment():
    global counter
    lock.acquire()        # take the lock
    try:
        counter += 1      # protected work
    finally:
        lock.release()    # always release, even on error
```

The `try/finally` guarantees the lock is released even if the code inside fails.

## Diagram
```mermaid
flowchart TD
    A["Thread wants shared data"] --> B{"Lock free?"}
    B -->|Yes| C["Acquire lock"]
    B -->|No| D["Wait"]
    D --> B
    C --> E["Modify data safely"]
    E --> F["Release lock"]
```

> [!warning] Common pitfalls
> - Releasing a lock you do not hold, or never releasing it at all.
> - Two threads grabbing locks in opposite orders, causing a [[Deadlock]].
> - Holding a lock during slow operations, which serializes everything and hurts speed.
> - Assuming reads are safe without a lock; even reads can see half-written data.

## Review
- What does acquiring a lock guarantee?::Exclusive access to the protected code until the lock is released. #flashcard
- Why use try/finally around locked code?::To ensure the lock is released even if the protected code raises an error. #flashcard
- Name one lock variant besides a basic mutex.::A read-write lock or a spinlock. #flashcard

## Related concepts
- [[Mutex]] — the most common single-holder lock
- [[Semaphore]] — a counting cousin that allows several holders
- [[Deadlock]] — what happens when locks are mis-ordered
- [[Race condition]] — the bug locks are meant to prevent
- [[Thread]] — the entities a lock coordinates

> [!info]- Learn more
> - [Reading 23: Locks and Synchronization - MIT 6.005](https://web.mit.edu/6.005/www/fa15/classes/23-locks/)
> - [Synchronizing Threads - Oracle Multithreaded Programming Guide](https://docs.oracle.com/cd/E19455-01/806-5257/6je9h0346/index.html)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
