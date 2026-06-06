---
title: "Breadth-first search"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: intermediate
---

# Breadth-first search

> [!abstract] In a nutshell
> Exploring a graph or tree level by level, visiting all neighbors before going deeper.

## What it is
Breadth-first search (BFS) is a way to systematically visit every point in a network of connected things. You start at one node, visit everything directly connected to it, then everything connected to those, and so on. It fans out in rings, finishing each layer completely before moving to the next.

Imagine dropping a stone in a pond. The ripple reaches everything one step away first, then everything two steps away, then three. BFS explores in exactly that order: closest things first, farthest things last.

To pull this off, BFS uses a [[Queue]] (first-in, first-out). When you visit a node, you add its unvisited neighbors to the back of the queue, then always process whatever is at the front next. A "visited" set keeps you from going in circles when the graph has loops.

> [!tip] Why it matters
> - Finds the shortest path in an unweighted graph, because it reaches nearer nodes before farther ones.
> - Powers features like "degrees of separation," maze solving, and web crawling.
> - It is the foundation for algorithms like Dijkstra's shortest path and many flood-fill operations.

## Example
```python
from collections import deque

def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()      # take from the front
        print(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)  # add to the back
```
Starting from a node, this prints nodes in order of distance: all 1-step neighbors, then all 2-step, and so on.

## Diagram
```mermaid
flowchart TD
    A[Start] --> B[Level 1 neighbor]
    A --> C[Level 1 neighbor]
    B --> D[Level 2 neighbor]
    B --> E[Level 2 neighbor]
    C --> F[Level 2 neighbor]
```

> [!warning] Common pitfalls
> - Forgetting the visited set, so cycles send you into an infinite loop.
> - Using a stack instead of a queue, which quietly turns BFS into depth-first search.
> - Marking nodes visited when you pop them instead of when you enqueue them, causing duplicates.
> - Assuming BFS gives shortest paths even when edges have weights; it only does so for equal-cost edges.

## Review
What data structure does BFS rely on?::A queue (first-in, first-out). #flashcard
In what order does BFS visit nodes?::Level by level, nearest nodes before farther ones. #flashcard
What problem does BFS solve naturally on unweighted graphs?::The shortest path between two nodes. #flashcard

## Connections
prerequisite:: [[Queue]]

## Related concepts
- [[Depth-first search]] — the sibling traversal that goes deep before wide
- [[Queue]] — the data structure that drives BFS
- [[Graph]] — the structure BFS explores
- Tree (data structure) — a special graph BFS often traverses level by level
- [[Time complexity]] — BFS runs in O(V + E) on a graph

> [!info]- Learn more
> - [Breadth First Search or BFS for a Graph - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/breadth-first-search-or-bfs-for-a-graph/)
> - [Breadth-first search - Wikipedia](https://en.wikipedia.org/wiki/Breadth-first_search)
> - [BFS Graph Algorithm - Programiz](https://www.programiz.com/dsa/graph-bfs)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
