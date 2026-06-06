---
title: "Greedy algorithm"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: intermediate
---

# Greedy algorithm

> [!abstract] In a nutshell
> An approach that makes the locally best choice at each step, hoping it leads to a good overall result.

## What it is
A greedy algorithm solves a problem by always grabbing whatever looks best right now, then moving on without ever looking back. At each step it makes the choice that seems most beneficial in the moment, trusting that a chain of these "best for now" decisions adds up to a great final answer.

This makes greedy algorithms simple and fast. The catch is that the locally best move isn't always part of the globally best solution. For some problems greedy is provably perfect; for others it confidently produces a decent-but-not-optimal answer.

Think of making change with coins. To hand over the fewest coins, you keep grabbing the largest coin that still fits. With normal currency this greedy habit gives the optimal answer. But with a weird coin system, always grabbing the biggest coin first can leave you worse off, which is exactly when greedy fails.

> [!tip] Why it matters
> - Greedy algorithms are easy to write and usually very fast.
> - They give exact, optimal answers for many classic problems (scheduling, shortest paths, compression).
> - They serve as a quick first approach before reaching for heavier methods.
> - Knowing when greedy *fails* is just as valuable as knowing when it works.

## Example
```python
# Activity selection: pick the most non-overlapping meetings
# Greedy rule: always choose the activity that finishes earliest
activities = [(1, 4), (3, 5), (0, 6), (5, 7), (8, 9)]   # (start, end)

activities.sort(key=lambda x: x[1])    # sort by finish time
chosen, last_end = [], -1
for start, end in activities:
    if start >= last_end:              # fits after the last chosen one
        chosen.append((start, end))
        last_end = end

print(chosen)   # [(1, 4), (5, 7), (8, 9)] -> 3 meetings, the most possible
```
Always taking the earliest-finishing meeting leaves the most room for the rest.

## Diagram
```mermaid
flowchart TD
    A[Start] --> B[Look at current options]
    B --> C[Pick the best one right now]
    C --> D{Any choices left?}
    D -->|yes| B
    D -->|no| E[Return the assembled solution]
```

> [!warning] Common pitfalls
> - Greedy does not always give the optimal answer; verify it actually works for your problem.
> - The 0/1 knapsack and similar problems need [[Dynamic programming]], not greedy.
> - "Best right now" depends on how you sort or rank choices; the wrong criterion breaks it.
> - Once a greedy choice is made it's never undone, so a wrong early pick can't be fixed later.

## Review
What choice does a greedy algorithm make at each step?::The locally best option available right now, without reconsidering past choices. #flashcard
Why might a greedy algorithm fail?::A series of locally best choices doesn't always add up to the globally best solution. #flashcard
Name a problem where greedy fails and you need a different method.::The 0/1 knapsack problem, which needs dynamic programming. #flashcard

## Connections
prerequisite:: [[Algorithm]]

## Related concepts
- [[Dynamic programming]] — the heavier alternative when greedy can't guarantee the best answer
- [[Algorithm]] — the broader category greedy belongs to
- [[Time complexity]] — greedy is often appealing because it's fast
- [[Sorting algorithm]] — greedy methods frequently start by sorting choices
- [[Recursion]] — sometimes used to express greedy or its alternatives

> [!info]- Learn more
> - [Greedy algorithm - Wikipedia](https://en.wikipedia.org/wiki/Greedy_algorithm)
> - [Greedy Algorithms: Concept, Examples, and Applications | Codecademy](https://www.codecademy.com/article/greedy-algorithm-explained)
> - [DSA Greedy Algorithms - W3Schools](https://www.w3schools.com/dsa/dsa_ref_greedy.php)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
