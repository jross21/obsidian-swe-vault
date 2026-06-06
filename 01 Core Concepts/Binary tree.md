---
title: "Binary tree"
aliases: []
tags: ["core-concepts/data-structures", "type/concept", "topic/data"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: intermediate
---

# Binary tree

> [!abstract] In a nutshell
> A tree where every node has at most two children, often used for fast searching and sorting.

## What it is
A binary tree is a [[Tree]] with one strict rule: every node can have **at most two children**. We call them the **left child** and the **right child**. A node might have two children, one, or none at all (in which case it's a leaf), but never three or more.

That simple "two-children-max" rule makes binary trees very easy to reason about and very fast to search, especially a popular variant called a binary search tree where smaller values go left and larger values go right.

Think of a "20 questions" game. Each question splits the possibilities into two groups: yes or no. After each answer, half the options fall away. A binary tree captures exactly that "split in two at every step" idea, which is why searching one can be so quick.

> [!tip] Why it matters
> - **Fast lookups**: in a balanced binary search tree, finding an item takes O(log n) time because each step halves the search space.
> - **Sorting and ordering**: walking a binary search tree in order produces sorted output.
> - **Foundation for many structures**: a [[Heap (data structure)|heap]] is a kind of binary tree, and so are the structures behind many databases and parsers.

## Example
```python
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None      # left child
        self.right = None     # right child

# A small binary search tree
root = Node(8)
root.left = Node(3)           # smaller goes left
root.right = Node(10)         # larger goes right
```
To find a value, you compare and go left if it's smaller or right if it's larger, ignoring half the tree each time.

## Diagram
```mermaid
flowchart TB
    Root["8"] --> L["3 left"]
    Root --> R["10 right"]
    L --> LL["1"]
    L --> LR["6"]
    R --> RR["14"]
```

> [!warning] Common pitfalls
> - **Assuming it stays balanced**: if you insert sorted data into a basic binary search tree, it degrades into a [[Linked list]] and search slows to O(n). Self-balancing trees fix this.
> - **Mixing up "binary tree" and "binary search tree"**: any node-with-two-children tree is a binary tree, but only one with the ordering rule is a search tree.
> - **Off-by-one in recursion**: tree algorithms are usually recursive; forgetting the base case (a null child) causes crashes.
> - **Confusing left/right ordering**: smaller values conventionally go left; swap them and search breaks.

## Review
What is the maximum number of children a node in a binary tree can have?::Two — a left child and a right child. #flashcard
Why is searching a balanced binary search tree fast?::Each comparison discards half the remaining nodes, giving O(log n) time. #flashcard
What happens to a binary search tree if you insert already-sorted data?::It becomes lopsided like a linked list, slowing search to O(n). #flashcard

## Related concepts
- [[Tree]] — the general hierarchy a binary tree specializes.
- [[Heap (data structure)]] — a binary tree that keeps the smallest or largest item on top.
- [[Recursion]] — the natural way to traverse a binary tree.
- [[Big O notation]] — explains the O(log n) search speed.
- [[Trie]] — a different tree shape specialized for strings.

> [!info]- Learn more
> - [Binary Tree Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/binary-tree-data-structure/)
> - [Binary Tree - Programiz](https://www.programiz.com/dsa/binary-tree)
> - [Binary tree - Wikipedia](https://en.wikipedia.org/wiki/Binary_tree)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
