---
title: "Dijkstra's algorithm"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: advanced
---

# Dijkstra's algorithm

> [!abstract] In a nutshell
> A classic algorithm for finding the shortest path from one node to all others in a weighted graph.

## What it is
Dijkstra's algorithm finds the cheapest route from a starting point to every other point in a network. The network is a [[Graph]] — dots (nodes) connected by lines (edges), where each line has a "weight" like distance, time, or cost. Starting from your chosen node, the algorithm figures out the lowest total cost to reach each of the others.

It works greedily: it always extends from the closest not-yet-finalized node. It keeps a running estimate of the shortest distance to every node, and each time it "settles" a node (locks in its final shortest distance), it checks that node's neighbors and lowers their estimates if a cheaper path was just found. It repeats until every node is settled.

Imagine ripple of water spreading out from a stone dropped in a pond, but the water moves slower through some channels than others. The ripple always advances first wherever it's "cheapest" to reach next, so the first time it touches any point, it has found the shortest path there.

> [!tip] Why it matters
> - **Maps and navigation**: GPS routing between cities or street intersections.
> - **Networks**: routing data packets along the lowest-latency path.
> - **Anything weighted**: flight connections, game pathfinding, supply-chain costs.
> - It's the foundation that smarter algorithms like [[A* search]] build on. A key rule: Dijkstra's only works when all weights are non-negative.

## Example
```python
import heapq

def dijkstra(graph, start):
    dist = {node: float("inf") for node in graph}
    dist[start] = 0
    pq = [(0, start)]
    while pq:
        d, node = heapq.heappop(pq)
        if d > dist[node]:
            continue
        for neighbor, weight in graph[node].items():
            if d + weight < dist[neighbor]:
                dist[neighbor] = d + weight
                heapq.heappush(pq, (dist[neighbor], neighbor))
    return dist

graph = {"A": {"B": 1, "C": 4}, "B": {"C": 2}, "C": {}}
print(dijkstra(graph, "A"))  # {'A': 0, 'B': 1, 'C': 3}
```
The path A to C directly costs 4, but going A to B to C costs 1+2 = 3, so the algorithm reports 3.

## Diagram
```mermaid
flowchart LR
    A((A)) -- 1 --> B((B))
    A -- 4 --> C((C))
    B -- 2 --> C
    A -- 0 --> A
```

> [!warning] Common pitfalls
> - **Negative edge weights break it** — use Bellman-Ford instead when costs can be negative.
> - **Confusing it with BFS**: plain [[Breadth-first search]] finds shortest paths only when every edge costs the same.
> - **Skipping the priority queue**: a naive version is much slower; a [[Priority queue|min-heap]] is what makes it efficient.
> - **Re-processing settled nodes**: forgetting to skip already-finalized nodes wastes work or causes bugs.

## Review
What does Dijkstra's algorithm compute?::The shortest path cost from one start node to all other nodes in a weighted graph. #flashcard
What limitation must the graph satisfy?::All edge weights must be non-negative. #flashcard
What data structure makes Dijkstra's efficient?::A priority queue (min-heap) to always pick the closest unsettled node next. #flashcard

## Related concepts
- [[Graph]] — the structure Dijkstra's algorithm operates on
- [[A* search]] — adds a heuristic to reach a goal faster
- [[Breadth-first search]] — shortest path when all edges are equal weight
- [[Priority queue]] — the heap that drives the node selection
- [[Greedy algorithm]] — the always-pick-the-best-next strategy Dijkstra's uses

> [!info]- Learn more
> - [Dijkstra's algorithm — Wikipedia](https://en.wikipedia.org/wiki/Dijkstra's_algorithm)
> - [Dijkstra's Shortest Path — freeCodeCamp](https://www.freecodecamp.org/news/dijkstras-shortest-path-algorithm-visual-introduction/)
> - [Introduction to Dijkstra's — GeeksforGeeks](https://www.geeksforgeeks.org/dsa/introduction-to-dijkstras-shortest-path-algorithm/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
