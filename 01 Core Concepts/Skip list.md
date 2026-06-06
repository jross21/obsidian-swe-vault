---
title: "Skip list"
aliases: []
tags: ["core-concepts/data-structures", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: advanced
---

# Skip list

> [!abstract] In a nutshell
> A layered linked list with express lanes that gives fast search without a tree's complexity.

## What it is
A skip list starts as an ordinary sorted [[Linked list]] — a chain of nodes where each points to the next. Searching such a list is slow because you have to walk node by node. A skip list fixes this by stacking extra "express lane" layers on top of the base chain. Higher layers contain fewer nodes, so each hop covers more ground.

To search, you start in the top express lane and move right until the next node would overshoot your target, then drop down a level and continue. By skipping over large chunks at the top and refining as you go down, you reach any item in roughly the same speed as a balanced tree — without the fiddly rebalancing code.

Picture a subway system. The express line has only a few stops far apart; the local line stops everywhere. You ride the express as far as you can, then transfer down to the local for the last short hops. A skip list works the same way, and decides each node's "highest line" with a coin flip.

> [!tip] Why it matters
> - **Tree-level speed, simpler code**: search, insert, and delete run in expected O(log n) time but are much easier to implement than [[Red-black tree|red-black]] or [[AVL tree|AVL trees]].
> - **Used in real systems**: databases, in-memory key-value stores (like Redis sorted sets), and indexes rely on skip lists.
> - **Good for concurrency**: because changes are local, skip lists are friendlier to lock-free, multi-threaded implementations than balanced trees.

## Example
```text
Level 2:  1 ----------- 9 ----------- 17
Level 1:  1 ----- 5 --- 9 ---- 13 --- 17
Level 0:  1 - 3 - 5 - 7 - 9 - 11 - 13 - 17   (full sorted list)

Searching for 13:
  Level 2: 1 -> 9 (next is 17, too big) -> drop down
  Level 1: 9 -> 13  found!
```
Instead of walking all 8 base nodes, the search took only a few hops through the upper lanes.

## Diagram
```mermaid
flowchart LR
    subgraph Express
      E1["1"] --> E2["9"] --> E3["17"]
    end
    subgraph Base
      B1["1"] --> B2["3"] --> B3["5"] --> B4["7"] --> B5["9"] --> B6["13"] --> B7["17"]
    end
    E1 -. drop .-> B1
    E2 -. drop .-> B5
```

> [!warning] Common pitfalls
> - **Forgetting it's probabilistic**: a bad run of coin flips can make it lopsided; performance is *expected* O(log n), not guaranteed.
> - **Wasting memory**: too many levels add pointer overhead with little speed gain — typically the level count is capped.
> - **Confusing it with a plain linked list**: without the express lanes you lose all the speed benefit.
> - **Concurrency bugs**: lock-free versions are tricky; updating pointers across multiple levels must be done carefully.

## Review
What problem do the upper "express lanes" of a skip list solve?::They let you skip over many nodes so search is O(log n) instead of O(n). #flashcard
How does a skip list decide how tall a new node is?::Randomly, like flipping a coin to promote the node to higher levels. #flashcard
Why pick a skip list over a balanced tree?::Similar O(log n) speed but much simpler to implement and concurrency-friendly. #flashcard

## Related concepts
- [[Linked list]] — the base structure a skip list builds on
- Binary search tree — an alternative for ordered fast lookup
- Balanced tree — what skip lists approximate without rebalancing logic
- [[Time complexity]] — explains the O(log n) search behavior
- Probabilistic data structures — the family skip lists belong to

> [!info]- Learn more
> - [Skip List — GeeksforGeeks](https://www.geeksforgeeks.org/dsa/skip-list/)
> - [Skip List — Brilliant](https://brilliant.org/wiki/skip-lists/)
> - [The Skip List Data Structure — Baeldung](https://www.baeldung.com/cs/skip-lists)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
