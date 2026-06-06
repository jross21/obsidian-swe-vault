---
title: "Stack vs Queue"
tags: ["comparison", "type/comparison", "topic/data"]
status: new
level: beginner
---

# Stack vs Queue

> A [[Stack]] removes the most recently added item first (LIFO), while a [[Queue]] removes the oldest item first (FIFO).

## TL;DR
Reach for a [[Stack]] when the last thing in should come out first, like undo history or call frames; reach for a [[Queue]] when items should be handled in arrival order, like a print spooler or task pipeline.

## Side by side
| Aspect | [[Stack]] | [[Queue]] |
| --- | --- | --- |
| Order | LIFO (last in, first out) | FIFO (first in, first out) |
| Add operation | Push to top | Enqueue at back |
| Remove operation | Pop from top | Dequeue from front |
| Access point | One end only | Both ends (add back, remove front) |
| Mental model | Stack of plates | Line at a checkout |
| Common uses | Undo, recursion, expression parsing | Scheduling, buffering, BFS |
| Core ops cost | O(1) push and pop | O(1) enqueue and dequeue |

## When to use which
- **Choose [[Stack]] when** … you need to reverse order, track nested context, or back out the most recent action first.
- **Choose [[Queue]] when** … you must preserve arrival order, smooth out bursts with a buffer, or process work fairly first-come-first-served.

## Related
- [[Stack]]
- [[Queue]]
- [[Data structure]]
- [[Breadth-first search]]

---
*A cheat sheet · part of [[Comparisons & Cheat Sheets (MOC)|Comparisons]]*
