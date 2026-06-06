---
title: "Backtracking"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: advanced
---

# Backtracking

> [!abstract] In a nutshell
> A trial-and-error technique that builds solutions incrementally and undoes choices that don't work out.

## What it is
Backtracking is a systematic way to explore all the possible ways to build a solution, one decision at a time. You make a choice, move forward, and if you hit a dead end — a state that can't possibly lead to a valid answer — you undo the last choice and try a different option. It's organized trial and error, usually written with [[Recursion]].

The power comes from *pruning*: the moment a partial solution becomes invalid, you abandon that whole branch instead of finishing it pointlessly. This can skip enormous numbers of combinations. The pattern is always the same three steps: choose an option, recurse to explore it, then un-choose (backtrack) so you can try the next option cleanly.

Imagine solving a maze with a ball of string. You walk down a path; if it dead-ends, you follow your string back to the last fork and try a different turn. You never lose your place, and you never re-explore a path you've already ruled out.

> [!tip] Why it matters
> - **Puzzles and constraints**: Sudoku solvers, N-Queens, crossword filling, and graph coloring.
> - **Generating combinations**: all permutations, subsets, or arrangements of items.
> - **Search with rules**: any problem where you build a candidate step by step and can reject bad partials early.
> - It's often the simplest correct approach when no clever formula exists — and pruning keeps it surprisingly practical.

## Example
```python
def permutations(items):
    result = []
    def backtrack(current, remaining):
        if not remaining:                 # complete solution
            result.append(current[:])
            return
        for i in range(len(remaining)):
            current.append(remaining[i])  # choose
            backtrack(current, remaining[:i] + remaining[i+1:])  # explore
            current.pop()                 # un-choose (backtrack)
    backtrack([], items)
    return result

print(permutations([1, 2, 3]))  # all 6 orderings
```
Each `append` is a choice, each `pop` undoes it so the next option starts from a clean state.

## Diagram
```mermaid
flowchart TD
    A["Make a choice"] --> B{"Valid so far?"}
    B -- No --> C["Undo choice and backtrack"]
    B -- Yes --> D{"Solution complete?"}
    D -- Yes --> E["Record solution"]
    D -- No --> A
    C --> A
```

> [!warning] Common pitfalls
> - **Forgetting to undo**: leaving the last choice in place corrupts every other branch you try next.
> - **No pruning**: failing to reject bad partials early turns backtracking into slow brute force.
> - **Exponential blowup**: even with pruning, some problems explode — know when the input is too big.
> - **Shared mutable state**: appending to one list across branches without copying can mix up solutions.

## Review
What are the three repeating steps of backtracking?::Choose an option, explore it recursively, then un-choose (backtrack). #flashcard
What is pruning in backtracking?::Abandoning a partial solution as soon as it can't possibly succeed. #flashcard
Name a classic problem solved by backtracking.::Sudoku, N-Queens, generating permutations, or graph coloring. #flashcard

## Related concepts
- [[Recursion]] — the mechanism backtracking is usually built on
- [[Depth-first search]] — backtracking explores the solution space depth-first
- Brute force — backtracking is brute force made smarter with pruning
- [[Dynamic programming]] — an alternative when subproblems overlap
- [[Greedy algorithm]] — commits to choices instead of undoing them

> [!info]- Learn more
> - [Backtracking — Wikipedia](https://en.wikipedia.org/wiki/Backtracking)
> - [Introduction to Backtracking — GeeksforGeeks](https://www.geeksforgeeks.org/dsa/introduction-to-backtracking-2/)
> - [Recursive Backtracking — Brilliant](https://brilliant.org/wiki/recursive-backtracking/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
