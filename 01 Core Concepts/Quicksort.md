---
title: "Quicksort"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: intermediate
---

# Quicksort

> [!abstract] In a nutshell
> A fast, in-place sorting algorithm that partitions data around a pivot and recurses.

## What it is
Quicksort is a way to put a list of items in order. It picks one element to act as a "pivot," then rearranges everything so all smaller items end up on the pivot's left and all larger items on its right. After that step, the pivot is in its final sorted position. Quicksort then repeats the same trick on the left chunk and the right chunk, over and over, until everything is sorted.

The rearranging step is called partitioning, and it is the heart of the algorithm. Because quicksort shuffles items within the original list, it is "in place," meaning it needs very little extra memory. It is one of the most widely used sorting algorithms in practice.

Picture sorting a stack of exam papers by score. You grab one paper as your reference (the pivot), then make two piles: lower scores on the left, higher scores on the right. Now that reference paper is in the right spot. You then sort each pile the same way, choosing a new reference each time, until the whole stack is ordered.

> [!tip] Why it matters
> - Very fast in practice, with average time `O(n log n)`.
> - Sorts in place, so it uses little extra memory.
> - The default sort in many language libraries (often a tuned variant).
> - A classic example of the [[Divide and conquer]] problem-solving style.

## Example
A simple readable version in Python.

```python
def quicksort(items):
    if len(items) <= 1:
        return items
    pivot = items[len(items) // 2]
    left  = [x for x in items if x < pivot]
    mid   = [x for x in items if x == pivot]
    right = [x for x in items if x > pivot]
    return quicksort(left) + mid + quicksort(right)
```

Each call splits around the pivot, then sorts the two sides recursively.

## Diagram
```mermaid
flowchart TD
    A["Unsorted list"] --> B["Pick a pivot"]
    B --> C["Partition: smaller left, larger right"]
    C --> D["Quicksort the left part"]
    C --> E["Quicksort the right part"]
    D --> F["Combined sorted list"]
    E --> F
```

> [!warning] Common pitfalls
> - A bad pivot on already-sorted data degrades to slow `O(n^2)`.
> - Forgetting the base case for empty or single-element lists causes infinite recursion.
> - Quicksort is not stable, so equal items may swap relative order.
> - The simple list-comprehension version above is clear but not truly in place.

## Review
- What is the pivot in quicksort?::The chosen element that data is partitioned around and lands in its final spot. #flashcard
- What is quicksort's average and worst-case time complexity?::Average `O(n log n)`, worst case `O(n^2)` with poor pivot choices. #flashcard
- Why is quicksort called in-place?::It rearranges items within the original array using little extra memory. #flashcard

## Related concepts
- [[Merge sort]] — another `O(n log n)` sort that is stable but uses extra memory
- [[Divide and conquer]] — the strategy quicksort follows
- [[Recursion]] — quicksort calls itself on smaller sublists
- [[Big O notation]] — describes quicksort's performance

> [!info]- Learn more
> - [Quick Sort - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/quick-sort-algorithm/)
> - [Quicksort - Wikipedia](https://en.wikipedia.org/wiki/Quicksort)
> - [Quicksort - Princeton Algorithms](https://algs4.cs.princeton.edu/23quicksort/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
