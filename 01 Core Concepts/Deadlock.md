---
title: "Deadlock"
aliases: []
tags: ["core-concepts/concurrency", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Concurrency"
status: new
level: advanced
---

# Deadlock

> [!abstract] In a nutshell
> A standstill where two or more threads each wait forever for a resource the other holds.

## What it is
A deadlock is a frozen state where threads (or processes) are stuck waiting on each other and none can move forward. Thread A holds resource 1 and wants resource 2; thread B holds resource 2 and wants resource 1. Neither will let go of what it has until it gets the other, so both wait forever. The program appears to hang with no error.

Computer scientists identified four conditions that must all be true for a deadlock to happen, known as the Coffman conditions: mutual exclusion (a resource can only be held by one at a time), hold and wait (you keep what you have while requesting more), no preemption (resources cannot be forcibly taken back), and circular wait (a loop of threads each waiting on the next). Break any one of these and deadlock becomes impossible.

Picture two people at a narrow doorway, each insisting "you go first." Person A waits for B to move; B waits for A to move. Both are polite, both are stuck, and nobody passes through. That mutual, circular waiting is exactly a deadlock.

> [!tip] Why it matters
> - A common and frustrating bug in any system using [[Lock]]s or shared resources.
> - Causes silent hangs that are hard to reproduce and debug.
> - Understanding the four conditions tells you how to prevent it.
> - Databases and operating systems include deadlock detection for this reason.

## Example
Two threads grabbing two locks in opposite orders.

```python
# Thread 1                     # Thread 2
with lock_a:                   with lock_b:
    with lock_b:                   with lock_a:
        work()                         work()
# Thread 1 holds A, waits for B
# Thread 2 holds B, waits for A  -> deadlock
```

The fix is to always acquire locks in the same global order (always A before B).

## Diagram
```mermaid
flowchart LR
    T1["Thread 1 holds Lock A"] -->|wants| LB["Lock B"]
    T2["Thread 2 holds Lock B"] -->|wants| LA["Lock A"]
    LB --> T2
    LA --> T1
```

> [!warning] Common pitfalls
> - Acquiring multiple locks in inconsistent orders across the codebase.
> - Holding a lock while calling code that itself tries to acquire locks.
> - Confusing a deadlock (mutual waiting) with livelock (threads active but stuck) or starvation.
> - Assuming "it works on my machine" means it is safe; deadlocks appear under specific timing.

## Review
- In one sentence, what is a deadlock?::A state where threads each wait forever for resources the others hold. #flashcard
- Name the four Coffman conditions for deadlock.::Mutual exclusion, hold and wait, no preemption, and circular wait. #flashcard
- What is a simple way to prevent lock-ordering deadlocks?::Always acquire locks in the same consistent global order. #flashcard

## Related concepts
- [[Lock]] — deadlocks arise from mismanaged locks
- [[Mutex]] — a common resource involved in deadlocks
- [[Semaphore]] — can also be part of a deadlock cycle
- [[Race condition]] — a related concurrency bug, but not the same as deadlock
- [[Thread]] — the entities that get stuck waiting

> [!info]- Learn more
> - [Deadlock (computer science) - Wikipedia](https://en.wikipedia.org/wiki/Deadlock_(computer_science))
> - [Conditions for Deadlock in Operating System - GeeksforGeeks](https://www.geeksforgeeks.org/operating-systems/conditions-for-deadlock-in-operating-system/)
> - [Concept and Principles of Deadlock - Engineering LibreTexts](https://eng.libretexts.org/Courses/Delta_College/Introduction_to_Operating_Systems/11:_Concurrency-__Deadlock_and_Starvation/11.01:_Concept_and_Principles_of_Deadlock)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
