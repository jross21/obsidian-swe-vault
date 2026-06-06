---
title: "Depth-first search"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: intermediate
---

# Depth-first search

> [!abstract] In a nutshell
> Exploring a graph or tree by going as deep as possible down one path before backtracking.

## What it is
Depth-first search (DFS) is a way to visit every point in a network by committing fully to one path. You pick a direction and keep walking until you hit a dead end, then you back up to the last spot with an unexplored branch and try that, repeating until everything is visited.

Think of exploring a maze by always keeping your hand on the right-hand wall. You follow one corridor as far as it goes, and only when you can go no further do you retrace your steps to the last junction and try a different turn. That "go deep, then back up" behavior is the heart of DFS.

DFS uses a [[Stack]] (last-in, first-out) to remember where to backtrack to. Often the stack is implicit: a recursive function call automatically uses the program's call stack, which is why DFS is usually written as a short recursive function.

> [!tip] Why it matters
> - Natural fit for problems about reaching, exploring, or fully searching every possibility.
> - Used for cycle detection, topological sorting (ordering tasks with dependencies), and finding connected components.
> - The engine behind backtracking solutions to puzzles like Sudoku and maze solving.

## Example
```python
def dfs(graph, node, visited=None):
    if visited is None:
        visited = set()
    visited.add(node)
    print(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)  # dive deeper first
```
Each call dives as far down a branch as it can before the loop moves on to the next neighbor, giving the deep-then-backtrack order.

## Diagram
```mermaid
flowchart TD
    A[Start] --> B[Go deep]
    B --> C[Go deeper]
    C --> D[Dead end - backtrack]
    D --> E[Try next branch]
    A --> F[Other branch visited last]
```

> [!warning] Common pitfalls
> - Skipping the visited set, so cycles cause infinite recursion.
> - Running into a stack overflow on very deep graphs when using recursion; an explicit stack avoids it.
> - Expecting DFS to find the shortest path; it does not, use BFS for that on unweighted graphs.
> - Confusing the order of visits when a node has multiple neighbors; DFS finishes one fully before the next.

## Review
What data structure underlies DFS?::A stack (last-in, first-out), often the recursion call stack. #flashcard
What does backtracking mean in DFS?::Returning to the last node with unexplored branches after hitting a dead end. #flashcard
Does DFS find the shortest path on an unweighted graph?::No; use BFS for that. #flashcard

## Connections
prerequisite:: [[Stack]]

## Related concepts
- [[Breadth-first search]] — the sibling traversal that explores level by level
- [[Stack]] — the data structure (often implicit) that DFS uses
- [[Recursion]] — the most common way DFS is implemented
- [[Graph]] — the structure DFS explores
- Tree (data structure) — a graph DFS commonly walks

> [!info]- Learn more
> - [Depth First Search or DFS for a Graph - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/depth-first-search-or-dfs-for-a-graph/)
> - [Depth-first search - Wikipedia](https://en.wikipedia.org/wiki/Depth-first_search)
> - [Depth-First Search (DFS) | Brilliant Math & Science Wiki](https://brilliant.org/wiki/depth-first-search-dfs/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
