---
title: "A* search"
aliases: ["A* search"]
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: intermediate
---

# A search

> [!abstract] In a nutshell
> A shortest-path algorithm that uses a heuristic to search toward the goal faster, common in games and maps.

## What it is
A* (pronounced "A-star") is a smarter way to find the shortest path between a start and a goal in a [[Graph]]. It builds on [[Dijkstra's algorithm]] but adds a crucial hint: an estimate of how far each node is from the goal. This estimate is called a **heuristic**, and it lets A* aim directly at the destination instead of exploring in every direction equally.

For each node, A* tracks two numbers: the actual cost to get there from the start (called g), and the estimated cost from there to the goal (called h). It always expands the node with the smallest total, f = g + h. Because it favors nodes that look closer to the goal, it usually checks far fewer nodes than Dijkstra's while still finding the true shortest path.

Imagine driving across a city with both an odometer and a compass. The odometer tells you how far you've already driven (g); the compass-and-map estimate tells you roughly how far the destination still is (h). You prefer turns that keep the total trip short, so you head toward the goal instead of wandering.

> [!tip] Why it matters
> - **Games**: characters and units use A* to navigate maps and avoid obstacles.
> - **Maps and robotics**: route planning and robot navigation in real time.
> - **Faster than Dijkstra's** when a good heuristic exists, because it explores far less of the graph.
> - It still guarantees the shortest path as long as the heuristic never overestimates the real distance (an "admissible" heuristic).

## Example
```python
import heapq

def a_star(graph, start, goal, h):
    open_set = [(h(start), 0, start)]   # (f, g, node)
    best_g = {start: 0}
    while open_set:
        f, g, node = heapq.heappop(open_set)
        if node == goal:
            return g
        for neighbor, cost in graph[node].items():
            new_g = g + cost
            if new_g < best_g.get(neighbor, float("inf")):
                best_g[neighbor] = new_g
                heapq.heappush(open_set, (new_g + h(neighbor), new_g, neighbor))
    return None
```
The only difference from Dijkstra's is `new_g + h(neighbor)` — adding the heuristic so the search leans toward the goal.

## Diagram
```mermaid
flowchart LR
    S["Start"] -->|"g = cost so far"| N["Current node"]
    N -->|"h = estimate to goal"| G["Goal"]
    N --> F["Pick node with smallest f = g + h"]
```

> [!warning] Common pitfalls
> - **Overestimating heuristics**: if h guesses too high, A* may return a path that isn't actually shortest.
> - **Heuristic that's always zero**: A* degrades into plain [[Dijkstra's algorithm]] and loses its speed advantage.
> - **Expensive heuristics**: a slow-to-compute h can erase the savings from exploring fewer nodes.
> - **Assuming it handles negative edges**: like Dijkstra's, it expects non-negative costs.

## Review
What two values does A* add together to rank nodes?::g, the cost so far, plus h, the estimated cost to the goal. #flashcard
What makes A* faster than Dijkstra's algorithm?::A heuristic that steers the search toward the goal, so it explores fewer nodes. #flashcard
What property must the heuristic have to guarantee the shortest path?::It must never overestimate the true remaining distance (be admissible). #flashcard

## Related concepts
- [[Dijkstra's algorithm]] — A* without the goal-directed heuristic
- [[Graph]] — the structure A* searches over
- Heuristic — the estimate that guides A* toward the goal
- [[Priority queue]] — the heap used to pick the lowest-f node
- [[Greedy algorithm]] — A* blends greedy goal-seeking with exact costs

> [!info]- Learn more
> - [A* search algorithm — Wikipedia](https://en.wikipedia.org/wiki/A*_search_algorithm)
> - [Introduction to A* — Stanford](https://theory.stanford.edu/~amitp/GameProgramming/AStarComparison.html)
> - [A* Search — Brilliant](https://brilliant.org/wiki/a-star-search/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
