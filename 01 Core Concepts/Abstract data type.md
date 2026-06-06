---
title: "Abstract data type"
aliases: []
tags: ["core-concepts/data-structures", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: intermediate
---

# Abstract data type

> [!abstract] In a nutshell
> A description of a data structure by what it does — its operations — independent of how it's actually built.

## What it is
An abstract data type (ADT) is a way of describing data purely by its behavior: what values it can hold and what operations you can perform on it. It deliberately says nothing about how those operations are implemented under the hood. You agree on the "contract" first, and worry about the machinery later.

For example, a [[Stack]] is an ADT defined by two main moves: push something on top, and pop the top thing off. That definition doesn't care whether the stack is built from an [[Array]] or a [[Linked list]] — both honor the same contract.

Think of it like ordering at a coffee shop. You ask for "a latte" — that's the abstract operation. You don't specify which machine, which grinder, or which barista's technique makes it. The menu is the abstract data type; the kitchen is the implementation.

> [!tip] Why it matters
> - Lets you reason about data in terms of meaning, not plumbing.
> - Decouples code that uses a structure from the code that builds it, so you can swap implementations without breaking callers.
> - Forms the basis of [[Encapsulation]] and clean [[API]] design.
> - Most standard-library collections (lists, maps, sets) are ADTs with several concrete implementations.

## Example
```python
# The "Stack" ADT contract: push, pop, peek, is_empty.
# Here implemented with a list — but callers don't need to know that.
class Stack:
    def __init__(self): self._items = []
    def push(self, x): self._items.append(x)
    def pop(self):     return self._items.pop()
    def peek(self):    return self._items[-1]
    def is_empty(self): return not self._items
```
The visible behavior (the four operations) is the ADT; the `list` inside is one possible implementation that could be swapped for another.

## Diagram
```mermaid
flowchart TD
    A[Abstract data type: the contract] --> B[Operations: push, pop, peek]
    A --> C[Hidden implementation]
    C --> D[Array-based]
    C --> E[Linked-list-based]
```

> [!warning] Common pitfalls
> - Confusing the ADT with a specific implementation — a "stack" is the idea, not the array.
> - Leaking implementation details through the interface, which defeats the purpose.
> - Assuming performance: two implementations of the same ADT can have very different speeds.

## Review
What is an abstract data type?::A definition of a data structure by its operations and behavior, not its implementation. #flashcard
Name one ADT and a way to implement it.::A stack, which can be implemented with an array or a linked list. #flashcard
Why are ADTs useful?::They let you swap implementations without changing code that depends on the behavior. #flashcard

## Related concepts
- [[Stack]] — a classic ADT defined by push and pop.
- [[Queue]] — an ADT defined by enqueue and dequeue.
- [[Encapsulation]] — hiding implementation details behind an interface.
- [[Data structure]] — the concrete realization of an ADT.
- [[Interface]] — the contract callers rely on.

> [!info]- Learn more
> - [Abstract data type — Wikipedia](https://en.wikipedia.org/wiki/Abstract_data_type)
> - [Abstract Data Types — GeeksforGeeks](https://www.geeksforgeeks.org/dsa/abstract-data-types/)
> - [What Is Abstract Data Type? — Baeldung on Computer Science](https://www.baeldung.com/cs/adt)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
