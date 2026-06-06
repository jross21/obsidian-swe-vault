---
title: "Deque"
aliases: []
tags: ["core-concepts/data-structures", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: intermediate
---

# Deque

> [!abstract] In a nutshell
> A double-ended queue where you can add and remove items from both the front and the back.

## What it is
A deque (pronounced "deck", short for double-ended queue) is a list-like collection that lets you add or remove items at either end. A normal [[Queue]] only lets you add at the back and remove from the front; a deque removes that restriction so both ends are fair game.

Because of that flexibility, a deque can behave like a [[Stack]] (push and pop from one end) or like a [[Queue]] (add at one end, take from the other) — it generalizes both.

Imagine a line of people where newcomers can join the front or the back, and people can leave from the front or the back. A regular queue is a polite single-file line; a deque is that same line but open at both doors.

> [!tip] Why it matters
> - Powers sliding-window algorithms, where you push new items on one end and drop stale ones off the other.
> - Used for undo/redo histories, browser back/forward navigation, and job scheduling.
> - A single deque can replace both a stack and a queue, simplifying code.
> - Efficient O(1) inserts and removals at both ends when backed by a doubly linked list or ring buffer.

## Example
```python
from collections import deque

d = deque()
d.append("b")        # add to back  -> [b]
d.appendleft("a")    # add to front -> [a, b]
d.append("c")        # add to back  -> [a, b, c]
d.pop()              # remove back  -> returns "c"
d.popleft()          # remove front -> returns "a"
```
Both ends support adding and removing, which is exactly what makes it a deque.

## Diagram
```mermaid
flowchart LR
    F[Front] -->|appendleft / popleft| A[item a]
    A --- B[item b]
    B --- C[item c]
    C -->|append / pop| R[Back]
```

> [!warning] Common pitfalls
> - Forgetting it is bounded in some libraries — a maxlen deque silently drops items from the far end when full.
> - Indexing into the middle of a deque is slow compared to an [[Array]]; deques shine at the ends, not the center.
> - Mixing up "left" (front) and "right" (back) method names leads to subtle ordering bugs.

## Review
What does deque stand for?::Double-ended queue — you can add or remove from both ends. #flashcard
How can a deque act like a stack?::By only pushing and popping from the same end. #flashcard
What operation is slow on a deque?::Accessing or inserting at an arbitrary middle position. #flashcard

## Related concepts
- [[Queue]] — a deque restricted to add-at-back, remove-at-front.
- [[Stack]] — a deque used from one end only.
- [[Circular buffer]] — a common way to implement a fixed-size deque.
- [[Linked list]] — a doubly linked list backs many deques.
- [[Abstract data type]] — the deque is an ADT with several implementations.

> [!info]- Learn more
> - [Double-ended queue — Wikipedia](https://en.wikipedia.org/wiki/Double-ended_queue)
> - [Deque Data Structure — Programiz](https://www.programiz.com/dsa/deque)
> - [Deque Data Structure — GeeksforGeeks](https://www.geeksforgeeks.org/dsa/deque-set-1-introduction-applications/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
