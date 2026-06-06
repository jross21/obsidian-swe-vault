---
title: "Tree"
aliases: []
tags: ["core-concepts/data-structures", "type/concept", "topic/data"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: intermediate
---

# Tree

> [!abstract] In a nutshell
> A hierarchical structure of nodes with a root, parents, and children, like a family tree or folder layout.

## What it is
A tree is a way of organizing data into a hierarchy, where each item branches out into other items. Each item is a **node**. The single node at the very top is the **root**. A node directly above another is its **parent**, and the nodes hanging below it are its **children**. A node with no children is called a **leaf**.

Unlike a [[Linked list]] (a straight chain) or a [[Graph (data structure)|graph]] (a tangled web), a tree has no loops: there's exactly one path from the root down to any node.

Think of the folders on your computer. There's a top folder, which contains subfolders, which contain more subfolders and files. A file deep inside has exactly one path of folders leading to it. That nested, branching layout is a tree.

> [!tip] Why it matters
> - **Modeling hierarchies**: file systems, org charts, comment threads, and the structure of an HTML page (the [[DOM]]) are all trees.
> - **Fast search and sorting**: balanced trees like a [[Binary tree]] let you find items quickly.
> - **Decision-making**: many algorithms explore options as branches of a tree.

## Example
```text
            CEO              <- root
          /     \
       VP-Eng   VP-Sales     <- children of root
       /   \         \
   Dev-A  Dev-B    Rep-1     <- leaves
```
This org chart is a tree: the CEO is the root, each VP is a parent, and the people with no reports are leaves.

## Diagram
```mermaid
flowchart TB
    Root["root: CEO"] --> A["VP-Eng"]
    Root --> B["VP-Sales"]
    A --> C["Dev-A leaf"]
    A --> D["Dev-B leaf"]
    B --> E["Rep-1 leaf"]
```

> [!warning] Common pitfalls
> - **Creating a cycle**: a true tree has no loops. If a child points back up to an ancestor, you have a [[Graph (data structure)|graph]], not a tree.
> - **Forgetting the single root**: every tree has exactly one root; more than one means you actually have a forest.
> - **Confusing depth and height**: depth is distance from the root down; height is distance from a node to its deepest leaf. Mixing them up causes off-by-one bugs.
> - **Unbalanced trees**: if a tree grows lopsided, searches can slow down to the speed of a plain list.

## Review
What is the topmost node of a tree called?::The root. #flashcard
What is a node with no children called?::A leaf. #flashcard
How many paths exist from the root to any given node in a tree?::Exactly one — trees have no cycles. #flashcard

## Related concepts
- [[Binary tree]] — a tree where each node has at most two children.
- [[Graph (data structure)]] — the more general structure that allows cycles.
- [[Heap (data structure)]] — a special complete tree used for priority queues.
- [[Trie]] — a tree of characters used for fast word lookups.
- [[Linked list]] — like a tree with only one child per node.

> [!info]- Learn more
> - [Introduction to Tree Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/introduction-to-tree-data-structure/)
> - [Tree Data Structure - TutorialsPoint](https://www.tutorialspoint.com/data_structures_algorithms/tree_data_structure.htm)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
