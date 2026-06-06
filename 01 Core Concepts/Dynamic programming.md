---
title: "Dynamic programming"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: advanced
---

# Dynamic programming

> [!abstract] In a nutshell
> Solving a big problem by breaking it into overlapping subproblems and reusing their answers.

## What it is
Dynamic programming (DP) is a technique for solving problems that can be split into smaller, repeated subproblems. The key insight is that those subproblems overlap, meaning the same little calculation gets needed again and again. Instead of redoing that work, DP solves each subproblem once and stores the answer for instant reuse.

There are two common styles. *Memoization* (top-down) writes the problem recursively but keeps a lookup table so repeated calls return cached answers. *Tabulation* (bottom-up) fills a table from the smallest subproblems upward. Either way, the goal is the same: never compute the same thing twice.

Think of climbing a staircase where each step's view depends on the views from the two steps below it. A naive approach re-climbs the lower steps every single time, exhausting you. DP instead jots down the view at each step the first time you reach it, so later you just glance at your notes. That notebook is the heart of dynamic programming.

> [!tip] Why it matters
> - It turns brutally slow exponential solutions into fast ones by killing repeated work.
> - It's the standard tool for optimization problems where greedy isn't guaranteed to work.
> - It powers real things: text diffing, route planning, scheduling, and resource allocation.
> - It's a heavily tested interview topic and a genuine problem-solving superpower.

## Example
```python
# Fibonacci with memoization: each value computed once, then reused
def fib(n, memo={}):
    if n < 2:
        return n
    if n in memo:                 # already solved this subproblem
        return memo[n]
    memo[n] = fib(n - 1, memo) + fib(n - 2, memo)
    return memo[n]

print(fib(40))   # 102334155, near-instant thanks to caching
```
Without the memo, fib(40) would recompute the same values millions of times.

## Diagram
```mermaid
flowchart TD
    A[Need answer for subproblem] --> B{Already in the cache?}
    B -->|yes| C[Return stored answer]
    B -->|no| D[Compute from smaller subproblems]
    D --> E[Store answer in cache]
    E --> C
```

> [!warning] Common pitfalls
> - DP only helps when subproblems overlap; if they don't, plain recursion or divide-and-conquer is fine.
> - Forgetting to actually store and reuse results gives you slow recursion with extra clutter.
> - The lookup table costs memory, so watch [[Space complexity]] on big inputs.
> - Defining the subproblem and its recurrence is the hard part; the coding is usually easy after that.

## Review
What two properties make a problem suited to dynamic programming?::Overlapping subproblems and optimal substructure, so smaller answers combine into bigger ones. #flashcard
What is memoization?::Caching the result of each subproblem the first time it's computed so later calls reuse it. #flashcard
How does DP speed up computing Fibonacci numbers?::It computes each F(n) only once and reuses stored values instead of recomputing them. #flashcard

## Connections
prerequisite:: [[Greedy algorithm]], [[Algorithm]]

## Related concepts
- [[Greedy algorithm]] — a simpler approach that DP replaces when greedy can't guarantee the best answer
- [[Recursion]] — the natural way to express the subproblem breakdown
- [[Space complexity]] — DP trades memory for speed via its lookup table
- [[Time complexity]] — DP's whole point is slashing the running time
- [[Algorithm]] — the broader category DP belongs to

> [!info]- Learn more
> - [Dynamic Programming (DP) Introduction - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/introduction-to-dynamic-programming-data-structures-and-algorithm-tutorials/)
> - [Overlapping subproblems - Wikipedia](https://en.wikipedia.org/wiki/Overlapping_subproblems)
> - [Dynamic Programming: Memoization & Tabulation | AlgoMap](https://algomap.io/lessons/dynamic-programming)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
