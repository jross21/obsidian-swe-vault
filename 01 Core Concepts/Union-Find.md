---
title: "Union-Find"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: advanced
---

# Union-Find

> [!abstract] In a nutshell
> A data structure/algorithm for tracking which elements belong to the same group, with near-constant merges.

## What it is
Union-Find (also called a disjoint-set structure) keeps track of a bunch of items split into separate groups, and answers two questions extremely fast: "are these two items in the same group?" and "merge these two groups into one." Every group is identified by a single representative item, like a team captain.

It supports two core operations. **Find** tells you which group an item belongs to by returning that group's representative. **Union** merges two groups by making one representative point to the other. To check if two items are connected, you just compare the representatives that Find returns. Two clever tricks — *path compression* (flattening the chain to the representative) and *union by rank* (attaching the smaller group under the larger) — make these operations run in nearly constant time.

Think of it like merging friend circles at a party. Each circle has one person everyone points to as "the leader." When two circles merge, one leader starts pointing to the other, and now everyone in both circles shares a single leader. To ask "are Alice and Bob in the same circle?" you just check whether they end up at the same leader.

> [!tip] Why it matters
> - **Network connectivity**: quickly tell if two computers (or people) are in the same connected cluster.
> - **Kruskal's algorithm**: builds a Minimum spanning tree by merging components and skipping edges that would form a cycle.
> - **Grouping problems**: detecting connected regions in images, grouping accounts, or finding Connected components in a [[Graph]].
> - It's beloved in competitive programming because merges and queries are almost free.

## Example
```python
parent = list(range(6))  # 6 items, each its own group at first

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]  # path compression
        x = parent[x]
    return x

def union(a, b):
    parent[find(a)] = find(b)

union(0, 1)
union(1, 2)
print(find(0) == find(2))  # True  (0,1,2 now one group)
print(find(0) == find(3))  # False (3 is still alone)
```
After two unions, items 0, 1, and 2 share a representative, so they're reported as the same group.

## Diagram
```mermaid
flowchart TD
    subgraph After_Union
      A0["0"] --> A2["2 (root)"]
      A1["1"] --> A2
    end
    subgraph Separate
      B3["3 (root)"]
    end
```

> [!warning] Common pitfalls
> - **Skipping the optimizations**: without path compression and union by rank, Find can degrade to a slow linked chain.
> - **Comparing items directly**: always compare the results of Find, not the raw items, to test membership.
> - **Expecting to split groups**: standard Union-Find only merges; it can't efficiently undo a union.
> - **Off-by-one with item indices**: make sure every item starts as its own parent.

## Review
What two operations define Union-Find?::Find (which group an item is in) and Union (merge two groups). #flashcard
How do you check if two items are in the same group?::Compare the representatives returned by Find for each item. #flashcard
What two tricks make Union-Find near-constant time?::Path compression and union by rank (or size). #flashcard

## Related concepts
- [[Graph]] — Union-Find finds connected components within a graph
- Minimum spanning tree — Kruskal's algorithm relies on Union-Find
- Connected components — the groups Union-Find tracks
- [[Tree]] — each disjoint set is stored as a shallow tree
- Amortized analysis — explains the "near-constant" time guarantee

> [!info]- Learn more
> - [Disjoint-set data structure — Wikipedia](https://en.wikipedia.org/wiki/Disjoint-set_data_structure)
> - [Introduction to Disjoint Set — GeeksforGeeks](https://www.geeksforgeeks.org/dsa/introduction-to-disjoint-set-data-structure-or-union-find-algorithm/)
> - [Disjoint-set (Union-Find) — Brilliant](https://brilliant.org/wiki/disjoint-set-data-structure/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
