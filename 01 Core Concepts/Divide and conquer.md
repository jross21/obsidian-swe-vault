---
title: "Divide and conquer"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: intermediate
---

# Divide and conquer

> [!abstract] In a nutshell
> Solving a problem by splitting it into smaller subproblems, solving those, and combining the results.

## What it is
Divide and conquer is a problem-solving strategy with three steps: **divide** the problem into smaller pieces of the same kind, **conquer** each piece (usually by applying the same strategy again, via [[Recursion]], until the pieces are tiny and trivial), and **combine** the small answers into the full answer.

The magic is that breaking a big problem into halves repeatedly often turns slow work into fast work. Many algorithms that would take O(n²) brute-force time drop to O(n log n) when you divide and conquer, because the splitting creates a shallow tree of subproblems instead of one giant flat pass.

Imagine sorting a huge stack of exam papers by name. Instead of sorting all 1,000 at once, you split the stack in half, hand each half to a friend, they each split again, and so on. Once everyone has just a paper or two, sorting is trivial — then you merge the sorted piles back together in order. That merging is the "combine" step.

> [!tip] Why it matters
> - **Sorting**: [[Merge sort]] and [[Quicksort]] both split, sort, and recombine.
> - **Searching**: [[Binary search]] halves the search space each step.
> - **Big numbers and matrices**: fast multiplication algorithms split operands.
> - **Parallelism**: independent subproblems can run on different cores at the same time.
> - It's a go-to pattern whenever a problem naturally breaks into similar smaller versions of itself.

## Example
```python
def merge_sort(arr):
    if len(arr) <= 1:               # base case: trivially sorted
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])    # divide + conquer
    right = merge_sort(arr[mid:])
    return merge(left, right)       # combine

def merge(a, b):
    result, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i]); i += 1
        else:
            result.append(b[j]); j += 1
    return result + a[i:] + b[j:]

print(merge_sort([5, 2, 8, 1, 9, 3]))  # [1, 2, 3, 5, 8, 9]
```
The list is split until each piece has one element, then the sorted halves are merged back together.

## Diagram
```mermaid
flowchart TD
    A["Big problem"] --> B["Subproblem 1"]
    A --> C["Subproblem 2"]
    B --> D["Solve"]
    C --> E["Solve"]
    D --> F["Combine results"]
    E --> F
    F --> G["Final answer"]
```

> [!warning] Common pitfalls
> - **Missing the base case**: without a "stop splitting" condition, the recursion never ends.
> - **Forgetting the combine step**: solving the pieces isn't enough — you must stitch them together correctly.
> - **Costly combining**: if merging the pieces is expensive, the speed advantage can shrink or vanish.
> - **Overusing it**: for tiny inputs, the splitting overhead can be slower than a simple loop.

## Review
What are the three steps of divide and conquer?::Divide into subproblems, conquer (solve) each, then combine the results. #flashcard
Name two classic divide-and-conquer algorithms.::Merge sort and quicksort (also binary search). #flashcard
Why does divide and conquer often beat brute force?::Splitting creates a shallow recursion tree, turning O(n^2) work into O(n log n). #flashcard

## Related concepts
- [[Recursion]] — the mechanism that applies the strategy to subproblems
- [[Merge sort]] — a textbook divide-and-conquer sorting algorithm
- [[Quicksort]] — partitions then conquers each side
- [[Binary search]] — halves the problem each step
- [[Dynamic programming]] — handles divide-and-conquer with overlapping subproblems

> [!info]- Learn more
> - [Divide-and-conquer algorithm — Wikipedia](https://en.wikipedia.org/wiki/Divide-and-conquer_algorithm)
> - [Introduction to Divide and Conquer — GeeksforGeeks](https://www.geeksforgeeks.org/dsa/introduction-to-divide-and-conquer-algorithm/)
> - [Merge Sort — W3Schools](https://www.w3schools.com/dsa/dsa_algo_mergesort.php)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
