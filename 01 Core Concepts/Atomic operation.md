---
title: "Atomic operation"
aliases: []
tags: ["core-concepts/concurrency", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Concurrency"
status: new
level: advanced
---

# Atomic operation

> [!abstract] In a nutshell
> An operation that completes fully or not at all, with no other thread seeing a half-done state.

## What it is
An atomic operation is one that the computer treats as a single, indivisible step. Once it starts, it runs all the way to the end before anything else can touch the same data. There is no moment where another thread can peek in and catch it half-finished.

The word "atomic" comes from the Greek for "uncuttable." The point is that you cannot slice the operation into smaller observable pieces. This is exactly what stops [[Race condition|race conditions]] caused by interrupted "read, change, write" sequences.

Think of a vending machine that only dispenses a snack after it has fully accepted your coins. You never end up in a halfway state where it took your money but gave nothing, or gave a snack without charging. The transaction either fully happens or doesn't — that all-or-nothing guarantee is atomicity.

> [!tip] Why it matters
> - Atomic operations let multiple threads safely update shared data without a heavyweight [[Lock]].
> - They are the building blocks for higher-level safety tools like counters, flags, and lock-free data structures.
> - A common hardware primitive, compare-and-swap (CAS), updates a value only if it still holds the expected value — guaranteeing your change is based on up-to-date data.

## Example
```java
import java.util.concurrent.atomic.AtomicInteger;

AtomicInteger counter = new AtomicInteger(0);

// Safe even when many threads call this at once:
counter.incrementAndGet();  // read, add, write happen as ONE atomic step
```
Unlike a plain `counter++`, this increment cannot be interrupted partway, so no update is ever lost.

## Diagram
```mermaid
flowchart TD
    A[Thread wants to update value] --> B{Atomic compare-and-swap}
    B -->|Value still as expected| C[Apply new value, succeed]
    B -->|Value changed by another thread| D[Fail, retry with fresh value]
    D --> B
```

> [!warning] Common pitfalls
> - Assuming everyday operations like `i++` are atomic — in most languages they are not.
> - Making each step atomic but the whole sequence not atomic; combining several atomic ops does not make the group atomic.
> - Overusing atomics where the logic is complex — sometimes a plain [[Lock]] is clearer and just as fast.
> - Forgetting that atomicity protects against interruption, not against logical mistakes in your code.

## Review
What does "atomic" mean for an operation::It runs fully or not at all, with no observable half-finished state. #flashcard
What does compare-and-swap (CAS) do::Updates a value only if it still equals the expected value, as one atomic step. #flashcard
Is `count++` atomic in most languages::No — it is a read, add, and write that can be interrupted between steps. #flashcard

## Related concepts
- [[Race condition]] — the bug that atomic operations are designed to prevent.
- [[Concurrency]] — the context where atomicity becomes important.
- [[Lock]] — an alternative, heavier way to guarantee exclusive access.
- [[Mutex]] — a lock primitive often built on top of atomic operations.
- [[Transaction]] — applies the same all-or-nothing idea to databases.

> [!info]- Learn more
> - [Compare-and-swap - Wikipedia](https://en.wikipedia.org/wiki/Compare-and-swap)
> - [Compare and Swap - Jenkov](https://jenkov.com/tutorials/java-concurrency/compare-and-swap.html)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
