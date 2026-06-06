---
title: "Topological sort"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: advanced
---

# Topological sort

> [!abstract] In a nutshell
> An ordering of tasks so that every dependency comes before the things that need it.

## What it is
Topological sort takes a set of items with "must come before" relationships and lines them up so no item appears before something it depends on. The items and their dependencies form a [[Graph]] with one-way arrows — specifically a **directed acyclic graph** (DAG), meaning the arrows all point in directions that never loop back.

A correct topological order satisfies one rule: for every arrow from A to B, A appears somewhere before B in the final list. There can be many valid orderings, and that's fine — any order that respects all the arrows works. The most common method (Kahn's algorithm) repeatedly removes items that have no remaining prerequisites and adds them to the output.

Think of getting dressed: socks before shoes, shirt before jacket. Some orders are flexible (socks vs. shirt first), but you can never put shoes on before socks. Topological sort produces any valid "getting dressed" sequence from the rules.

> [!tip] Why it matters
> - **Build systems**: compile files in an order that respects their imports and dependencies.
> - **Task scheduling**: run jobs only after the jobs they depend on finish.
> - **Course planning**: take prerequisites before the advanced courses.
> - **Spreadsheets and package managers**: recalculate or install in dependency order.
> - A bonus: if no valid ordering exists, you've found a dependency cycle — a useful error to catch.

## Example
```python
from collections import deque

def topo_sort(graph):
    indegree = {n: 0 for n in graph}
    for n in graph:
        for m in graph[n]:
            indegree[m] += 1
    queue = deque(n for n in graph if indegree[n] == 0)
    order = []
    while queue:
        n = queue.popleft()
        order.append(n)
        for m in graph[n]:
            indegree[m] -= 1
            if indegree[m] == 0:
                queue.append(m)
    return order

graph = {"socks": ["shoes"], "shoes": [], "shirt": ["jacket"], "jacket": []}
print(topo_sort(graph))  # e.g. ['socks', 'shirt', 'shoes', 'jacket']
```
Items with no pending prerequisites come out first, and each one unlocks the items that depended on it.

## Diagram
```mermaid
flowchart LR
    Socks --> Shoes
    Shirt --> Jacket
    Pants --> Shoes
```

> [!warning] Common pitfalls
> - **Cycles make it impossible**: if dependencies loop, there's no valid order — your algorithm should detect and report this.
> - **Assuming one answer**: many valid orderings often exist; tests should accept any correct one.
> - **Mixing up arrow direction**: an edge A to B means A comes first; reversing it produces a wrong order.
> - **Using it on undirected graphs**: topological sort only makes sense on a directed acyclic graph.

## Review
What kind of graph can be topologically sorted?::A directed acyclic graph (DAG) — directed edges with no cycles. #flashcard
What does an edge from A to B mean in a topological sort?::A must come before B in the final ordering. #flashcard
What does it mean if no topological order exists?::The graph contains a cycle, so the dependencies are contradictory. #flashcard

## Related concepts
- [[Graph]] — topological sort orders the nodes of a directed graph
- Directed acyclic graph — the exact structure required for a valid ordering
- [[Depth-first search]] — one common way to compute a topological order
- [[Breadth-first search]] — powers Kahn's algorithm via in-degree counting
- [[Dependency]] — the "must come before" relationship being ordered

> [!info]- Learn more
> - [Topological sorting — Wikipedia](https://en.wikipedia.org/wiki/Topological_sorting)
> - [Topological Sorting — GeeksforGeeks](https://www.geeksforgeeks.org/dsa/topological-sorting/)
> - [Topological Sort of a DAG — Baeldung](https://www.baeldung.com/cs/dag-topological-sort)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
