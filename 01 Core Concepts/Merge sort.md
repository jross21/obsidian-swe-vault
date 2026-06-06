---
title: "Merge sort"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: intermediate
---

# Merge sort

> [!abstract] In a nutshell
> A stable, predictable sorting algorithm that splits, sorts, and merges halves.

## What it is
Merge sort puts a list in order by repeatedly splitting it in half until each piece holds just one item. A single item is already "sorted," so the algorithm then merges pairs of pieces back together, always choosing the smaller front element first. Merge after merge, the sorted pieces grow until the whole list is back together and fully ordered.

The two phases are split (divide the list down to single items) and merge (combine sorted pieces in order). Because it always divides evenly and merging is steady work, merge sort has a dependable `O(n log n)` running time no matter what the input looks like. It is also stable, meaning items that compare as equal keep their original order.

Imagine merging two already-sorted piles of cards into one. You look at the top card of each pile, take the smaller one, and repeat. Merge sort scales this up: it first creates lots of tiny sorted piles, then merges them two at a time until one big sorted pile remains.

> [!tip] Why it matters
> - Guaranteed `O(n log n)` time on every input, with no bad-luck slowdowns.
> - Stable, so it preserves the original order of equal elements.
> - Great for sorting linked lists and huge data sets that do not fit in memory.
> - A textbook example of the [[Divide and conquer]] approach.

## Example
A clear recursive version in Python.

```python
def merge_sort(items):
    if len(items) <= 1:
        return items
    mid = len(items) // 2
    left  = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:      # <= keeps it stable
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    return merged + left[i:] + right[j:]
```

Split until single items, then merge sorted halves back together.

## Diagram
```mermaid
flowchart TD
    A["Full list"] --> B["Left half"]
    A --> C["Right half"]
    B --> D["Sort left"]
    C --> E["Sort right"]
    D --> F["Merge halves in order"]
    E --> F
    F --> G["Sorted list"]
```

> [!warning] Common pitfalls
> - It needs extra `O(n)` memory for the temporary merged arrays.
> - Using `<` instead of `<=` in the merge breaks stability.
> - Forgetting to append the leftover tail of either half loses elements.
> - Slower than quicksort in practice on small arrays due to copying overhead.

## Review
- What two phases make up merge sort?::Splitting the list into halves, then merging sorted pieces back in order. #flashcard
- Why is merge sort considered stable?::It preserves the relative order of equal elements during the merge. #flashcard
- What is merge sort's main downside versus quicksort?::It needs extra `O(n)` memory for temporary arrays. #flashcard

## Related concepts
- [[Quicksort]] — a faster in-place sort that is not stable
- [[Divide and conquer]] — the strategy merge sort follows
- [[Recursion]] — merge sort calls itself on each half
- [[Big O notation]] — describes its steady `O(n log n)` time

> [!info]- Learn more
> - [Merge sort - Wikipedia](https://en.wikipedia.org/wiki/Merge_sort)
> - [Merge Sort Algorithm - EnjoyAlgorithms](https://www.enjoyalgorithms.com/blog/merge-sort-algorithm/)
> - [Merge Sort - CodeLucky](https://codelucky.com/merge-sort/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
