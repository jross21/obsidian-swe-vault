---
title: "Heap (data structure)"
aliases: ["Heap (data structure)"]
tags: ["core-concepts/data-structures", "type/concept", "topic/data"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: intermediate
---

# Heap

> [!abstract] In a nutshell
> A tree-based structure that always keeps the smallest (or largest) item easy to reach, powering priority queues.

## What it is
A heap is a special kind of [[Binary tree]] that keeps one extreme value — either the smallest or the largest — sitting right at the top, always ready to grab. In a **min-heap**, every parent is smaller than its children, so the smallest item is the root. In a **max-heap**, every parent is larger, so the largest item is the root.

The heap doesn't bother fully sorting everything. It only enforces that loose parent-child rule, which is enough to make finding the top item instant while still allowing fast inserts and removals.

Think of a hospital emergency room. Patients aren't seen in the order they arrived; the most urgent case is always seen next. The triage system keeps the most critical patient "on top" no matter when they walked in. A heap does the same thing with data: the highest-priority item is always reachable first.

> [!tip] Why it matters
> - **Priority queues**: a heap is the standard way to build a queue where the most important item comes out first, not the oldest.
> - **Efficient scheduling**: operating systems and task runners use heaps to pick the next job.
> - **Key algorithms**: Dijkstra's shortest-path and Huffman coding rely on heaps.
> - **Speed**: getting the top item is O(1), and inserting or removing is O(log n).

## Example
```python
import heapq

tasks = []
heapq.heappush(tasks, (2, "email"))      # (priority, task)
heapq.heappush(tasks, (1, "fix outage")) # lower number = higher priority
heapq.heappush(tasks, (3, "lunch"))

print(heapq.heappop(tasks))  # (1, "fix outage") -> most urgent first
```
Python's `heapq` is a min-heap, so the lowest priority number bubbles to the top and comes out first.

## Diagram
```mermaid
flowchart TB
    Root["1 root smallest"] --> A["3"]
    Root --> B["2"]
    A --> C["7"]
    A --> D["5"]
    B --> E["4"]
```

> [!warning] Common pitfalls
> - **Expecting it to be fully sorted**: a heap only guarantees the root is the min or max. The rest is loosely ordered, not sorted.
> - **Mixing up min and max**: pushing data into the wrong heap type gives you the opposite extreme. Many languages default to a min-heap.
> - **Using it for searching arbitrary values**: a heap is great for the top item but slow for finding some middle value — use a [[Binary tree]] or Hash table for that.
> - **Forgetting it's a complete tree**: a heap fills each level left to right; breaking that shape breaks the efficient array-based storage.

## Review
Where is the smallest item in a min-heap?::At the root (the top of the tree). #flashcard
What data structure is most commonly built on top of a heap?::A priority queue. #flashcard
Does a heap keep all its elements fully sorted?::No — it only guarantees the root is the minimum or maximum. #flashcard

## Connections
prerequisite:: [[Queue]]

## Related concepts
- [[Binary tree]] — the tree shape a heap is built on.
- [[Queue]] — a heap powers a priority queue, an upgraded queue.
- [[Tree]] — the broader family heaps belong to.
- Hash table — better than a heap for looking up arbitrary keys.
- [[Big O notation]] — explains the O(1) top access and O(log n) updates.

> [!info]- Learn more
> - [Introduction to Priority Queue - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/priority-queue-set-1-introduction/)
> - [Priority Queue Data Structure - Programiz](https://www.programiz.com/dsa/priority-queue)
> - [heapq — Heap queue algorithm (Python docs)](https://docs.python.org/3/library/heapq.html)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
