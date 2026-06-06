---
title: "Sorting algorithm"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: intermediate
---

# Sorting algorithm

> [!abstract] In a nutshell
> A method for arranging items into order, such as bubble sort, merge sort, or quicksort.

## What it is
A sorting algorithm is a step-by-step recipe for putting a collection of items into order, like numbers from smallest to largest or names from A to Z. There are many such recipes, and they differ in how clever they are and how fast they run.

Some are simple but slow, like bubble sort, which repeatedly compares neighbors and swaps them until everything settles. Others are faster but more involved, like merge sort and quicksort, which use a "divide and conquer" trick: split the data into smaller chunks, sort those, and combine the results.

Think of sorting a deck of cards. A beginner might scan the whole deck again and again, swapping any two cards that are out of order (bubble sort). A faster person splits the deck into piles, sorts each pile, and merges them back together (merge sort). Same goal, very different speed.

> [!tip] Why it matters
> - Sorted data unlocks fast techniques like [[Binary search]], which only works on ordered lists.
> - Sorting is one of the most common operations in real software, from search results to leaderboards.
> - It's a classic lens for learning [[Time complexity]] and trade-offs between algorithms.
> - The right choice can be the difference between instant and sluggish on large data.

## Example
```python
nums = [5, 2, 9, 1, 5, 6]

# Bubble sort: simple, O(n^2) - good for learning, bad for big data
def bubble_sort(a):
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

print(bubble_sort(nums))     # [1, 2, 5, 5, 6, 9]
# In real code you'd just call sorted(nums), which uses an O(n log n) algorithm
```
Bubble sort is easy to read but slow; built-in sorts use far faster O(n log n) methods.

## Diagram
```mermaid
flowchart TD
    A[Unsorted list] --> B{Pick a strategy}
    B -->|compare neighbors| C[Bubble sort O of n squared]
    B -->|split and merge| D[Merge sort O of n log n]
    B -->|pivot and partition| E[Quicksort O of n log n average]
    C --> F[Sorted list]
    D --> F
    E --> F
```

> [!warning] Common pitfalls
> - Bubble sort is fine for learning but too slow for large real-world data; prefer built-ins.
> - "Stable" sorts keep equal items in their original order; some sorts don't, which can matter.
> - Quicksort is fast on average but can degrade to O(n squared) on bad pivots.
> - Sorting changes order; if you need the original order back, keep a copy or an index.

## Review
What trick do merge sort and quicksort share?::Divide and conquer: split the data into smaller parts, sort those, and combine. #flashcard
What is the typical time complexity of good sorting algorithms?::O(n log n), much faster than bubble sort's O(n squared). #flashcard
Why does sorting matter for searching?::Some fast searches, like binary search, only work on sorted data. #flashcard

## Connections
prerequisite:: [[Algorithm]], [[Array]]

## Related concepts
- [[Binary search]] — relies on data already being sorted
- [[Time complexity]] — explains why some sorts beat others
- [[Big-O notation]] — the language for comparing sort speeds
- [[Algorithm]] — the broader category sorting belongs to
- [[Array]] — the structure most commonly sorted

> [!info]- Learn more
> - [Sorting (Bubble, Selection, Insertion, Merge, Quick) - VisuAlgo](https://visualgo.net/en/sorting)
> - [Sorting Algorithms: Slowest to Fastest | Built In](https://builtin.com/machine-learning/fastest-sorting-algorithm)
> - [Sorting Algorithms Explained: From Bubble Sort to Quick Sort](https://algocademy.com/blog/sorting-algorithms-explained-from-bubble-sort-to-quick-sort/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
