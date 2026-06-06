---
title: "Race condition"
aliases: []
tags: ["core-concepts/concurrency", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Concurrency"
status: new
level: advanced
---

# Race condition

> [!abstract] In a nutshell
> A bug where the outcome depends on the unpredictable timing of concurrent operations.

## What it is
A race condition happens when two or more pieces of code run at the same time, share the same data, and the final result depends on who happens to finish first. Because that timing is unpredictable, the program might work fine a thousand times and then quietly produce the wrong answer on the next run.

The classic setup is a "read, change, write" sequence on shared data. Two workers both read the same starting value, both make their change based on that stale value, and both write back — so one of the updates gets silently overwritten.

Imagine two people editing the same shared shopping list at the same time. Both read "milk, eggs." One adds "bread" and saves; the other adds "butter" and saves a moment later, overwriting the first save. The list ends up with "butter" but lost "bread." Nobody made a mistake on purpose — the bad outcome came purely from the timing.

> [!tip] Why it matters
> - Race conditions cause bugs that are intermittent and maddeningly hard to reproduce — they vanish when you add logging or run a debugger.
> - They can corrupt data, crash programs, or create security holes (for example, checking a permission and then using it a moment later, after it has changed).
> - Any time you have [[Concurrency]], shared mutable state, and no coordination, you risk one.

## Example
```python
# Two threads run increment() at the same time on a shared counter.
balance = 100

def deposit(amount):
    global balance
    current = balance      # read   (both threads may read 100)
    current = current + amount
    balance = current      # write  (one write clobbers the other)

# Thread A deposits 50, Thread B deposits 30.
# Expected final balance: 180. Actual: sometimes 150 or 130.
```
Both threads read `100` before either writes back, so one deposit is lost.

## Diagram
```mermaid
sequenceDiagram
    participant A as Thread A
    participant M as Shared balance
    participant B as Thread B
    A->>M: read 100
    B->>M: read 100
    A->>M: write 150
    B->>M: write 130
    Note over M: Final = 130, A's update lost
```

> [!warning] Common pitfalls
> - Assuming a single line like `count += 1` is safe — it is actually read, add, then write, and can be interrupted in the middle.
> - "It worked on my machine" — race conditions hide until load, timing, or a different CPU exposes them.
> - Adding a [[Lock]] around only part of the shared access, leaving a gap that still races.
> - Confusing a race condition with a [[Deadlock]]; a race produces a wrong result, a deadlock produces a frozen program.

## Review
What makes a race condition's bugs so hard to find::They are intermittent and timing-dependent, so they rarely reproduce on demand. #flashcard
What basic ingredients create a race condition::Concurrent execution plus shared mutable data plus no coordination. #flashcard
How do you typically prevent a race condition::Synchronize access to shared data with a lock, mutex, or atomic operation. #flashcard

## Related concepts
- [[Concurrency]] — running multiple tasks at once, the setting where races occur.
- [[Lock]] — a tool to give one task exclusive access and prevent races.
- [[Mutex]] — a specific lock that enforces mutual exclusion.
- [[Atomic operation]] — an indivisible operation that cannot be interrupted mid-way.
- [[Deadlock]] — a related concurrency bug where tasks freeze waiting on each other.

> [!info]- Learn more
> - [Race condition - GeeksforGeeks](https://www.geeksforgeeks.org/operating-systems/race-condition-in-operating-systems/)
> - [What is a Race Condition? - TechTarget](https://www.techtarget.com/searchstorage/definition/race-condition)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
