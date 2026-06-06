---
title: "Binary search"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: intermediate
---

# Binary search

> [!abstract] In a nutshell
> A fast way to find an item in a sorted list by repeatedly halving the search range.

## What it is
Binary search is a clever method for finding something in a list that's already sorted. Instead of checking items one by one, it jumps to the middle and asks: is my target bigger or smaller than this? Based on the answer, it throws away half the list and repeats on what's left.

Because each step discards half the remaining items, it homes in on the answer incredibly quickly. A list of a million items takes only about twenty checks. The one catch: the list must be sorted first, or the "which half" logic breaks.

Think of looking up a word in a paper dictionary. You don't start at page one. You flip to the middle, see whether your word comes before or after, and keep halving the section until you land on it. Binary search is exactly that strategy, written as code.

> [!tip] Why it matters
> - It's dramatically faster than scanning every item, especially on large lists.
> - It runs in O(log n) time, so it barely slows down even as data grows huge.
> - It's a foundational pattern that shows up in databases, libraries, and interviews.
> - It pairs naturally with a [[Sorting algorithm]] to keep data ready for fast lookups.

## Example
```python
def binary_search(a, target):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == target:
            return mid          # found it
        elif a[mid] < target:
            lo = mid + 1        # target is in the right half
        else:
            hi = mid - 1        # target is in the left half
    return -1                   # not found

print(binary_search([1, 3, 5, 7, 9, 11], 7))   # 3
```
Each loop halves the range, so even big lists are found in just a handful of steps.

## Diagram
```mermaid
flowchart TD
    A[Look at middle item] --> B{Equal to target?}
    B -->|yes| C[Found it]
    B -->|target larger| D[Discard left half, search right]
    B -->|target smaller| E[Discard right half, search left]
    D --> A
    E --> A
```

> [!warning] Common pitfalls
> - The list must be sorted first, or binary search gives wrong answers.
> - Off-by-one errors with the low and high bounds are extremely common; test edges carefully.
> - Computing the midpoint as low plus high can overflow in some languages; use low plus half the gap.
> - On tiny or unsorted data, a plain linear scan can be simpler and just as fast.

## Review
What must be true about the list before binary search works?::It must already be sorted. #flashcard
Why is binary search so fast?::Each step throws away half the remaining items, giving O(log n) time. #flashcard
Roughly how many steps does binary search need for a million sorted items?::About twenty, since log base 2 of a million is around twenty. #flashcard

## Connections
prerequisite:: [[Algorithm]], [[Array]]

## Related concepts
- [[Sorting algorithm]] — gets data into the sorted order binary search requires
- [[Time complexity]] — explains the O(log n) speed advantage
- [[Big-O notation]] — the notation used to describe that speed
- [[Algorithm]] — the broader category binary search belongs to
- [[Array]] — the indexed structure binary search jumps around in

> [!info]- Learn more
> - [Binary search - Wikipedia](https://en.wikipedia.org/wiki/Binary_search)
> - [The Binary Search — Problem Solving with Algorithms and Data Structures](https://runestone.academy/ns/books/published/pythonds/SortSearch/TheBinarySearch.html)
> - [Binary Search | Brilliant Math & Science Wiki](https://brilliant.org/wiki/binary-search/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
