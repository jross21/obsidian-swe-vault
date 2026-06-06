---
title: "Red-black tree"
aliases: []
tags: ["core-concepts/data-structures", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: advanced
---

# Red-black tree

> [!abstract] In a nutshell
> A self-balancing binary search tree using color rules, common in language standard libraries.

## What it is
A red-black tree is a Binary search tree that stays balanced by tagging each node with a color — red or black — and obeying a small set of coloring rules. Those rules guarantee that no path from the root to a leaf is more than twice as long as any other, which keeps the tree's height under control and operations fast.

The rules are: the root is black, red nodes can't have red children, and every path from a node down to its leaves passes through the same number of black nodes. After an insert or delete, the tree restores these rules with a mix of recoloring and rotations. The payoff is guaranteed O(log n) search, insert, and delete — with fewer rotations on updates than a stricter [[AVL tree]].

Imagine a corporate org chart with a rule that you can never have two "red" temporary managers stacked directly on top of each other, and every chain of command must pass the same number of permanent "black" managers. Those constraints stop any one branch from growing wildly taller than the rest.

> [!tip] Why it matters
> - Backs the ordered map and set types in many standard libraries — Java's TreeMap, C++'s std::map, and more.
> - Balances faster updates against slightly slower lookups compared to AVL trees, making it a great all-rounder.
> - Used inside the Linux kernel's scheduler and memory management.
> - Keeps data sorted while supporting efficient range and ordered traversal.

## Example
```text
Insert keys, then recolor/rotate to satisfy the rules:

        13(B)
       /     \
     8(R)    17(R)
    /   \    /    \
  1(B) 11(B) 15(B) 25(B)

Every root-to-leaf path crosses the same number of black nodes,
so the tree never gets too lopsided.
```
The colors are bookkeeping that keeps the tree balanced as items are added or removed.

## Diagram
```mermaid
flowchart TD
    R[Root 13 black] --> A[8 red]
    R --> B[17 red]
    A --> C[1 black]
    A --> D[11 black]
    B --> E[15 black]
    B --> F[25 black]
```

> [!warning] Common pitfalls
> - Forgetting the root and leaves must be black, which breaks the balancing guarantee.
> - Allowing a red node to have a red child violates the rules and lets the tree skew.
> - Treating colors as meaningful data — they exist only to maintain balance.
> - Expecting AVL-level balance: red-black trees can be up to twice as tall, so lookups are slightly slower.

## Review
What two colors do red-black tree nodes use, and why?::Red and black, to enforce rules that keep the tree balanced. #flashcard
What rule prevents long unbalanced paths?::Every root-to-leaf path must pass through the same number of black nodes. #flashcard
Where are red-black trees commonly used?::In ordered map and set implementations like Java's TreeMap and C++'s std::map. #flashcard

## Related concepts
- Binary search tree — the base structure red-black trees balance.
- [[AVL tree]] — a more strictly balanced alternative.
- [[B-tree]] — a balanced tree built for disk rather than memory.
- [[Big O notation]] — describes the O(log n) guarantee.
- [[Hash map]] — an unordered alternative for key-value storage.

> [!info]- Learn more
> - [Red-black tree — Wikipedia](https://en.wikipedia.org/wiki/Red%E2%80%93black_tree)
> - [Red-Black Tree — Programiz](https://www.programiz.com/dsa/red-black-tree)
> - [Red-Black Trees Explained with Examples — freeCodeCamp](https://www.freecodecamp.org/news/red-black-trees/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
