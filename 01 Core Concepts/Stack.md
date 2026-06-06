---
title: "Stack"
aliases: []
tags: ["core-concepts/data-structures", "type/concept", "topic/data"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: beginner
---

# Stack

> [!abstract] In a nutshell
> A last-in, first-out (LIFO) collection where you add and remove items only from the top.

## What it is
A stack is a way of organizing a pile of items so that the only one you can touch is the one on top. You can put a new item on top (called a **push**) and you can take the top item off (called a **pop**). You cannot reach into the middle of the pile.

Because the last thing you put on is the first thing you take off, this is called **LIFO**: Last In, First Out.

Think of a stack of plates in a cafeteria. You add clean plates to the top of the spring-loaded holder, and the next person grabs the plate from the top. The plate you added most recently is the one that leaves first. A stack in code works exactly the same way.

> [!tip] Why it matters
> - **Undo/redo** in editors: each action is pushed, and "undo" pops the most recent one.
> - **The call stack**: when one function calls another, the computer pushes a record onto a stack and pops it when the function finishes.
> - **Browser back button**: pages you visit are pushed; "back" pops the latest.
> - Stacks are simple and fast: push and pop are constant-time, O(1).

## Example
```python
stack = []
stack.append("page1")   # push
stack.append("page2")   # push
stack.append("page3")   # push

print(stack.pop())      # "page3" -> last in, first out
print(stack.pop())      # "page2"
```
Each `pop` removes the most recently added item, just like hitting "back" in a browser.

## Diagram
```mermaid
flowchart TB
    Push["push adds here"] --> T
    subgraph Stack
        direction TB
        T["page3 top"]
        M["page2"]
        B["page1 bottom"]
    end
    T --> Pop["pop removes from here"]
```

> [!warning] Common pitfalls
> - **Popping an empty stack**: trying to remove from an empty stack causes an error in many languages. Always check first.
> - **Confusing it with a [[Queue]]**: a stack is LIFO, a queue is FIFO. They are opposites.
> - **Forgetting the size limit**: a runaway program that keeps pushing (like infinite [[Recursion]]) can overflow the call stack.
> - **Reaching into the middle**: a true stack only exposes the top; if you need random access, you want an [[Array]] instead.

## Review
What does LIFO stand for?::Last In, First Out — the most recently added item is removed first. #flashcard
What are the two main stack operations?::push (add to the top) and pop (remove from the top). #flashcard
Name one real-world use of a stack.::Undo functionality, the function call stack, or the browser back button. #flashcard

## Connections
contrast:: [[Queue]]

## Related concepts
- [[Queue]] — the opposite ordering (FIFO) where the first item in leaves first.
- [[Array]] — often used to implement a stack under the hood.
- [[Linked list]] — another structure that can back a stack.
- [[Recursion]] — relies on the call stack to track nested calls.
- [[Big O notation]] — describes why push and pop are O(1).

> [!info]- Learn more
> - [Stack Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/stack-data-structure/)
> - [Python Stack: Implementing LIFO Data Structures - DataCamp](https://www.datacamp.com/tutorial/python-stack)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
