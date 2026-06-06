---
title: "AVL tree"
aliases: []
tags: ["core-concepts/data-structures", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: advanced
---

# AVL tree

> [!abstract] In a nutshell
> A self-balancing binary search tree that rotates nodes to keep its height small.

## What it is
An AVL tree is a Binary search tree that automatically keeps itself balanced. The danger with a plain binary search tree is that inserting values in sorted order makes it degenerate into a long chain — basically a [[Linked list]] — and searches slow to O(n). An AVL tree prevents that.

It does so with a balance factor: for every node, the heights of its left and right subtrees may differ by at most one. After any insert or delete, if a node breaks that rule, the tree performs small rearrangements called rotations to restore balance. There are four rotation cases — left, right, left-right, and right-left — and they fix the imbalance without disturbing the sorted order. The result is guaranteed O(log n) search, insert, and delete. AVL is named after its inventors, Adelson-Velsky and Landis.

Think of a librarian who reshelves books the instant one shelf gets taller than its neighbors by more than one book, sliding things over so every aisle stays roughly the same height. You never have to walk far to find anything.

> [!tip] Why it matters
> - Guarantees fast O(log n) operations even with adversarial input order.
> - Stricter balancing than a [[Red-black tree]] means slightly faster lookups, at the cost of more rotations on updates.
> - Good for read-heavy workloads where searches vastly outnumber changes.
> - Teaches the core idea of self-balancing that databases and language libraries rely on.

## Example
```text
Insert 1, 2, 3 into a plain BST -> it leans into a chain:

    1
     \
      2
       \
        3

An AVL tree detects the imbalance at 1 and rotates left:

      2
     / \
    1   3   <- balanced, height stays small
```
The single rotation turns a lopsided chain back into a short, balanced tree.

## Diagram
```mermaid
flowchart TD
    A[Insert breaks balance factor] --> B{Which case?}
    B -->|Left-Left| C[Right rotation]
    B -->|Right-Right| D[Left rotation]
    B -->|Left-Right| E[Left then right rotation]
    B -->|Right-Left| F[Right then left rotation]
    C --> G[Tree rebalanced, height O of log n]
    D --> G
    E --> G
    F --> G
```

> [!warning] Common pitfalls
> - Recomputing heights wrong leads to incorrect balance factors and broken trees.
> - Choosing the wrong rotation case (especially the double rotations) reintroduces imbalance.
> - Using AVL for write-heavy workloads — its frequent rotations can cost more than a red-black tree.

## Review
What does an AVL tree keep within one for every node?::The difference in height between its left and right subtrees, called the balance factor. #flashcard
What operation restores balance after an insert?::A rotation — left, right, or a left-right or right-left double rotation. #flashcard
What time complexity does an AVL tree guarantee?::O(log n) for search, insert, and delete. #flashcard

## Related concepts
- Binary search tree — the structure AVL adds balancing to.
- [[Red-black tree]] — a looser-balancing alternative with cheaper updates.
- [[B-tree]] — a balanced tree optimized for disk instead of memory.
- [[Big O notation]] — describes the guaranteed O(log n) behavior.
- [[Tree]] — the broader hierarchical structure family.

> [!info]- Learn more
> - [AVL tree — Wikipedia](https://en.wikipedia.org/wiki/AVL_tree)
> - [AVL Tree — Programiz](https://www.programiz.com/dsa/avl-tree)
> - [AVL Tree Insertion, Rotation, and Balance Factor Explained — freeCodeCamp](https://www.freecodecamp.org/news/avl-tree-insertion-rotation-and-balance-factor/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
