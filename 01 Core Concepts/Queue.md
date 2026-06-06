---
title: "Queue"
aliases: []
tags: ["core-concepts/data-structures", "type/concept", "topic/data"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: beginner
---

# Queue

> [!abstract] In a nutshell
> A first-in, first-out (FIFO) collection where items are added at the back and removed from the front.

## What it is
A queue is a way of organizing items so that they leave in the same order they arrived. You add a new item to the **back** of the line (called an **enqueue**) and you remove an item from the **front** of the line (called a **dequeue**).

Because the first thing you put in is the first thing that comes out, this is called **FIFO**: First In, First Out.

Think of a checkout line at a grocery store. The person who got in line first is served first, and new arrivals join at the back. Nobody jumps the line. A queue in code follows the exact same fairness rule.

> [!tip] Why it matters
> - **Task scheduling**: jobs waiting to run (print jobs, background tasks) are handled in arrival order.
> - **Handling requests**: web servers often queue incoming requests so none get skipped.
> - **Breadth-first search**: exploring a [[Graph (data structure)|graph]] level by level uses a queue.
> - It guarantees fairness: items are processed in the order they came in.

## Example
```python
from collections import deque

queue = deque()
queue.append("alice")    # enqueue (join the back)
queue.append("bob")
queue.append("carol")

print(queue.popleft())   # "alice" -> first in, first out
print(queue.popleft())   # "bob"
```
`popleft` always removes the person who has been waiting the longest, just like a real line.

## Diagram
```mermaid
flowchart LR
    In["enqueue (back)"] --> C["carol"]
    C --> B["bob"]
    B --> A["alice"]
    A --> Out["dequeue (front)"]
```

> [!warning] Common pitfalls
> - **Confusing it with a [[Stack]]**: a queue is FIFO, a stack is LIFO. They are opposites.
> - **Using a plain list inefficiently**: removing from the front of a normal [[Array]] can be slow because everything shifts. Use a purpose-built queue (like Python's `deque`).
> - **Dequeuing an empty queue**: this errors out in many languages, so check `isEmpty` first.
> - **Assuming priority**: a basic queue ignores importance. If you need urgent items first, use a priority queue backed by a [[Heap (data structure)|heap]].

## Review
What does FIFO stand for?::First In, First Out — items leave in the same order they arrived. #flashcard
What are the two main queue operations?::enqueue (add to the back) and dequeue (remove from the front). #flashcard
Name one real-world use of a queue.::Print job scheduling, web request handling, or breadth-first search. #flashcard

## Connections
contrast:: [[Stack]]

## Related concepts
- [[Stack]] — the opposite ordering (LIFO) where the newest item leaves first.
- [[Heap (data structure)]] — backs a priority queue when order should depend on importance.
- [[Array]] — one way to implement a queue.
- [[Linked list]] — another structure that can back a queue efficiently.
- [[Graph (data structure)]] — breadth-first traversal relies on a queue.

> [!info]- Learn more
> - [Queue Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/queue-data-structure/)
> - [Introduction to Queue Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/introduction-to-queue-data-structure-and-algorithm-tutorials/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
