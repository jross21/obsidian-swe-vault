---
title: "Priority queue"
aliases: []
tags: ["core-concepts/data-structures", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: intermediate
---

# Priority queue

> [!abstract] In a nutshell
> A queue where each item has a priority and the highest-priority item is always served first.

## What it is
A priority queue is a collection where every item carries a priority. Instead of serving items in the order they arrived (like a normal [[Queue]]), it always hands you the most important one next, regardless of when it was added.

It is an [[Abstract data type]] — you can implement it many ways — but it is most often built on a [[Heap]], a tree-shaped structure that keeps the top-priority item cheap to find and remove. That gives fast O(log n) inserts and removals.

Think of a hospital emergency room. Patients don't get treated strictly first-come-first-served; someone with a life-threatening injury jumps ahead of someone with a sprained ankle, even if they arrived later. The triage nurse runs a priority queue.

> [!tip] Why it matters
> - Drives shortest-path algorithms like Dijkstra's, where you always expand the cheapest frontier node.
> - Used in task schedulers, event simulations, and bandwidth/network packet management.
> - Powers "top-K" problems: keep the K most relevant items efficiently.
> - Lets a system handle urgent work without scanning the whole list each time.

## Example
```python
import heapq

pq = []
heapq.heappush(pq, (2, "write tests"))
heapq.heappush(pq, (1, "fix outage"))   # lower number = higher priority
heapq.heappush(pq, (3, "update docs"))

heapq.heappop(pq)   # -> (1, "fix outage")  served first
heapq.heappop(pq)   # -> (2, "write tests")
```
Even though "fix outage" was added second, its higher priority means it comes out first.

## Diagram
```mermaid
flowchart TD
    I[Insert items with priorities] --> H{Min-heap orders by priority}
    H --> O[Pop always returns highest priority]
    O --> N[Next item: fix outage, priority 1]
```

> [!warning] Common pitfalls
> - Confusing min-heaps and max-heaps: decide whether smaller numbers mean higher or lower priority.
> - Assuming order among equal priorities — most priority queues are not stable, so ties can come out in any order.
> - Expecting fast lookup of arbitrary items: finding a non-top element is slow.

## Review
How does a priority queue decide what to serve next?::It serves the item with the highest priority, not the one that arrived first. #flashcard
What data structure usually backs a priority queue?::A heap, giving O(log n) insert and remove. #flashcard
Name a real algorithm that relies on a priority queue.::Dijkstra's shortest-path algorithm. #flashcard

## Related concepts
- [[Queue]] — the plain FIFO version without priorities.
- [[Heap]] — the usual implementation of a priority queue.
- [[Abstract data type]] — a priority queue is an ADT.
- [[Binary tree]] — heaps are a kind of complete binary tree.
- [[Big O notation]] — describes the O(log n) cost of its operations.

> [!info]- Learn more
> - [Priority queue — Wikipedia](https://en.wikipedia.org/wiki/Priority_queue)
> - [Priority Queue Data Structure — Programiz](https://www.programiz.com/dsa/priority-queue)
> - [Heaps and Priority Queues — HackerEarth](https://www.hackerearth.com/practice/notes/heaps-and-priority-queues/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
