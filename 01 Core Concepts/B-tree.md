---
title: "B-tree"
aliases: []
tags: ["core-concepts/data-structures", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: advanced
---

# B-tree

> [!abstract] In a nutshell
> A balanced tree that keeps data sorted with many children per node, the backbone of database indexes.

## What it is
A B-tree is a self-balancing tree that stores keys in sorted order. Unlike a [[Binary tree]], where each node has at most two children, a B-tree node can hold many keys and have many children — often dozens or hundreds. This "fat and shallow" shape keeps the tree very short even with millions of entries.

That shallowness is the whole point for databases. Reading from disk is slow, and each node is sized to match one disk block. Because the tree is only a few levels deep, finding any record takes just a handful of disk reads. Real-world indexes with millions of rows often have a depth of only four or five.

Think of a giant library catalog organized by tabbed dividers. The top divider sends you to a section, the next to a sub-section, and so on. With wide dividers, you reach any book in just a few hops instead of flipping through every card.

> [!tip] Why it matters
> - It is the standard structure behind database indexes in MySQL, PostgreSQL, MongoDB, and many others.
> - Keeps search, insert, and delete all at O(log n) even as data grows huge.
> - Optimized for disk and SSD access, minimizing slow I/O operations.
> - A close variant, the B+ tree, stores all values in the leaves and chains them for fast range scans.
> - Supports range queries like "all orders between two dates" efficiently.

## Example
```text
A B-tree of order 4 (each node holds up to 3 keys):

              [ 10 | 20 ]
             /     |      \
      [3|7]    [12|15]   [25|30|40]

To find 15: start at root, 15 is between 10 and 20,
follow the middle child, find 15 there — just 2 hops.
```
Each node packs several keys, so even a tall dataset stays only a few levels deep.

## Diagram
```mermaid
flowchart TD
    R[Root: 10 and 20] --> A[3 and 7]
    R --> B[12 and 15]
    R --> C[25, 30, 40]
```

> [!warning] Common pitfalls
> - Confusing a B-tree with a binary tree — the B stands for balanced/broad, not binary.
> - Mixing up B-tree and B+ tree: only the B+ tree keeps all data in the leaves with linked siblings.
> - Assuming random inserts are free — keeping the tree balanced requires node splits and merges.

## Review
How does a B-tree differ from a binary tree?::Each node can hold many keys and have many children, keeping the tree short. #flashcard
Why are B-trees ideal for databases?::Their shallow shape minimizes slow disk reads, matching node size to disk blocks. #flashcard
What does the B+ tree variant add?::It stores all values in the leaves and links them, making range scans fast. #flashcard

## Related concepts
- Binary search tree — the simpler two-child cousin.
- [[Database index]] — the main real-world application of B-trees.
- [[Red-black tree]] — another balanced tree, used in memory rather than on disk.
- [[Big O notation]] — describes the O(log n) lookup cost.
- [[Tree]] — the broader family of hierarchical structures.

> [!info]- Learn more
> - [B-tree — Wikipedia](https://en.wikipedia.org/wiki/B-tree)
> - [B-trees and database indexes — PlanetScale](https://planetscale.com/blog/btrees-and-database-indexes)
> - [How Database B-Tree Indexing Works — Built In](https://builtin.com/data-science/b-tree-index)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
