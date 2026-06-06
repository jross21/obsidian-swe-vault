---
title: "Graph (data structure)"
aliases: ["Graph (data structure)"]
tags: ["core-concepts/data-structures", "type/concept", "topic/data"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: intermediate
---

# Graph

> [!abstract] In a nutshell
> A set of nodes connected by edges, used to model networks like maps, social graphs, or dependencies.

## What it is
A graph is a collection of items, called **nodes** (or vertices), with **edges** (connections) between them showing how they relate. Unlike a [[Tree]], a graph has no top and no strict hierarchy: any node can connect to any other node, connections can form loops, and there can be many paths between two points.

Edges can be **undirected** (the connection goes both ways, like a two-way street) or **directed** (one-way, shown with an arrow). They can also carry a **weight**, like the distance or cost of crossing that edge.

Think of a social network. Each person is a node, and each friendship is an edge linking two people. Friendships go both ways, friends-of-friends create many paths, and there's no single "boss" at the top. That web of people and connections is a graph.

> [!tip] Why it matters
> - **Maps and routing**: cities are nodes, roads are edges, and finding the shortest drive is a graph problem.
> - **Social and recommendation systems**: people, posts, and products as nodes with relationships as edges.
> - **Dependencies**: build systems and package managers model "X needs Y" as a directed graph.
> - **Networks**: the internet, power grids, and supply chains are all graphs.

## Example
```python
# Adjacency list: each node maps to its neighbors
graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C"],
}
# From A you can reach B and C; from B you can reach A and D, etc.
```
This represents four nodes connected in a loop — there are multiple ways to get from A to D.

## Diagram
```mermaid
flowchart LR
    A((A)) --- B((B))
    A((A)) --- C((C))
    B((B)) --- D((D))
    C((C)) --- D((D))
```

> [!warning] Common pitfalls
> - **Forgetting direction**: a directed edge from A to B does not mean you can go from B to A. Treating a directed graph as undirected gives wrong paths.
> - **Infinite loops in traversal**: because graphs can have cycles, you must track visited nodes or your search loops forever.
> - **Confusing it with a [[Tree]]**: a tree is a special graph with no cycles and one root; a general graph allows both.
> - **Wrong representation**: an adjacency list is efficient for sparse graphs; an adjacency matrix suits dense ones. Picking the wrong one wastes memory or time.

## Review
What are the two basic parts of a graph?::Nodes (vertices) and edges (connections between them). #flashcard
What is the difference between a directed and an undirected edge?::A directed edge goes one way only; an undirected edge connects both ways. #flashcard
Why must graph traversal track visited nodes?::Because cycles can make a search revisit nodes endlessly. #flashcard

## Connections
prerequisite:: [[Queue]], [[Stack]]

## Related concepts
- [[Tree]] — a special graph with no cycles and a single root.
- [[Queue]] — used to power breadth-first traversal of a graph.
- [[Stack]] — used (or recursion) to power depth-first traversal.
- [[Linked list]] — a graph can be stored as lists of neighbors.
- [[Big O notation]] — describes the cost of exploring a graph.

> [!info]- Learn more
> - [Introduction to Graph Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/introduction-to-graphs-data-structure-and-algorithm-tutorials/)
> - [Graph Data Structure - Programiz](https://www.programiz.com/dsa/graph)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
