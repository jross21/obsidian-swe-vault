---
title: "Mutex"
aliases: []
tags: ["core-concepts/concurrency", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Concurrency"
status: new
level: advanced
---

# Mutex

> [!abstract] In a nutshell
> A lock that ensures only one thread at a time can access a shared resource.

## What it is
A mutex (short for "mutual exclusion") is a tool that lets only one thread touch a shared piece of data at a time. Before a thread reads or changes the shared thing, it must "acquire" (lock) the mutex. When it is done, it "releases" (unlocks) the mutex so another thread can take a turn. If the mutex is already locked, any other thread that asks for it waits until it becomes free.

The stretch of code protected by the mutex is called the critical section, the part where simultaneous access would cause trouble. By forcing threads to take turns, a mutex prevents the data from being corrupted by two threads writing at once.

Think of a single-occupancy restroom with one key on a hook. To go in, you take the key and lock the door; anyone else has to wait outside until you come out and hang the key back up. The key is the mutex: only the holder gets exclusive access, and everyone else queues.

> [!tip] Why it matters
> - Prevents [[Race condition]] bugs where overlapping writes scramble shared data.
> - The most common building block for safe multithreaded code.
> - Underpins higher-level tools like thread-safe queues and counters.
> - Essential whenever multiple threads share mutable state.

## Example
A bank balance protected by a mutex in Python.

```python
import threading

balance = 0
lock = threading.Lock()   # a mutex

def deposit(amount):
    with lock:            # acquire on enter, release on exit
        global balance
        balance += amount # critical section: only one thread here
```

The `with lock:` block guarantees that only one thread runs the update at a time.

## Diagram
```mermaid
sequenceDiagram
    participant T1 as Thread 1
    participant M as Mutex
    participant T2 as Thread 2
    T1->>M: acquire (locks)
    T2->>M: acquire (must wait)
    T1->>M: release
    M-->>T2: now granted
    T2->>M: release
```

> [!warning] Common pitfalls
> - Forgetting to release the lock leaves other threads stuck forever.
> - Acquiring two mutexes in different orders across threads can cause a [[Deadlock]].
> - Locking too much code kills the performance benefit of multiple threads.
> - A plain mutex re-locked by the same thread can hang; use a recursive mutex if needed.

## Review
- What does mutex stand for?::Mutual exclusion. #flashcard
- How many threads can hold a mutex at once?::Exactly one. #flashcard
- What is the critical section?::The protected code where only one thread may run at a time. #flashcard

## Related concepts
- [[Lock]] — the general category a mutex belongs to
- [[Semaphore]] — allows several threads instead of just one
- [[Deadlock]] — the trap of mismatched mutex ordering
- [[Race condition]] — the bug a mutex prevents
- [[Thread]] — the unit of execution a mutex coordinates

> [!info]- Learn more
> - [Mutexes and threads - IBM Documentation](https://www.ibm.com/docs/en/i/7.4.0?topic=threads-mutexes)
> - [CS 341 Synchronization - University of Illinois](https://cs341.cs.illinois.edu/coursebook/Synchronization)
> - [What is Mutex - Lenovo Glossary](https://www.lenovo.com/us/en/glossary/what-is-mutex/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
